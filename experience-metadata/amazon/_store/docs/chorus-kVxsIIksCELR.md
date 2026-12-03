# Digital Central: Backend Authorization for Tenant APIs

| Field | Value |
|---|---|
| Type | Chorus document (prose) |
| ID | kVxsIIksCELR |
| Project | Federated KB (linked) |
| Words | about 2900 |
| Depth | 1 |
| Found from | linked from Quip doc A9jmA0XTFQty |
| Owner | jianyume |
| Created | 2026-11-12 |
| Updated | 2026-11-12 |

## Outline

- 1. What this gives you
- 2. Prerequisites
- 3. Decisions to make before any code (D1-D7)
- 4. Changes in your own packages: 4.1 API Gateway authorizer; 4.2 Business identifier at the edge; 4.3 Routes: browser vs service callers; 4.4 Mons; 4.5 Frontend; 4.6 Monitoring and rollout
- 5. Changes in the authorizer packages
- 6. Verification checklist (per stage)
- 7. Open questions for the DiCE onboarding

## Content

Status: Draft (2026-11-12). Companion to the Digital Central Tenant Onboarding Guide (Quip doc A9jmA0XTFQty); to be merged into its access-control section later. Every code example links to Launch Acceleration's (LA) production implementation, pinned to a commit so the line numbers stay valid (links not kept here).

## 1. What this gives you

The onboarding guide's "Enabling tenant-level access control" section covers the frontend only: DC calls its access-control APIs, stores the result in cookies, and `DigitalCentralAppLayout` / `useDigitalCentralCookieContext` decide what to render. Nothing there stops a caller from hitting your backend API directly.

`DigitalCentralConsoleAuthorizer` closes that gap at the edge. It is an API Gateway REQUEST Lambda authorizer, owned by Digital Central, that:

- verifies the DC-signed JWT cookies the browser already holds (`dc-bops-token` for business permissions, `dc-uops-token` for tenant permissions),
- reads the target business from the request (a header or a query parameter, never the body),
- looks up which permission the operation requires in a server-side registry, and
- allows or denies before your service runs.

LA's backend (LADMS) has run it in enforce mode in beta, gamma and prod since 2026-09-30. Code: package DigitalCentralConsoleAuthorizerLambda, package DigitalCentralConsoleAuthorizerLambdaCDK.

## 2. Prerequisites

Everything in the onboarding guide must already be in place, in particular:

- Your backend is reachable through a Mons route under the `digitalCentral` site (`/api/{launch|apps}/{your-app}`). The DC cookies are scoped to the digital-central DA domain, so a backend reached any other way never sees them.
- Your users' permissions are granted through DC access control: business permissions via the business bindles, tenant permissions via your tenant resource type in B4A.
- Your page is rendered inside Digital Central, so the navbar has called `GetBusinessGroups` / `GetUserPermissions` and the cookies exist.
- Your backend is API Gateway REST (the authorizer is an API Gateway Lambda authorizer). Other front doors are out of scope.

## 3. Decisions to make before any code

| # | Decision | Why it matters |
| --- | --- | --- |
| D1 | **Which operations to bind.** Browser-facing operations only. Service-to-service callers sign with SigV4 and keep `AWS_IAM` routes. | An operation used by both needs two routes (see 4.3). |
| D2 | **Axis per operation.** `business` (the caller needs `Can View` / `Can Edit` on the target business) or `tenant` (the caller needs an operation on your tenant, e.g. `Can Administer`, cross-business). | Decides which cookie and claim is checked. |
| D3 | **Required permission per operation.** Exact operation names, e.g. reads accept `Can View`, writes accept `Can Edit`. No hierarchy is applied: `Can Edit` does not imply `Can View`. | Registry is the only source; callers cannot assert it. |
| D4 | **How each business-axis request names its business.** Header or query parameter, and its format. | The hard part. See 4.2. |
| D5 | **Tenant id**, exactly as it appears in the `userPermissions` claim (`{tenantId}:{operation}`). LA's is `Launch Acceleration`, with the space. | A spelling mismatch silently denies every tenant-axis request. |
| D6 | **Path prefix** for all bound operations, e.g. `/apps/dice/console`. Must not overlap with another tenant's. | The registry partitions tenants by prefix. |
| D7 | **Rollout gate.** How you move traffic onto the bound routes gradually and roll back without a deploy. LA used weblab `LAUNCH_ACCELERATION_CONSOLE_AUTHZ_ROUTE_1461484`, which switched the frontend between the legacy and console paths. | The authorizer's mode is per stage, shared by all tenants (see 5, step 2). |

Operations with no business scope (the response is identical for every caller, e.g. a global catalog) are not bound. They stay on the existing route.

## 4. Changes in your own packages

### 4.1 API Gateway: declare the authorizer

Example: the service-level declaration in LADMS's model (package LaunchAccelerationDataManagementServiceModel, file model/main.smithy lines 11-33):

```smithy
@aws.apigateway#authorizers(
    DigitalCentralConsoleAuthorizer: {
        scheme: sigv4
        customAuthType: "crossAccountSigV4"
        type: "request"
        uri: "arn:${AWS::Partition}:apigateway:${DigitalCentralConsoleAuthorizerRegion}:lambda:path/2015-03-31/functions/${DigitalCentralConsoleAuthorizerArn}/invocations"
        resultTtlInSeconds: 0
    }
)
```

and on each bound operation, e.g. model/operations/console/updateLaunchInputConsole.smithy lines 5-6:

```smithy
@http(code: 200, method: "PATCH", uri: "/launch/console/update-launch-input")
@aws.apigateway#authorizer("DigitalCentralConsoleAuthorizer")
```

Example: the two CloudFormation parameters that fill `${DigitalCentralConsoleAuthorizerArn}` and `${DigitalCentralConsoleAuthorizerRegion}`, in package LaunchAccelerationDataManagementCDK, files lib/constants.ts lines 201-238 and lib/stacks/cleStack/cleStack.ts lines 291-303.

Rules, each learned the hard way:

- **Invoke the `:live` alias, not the bare function.** The canary deployment and provisioned concurrency are on the alias, and the invoke permission is granted on the alias only. The region in the `uri` is the authorizer's region, not your API's (see the table below).
- **`resultTtlInSeconds: 0`.** The decision is per caller and per business, so a cached Allow could be replayed for another business or user.
- **Declare no `identitySource`.** API Gateway returns 401 without invoking the authorizer when a declared identity source is missing, so any declared source becomes a hard requirement on every bound operation.
- **Gateway response for denials: 400, not 403.** Mons masks any 403 from an IAM-authenticated backend as an empty 500, and 401 is an authentication signal.

  Example: LADMS smithy-build.json lines 9-26. LADMS declares it in the OpenAPI document via `jsonAdd`, not as a `CfnGatewayResponse`, because CloudFormation's re-import of the document drops API-level config the document does not declare:

  ```json
  "ACCESS_DENIED": {
    "statusCode": "400",
    "responseTemplates": {
      "application/json": "{\"message\":\"$context.authorizer.message\",\"errorType\":\"$context.authorizer.errorType\",\"requestId\":\"$context.requestId\"}"
    }
  }
  ```

  Gateway response templates are not Velocity: only plain `$context.*` substitution works.
- **A gateway response change does nothing until the stage is redeployed.** Editing a status code in the API Gateway console also silently resets the template; re-check after any console edit.

Authorizer to invoke, per stage:

| Your stage | Authorizer ARN | Authorizer region |
| --- | --- | --- |
| Beta / Gamma | `arn:aws:lambda:us-west-2:654654362268:function:DigitalCentralConsoleAuthorizerLambda:live` | `us-west-2` |
| Prod | `arn:aws:lambda:us-east-1:058264097602:function:DigitalCentralConsoleAuthorizerLambda:live` | `us-east-1` |

### 4.2 Make the business identifier visible at the edge

A Lambda authorizer never receives the request body. For every business-axis operation, the business must be in a header (`@httpHeader`) or query parameter (`@httpQuery`), and it must be the same field your service reads, so a caller cannot name one business at the edge and act on another in the body. Path parameters (`@httpLabel`) are not supported.

Example: LADMS moved the body identifiers of its write operations to headers, in updateLaunchInputConsole.smithy lines 10-31 (`@httpHeader("dc-client-onboarding-id")`, `@httpHeader("dc-wave-id")`). Its reads already carried the id as a query parameter, so they needed no model change beyond the new path, e.g. getLaunchInputConsole.smithy.

What the authorizer can parse today (`IdentifierKind`, package DigitalCentralConsoleAuthorizerLambda, src/constants/operationRegistry.ts lines 22-31):

| Kind | Format | Example binding |
| --- | --- | --- |
| `BusinessName` | The business name itself, e.g. `PrimeVideo`. Must not contain `-`. | header `dc-client-business` |
| `ClientOnboardingId` | LA launch id, business at segment 1 | header `dc-client-onboarding-id`, query `client-onboarding-id` |
| `WaveId` | LA wave id, business at segment 2 | header `dc-wave-id`, query `wave-id` |

The permission claims are keyed on business name, not business profile id (`amzn.dc.business.*`). If your requests carry a profile id or your own resource id, either send the business name as well (recommended: `dc-client-business`, already defined as `BUSINESS_HEADER`, operationRegistry.ts lines 140-144), or add a new `IdentifierKind` (see 5, step 3).

Exactly one identifier binding may be present per request; two different identifiers are refused as ambiguous.

### 4.3 Routes: browser vs service callers

- **Browser-only operation:** move it under your console prefix (D6) and add the authorizer trait in place.
- **Used by the browser and by service callers:** keep the existing `AWS_IAM` operation untouched and add a `<Name>Console` twin under the console prefix. Have both activities call a shared handler.

  Example: `GetLaunchSummaryConsoleActivity.java` and `GetLaunchSummaryHandler.java` in package LaunchAccelerationDataManagementService (src/main/java/com/amazon/launchaccelerationdatamanagementservice/...).

  Do not let the console activity call the legacy activity: Coral metrics annotations are woven at compile time, so the call fires the legacy operation's metrics as well.

### 4.4 Mons

- **Route:** a prefix route for the console prefix (e.g. `/api/apps/dice/console`) to your backend config. LA's is `/api/launch/console` on the `digitalCentral` site. A path with no Mons route returns the SPA shell with HTTP 200, so a write appears to succeed and writes nothing.

  (Image: LA's Mons routes on the digitalCentral site: /api/launch/console maps to LaunchAcceleration / LaunchAccelerationBackendConfig.)
- **Forwarded headers:** Mons forwards only the request headers on the backend config's allowlist ("Custom Request Headers List" in Monster). Every identifier header (e.g. `dc-client-business`) must be on it, in every stage, by hand. It is not in version control. A missing entry makes the authorizer see no identifier, which looks exactly like a missing permission. Add entries first: they are inert until a request sends the header.

Example: LA's backend config `LaunchAccelerationBackendConfig`. The settings that matter here, as returned by the Mons metadata API on 2026-11-12 (API Gateway host names left out):

```json
{
  "name": "LaunchAccelerationBackendConfig",
  "backends": {
    "NA-BETA": "<API Gateway wd6onza4la, us-west-2>",
    "NA-PROD": "<API Gateway 12fvn4eznl, us-east-1>"
  },
  "protocolAuthentication": "IAM",
  "awsService": "execute-api",
  "iamRoles": {
    "NA-BETA": "arn:aws:iam::046471611638:role/MonsAPIGatewayAccessRole",
    "NA-PROD": "arn:aws:iam::249159673624:role/MonsAPIGatewayAccessRole"
  },
  "allowListRequestHeaders": [
    "dc-client-onboarding-id",
    "referer",
    "dc-wave-id",
    "x-original-args",
    "dc-client-business"
  ]
}
```

`allowListRequestHeaders` is the "Custom Request Headers List" in Monster (image: Monster page showing dc-client-business, dc-client-onboarding-id, dc-wave-id, referer, x-original-args). `protocolAuthentication: IAM` is why a 403 from your API is masked as a 500 (4.1).

### 4.5 Frontend

- **Send the identifier header** on every bound call, from the same value the request body uses. Never send an empty value: the authorizer treats it as absent and returns `DigitalCentralAuthorizationError`.

  Example: `submitLaunchInput` in package LaunchAccelerationApplicationCoreFacades, src/api/la-data-management-facade.ts lines 269-289, sends `dc-wave-id` for a wave and `dc-client-onboarding-id` otherwise.
- **Recognise a refusal.** A denial is HTTP 400 with one of these `errorType` values in the body. Branch on `errorType`, not on the status, because your service's own validation errors are also 400 (see the table below). Show `message` from the body: it is written for end users.

  Example: refusal detection in `throwIfAuthorizationFailed`, package LaunchAccelerationApplicationWebsite, src/api/utils.ts lines 32-64, and the session re-mint in `remintAuthToken`, src/api/sessionRetry.ts.
- **Every call site must handle both failure modes.** If your facade returns `null` on ordinary errors and throws on a refusal, components need both an `if (!response)` branch and a `catch`, plus `finally` to reset spinners. Forgetting either fails silently.

Denial `errorType` values:

| `errorType` | Meaning | Suggested handling |
| --- | --- | --- |
| `DigitalCentralSessionExpired` | No usable token. Tokens expire after 15 minutes. | Re-mint once (call DC `GetBusinessGroups`, which sets `dc-bops-token`), then retry. |
| `DigitalCentralAccessDenied` | Token valid, permission missing for that business. | Show the message; no retry. |
| `DigitalCentralAuthorizationError` | Our side or a misconfiguration (operation not registered, identifier missing or unparseable). | Show the message; log `requestId`. |

### 4.6 Monitoring and rollout

- Add alarms for each bound operation, like any other API. Example: LADMS's `API_OPERATIONS` list in package LaunchAccelerationDataManagementCDK, lib/stacks/monitoringStack.ts line 54.
- Roll out behind your gate (D7): ship the bound routes, move a small share of browser traffic onto them, watch denials, then dial up.
- Denials are investigated in the authorizer's logs (owned by DC). Give us the `requestId` from the response body.

## 5. Changes in the authorizer packages

These changes are in DC-owned packages, but the tenant team makes them, in CRs that the Digital Central team reviews and approves. Open a SIM with the decisions from section 3 first, so the review has the context.

| # | Change | Where | Example to copy |
| --- | --- | --- | --- |
| 1 | **Register your tenant:** a `TenantOperations` entry (`tenantId` D5, `pathPrefix` D6, one `OperationRule` per bound operation from D2-D4), appended to `TENANTS`. The existing registry tests assert that every rule key starts with your prefix and that prefixes do not overlap, so they cover your entry automatically. | package DigitalCentralConsoleAuthorizerLambda, src/constants/operationRegistry.ts | Types `OperationRule` / `TenantOperations`: L50-L108. LA's tenant entry and `TENANTS`: L294-L308. Rules: header write L183-L187; business-name write L213-L219; query read with tenant-admin fallback L223-L228; tenant-axis admin op L272-L275. Tests: tests/constants/operationRegistry.test.ts L116-L135. |
| 2 | **Soak plan (no code today).** `AUTHZ_MODE` is set per stage for the whole authorizer and is `enforce` in beta and prod, so your operations are enforced from their first request. There is no per-tenant log-only period unless one is added. Until then your rollout gate (D7) is the only soak and rollback. Discuss with DC before starting. | package DigitalCentralConsoleAuthorizerLambdaCDK, lib/pipeline/constants.ts | `AuthorizationMode`, L99-L115 |
| 3 | **New identifier kind**, only if you cannot send a business name (4.2). Agree the format with DC first. | operationRegistry.ts `IdentifierKind`, src/utils/businessIdentifierUtil.ts | `IdentifierKind` L22-L31; businessIdentifierUtil.ts |
| 4 | **Allow your API Gateway to invoke the authorizer:** add your accounts and regions per stage. The beta authorizer serves both beta and gamma consumers. Without this, every bound operation returns 500. | package DigitalCentralConsoleAuthorizerLambdaCDK, lib/pipeline/constants.ts | `AuthorizerConsumers`, L78-L97, consumed in lib/stacks/serviceStack.ts L113-L126 |
| 5 | **Deploy order:** steps 1, 3 and 4 must reach each stage before you bind any operation there. An operation bound in your model but missing from the registry is refused with `DigitalCentralAuthorizationError`; a missing invoke permission returns 500. | both authorizer pipelines | n/a |

## 6. Verification checklist (per stage)

1. Unsigned `curl` to a bound path with no cookies returns 400 `DigitalCentralSessionExpired`. (Do not SigV4-sign probes: a signed call can be stopped by your API's resource policy before the authorizer runs.)
2. A user with the permission succeeds through the DC page.
3. A user without it gets 400 `DigitalCentralAccessDenied` and sees the message.
4. A request with the identifier header removed gets 400 `DigitalCentralAuthorizationError` (proves the header is required, and that Mons forwards it when present).
5. After 15 minutes idle, the next call re-mints and succeeds (session retry works).
6. Ask DC to confirm the authorizer logs show your tenant's operations allowed, with no `internal` denials from real browsers.

## 7. Open questions for the DiCE onboarding

1. Which DiCE operations are browser-facing, and which also have service callers? (D1, 4.3)
2. Business or tenant axis per operation, and the tenant id DiCE uses in DC access control. (D2, D5)
3. How DiCE requests identify the business today: name, profile id, or a DiCE resource id? (D4, section 5 step 3)
4. DiCE's API Gateway accounts and regions per stage. (section 5 step 4)
5. DiCE's rollout gate, given there is no per-tenant log mode yet. (D7, section 5 step 2)

## Links found

| Kind | ID or name |
|---|---|
| quip | A9jmA0XTFQty |
| package | DigitalCentralConsoleAuthorizerLambda |
| package | DigitalCentralConsoleAuthorizerLambdaCDK |
| package | LaunchAccelerationDataManagementServiceModel |
| package | LaunchAccelerationDataManagementCDK |
| package | LaunchAccelerationDataManagementService |
| package | LaunchAccelerationApplicationCoreFacades |
| package | LaunchAccelerationApplicationWebsite |
