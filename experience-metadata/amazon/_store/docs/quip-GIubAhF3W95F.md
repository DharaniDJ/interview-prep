# DC Managed Authorizer Lambda Runbook

| Field | Value |
|---|---|
| Type | Quip document |
| ID | GIubAhF3W95F |
| Project | Federated KB (linked) |
| Words | 2178 |
| Depth | 1 |
| Found from | linked from BPe4Ay4coRg1 |

## Outline

  - Supported Features
  - Application Specific Resources
  - Pre Requisites
  - 
  - Post Onboarding Validation Steps
- CloudWatch Logs Diagnosis
- Authorizer Lambda Failure Modes
  - Failure 1 - User is not authorized
  - Failure 2 - Expired token
  - Failure 3 - Invalid Signature
  - Failure 4 - Missing Headers
  - Failure 5 - Token Not Found

## Content

# Overview
**This document contains...**
* **SOP to onboard DC authorizer lambda to DC tenant backend API gateways.**
* **List of onboarded DC tenant backend API gateways.**
* **Troubleshooting guide**
​
Digital Central authorizer lambda is a managed authorization solution built on top of Digital Central’s access control model.
This authorizer is a lightweight lambda function that acts as an authorization middleware for AWS API Gateway.
### Supported Features
* API endpoint protection using token based stateless authorization.
* Out of the box capabilities for verifying signed Digital Central tokens with custom claims.
* Supports both Digital Central business and native tenant application defined permissions.
---
# Resources
* **Application Package** - DigitalCentralConsoleAuthorizerLambda [package DigitalCentralConsoleAuthorizerLambda]
* **CDK Package** - DigitalCentralConsoleAuthorizerLambdaCDK [package DigitalCentralConsoleAuthorizerLambdaCDK]
* **Pipelines** - Pipelines URL [pipeline DigitalCentralConsoleAuthorizerLambda]
* **Primary Version Set** - DigitalCentralConsoleAuthorizerLambda/development [version set DigitalCentralConsoleAuthorizerLambda/development]
* **Design Doc** - DC Access Control - Server Side Authorization LLD [Quip doc BPe4Ay4coRg1]
### Application Specific Resources
* **CloudFront JWKs URI \(Beta\) **
 * https://d3r02sgr2p4xsh.cloudfront.net/.well-known/jwks.json
* **CloudFront JWKs URI \(Prod\) **
 * ****https://d2gh30mytmi266.cloudfront.net/.well-known/jwks.json
* **Authorizer Lambda ARN \(Beta\) **
 * arn:aws:lambda:us-west-2:654654362268:function:DigitalCentralConsoleAuthorizerLambda
* **Authorizer Lambda ARN \(Prod\) **
 * arn:aws:lambda:us-west-2:058264097602:function:DigitalCentralConsoleAuthorizerLambda
---
# Onboarding DC Authorizer Lambda to API Gateway
### Pre Requisites
* Mons Control Plane [package MonsControlPlane, file src/main/java/com/amazon/mons/control/backend/IAMProxy.java L48,L120,L119,L118,L121,L122,L49,L50] will wrap exceptions into a **500 internal error** when a response header contains **x-amnz-errorType **regardless if the response is a **401 Unauthorized** or **403 Forbidden**. The API Gateway response for **403** type errors must override the **x-amzn-errorType** header with the context returned from the authorizer lambda.
 * [image: Screenshot 2025-07-22 at 3.21.07 PM.png]
* Update the tenant application backend config to allow **two** required request headers.   
_Link to example LA Backend Config [internal link removed: monster.mons]_
 * **Dc-Auth-Context**
  * This header is structured as {**prefix**}-{**businessId** or **tenantID**}.
  * There are 2 header prefixes, **buid** and **tid**, where **buid** is used to authorize requests with **dc-bops-token** and **tid** is used to authorize requests with **dc-uops-token**.
  * An example header value for authorizing against business operations is **buid-Music**
  * An example header value for authorizing against tenant operations is **tid-Dochub**
 * **Dc-Required-Permission**
  * The value of this header must match the authorized operations in the token payload.
  * An example header value is **Can View**
* Tenant application frontend HTTP clients must send both required headers for any API endpoint that requires authorization.   
_DC auth tokens are already automatically passed per request as a cookie._
###   
Onboarding Steps 
* Add the appropriate tenant team API Gateway ARN to DC Lambda Authorizer’s resource based policy.
 * [DC Auth Lambda] **Beta** AWS Account - 654654362268 [pipelines page]
 * [DC Auth Lambda] **Prod** AWS Account - 058264097602 [pipelines page]
 * {  
   "Sid": "test-personal-stacks-la-apigateway",  
   "Effect": "Allow",  
   "Principal": {  
     "Service": "[AWS endpoint apigateway]"  
   },  
   "Action": "lambda:InvokeFunction",  
   "Resource": "arn:aws:lambda:us-west-2:{DC-AWS-Account#}:function:DigitalCentralConsoleAuthorizerLambda",  
   "Condition": {  
     "ArnLike": {  
       "AWS:SourceArn": "arn:aws:execute-api:us-west-2:{tenant-AWS-Account#}:{tenant-API-Gateway-ID}/authorizers/*"  
     }  
   }  
}
* Create an authorizer for the tenant application API Gateway.
 * **Beta Authorizer**
  * **ARN** - arn:aws:lambda:us-west-2:654654362268:function:DigitalCentralConsoleAuthorizerLambda
  * **Region** - us-west-2
 * **Prod Authorizer **
  * **ARN** - arn:aws:lambda:us-west-2:058264097602:function:DigitalCentralConsoleAuthorizerLambda
  * **Region** - us-west-2
 * [image: Screenshot 2025-07-22 at 3.29.35 PM.png]
* Configure an appropriate TTL for authorization cache.   
_Both DC auth tokens have a cookie and token TTL of 15 minutes._
* Determine which API endpoint requires authorization.
* Configure your route to use the lambda authorizer you created in **step 1**.   
_At this step, if you have not completed the pre-requisite, you may see unintended request failures if you are making API requests from the UI through mons proxy. _
 * [image: Screenshot 2025-07-22 at 3.32.22 PM.png]
​
### Post Onboarding Validation Steps
* Confirm that the onboarding pre requisites were completed.
* Confirm that the tenant application HTTP client is passing the required headers (**dc-auth-context **and** dc-required-permission**).
* Confirm that the tenant application’s mons backend config is configured to send the required headers under **Custom Request Headers List**
* Sign off with DC team that authorization is working as expected.
---
# Onboarded API Gateways
|CDK Package|Owning Team|Mons Backend Config|Status|Weblab|Tracking SIM|
|---|---|---|---|---|---|
|LaunchAccelerationDataManagementCDK [package LaunchAccelerationDataManagementCDK]|ClientX|LaunchAccelerationBackendConfig [internal link removed: monster.mons]|Onboarding In Progress|DIGITAL\_CENTRAL\_AUTHZ\_1288608 [weblab DIGITAL_CENTRAL_AUTHZ_1288608]|SIM [SIM CLIENTX-281]|

---
# Troubleshooting
## CloudWatch Logs Diagnosis
The expected happy path log output should look like this below when a user is authorized.

```
{  
    "level": "INFO",  
    "message": "User sawdan is authorized with claim: buid-Wondery and operation: [Can View] for API method: arn:aws:execute-api:us-west-2:940091266692:2duyb0tisb/ESTestInvoke-stage/GET/",  
    "sampling_rate": 0,  
    "service": "DigitalCentralConsoleAuthorizer",  
    "timestamp": "2025-07-22T20:49:19.185Z",  
    "xray_trace_id": "1-687ff94f-8747df32e198e216e96a21b2",  
    "environment": "beta",  
    "methodArn": "arn:aws:execute-api:us-west-2:940091266692:2duyb0tisb/ESTestInvoke-stage/GET/",  
    "principalId": "sawdan",  
    "auditInfo": {  
        "requestId": "68c0e6dc-7ac4-4e63-b007-8fca30ea6188",  
        "userArn": "arn:aws:sts::940091266692:assumed-role/IibsAdminAccess-DO-NOT-DELETE/ConduitAccountService+Prod+Default+NA+Fleet+P-sawdan",  
        "caller": "AROA5VYOOK2CJ7VE5TPI4:ConduitAccountService+Prod+Default+NA+Fleet+P-sawdan",  
        "apiPath": "/",  
        "httpMethod": "GET"  
    }  
}
```
Each log output has application specific additional fields.
* **methodArn**
 * This field determines the intended method that the DC authorizer lambda is checking authorization for.
 * Each API Gateway endpoint has a method ARN value, for example, **arn:aws:execute-api:us-west-2:940091266692:2duyb0tisb/\*/GET/features/launch/get-launch-input**
* **principalId**
 * This field is either the **user alias** (extracted from the JWT **sub** field) or a hard coded **unauthorized-principal**.
 * This field may be used to determine the legitimacy of the authorization request.
 * If token verification fails, the value of this field is **unauthorized-principal **as the authorizer can not determine if the request is for the intended user.
* **auditInfo**
 * This field contains the necessary information to trace back what entity is making the authorization request.
 * This is helpful for determining where the authorization request originated from.
* **errorDetails **
 * This is an optional field that determines the cause of the authorization failure. This message is bubbled up and logged at the entry point of the request.
​
## Authorizer Lambda Failure Modes
_Cyberchef [internal link removed: cyberchef.infosec] provides a set of useful tools to validate DC JWTs \(JSON Web Token\) manually._
### Failure 1 - User is not authorized
**Cause**
The token was verified but the user is missing the correct permission in the token payload to access a resource.
​
**Sample Log Output**

```
{  
    "level": "WARN",  
    "message": "Authorization failed",  
    "sampling_rate": 0,  
    "service": "DigitalCentralConsoleAuthorizer",  
    "timestamp": "2025-07-22T20:52:18.707Z",  
    "xray_trace_id": "1-687ffa02-45764e2c0a4f03c92bce9219",  
    "environment": "beta",  
    "methodArn": "arn:aws:execute-api:us-west-2:940091266692:2duyb0tisb/ESTestInvoke-stage/GET/",  
    "principalId": "sawdan",  
    "auditInfo": {  
        "requestId": "7415f006-c281-4617-a6d7-35bf3955726b",  
        "userArn": "arn:aws:sts::940091266692:assumed-role/IibsAdminAccess-DO-NOT-DELETE/ConduitAccountService+Prod+Default+NA+Fleet+P-sawdan",  
        "caller": "AROA5VYOOK2CJ7VE5TPI4:ConduitAccountService+Prod+Default+NA+Fleet+P-sawdan",  
        "apiPath": "/",  
        "httpMethod": "GET"  
    },  
    "errorDetails": "User sawdan is not authorized with claim: buid-Music and operation: [Can View] for API method: arn:aws:execute-api:us-west-2:940091266692:2duyb0tisb/ESTestInvoke-stage/GET/"  
}
```
**Debug Steps**
* Verify that the user permissions exists in the payload of the JWT.
* If the permission is missing, confirm if it is expected or if the user should have the missing permission.
* Upon confirming, add the user the appropriate business bindle or tenant bindle with the missing permission.
---
### Failure 2 - Expired token
**Cause**
The payload of the JWT contains an expiration time. The passed token inside the cookie is expired and should be renewed.
​
**Sample Log Output**

```
{  
    "level": "WARN",  
    "message": "Authorization failed",  
    "sampling_rate": 0,  
    "service": "DigitalCentralConsoleAuthorizer",  
    "timestamp": "2025-07-22T20:47:59.888Z",  
    "xray_trace_id": "1-687ff8ff-87f9126d2087bac513176b4d",  
    "environment": "beta",  
    "methodArn": "arn:aws:execute-api:us-west-2:940091266692:2duyb0tisb/ESTestInvoke-stage/GET/",  
    "principalId": "unauthorized-principal",  
    "auditInfo": {  
        "requestId": "16c0bc4f-84ba-4916-a4fa-679d2c74c78d",  
        "userArn": "arn:aws:sts::940091266692:assumed-role/IibsAdminAccess-DO-NOT-DELETE/ConduitAccountService+Prod+Default+NA+Fleet+P-sawdan",  
        "caller": "AROA5VYOOK2CJ7VE5TPI4:ConduitAccountService+Prod+Default+NA+Fleet+P-sawdan",  
        "apiPath": "/",  
        "httpMethod": "GET"  
    },  
    "errorDetails": "Token expired at 2025-07-22T20:05:23.000Z"  
}
```
**Debug Steps**
* The root cause is most likely a provider issue (either the frontend application or whoever is supplying the token). The provider is responsible for correctly passing the most up to date cookies.
* Verify that the JWT payload has a reasonable TTL, for example, **"exp": 1753219135** and **"iat": 1753218235** where **exp** is the timestamp of when the token is considered invalid and **iat** is when the token was issued.
---
### Failure 3 - Invalid Signature
**Cause**
The signature of the token could not be verified against the public key (JSON Web Key).
​
**Sample Log Output**

```
{  
    "level": "WARN",  
    "message": "Authorization failed",  
    "sampling_rate": 0,  
    "service": "DigitalCentralConsoleAuthorizer",  
    "timestamp": "2025-07-22T20:50:19.989Z",  
    "xray_trace_id": "1-687ff98b-7f5de6727dab018a921ecec0",  
    "environment": "beta",  
    "methodArn": "arn:aws:execute-api:us-west-2:940091266692:2duyb0tisb/ESTestInvoke-stage/GET/",  
    "principalId": "unauthorized-principal",  
    "auditInfo": {  
        "requestId": "54fad8b4-cf7c-4de4-a8cf-a0cd55c01874",  
        "userArn": "arn:aws:sts::940091266692:assumed-role/IibsAdminAccess-DO-NOT-DELETE/ConduitAccountService+Prod+Default+NA+Fleet+P-sawdan",  
        "caller": "AROA5VYOOK2CJ7VE5TPI4:ConduitAccountService+Prod+Default+NA+Fleet+P-sawdan",  
        "apiPath": "/",  
        "httpMethod": "GET"  
    },  
    "errorDetails": "Invalid signature"  
}
```
**Debug Steps**
* The provided token has either been forged with a different private key or there is a mismatch between the private key and public key pair.
* Confirm with another token if it can be verified with the deployed JWKS URI. If so, assume that the provided token was forged.
* Else, this is an issue with the JWKS URI. Confirm if the CloudFront URI that is hosting the JWKS is reachable.
* Confirm if the JWKS contain the correct key pair by checking the KID (Key Identifier) field with the private key ID.
---
### Failure 4 - Missing Headers
**Cause**
One or both required headers are missing the in the API request. The required headers are
* **dc-auth-context** - This field determines if the token is a business or user permissions token and tells the authorizer what claim to verify the required permission against.
* **dc-required-permission **- This field determines the permission to be verified against a single claim of token payload.
​
**Sample Log Output**

```
{  
    "level": "WARN",  
    "message": "Authorization failed",  
    "sampling_rate": 0,  
    "service": "DigitalCentralConsoleAuthorizer",  
    "timestamp": "2025-07-22T20:45:32.185Z",  
    "xray_trace_id": "1-687ff86c-242e24a8349f8c324f056291",  
    "environment": "beta",  
    "methodArn": "arn:aws:execute-api:us-west-2:940091266692:2duyb0tisb/ESTestInvoke-stage/GET/",  
    "principalId": "unauthorized-principal",  
    "auditInfo": {  
        "requestId": "59b2672a-5044-4faf-a25e-ea0e4204a3c6",  
        "userArn": "arn:aws:sts::940091266692:assumed-role/IibsAdminAccess-DO-NOT-DELETE/ConduitAccountService+Prod+Default+NA+Fleet+P-sawdan",  
        "caller": "AROA5VYOOK2CJ7VE5TPI4:ConduitAccountService+Prod+Default+NA+Fleet+P-sawdan",  
        "apiPath": "/",  
        "httpMethod": "GET"  
    },  
    "errorDetails": "Missing dc-auth-context header" // Or "Missing dc-required-permission header"  
}
```
**Debug Steps**
* This is a client side error as the authorizer is unable to find the required headers in the event request context.
* Verify that the client is sending the required headers.
* Verify that mons is not filtering out the headers in the route configurations.
---
### Failure 5 - Token Not Found
**Cause**
Either or both cookies, **dc-bops-token \(Authorized Business Permissions\)** or** dc-uops-token \(Authorized User Permissions\)** are missing in the Cookie header.
​
**Sample Log Output**

```
{  
    "level": "WARN",  
    "message": "Authorization failed",  
    "sampling_rate": 0,  
    "service": "DigitalCentralConsoleAuthorizer",  
    "timestamp": "2025-07-22T20:44:04.933Z",  
    "xray_trace_id": "1-687ff814-a45fad0eb1973f56b61e6bea",  
    "environment": "beta",  
    "methodArn": "arn:aws:execute-api:us-west-2:940091266692:2duyb0tisb/ESTestInvoke-stage/GET/",  
    "principalId": "unauthorized-principal",  
    "auditInfo": {  
        "requestId": "eb097720-5352-4dd0-b3d8-d1afd2d199ff",  
        "userArn": "arn:aws:sts::940091266692:assumed-role/IibsAdminAccess-DO-NOT-DELETE/ConduitAccountService+Prod+Default+NA+Fleet+P-sawdan",  
        "caller": "AROA5VYOOK2CJ7VE5TPI4:ConduitAccountService+Prod+Default+NA+Fleet+P-sawdan",  
        "apiPath": "/",  
        "httpMethod": "GET"  
    },  
    "errorDetails": "No token found in the cookie for auth context: buid-Wondery"  
}
```
**Debug Steps**
* This could be a client side error because the authorizer is unable parse out the cookies from the Cookie header.
* Verify that **dc-bops-token** and **dc-uops-token** is parsable from the Cookie header.
* The **dc-auth-context** header prefix determines if the **dc-bops-token** or **dc-uops-token** should be used.
* If the auth context header starts with **buid- **then the** dc-bops-token** will be used for authorization.
* If the auth context header starts with **tid-** then the **dc-uops-token** will be used for authorization.
* If the tokens are not present in the Cookie header, verify that it is getting passed per request from the UI.
* Verify that the current deployed mons site configuration [internal link removed: monster.mons] allows both tokens in the Cookie list.


## Links found

| Kind | ID or name |
|---|---|
| Quip doc | BPe4Ay4coRg1 |
| Package | DigitalCentralConsoleAuthorizerLambda |
| Package | DigitalCentralConsoleAuthorizerLambdaCDK |
| Package | MonsControlPlane |
| Package | LaunchAccelerationDataManagementCDK |
| Pipeline | DigitalCentralConsoleAuthorizerLambda |
| SIM | CLIENTX-281 |
