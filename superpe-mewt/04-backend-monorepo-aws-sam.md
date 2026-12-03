# Interview Prep: AWS SAM for the Backend Monorepo

**Company:** Mewt, now SuperPe  
**Role:** Full-time Software Engineer  
**Location:** Bengaluru, India  
**Tenure:** May 2022 through November 2022  
**Tech team:** About 15 people, including interns  
**Working project dates:** September through November 2022

> This is a practice narrative. The behavioral PDF does not describe the SAM work. Service count, repository layout, CI tool, setup measurements, and rollout details are realistic values added for practice.

---

## 1. Updated resume bullet

> **Introduced AWS SAM across five Python serverless services in Mewt’s backend monorepo, cutting development-environment provisioning from 75 to 30 minutes and fresh setup from 8 to 3 hours while creating one reviewed deployment path.**

Shorter version:

> **Introduced AWS SAM across five backend services, cutting environment provisioning 60% and fresh developer setup 62.5%.**

---

## 2. Context

“Mewt was a small fintech team with around 15 people, including interns. We moved quickly, but our serverless services had grown with different setup steps.

Some Lambda functions were deployed with scripts. Some resources were checked through the AWS console. Environment values came from notes or another engineer.

That made new setup slow and created differences between development environments. I proposed AWS SAM after seeing the same problem while building the verification-log pipeline.”

---

## 3. Working service list

These are clear practice names, not proven internal names.

| Service | Main job |
|---|---|
| `bank-statement-service` | Build and serve statements |
| `onboarding-service` | Register merchants |
| `account-verification-service` | Verify bank accounts |
| `merchant-profile-service` | Store business profile state |
| `notification-service` | Send user status messages |
| `payments-service` | Older payment operations |
| `bank-integration-service` | Older bank connections |

The monorepo had seven top-level serverless services.

Five used SAM before I left in November.

The older payments and bank-integration services stayed on the prior path. They owned stateful resources.

The credit-check worker lived inside the onboarding stack.

The log transformer lived inside the account-verification stack.

---

## 4. Numbers to remember

| Metric | Before | After | Change |
|---|---:|---:|---:|
| Dev environment provisioning | 75 minutes | 30 minutes | 60% lower |
| Worst observed provisioning | 105 minutes | 38 minutes | Supporting value |
| Fresh clone to first test call | 8 hours | 3 hours | 62.5% lower |
| Manual setup steps | 12 | 4 | 67% lower |
| Services using one SAM path | 0 | 5 | Shared standard |
| Setup data points | 3 on old path (2 timed, 1 from notes) | 5 timed on new path | Median used |

The resume should use median provisioning time.

P99 was considered but not calculated.

Eight setup data points cannot support a stable p99.

Use the observed maximum as supporting context.

All values are realistic practice values.

---

## 5. Thirty-second answer

“At Mewt, seven serverless services shared one repository, but each had different setup steps. A fresh development environment took about 75 minutes to create, and a new engineer needed most of a day before the first test call.

I piloted AWS SAM on the account-verification service. I created a common template pattern, named environment settings, and one GitHub Actions flow. Five services adopted it.

Provisioning fell from 75 minutes to 30. Fresh setup fell from eight hours to three. I learned that infrastructure as code works only when commands, access, testing, and ownership are also standard.”

---

## 6. Sixty-second answer

“At Mewt, our backend monorepo held seven AWS Lambda services. Each service had its own scripts and setup notes. Developers used about twelve manual steps to create a working development environment.

After building the verification-log pipeline, I proposed AWS SAM to our senior engineer. I built a pilot for `account-verification-service`. The template defined Lambda, API events, roles, alarms, and environment inputs. Existing DynamoDB tables and S3 buckets stayed outside the SAM stack and entered through parameters, so no live data moved.

I added one flow: validate, build, test, and deploy. GitHub Actions used a short-lived development role. Production still required approval and a reviewed CloudFormation change set.

After the pilot, I migrated two more services. Two owners moved theirs with my template. Five of seven services moved before I left.

Median development provisioning fell from 75 minutes to 30. Fresh clone to first test call fell from eight hours to three. The main lesson was to pilot first and protect stateful resources during every migration.”

---

## 7. Main STAR speech

### Situation

“In September 2022, I had just delivered a serverless logging pipeline. Building its development environment exposed a wider problem.

Our backend monorepo held seven Python Lambda services. Each service used different scripts, role steps, environment files, and console checks.

A developer followed about twelve manual steps. Provisioning one development environment took around 75 minutes. A new engineer often needed eight hours before making the first successful test request.

The tech team had around 15 people, including interns. Hidden setup knowledge cost a lot for a small team.”

### Task

“I proposed using AWS SAM to a senior engineer and my manager.

They approved one pilot on `account-verification-service`.

My goal was to prove four things: the new template matched current behavior, live data stayed safe, developers used one command path, and setup time fell by more than half.

After the pilot, I would help service owners migrate. I did not need to move every service before showing value.”

### Action

“I first wrote down the old setup path. It had twelve steps across a README, scripts, copied environment values, and AWS console work.

I mapped the pilot service’s resources: Lambda functions, API Gateway events, IAM policies, log groups, alarms, and references to existing DynamoDB tables.

I kept stateful resources outside the new stack. Their names came from stage parameters and SSM Parameter Store. This avoided importing or replacing live tables during the first rollout.

For stateless Lambdas, SAM created new functions and a new API stage. The platform stack kept the shared custom domain. Cutover moved each service’s base-path mapping to the new stage. Moving it back was our rollback.

I created one `template.yaml` and one `samconfig.toml` per service. Each config had `dev` and `prod` environments. The root Makefile passed `--stack-name dev-$(ALIAS)-$(SERVICE)` for personal stacks.

Each template repeated the same `Globals` block for runtime, timeout, tracing, and tags. Log retention came from an explicit `AWS::Logs::LogGroup` for each function.

I kept separate CloudFormation stacks per service. That limited each deployment’s blast radius. Cross-service values came through SSM parameters instead of fixed stack exports.

Every service used the same four steps:

1. `sam validate` and standalone `cfn-lint`
2. `sam build`
3. `pytest`
4. `sam deploy --config-env dev`

A root Makefile wrapped those commands. A developer selected only the service and stage.

For fast checks, `sam local invoke` and `sam local start-api` ran Lambda code in containers. We still used a real development stack for IAM, API Gateway, and event-source tests.

GitHub Actions ran validation and tests on changed service paths. It assumed a short-lived AWS role through OIDC. Developers could deploy personal development stacks through a limited role and permission boundary.

Production deploys did not run from laptops. The pipeline created a CloudFormation change set. A senior engineer approved it. A replacement of a table or bucket stopped the release.

I measured five clean setups: two interns, two engineers, and one clean rebuild of my own environment. I used the median, not the fastest case.

After the pilot passed, I migrated two more services. Two other owners moved their services using my template and review checklist. We held one short demo and added a six-page setup guide.

We left two older services on the old path. Moving them required deeper stateful-resource work, which did not fit my remaining time.”

### Result

“Five of seven services used AWS SAM before I left in November.

Median environment provisioning fell from 75 minutes to 30 minutes. That was a 60% reduction.

Fresh clone to first test request fell from eight hours to three. That was a 62.5% reduction.

Manual setup steps fell from twelve to four.

We had only one month of drift data before I left. I do not claim a drift reduction.”

### Lessons learned

“First, infrastructure code must replace hidden steps, not only describe resources.

Second, stateful resources need a separate migration plan.

Third, local emulation cannot prove IAM or real cloud behavior.

Fourth, a small pilot earns trust faster than a large migration proposal.”

---

## 8. Before and after

### Before

```text
Clone repository
  -> ask for environment file
  -> install each service differently
  -> create or check roles
  -> check Lambda settings
  -> check API routes
  -> copy table names
  -> run service script
  -> fix missing step
  -> deploy from laptop
```

### After

```text
Clone repository
  -> install one tool set
  -> choose service and stage
  -> validate
  -> build
  -> test
  -> deploy through one role
  -> make one test call
```

---

## 9. Repository design

```text
backend/
  Makefile
  shared/
    python/
  services/
    account-verification/
      template.yaml
      samconfig.toml
      requirements.txt
      src/
      tests/
    onboarding/
      template.yaml
      samconfig.toml
      requirements.txt
      src/
      tests/
    bank-statements/
      template.yaml
      samconfig.toml
      requirements.txt
      src/
      tests/
    merchant-profile/
      template.yaml
      samconfig.toml
      requirements.txt
      src/
      tests/
    notifications/
      template.yaml
      samconfig.toml
      requirements.txt
      src/
      tests/
  events/
  scripts/
  docs/
```

### Why separate stacks

- One service could deploy without every other service.
- A failed stack had a smaller blast radius.
- Each service had its own role and alarms.
- Path-based CI stayed simple.

### Main cost

Cross-service values needed parameters.

The team had to manage dependency order for shared changes.

---

## 10. Example SAM pattern

```yaml
Transform: AWS::Serverless-2016-10-31

Parameters:
  Stage:
    Type: String
  VerificationTableName:
    Type: String
  PermissionsBoundaryArn:
    Type: String

Globals:
  Function:
    Runtime: python3.9
    Timeout: 15
    Tracing: Active
    PermissionsBoundary: !Ref PermissionsBoundaryArn
    Environment:
      Variables:
        STAGE: !Ref Stage
  Api:
    Auth:
      DefaultAuthorizer: AWS_IAM

Resources:
  VerificationFunction:
    Type: AWS::Serverless::Function
    Properties:
      CodeUri: src/
      Handler: app.handler
      Policies:
        - DynamoDBCrudPolicy:
            TableName: !Ref VerificationTableName
      Events:
        VerifyAccount:
          Type: Api
          Properties:
            Path: /accounts/verify
            Method: post
```

This example shows the practice design.

It does not copy private company code.

---

## 11. Environment design

### Development

- Personal stack name: `dev-<alias>-<service>`
- Limited development deployment role
- Permission boundary on created roles
- Short log retention
- Test data only
- Automatic cleanup after fourteen idle days

### Production

- Pipeline-only deployment role
- Reviewed change set
- No developer laptop deployment
- Longer log retention
- Alarm checks before completion
- Existing tables and buckets passed as parameters
- Resource replacement blocked during review

### Secrets

Secret values did not enter templates or `samconfig.toml`.

The runtime read them from AWS Secrets Manager.

The deployment role could reference secret names, not values.

---

## 12. CI/CD flow

```mermaid
flowchart LR
    A[Pull request] --> B[Changed paths]
    B --> C[sam validate + cfn-lint]
    C --> D[SAM build]
    D --> E[pytest]
    E --> F[Dev deploy]
    F --> G[Integration test]
    G --> H[Prod change set]
    H --> I[Senior approval]
    I --> J[Production deploy]
    J --> K[Alarm check]
```

### Rollback

CloudFormation rolled back a failed stack update.

The pipeline could redeploy the last known artifact.

A stateful-resource replacement stopped before deployment.

---

## 13. Metric proof

### Provisioning

```text
(75 - 30) / 75 × 100 = 60%
```

Thirty minutes covered five stacks, dependency builds, and smoke tests.

Each stack used about four to six minutes.

### Why no p99

P99 needs many repeated measurements.

We had three old and five new setup data points.

A calculated p99 would only repeat the observed maximum.

We report median and maximum instead.

### Fresh setup

```text
(8 - 3) / 8 × 100 = 62.5%
```

### Manual steps

```text
(12 - 4) / 12 × 100 = 66.7%
```

### Measurement method

**Provisioning:** From a ready laptop, deploy shared parameters and all five service stacks in dependency order. Stop after every smoke test passes.

**Fresh setup:** From a clean clone, include tool installation and development access. Stop after the first successful API call.

Production access was excluded from both measures.

I had three old-path data points: two timed rebuilds and one recent joiner’s setup notes. I timed five runs on the new path.

The 75-minute baseline used my two old-path rebuilds and one recent joiner’s setup notes. The sample was small, so I call it approximate.

---

## 14. Tool choice

| Option | Good part | Main cost | Decision |
|---|---|---|---|
| Raw CloudFormation | Full AWS control | More serverless template work | SAM reduced repeated YAML |
| AWS SAM | Serverless syntax and local tools | AWS-specific and still YAML | Selected |
| AWS CDK | Reusable code constructs | More abstraction and team learning | Not selected in 2022 |
| Terraform | Broad provider support | Another state and tool path | Not selected |
| Serverless Framework | Fast serverless setup | Plugin and tool dependency | Not selected |

### Why SAM

The team already used AWS and understood CloudFormation concepts.

SAM added shorter serverless resources and useful local commands.

It solved the current problem without another programming framework.

---

## 15. Migration choices

### What entered SAM

- Lambda functions
- API events
- Function IAM policies
- Log groups
- Alarms
- Environment references
- Tags

### What stayed outside initially

- Existing DynamoDB tables
- Existing S3 buckets
- Shared secrets
- Shared domains
- Older stateful service stacks

This reduced migration risk.

### How live functions moved

Stateless functions were recreated, not imported.

SAM created new functions with generated names and a new API stage.

The shared custom domain stayed in a platform stack.

Cutover moved one base-path mapping to the new API stage.

We watched errors for one week before removing old functions.

Switching the mapping back was the rollback.

The logging pipeline first used handwritten CloudFormation and a script.

That repeated YAML helped make the case for SAM.

A later project could import stateful resources into plain CloudFormation stacks.

---

## 16. Question bank

### Ownership and scope

1. **What problem did you see?**  
   Seven services had different manual setup and deployment paths.

2. **Was this assigned to you?**  
   I proposed it after the logging-pipeline setup exposed the pattern.

3. **Who approved the pilot?**  
   A senior engineer and my manager.

4. **Was this full-time work?**  
   Yes. I was a full-time Software Engineer.

5. **How large was the tech team?**  
   Around 15 people, including interns.

6. **How many services existed?**  
   Seven serverless services in the monorepo.

7. **How many moved to SAM?**  
   Five before I left.

8. **How many did you move yourself?**  
   Three. Two owners used my pattern for theirs.

9. **When did this happen?**  
   From late September through November 2022.

10. **Why trust a new engineer with this?**  
    The team approved one limited pilot after a working demo.

### SAM basics

11. **What is AWS SAM?**  
    A CloudFormation transform plus serverless development tools.

12. **Is SAM a separate deployment engine?**  
    No. AWS transforms it into CloudFormation.

13. **What resources did you define?**  
    Functions, API events, roles, logs, alarms, and parameters.

14. **What did `sam validate` do?**  
    It checked SAM structure. CI ran `cfn-lint` separately.

15. **What did `sam build` do?**  
    It packaged Python code and requirements.

16. **What did `sam local` do?**  
    It ran Lambda and API events in local containers.

17. **What did `sam deploy` do?**  
    It created and applied a CloudFormation change set.

18. **What did Globals do?**  
    Each template shared runtime, timeout, tracing, tags, and environment values. Log retention used explicit log groups.

### Monorepo design

19. **Why separate service stacks?**  
    They limited blast radius and allowed service-level deploys.

20. **Why not one large stack?**  
    Every release would touch more resources and teams.

21. **Why not nested applications?**  
    Separate stacks fitted independent service ownership better.

22. **How did CI find changed services?**  
    Git path filters selected each service directory.

23. **How did services share Python code?**  
    A versioned shared package handled small common helpers.

24. **Why not one large Lambda layer?**  
    It coupled unrelated service releases.

25. **How did services share resource names?**  
    Stage-specific SSM parameters supplied stable values.

26. **How did you order dependent deploys?**  
    Shared values deployed first, then consuming services.

27. **How did you avoid one service blocking others?**  
    Each service had separate build and deploy jobs.

### Environments

28. **How did environments differ?**  
    One template used stage parameters and separate roles.

29. **Where did non-secret values live?**  
    SAM config and SSM Parameter Store.

30. **Where did secrets live?**  
    AWS Secrets Manager.

31. **Could developers deploy production?**  
    No. Production used a pipeline role and approval.

32. **Could developers create IAM roles in development?**  
    Only through a limited role with a permission boundary.

33. **How were personal stacks named?**  
    Developer alias, service, and stage.

34. **Who cleaned unused stacks?**  
    A scheduled cleanup checked a fourteen-day idle tag.

35. **What did personal stacks cost?**  
    Lambda was near-zero while idle; logs had short retention.

### Stateful resources

36. **Did SAM recreate DynamoDB tables?**  
    No. Existing table names entered as parameters.

37. **Why keep tables outside first?**  
    It removed data replacement risk from the migration.

38. **Did you import existing resources?**  
    No. Import stayed outside the first project scope.

39. **How would you import later?**  
    Use a separate plain CloudFormation stack and retain data.

40. **What if a change set showed replacement?**  
    Stop the release and change the template.

41. **How did services share an API domain?**  
    A platform stack owned the domain and routing values.

42. **How did you handle existing API routes?**  
    The platform stack owned the domain. Cutover switched one base-path mapping. Switching back was rollback.

### Testing

43. **Could `sam local` prove IAM?**  
    No. Real development stacks tested IAM.

44. **Could it prove API Gateway behavior?**  
    Not fully. Integration tests called the real endpoint.

45. **What unit tests ran?**  
    `pytest` ran for each changed service.

46. **What template checks ran?**  
    `sam validate`, standalone `cfn-lint`, and a change-set replacement check.

47. **What integration test ended setup timing?**  
    One authenticated API request returned success.

48. **How did you test rollback?**  
    A failed development update had to restore the prior stack.

49. **How did you test parameters?**  
    CI deployed development with each required stage value.

### CI/CD and safety

50. **Which CI tool did you use?**  
    GitHub Actions.

51. **How did it access AWS?**  
    OIDC supplied a short-lived stage role.

52. **Why not long-lived keys?**  
    They are harder to limit, rotate, and audit.

53. **What happened before production?**  
    Tests passed, then a senior engineer reviewed the change set.

54. **Did production deploy from laptops?**  
    No. The pipeline owned that path.

55. **How did rollback work?**  
    CloudFormation rollback plus the last known artifact.

56. **What stopped destructive changes?**  
    Change-set review blocked stateful replacement.

57. **How did you detect drift?**  
    We checked stack drift and stopped console edits.

### Metrics

58. **What did provisioning time mean?**  
    Deploy all five development stacks until every smoke test passed.

59. **What did fresh setup time mean?**  
    Clone through that same successful call.

60. **Why use the median?**  
    One download or access delay could distort an average.

61. **How many runs did you measure?**  
    Three old-path data points and five timed new-path runs.

62. **Who ran the new path?**  
    Two interns, two engineers, and one clean rebuild.

63. **What was the main resume metric?**  
    Provisioning fell from 75 minutes to 30.

64. **How did fresh setup change?**  
    Eight hours fell to three.

65. **How did manual steps change?**  
    Twelve steps fell to four.

66. **How did drift change?**  
    I had only one month of data before leaving, so I do not claim a reduction.

### Team and behavior

67. **Did anyone resist SAM?**  
    Owners worried about migration risk and another YAML standard.

68. **How did you gain support?**  
    I showed one working service and measured setup time.

69. **What did you cut from scope?**  
    The older payments and bank-integration services stayed on the old path.

70. **Did that make the project incomplete?**  
    No. Five services gained one safe standard.

71. **How did you teach others?**  
    A short demo, review checklist, and six-page guide.

72. **What failed in the pilot?**  
    A local test missed an IAM permission in AWS.

73. **How did you fix that gap?**  
    Real development integration became a required step.

74. **How did four projects fit about six months?**  
    SAM started after the logging pilot and grew service by service.

75. **What would you change today?**  
    Add temporary pull-request stacks and policy checks earlier.

76. **What was the main lesson?**  
    A standard needs process, access, tests, and clear ownership.

77. **Why did you leave after about six months?**  
    Use your real reason. Keep it short and neutral.

78. **Why did thirty minutes take so long?**  
    Five stacks, Python builds, dependency order, and smoke tests took four-to-six minutes each.

79. **How did you get the old baselines?**  
    I timed two rebuilds and used one recent joiner’s setup notes.

80. **Why pilot account verification?**  
    I knew it from penny-drop and logging work. Its tables could stay outside the stack.

81. **How was the logging pipeline deployed before SAM?**  
    A handwritten CloudFormation template and script showed the repeated setup work.

82. **Why did you not report setup p99?**  
    Eight data points cannot support a stable tail percentile. I used median and maximum.

---

## 17. Sources

- [AWS: What is AWS SAM?](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam.html)
- [AWS SAM Globals](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-template-anatomy-globals.html)
- [AWS SAM local testing](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-local.html)
- [AWS SAM CLI configuration](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-config.html)
- [AWS SAM gradual deployments](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/automating-updates-to-serverless-apps.html)
- [CloudFormation drift detection](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-stack-drift.html)
- [CloudFormation resource import](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resource-import.html)

The behavioral PDF does not contain this SAM story.

All internal service and metric details here are practice assumptions.