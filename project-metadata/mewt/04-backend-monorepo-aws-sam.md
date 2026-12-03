# Backend Monorepo: AWS SAM Standardization

Company: Mewt (now SuperPe). Working dates: late September to November 2022.

## 1. Summary

Mewt's backend monorepo held seven Python Lambda services, each with its own scripts, role steps, environment files and console checks. A developer followed about twelve manual steps, creating a development environment took about 75 minutes, and a new engineer needed about eight hours before the first successful test request. After building the log pipeline, an engineer proposed AWS SAM. A senior engineer and the manager approved a pilot on the account-verification service. The pilot defined Lambda functions, API events, roles, log groups, alarms and environment inputs in one template per service, kept existing DynamoDB tables and S3 buckets outside the stack, and added one four-step flow (validate, build, test, deploy) run through GitHub Actions with short-lived AWS roles. Production deploys needed a reviewed CloudFormation change set. Five of the seven services moved to SAM before November 2022. Median development-environment provisioning fell from 75 to 30 minutes (60%), fresh setup from 8 to 3 hours (62.5%) and manual steps from 12 to 4 (about 67%).

## 2. Context and problem

Company: Mewt was a small Bengaluru fintech team of about 15 people, including interns. Serverless services had grown with different setup steps. Some Lambda functions were deployed with scripts, some resources were checked in the AWS console, and environment values came from notes or another engineer. That made new setup slow and created differences between development environments. The pattern became visible while building the log pipeline, whose deployment used a handwritten CloudFormation template and a script; that repeated YAML helped make the case for SAM.

Before:

```text
Clone repository -> ask for environment file -> install each service differently
  -> create or check roles -> check Lambda settings -> check API routes
  -> copy table names -> run service script -> fix missing step -> deploy from laptop
```

After:

```text
Clone repository -> install one tool set -> choose service and stage
  -> validate -> build -> test -> deploy through one role (deploy ends with one smoke-test call)
```

## 3. Goals, requirements and constraints

| Kind | Item |
|---|---|
| Pilot goals | The new template matches current behavior; live data stays safe; developers use one command path; setup time falls by more than half. |
| Functional | Standard validate, build, test and deploy for each service; personal development stacks; production deploys through a pipeline only. |
| Non-functional | Small blast radius per deployment; no secrets in templates; reviewed change sets for production. |
| In scope | Lambda functions, API events, function IAM policies, log groups, alarms, environment references, tags. |
| Out of scope at first | Existing DynamoDB tables, existing S3 buckets, shared secrets, shared domains and older stateful service stacks; resource import. |
| Not migrated | The older payments and bank-integration services, because they own stateful resources and moving them needed deeper work than the remaining time allowed. |

## 4. Users and use cases

| User | Use case |
|---|---|
| New engineer | Clones the repository and makes a first test call. |
| Service owners | Deploy a service on their own using the standard template and review checklist. |
| Reviewers | Senior engineer approves production change sets. |
| Interns and engineers | Create personal development stacks. |

## 5. Architecture

| Service in the monorepo | Main job |
|---|---|
| Bank statement service | Build and serve statements |
| Onboarding service | Register merchants (its stack also holds the credit-check worker) |
| Account-verification service | Verify bank accounts (its stack also holds the log transformer) |
| Merchant-profile service | Store business profile state |
| Notification service | Send user status messages |
| Older payments service | Older payment operations (not migrated) |
| Older bank-integration service | Older bank connections (not migrated) |

The first five used SAM before November 2022. The monorepo had seven top-level serverless services.

Repository layout: a backend folder with a root build script, a shared Python folder, a services folder with one folder per service (each with its own SAM template, config file, requirements, source and tests), an events folder, a scripts folder and a docs folder. Shared Python helpers come from a versioned shared package; a single large Lambda layer was rejected because it coupled unrelated releases.

Why separate CloudFormation stacks per service: a service can deploy without every other service; a failed stack has a smaller blast radius; each service has its own role and alarms; path-based CI stays simple. Cost: cross-service values need parameters, and shared changes need dependency ordering. Nested applications and one large stack were rejected because every release would touch more resources and teams.

SAM pattern per service (described in words):

- The template transform marks it as a SAM template.
- Parameters: stage, the name of each existing table, and a permissions boundary reference.
- A Globals block repeats the same runtime (Python 3.9), timeout (15 seconds), active tracing, tags, permissions boundary and stage variable across functions. API authorization defaults to IAM.
- Log retention comes from an explicit log group for each function.
- A function resource with source folder, handler, an IAM policy limited to the existing table, and an API event (for example a POST route to verify an account).
- This pattern is a generic description; it does not reproduce any private code.

Environments:

| Environment | Rules |
|---|---|
| Development | Personal stack named by developer alias, service and stage; limited development deployment role; permission boundary on created roles; short log retention; test data only; automatic cleanup after 14 idle days |
| Production | Pipeline-only deployment role; reviewed change set; no developer laptop deployment; longer log retention; alarm checks before completion; existing tables and buckets passed as parameters; resource replacement blocked in review |

The log pipeline's parts: only the transform Lambda (with its log group) was added to the account-verification service's SAM stack. The delivery stream, the log bucket, the table schema and the query workgroup stayed in the handwritten template and script as they were, and the stream takes the Lambda's address as a parameter.

Secrets: secret values never enter templates or config files. The runtime reads them from AWS Secrets Manager; the deployment role can reference secret names, not values.

## 6. Data model

Stateful resources stay outside the stacks: existing DynamoDB tables and S3 buckets are passed in by name through stage parameters and AWS Systems Manager Parameter Store. Cross-service values are stage-specific SSM parameters instead of fixed stack exports. Personal stacks carry an idle tag used by a scheduled cleanup (14 days). Nothing else is stored.

## 7. Interfaces

| Interface | Detail |
|---|---|
| Per-service config | One SAM config file per service with a development and a production environment |
| Root build script | Wraps the four standard commands; a developer selects only the service and stage; personal stacks get a stack name from alias and service |
| CI to AWS | GitHub Actions assumes a short-lived AWS role through OpenID Connect; long-lived keys are avoided because they are harder to limit, rotate and audit |
| Domain | A platform stack owns the shared custom domain and routing values; each service's base-path mapping points to its API stage |
| Secrets | Secrets Manager at runtime |
| API caller identity | The mobile app signs the merchant in, and an identity service (for example Amazon Cognito identity pools) exchanges that sign-in for short-lived AWS credentials. The app signs each request with them, and the API's default IAM authorizer checks the signature. The service code then reads the caller's business and account membership from the merchant-profile store and rejects a request for an account the caller does not belong to. The bank statement and onboarding services use this path. Registration is the exception: a merchant who is registering has no profile yet, so the app uses a sign-up identity from the identity service to get short-lived credentials for the registration call, and the membership check does not apply to registration. The profile record created in the registration flow is what later calls check. |
| CI trust rule | The CI role's trust policy accepts only tokens from the GitHub OpenID Connect provider whose repository claim is the monorepo. There is one role per stage: pull-request jobs may assume only the development role, and only the main branch may assume the production role |
| Shared package | The shared Python folder is built as a package with a version number. Each service pins a version in its requirements. A change in the shared folder matches every service's path filter, so all service tests run |
| Permission boundary | Allows the actions a service needs at runtime (logs, the service's own tables, parameter and secret reads); denies creating IAM users, changing the boundary itself and touching production resources from a development role |

## 8. Configuration, flags and environments

- Non-secret values live in the SAM config and SSM Parameter Store; secrets in Secrets Manager.
- One template uses stage parameters and separate roles to differ between development and production.
- Standard tooling: SAM CLI, standalone cfn-lint, pytest, Make.
- CI deployed development stacks with each required stage value to test parameters.

## 9. End-to-end flows

### 9.1 Standard developer flow (four steps)

1. Validate: `sam validate` checks SAM structure; standalone cfn-lint runs separately. Output: template pass or fail.
2. Build: `sam build` packages Python code and requirements. Input: the validated template and source. Output: a build artifact.
3. Test: pytest runs for each changed service. Output: pass or fail; a failure stops the flow.
4. Deploy: `sam deploy` for the development environment creates and applies a CloudFormation change set. Input: the artifact and the chosen service and stage. Output: a development stack; one authenticated API request must then succeed. This request is the smoke test: one authenticated call to the service that must return a success status.

```text
Developer -> script(service, stage) -> validate -> build -> pytest -> deploy
  -> dev stack -> one authenticated API call (setup timing ends)
```

For fast checks, `sam local invoke` and `sam local start-api` run Lambda code and API events in local containers. Local runs cannot prove IAM or full API Gateway behavior, so a real development stack is used for IAM, API Gateway and event-source tests. A local test once missed an IAM permission that only failed in AWS; real development integration became a required step. It was found during the pilot, when the service was deployed to a real development stack and a call was denied. The missing permission was on the function's own policy for the existing table; a local run uses the developer's own credentials, so it cannot show a policy gap.

Provisioning a whole development environment deploys the shared parameters first, then the services whose values other services read, then the services that read them. The run ends when every service's smoke test passes.

### 9.2 Pull request to production

```text
Pull request -> changed paths -> validate + cfn-lint -> build -> pytest
  -> dev deploy -> integration test -> prod change set -> senior approval
  -> production deploy -> alarm check
```

1. GitHub Actions: input is the list of changed files. Path filters pick the changed service directories (a change in the shared folder picks all). Output: the services to build.
2. Each service has separate build and deploy jobs, so one service never blocks another.
3. Each selected service runs validation with cfn-lint, build and pytest, then a development deploy and an integration test (an authenticated API request returns success). Input: source and template. Output: a development stack and a pass or fail.
4. Pipeline: input is the tested artifact. It creates a production change set; a senior engineer reviews it. A change set that shows replacement of a table or bucket stops the release and the template is changed. Output: an approved change set.
5. Pipeline: executes the approved change set from the pipeline role, never from a laptop. Then it reads the alarm states: an alarm in the alarm state counts as a failed release. Output: a production stack and an alarm check result.
6. Order: shared values deploy first, then the services that consume them.

### 9.3 Migrating a stateless service

1. Engineers map the service's resources: functions, API events, roles, log groups, alarms, references to existing tables. Output: a resource list for the template.
2. SAM creates new functions with generated names and a new API stage; stateless functions are recreated, not imported. Input: the template. Output: a new stage next to the old one.
3. Cutover moves the service's base-path mapping on the shared domain to the new stage. Input: the mapping; output: traffic on the new stage.
4. Errors are watched for one week before the old functions are removed.
5. Rollback: switch the mapping back; the old functions are still there for the week.

The cutover used a single mapping switch per service, not gradual traffic shifting, with the old functions kept for one week as the rollback.

```text
Shared domain -> base-path mapping -> old API stage
   cutover: mapping -> new API stage (watch errors one week)
   rollback: mapping -> old API stage; then old functions removed
```
Stateful resources stay outside; a later project could import them into plain CloudFormation stacks (SAM does not import), retaining data.

### 9.4 Spreading the pattern

After the pilot passed, four more services moved to the same template, two of them by their own service owners using the template and review checklist, which makes five of seven services. A short demo and a six-page setup guide supported this.

```text
Pilot service -> template + review checklist + demo + setup guide
  -> 4 more services moved (2 by their owners) -> 5 of 7 on one path
```

## 10. Reliability and error handling

- CloudFormation rolls back a failed stack update; the pipeline can redeploy the last known artifact.
- Rollback was tested by confirming that a failed development update restored the prior stack.
- Stateful-resource replacement stops before deployment (change-set review).
- Stack drift is checked and console edits are stopped.
- Rollback for a service cutover is switching the base-path mapping back.

## 11. Security and access control

- Production deploys only through the pipeline role with approval.
- Developers deploy personal stacks through a limited role with a permission boundary on created roles.
- OIDC short-lived roles instead of long-lived keys.
- Secrets in Secrets Manager; the deploy role sees names, not values.
- Development uses test data only.

## 12. Performance, scale and cost

- Thirty minutes to provision covers five stacks, dependency builds and smoke tests; each stack takes about four to six minutes.
- Personal stacks are close to zero cost while idle (Lambda); logs have short retention; unused stacks are cleaned after 14 idle days.

## 13. Testing and quality

| Check | Detail |
|---|---|
| Template checks | `sam validate`, standalone cfn-lint, and a change-set replacement check |
| Unit tests | pytest per changed service |
| Integration | One authenticated API request must succeed on a real development stack; also ends the setup timing |
| Rollback test | A failed development update must restore the prior stack |
| Parameter test | CI deploys development with each required stage value |
| Local tests | `sam local` for fast checks only; it cannot prove IAM or API Gateway behavior |

## 14. Build, CI/CD, deployment and rollout

Tool choice:

| Option | Good part | Main cost | Decision |
|---|---|---|---|
| Raw CloudFormation | Full AWS control | More serverless template work | SAM reduced repeated YAML |
| AWS SAM | Serverless syntax and local tools | AWS-specific, still YAML | Selected |
| AWS CDK | Reusable code constructs | More abstraction and team learning | Not selected in 2022 |
| Terraform | Broad provider support | Another state and tool path | Not selected |
| Serverless Framework | Fast serverless setup | Plugin and tool dependency | Not selected |

Why SAM: the team already used AWS and understood CloudFormation concepts; SAM added shorter serverless resources and local commands and solved the problem without another programming framework. SAM is a CloudFormation transform plus serverless development tools, not a separate deployment engine; AWS transforms it into CloudFormation. Global settings were repeated per template; the Globals section lets functions share runtime, timeout, tracing and tags.

Approval gates, in order: the manager and a senior engineer approved one pilot on the account-verification service after a working demo; a senior engineer reviews every production change set; service owners follow the review checklist before moving their own service.

Rollout: pilot on the account-verification service (chosen because its tables could stay outside the stack; the team approved one limited pilot because a working demo existed), then four more services after the pilot, two of them moved by their owners. Five of seven by November 2022.

## 15. Monitoring, alarms and operations

- Alarms are defined in each service's template; production checks alarms before completing. The alarms cover function errors, function throttles and API 5XX responses for each service. The pipeline reads the alarm states after the deploy finishes; an alarm in the alarm state is read as a failed release.
- Drift is checked on each stack before a production change set is reviewed, and console edits are stopped. The service owner acts on a drift finding by putting the change into the template or undoing it.
- A scheduled cleanup removes personal stacks after 14 idle days. Each personal stack carries a last-deployed tag; the cleanup compares that date with today. The cleanup runs more often than every 14 days.
- Errors watched for one week after each cutover.

## 16. Incidents, bugs and fixes

| Date | What broke | Cause | Fix | Result |
|---|---|---|---|---|
| During the pilot, autumn 2022 | A local test passed but an IAM permission was missing in AWS | `sam local` cannot prove IAM | Real development-stack integration made a required step | Gap closed |

## 17. Metrics and results

| Number | Meaning | How measured | Period |
|---|---|---|---|
| Provisioning median 75 min to 30 min (60% lower) | Time from a ready laptop to deploy shared parameters and all five service stacks in dependency order, until every smoke test passes; production access excluded | `(75 - 30) / 75 = 60%`; three old-path data points (two timed rebuilds and one recent joiner's setup notes, so the baseline is approximate) and five timed new-path runs | Late September to November 2022 |
| Worst observed provisioning 105 min to 38 min | Maximum of the data points | Observed | Same |
| Fresh setup 8 hours to 3 hours (62.5% lower) | Clean clone with tool installation and development access to the first successful API call; production access excluded | `(8 - 3) / 8 = 62.5%` | Same |
| Manual setup steps 12 to 4 (66.7%) | Manual actions a developer performs; the list of twelve and the counting rule are below | `(12 - 4) / 12 = 66.7%` | Same |
| Services on one SAM path 0 to 5 of 7 | Adoption | Count | By November 2022 |
| Setup data points | 3 on the old path (two timed rebuilds and one recent joiner's setup notes), 5 timed on the new path (two interns, two engineers, one clean rebuild of an environment) | Count | Same |

Only the medians and maxima above are kept, not each data point. A median of three old values that includes one note-based value is approximate, and so is the 8-hour figure.

Counting rule: a manual step is an action a person does by hand that can be skipped or done wrong. Cloning the repository and installing the tool set on a laptop are one-time actions and are not counted on either side. The test call at the end is counted on both sides: a by-hand step before, and part of the deploy command after. Installing a service's own dependencies is counted before (step 4) and is done by the build command after. The twelve manual steps before, and the command that replaced each:

| Number | Manual step before | Replaced by |
|---|---|---|
| 1 | Read the README for the service | The single root script (build) |
| 2 | Ask a teammate for the environment file | Stage parameters (deploy) |
| 3 | Copy environment values into the service | Stage parameters (deploy) |
| 4 | Install the service's dependencies in its own way | Build |
| 5 | Create or check roles in the console | Validate (roles are in the template) |
| 6 | Check Lambda settings in the console | Validate |
| 7 | Check API routes in the console | Validate |
| 8 | Copy table names | Stage parameters (deploy) |
| 9 | Run the service's own script | Build |
| 10 | Find and fix the step that was missing | Test (a missing piece shows as a failing test) |
| 11 | Deploy from a laptop | Deploy |
| 12 | Make a test call by hand | Deploy (the integration call) |

After: four commands (validate, build, test, deploy) run through one script with the service and stage as its arguments; deploy includes the smoke-test call. The same counting rule gives twelve steps before and four after.

Baselines: the three old-path provisioning values are 75 minutes and 105 minutes from the two timed rebuilds, and a value of 75 minutes or less from the recent joiner's setup notes, which also listed provisioning time. With a third value of 75 or less, the middle value is 75 and the largest is 105. The 8-hour fresh-setup baseline is the joiner's clean-clone setup notes (a clean clone by a new person); the timed rebuilds cover provisioning only. Old provisioning covered the same five services as the new 30 minutes. The 3 hours is the median of the five timed new-path runs.

No p99 is reported: eight data points cannot support a stable tail percentile; a calculated p99 would only repeat the observed maximum, so median and maximum are used. The median is used because one download or access delay could distort an average. Only one month of drift data existed, so no drift reduction is claimed.

## 18. Decisions and trade-offs

| Decision | Options | Chosen | Why | Trade-off |
|---|---|---|---|---|
| Stack layout | One stack, nested applications, a stack per service | A stack per service | Smaller blast radius, independent deploys | Cross-service parameters and ordering |
| Stateful resources | Import into SAM or keep outside | Keep outside | Removes data replacement risk from the migration | Resources stay unmanaged for now |
| Shared code | Large Lambda layer or versioned shared package | Shared package | Layer coupled unrelated releases | Package versioning |
| Cross-service values | Stack exports or SSM parameters | SSM parameters | Avoids fixed exports | Parameter management |
| Migration | Recreate or import stateless functions | Recreate, with mapping cutover | Easy rollback by mapping | Generated function names |
| Scope | Move all seven or five | Five | Older services own stateful resources | Two services remain on the old path |
| Credentials | Long-lived keys or OIDC | OIDC | Easier to limit, rotate, audit | Setup work |
| Production deploys | Laptop or pipeline | Pipeline with approval | Safety | Slower |
| Tool | SAM, CloudFormation, CDK, Terraform, Serverless Framework | SAM | See section 14 | AWS-specific |

Owners' concerns: migration risk and another YAML standard. Support was gained by showing one working service and measured setup time.

## 19. Known limits and future work

- Two older services (payments, bank integration) remain on the old path.
- Add temporary pull-request stacks and policy checks earlier.
- Import stateful resources through plain CloudFormation in a later project.
- Drift reduction is unmeasured.

## 20. Timeline

| Date | Milestone |
|---|---|
| September 2022 | Log pipeline delivered; SAM proposed after its setup exposed the pattern |
| Late September 2022 | SAM proposed, in the last days of the log work |
| October 2022 | Pilot on the account-verification service, started after the 30 September log cutover |
| October to November 2022 | Four more services moved after the pilot, two of them by their owners |
| November 2022 | Five of seven services on SAM |

## 21. Lessons learned

- Infrastructure code must replace hidden steps, not only describe resources.
- Stateful resources need a separate migration plan.
- Local emulation cannot prove IAM or real cloud behavior.
- A small pilot earns trust faster than a large proposal.
- A standard needs process, access, tests and clear ownership.

## 22. Where sources give different figures

| Item | Figure used | Other figure |
|---|---|---|
| Provisioning change | 75 to 30 minutes (60%) | Another figure given: over 50% |
| Setup data points | 3 old and 5 new (8 total) | The final summary says "eight data points" |
