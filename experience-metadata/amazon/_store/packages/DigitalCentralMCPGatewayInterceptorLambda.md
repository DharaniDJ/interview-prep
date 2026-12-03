# DigitalCentralMCPGatewayInterceptorLambda

| Field | Value |
|---|---|
| What it is | Python Lambda holding the request and response interceptors for Digital Central's MCP Gateway (JWT verification, business and tenant permission checks, tool-list filtering) |
| Project | Federated KB |
| Language / build | Python 3 (Brazil BrazilPython 3.0, BATS lambda transform) |
| Created | 2026-03-22 |
| Last commit | 2026-10-16 (06275549) |
| Branches | mainline |
| Owners | Bindle DigitalCentralGenAIAssistant; owner bisib; team DA-Launch-Acceleration |
| Version sets | Primary DigitalCentralGenAIAssistant/development (1.0.139.0) |
| Pipelines | not shown (deployed from DigitalCentralGenAIAssistantCDK per README) |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
The package contains the request interceptor and response interceptor lambdas attached to Digital Central's MCP Gateway on AgentCore. The request side verifies the JWT tokens in the request metadata (business permission token and user permission token) and short-circuits unauthorized calls. The response side promotes `_meta` fields from tool results, replaces responses with a soft-landing message when the request was flagged unauthorized, and filters the `tools/list` and `x_amz_bedrock_agentcore_search` results by weblab treatment, caller source and tenant-level permission. Deployment logic lives in the CDK package, not here.

## Layout
```
.crux_template.md, .gitignore, Config, README.md, pyproject.toml, setup.cfg, setup.py
configuration/aws_lambda/   handlers.py, lambda-transform.yml
doc/                        conf.py, index.rst
resources/events/           request_interceptor_test.json, response_interceptor_test.json,
                            response_interceptor_test_toolsList.json
src/requirements.txt
src/digital_central_mcp_gateway_interceptor_lambda/
    __init__.py, constants.py, metrics.py, permission_encoding.py,
    request_interceptor_handler.py, response_interceptor_handler.py, token_verifier.py
test/
    README.md, test_digital_central_mcp_gateway_interceptor_lambda.py
    digital_central_mcp_gateway_interceptor_lambda/
        test_permission_encoding.py, test_request_interceptor_handler.py,
        test_response_interceptor_handler.py, test_token_verifier.py
    fixtures/business-permission-golden-vectors.json
```

## Key files
| Path | What it does |
|---|---|
| src/.../request_interceptor_handler.py | Request interceptor handler: validates the tokens and marks or short-circuits unauthorized requests |
| src/.../response_interceptor_handler.py | Response interceptor handler: unauthorized soft-landing response, `_meta` extraction, tools/list filtering, search result filtering |
| src/.../token_verifier.py | JWT verification (JWKS) returning a TokenVerificationResult |
| src/.../permission_encoding.py | Decoding of business permissions, including bitmask entries |
| src/.../constants.py | MCP method names, token header and meta keys, user-facing unauthorized messages, metric names, origins that bypass business permission checks (ParkerSummary) |
| src/.../metrics.py | Authorization failure metrics (token expired, JWKS verification failed, business not onboarded, insufficient business or tenant permissions) |
| configuration/aws_lambda/handlers.py | BATS lambda entry points |
| configuration/aws_lambda/lambda-transform.yml | BATS lambda transform config |
| resources/events/*.json | Sample events for SAM local invoke |
| test/fixtures/business-permission-golden-vectors.json | Golden vectors for permission encoding tests |
| test/.../test_*.py | Unit tests for permission encoding, both handlers and the token verifier |
| Config | Brazil config (BrazilPython 3.0, dependencies below) |

Tool-description tags handled in the response interceptor: `[_meta:weblabTreatment=KEY:VALUE]`, `[_meta:source=NAME,...]` and `[_meta:requiredTenantPermission=APP:OPERATION]`.

## Dependencies
- Python-aws-lambda-powertools 3.x, Python-default-for-BATS-lambda 1.0, PyJWT 2.x, Python-cryptography 3.2.x
- Test: Pytest 8.x, Python-Pytest-cov 4.x, Coverage 7.x, Sphinx 7.x, Python-isort 8.x, Python-mypy 2.x, Python-flake8 7.x, Python-pep8-naming 0.x

## README
## DigitalCentralMCPGatewayInterceptorLambda

** Describe DigitalCentralMCPGatewayInterceptorLambda here **

This package is a Python Lambda package to use with CDK Pipeline. It doesn't have an API Gateway
definition associated with it. It's most useful when you just want to deploy a lambda function,
perhaps for use as a stream consumer, or invoked by SQS, SNS, or CloudWatch.

In addition to usual Python code and configuration files, this package contains BATS transformation
configurations under `configurations/aws_lambda`. BATS requires these configurations to know how to
transform this package into a deployable Lambda package. If you customize your build system, don't
forget this requirement. Read more about the BATS Lambda Transformer in the BuilderHub docs.

This package does not contain any deployment logic, they are defined in CDK Package.

## Integrating with existing CDK package

If your CDK package does not have any stages or stacks yet, follow the BuilderHub guides
to add them to your setup.

Once you have your stack ready, add the sample Lambda function using this snippet:

```
  new lambda.Function(this, 'DigitalCentralMCPGatewayInterceptorLambdaHelloWorldService', {
    code: LambdaAsset.fromBrazil({
      brazilPackage: BrazilPackage.fromString('DigitalCentralMCPGatewayInterceptorLambda-1.0'),
      componentName: 'HelloWorldService',
    }),
    handler: 'handlers.hello_world',
    memorySize: 128,
    timeout: cdk.Duration.seconds(30),
    runtime: lambda.Runtime.PYTHON_3_8
  });
```

## General Workflow

For testing with this Lambda package, here's our current recommendation:

1. Unit tests. Run good old fashioned unit tests against your code.
1. Deploy to your personal stack and validate the functionalities there. This needs to be done in two steps:
   1. Run `brazil-build` in this package.
   1. Run `brazil-build cdk deploy --hotswap $StackName` in your CDK package.
1. CR and Push. Run integration tests in your pipeline for your function.

## Local Testing with SAM

You can build and invoke the Lambda locally using AWS SAM CLI with the CDK-synthesized template.

### One-time CloudDesk setup

On a CloudDesk, register QEMU handlers once per host so Docker can run images from other architectures (needed if you ever invoke with `--invoke-image` for a non-native arch):

```bash
docker run --rm --privileged multiarch/qemu-user-static --reset -p yes
```

### Build

First synthesize the CDK template (`bb build` in the CDK package), then build with SAM from this package root:

```bash
sam build -t ../DigitalCentralGenAIAssistantCDK/build/cdk.out/DigitalCentralGenAIAssistant-RequestInterceptor-148761638044-us-west-2-beta.template.json
```

### Invoke

```bash
sam local invoke McpGatewayRequestInterceptor \
  -e resources/events/request_interceptor_test.json \
  --region us-west-2 \
  --docker-network host \
  --log-file logfile.txt
```

### Match the Lambda architecture to your dev desktop

The interceptor lambdas are declared as `arm64` in `DigitalCentralGenAIAssistantCDK/lib/mcp/gatewayInterceptorStack.ts` (`architecture: Architecture.ARM_64`). If your dev desktop is x86_64 (check with `uname -m`), Brazil builds x86_64 native wheels that won't load inside the arm64 Lambda runtime image. You'll see:

```
Runtime.ImportModuleError: ... cryptography/hazmat/bindings/_rust.abi3.so: cannot open shared object file
```

Fix: flip `Architecture.ARM_64` → `Architecture.X86_64` in `gatewayInterceptorStack.ts`, re-run `bb build` in the CDK package, then `sam build` again. Revert before committing — prod runs arm64.

### Tips

- Run `sam build` and `sam local invoke` from the same directory (this package root). `sam build` writes to `.aws-sam/` and `sam local invoke` reads from there by default.

### Skipping JWT Verification

To bypass JWT signature validation locally, set `SKIP_JWT_VERIFICATION` to `"true"` and `STAGE` to `"dev"` in the CDK stack's environment variables, then re-synth.

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-10-16 | jianyume | 06275549 | Accept only bitmask entries for operations with a bit |
| 2026-10-14 | jianyume | 7c469eac | Accept bitmask entries in businessPermissions |
| 2026-09-09 | kaztahsi | 4929fdb2 | Bump Python-isort to 8.x for Gordian Knot |
| 2026-08-12 | deloke | ec131a64 | Bump Python-mypy to 2.x to clear Gordian Knot NEWER_VERSION_AVAILABLE finding |
| 2026-07-24 | nitsekar | 752c4b70 | Bundle missing library in lambda-transform to fix build issues |
| 2026-07-23 | nitsekar | 7e6f04f2 | Updating the CRUX template for Parker packages, as reviewed with the team |
| 2026-06-22 | nitsekar | bc4fc1e6 | Refactoring the response interceptor lambda to iterate through the tools once, and filter based on w... |
| 2026-06-10 | vibhuvt | 84ab8a29 | Strip SigV4 headers and short-circuit unauthorized requests to fix McpServer auth and streaming bypa... |
| 2026-05-29 | kaztahsi | eb379fe2 | Updating business permission token processing |
| 2026-05-18 | sindhugi | dd7eea95 | Apply weblab/source filtering to x_amz_bedrock_agentcore_search results |
| 2026-05-18 | sindhugi | b8ab45b3 | Bypassing business permission check for Parker Summary |
| 2026-05-14 | kaztahsi | 9239c2d0 | Adding tool name to logs |
| 2026-05-11 | kaztahsi | 8d5b5f30 | Adding interceptor tool filter by source |
| 2026-05-06 | sindhugi | d3be6afd | Adding success metrics on interceptor |
| 2026-05-05 | sindhugi | ae68817f | Updating error messages and handling failure responses in response interceptors |
| 2026-05-05 | sindhugi | 2236472a | Adding more logs and refactoring |
| 2026-05-04 | sindhugi | ca7b5657 | Adding metrics and cleanup |
| 2026-05-01 | sindhugi | 21cf9e8d | Attempting to fix deployment error with binaries |
| 2026-05-01 | sindhugi | 5dab0382 | Adding jwt token validation |
| 2026-04-28 | sindhugi | 10ed636d | Adds unit tests on request interceptor |

## Links found
| Kind | ID or name |
|---|---|
| Package | DigitalCentralGenAIAssistantCDK |
