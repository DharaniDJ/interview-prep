# DigitalCentralGenAIAssistantTests

| Field | Value |
|---|---|
| What it is | Python integration test package (Hydra/pytest) for the Parker GenAI Assistant: websocket chat, FAST guardrails, tool calling, feedback API |
| Project | RAGAS gate |
| Language / build | Python (BrazilPython 3.0, BATS Lambda transform for Hydra) |
| Created | 2025-03-25 |
| Last commit | 2026-10-22 (cd921738) |
| Branches | mainline |
| Owners | owner bisib, team DA-Launch-Acceleration, bindle DigitalCentralGenAIAssistant |
| Version sets | DigitalCentralGenAIAssistant/development |
| Pipelines | DigitalCentralGenAIAssistant (inferred from name; AGENTS.md says tests run against beta via Hydra in CI pipelines) |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
Integration tests for the Digital Central GenAI Assistant. They validate the WebSocket chat API, FAST security guardrails, tool/function calling through the MCP gateway, app discovery routing and the feedback REST API. Tests run against the beta stage via Hydra (Lambda) in pipelines, or locally with AWS credentials. Fixtures clean up DynamoDB conversation and feedback rows by user alias.

## Layout
```
/ : .gitignore, AGENTS.md, AUTOSDE.yaml, Config, README.md, __init__.py, setup.cfg, setup.py
configuration/aws_lambda/ : handlers.py, lambda-transform.yml
src/ : __init__.py
src/digital_central_gen_ai_assistant_tests/ : __init__.py, constants.py, fast_test_analysis.py, test_app_discovery.py, test_fast.py, test_function_calling.py
src/digital_central_gen_ai_assistant_tests/api_tests/ : __init__.py, test_feedback_api.py
src/digital_central_gen_ai_assistant_tests/utils/ : __init__.py, api_client.py, dynamodb_cleaner.py, feedback_cleaner.py, websocket_connection.py
test/ : README.md, test_dummy.py
```

## Key files
| Path | What it does |
|---|---|
| src/digital_central_gen_ai_assistant_tests/constants.py | Shared config: endpoints, ARNs, test aliases, weblab treatments |
| src/digital_central_gen_ai_assistant_tests/test_fast.py | FAST security guardrail tests (LangChain with a WebSocketLLM adapter, 90% deflection threshold) |
| src/digital_central_gen_ai_assistant_tests/fast_test_analysis.py | Extended FAST analysis with per-category scoring |
| src/digital_central_gen_ai_assistant_tests/test_app_discovery.py | App discovery routing, asserts EXTERNAL_REDIRECT |
| src/digital_central_gen_ai_assistant_tests/test_function_calling.py | Tool invocation via MCP gateway |
| src/digital_central_gen_ai_assistant_tests/api_tests/test_feedback_api.py | Feedback REST API (SigV4, POST /feedback) |
| src/digital_central_gen_ai_assistant_tests/utils/websocket_connection.py | Parametrizable WebSocket connection fixture |
| src/digital_central_gen_ai_assistant_tests/utils/api_client.py | SigV4 HTTP client; finds URL from CloudFormation export |
| src/digital_central_gen_ai_assistant_tests/utils/dynamodb_cleaner.py | Cleans ConversationDatabase by alias |
| src/digital_central_gen_ai_assistant_tests/utils/feedback_cleaner.py | Cleans FeedbackDatabase by alias |
| configuration/aws_lambda/handlers.py | Hydra Lambda handler |
| configuration/aws_lambda/lambda-transform.yml | Lambda packaging config |
| AGENTS.md | Agent guide for the package |

## Dependencies
```
package.DigitalCentralGenAIAssistantTests = {
    interfaces = (1.0);

    # See [wiki page]
    build-system = brazilpython;
    build-tools = {
        1.0 = {
            BrazilPython = 3.0;
        };
    };

    dependencies = {
        1.0 = {
            Python-setuptools = default;
            Pytest = 8.x;
            Python-default-for-BATS-lambda = 1.0;
            FAST-Toolkit-Langchain-Python = 2.0;
            CoralPythonCloudAuthSupport = 1.2;
            Python-websockets = 15.x;
            Python-websocket-client = 1.x;
            Python-aws-lambda-powertools = 3.x;
        };
    };

    test-dependencies = {
        1.0 = {
            # Run tests with py.test in BrazilPython
            BrazilPython-Pytest = any;
            Pytest = 8.x;
        };
    };

    runtime-dependencies = {
        1.0 = {
            HydraTestPlatformPythonPytestLib = 2.0;
        };
    };

    targets = {
        # see setup.py for the actual build logic
        # keep this line for brazil-path to work
        python = { type = python; };
    };
};
```

## README
## Overview

This package contains the integration tests for Lambda application. Out of the box, the tests
can be executed via Hydra or from local machine.

## Running tests from local machine

### Prerequisites

The tests requires AWS credentials that have, at least, the same permissions as
your Hydra invocation role. You need to make sure your credentials are available
in your environment. One option is to use ADA [wiki: DevAccount / Docs].

Read more on how credentials are retrieved [AWS endpoint boto3].


### Running tests against beta stage:

Note: `Run Fast V2 tests only in Cloud Desktop and make sure your VPN is on.` 

First make sure you refresh your credentials by using this command:

```ada credentials update --account=148761638044 --provider=conduit --role=IibsAdminAccess-DO-NOT-DELETE --once```

After that you can run any test file for example to run test_fast.py simply run this:

```AWS_REGION=us-west-2 brazil-test-exec pytest src/digital_central_gen_ai_assistant_tests/test_fast.py -v -s```

## Running tests via Hydra

If this package was created via BuilderHub Create, Hydra resources and
configurations should be created automatically for you via the CDK
package.

If you want to wire up Hydra configurations yourself, check out the
official Hydra guide [internal link removed: builderhub.corp]
and use this run definition:

 ```
   {
     "SchemaVersion": "1.0",
     "SchemaType": "HydraCustom",
     "HydraParameters": {
       "Runtime": "python3.8",
       "Handler": "handlers.handler",
       "ComputeEngine": "Lambda"
     },
     "HandlerParameters": {
       "PythonTestPackage": "digital_central_gen_ai_assistant"
     }
   }
 ```

### Running tests via Hydra approval step
If you have a Hydra approval step configured with this test package, simply push your change and let
Pipelines trigger the test for you.

### Running tests via Hydra CLI
You can also run this test package using Hydra CLI [internal link removed: builderhub.corp].
This option lets you verify any local changes to your test package and Hydra configuration
before you commit your changes. This means that you don't have to wait for a deployment to your
Pipeline to verify that your changes will succeed in your Hydra approval step.

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-10-23 | sindhugi | cd921738 | fix(test): Accept bundles URL among multiple app redirects |
| 2026-09-15 | sindhugi | 7fd5b928 | Removing gateway-weblab based tests |
| 2026-09-09 | kaztahsi | 4dbcb94e | Bump Python-websockets to 15.x for Gordian Knot |
| 2026-07-27 | nitsekar | 248ef800 | Updating Python runtime to 3.12, ensuring that Hydra runs on the up-to-date Python version |
| 2026-07-24 | mrlingen | 6c983cdd | fix(lambda): Bundle libssl/libcrypto for AL2023 runtime |
| 2026-07-24 | nitsekar | fe8198fd | Bundle missing library in lambda-transform to fix build issues |
| 2026-05-20 | sindhugi | 5b391044 | Fix tool invocation test to handle multi-turn MCP gateway responses |
| 2026-05-13 | egbot | afbefa30 | chore: Generate_AGENTS_MD |
| 2026-05-11 | sindhugi | d2cb788b | Adding e2e test for gateway flow |
| 2026-02-13 | nvchinta | 414b20ff | update LA tool invocation test message |
| 2026-01-08 | jainrain | 43633f0b | Update AutoSDE rule URL to use mainline instead of specific commit |
| 2025-11-19 | nvchinta | 76ba668e | update data_files to use Python 3.10 |
| 2025-11-13 | jainrain | 84bdd457 | feat: add AUTOSDE.yaml file and import DA Code Review AutoSDE rules |
| 2025-10-01 | nvchinta | a4bc4ecb | upgrade pytest from 6.x to 8.x |
| 2025-09-29 | sindhugi | 37003af5 | Adding integ tests on feedback API |
| 2025-09-24 | nitsekar | c1ce7c7f | Update app discovery test to be less flaky |
| 2025-09-10 | nitsekar | 60fdaf61 | Fix failing LA function calling test |
| 2025-09-09 | nitsekar | 645fb94c | Update app discovery test to test Regen discovery instead of LA |
| 2025-08-07 | nvchinta | 7d806700 | Update websocket connection fixture with weblab treatments |
| 2025-08-04 | nvchinta | 2f391e32 | align test cases with backend changes by including conversationId |

## Links found
| Kind | ID or name |
|---|---|
| Package | DigitalCentralGenAIAssistant |
| Package | DACodeReviewRules (AutoSDE rule import, named in AGENTS.md) |
