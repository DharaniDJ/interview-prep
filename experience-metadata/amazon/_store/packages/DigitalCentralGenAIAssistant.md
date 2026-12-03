# DigitalCentralGenAIAssistant

| Field | Value |
|---|---|
| What it is | Python Lambda backend for Parker, the Digital Central chatbot (websocket chat, feedback, evaluation handlers) |
| Project | Federated KB / RAGAS gate |
| Language / build | Python 3.x (BrazilPython 3.0, BATS Lambda transform; AGENTS.md says Python 3.9) |
| Created | 2025-03-25 |
| Last commit | 2026-10-23 (06ea7792) |
| Branches | demo\_test, mainline, metadata, simQuery-integ, vibhuvt-streaming-progress |
| Owners | owner bisib, team DA-Launch-Acceleration, bindle DigitalCentralGenAIAssistant |
| Version sets | DigitalCentralGenAIAssistant/development |
| Pipelines | DigitalCentralGenAIAssistant (inferred from name) |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
Holds the Lambda handler code for Parker, the Digital Central chatbot, plus resources to test and evaluate its answers. Three Lambda functions share one deployment package: a WebSocket handler (RAG chat with a tool-use loop over Bedrock models and Knowledge Bases, MCP gateway tools), a Feedback handler (REST POST /feedback into DynamoDB) and an Evaluation handler (batch generation of evaluation data). Deployment logic is not here; it lives in the CDK package DigitalCentralGenAIAssistantCDK. Evaluation uses RAGAS (test/evaluation/ragas.ipynb) and a dataset in datasets/evaluation_dataset.csv.

## Layout
```
/ : .bandit, .crux_template.md, .gitignore, AGENTS.md, AUTOSDE.yaml, Config, README.md, __init__.py, pyproject.toml, requirements.txt, setup.cfg, setup.py
configuration/aws_lambda/
datasets/ : evaluation_dataset.csv, gl_ordering_configs.csv, spid_configs.csv
doc/ : conf.py, index.rst
resources/curl/
resources/env/
resources/events/
src/ : __init__.py
src/digital_central_gen_ai_assistant/
test/ : README.md, __init__.py
test/digital_central_gen_ai_assistant/
test/evaluation/
test/functional_test_events/
```

## Key files
| Path | What it does |
|---|---|
| src/digital_central_gen_ai_assistant/__init__.py | Exports lambda_handler (WebSocket) |
| src/digital_central_gen_ai_assistant/websocket_handler/handlers/handler.py | Lambda entry point (lazy singleton) |
| src/digital_central_gen_ai_assistant/websocket_handler/handlers/websocket.py | WebSocketHandler: routing and RAG tool-use loop |
| src/digital_central_gen_ai_assistant/websocket_handler/services/knowledge_base.py | KnowledgeBaseService: retrieve and rerank |
| src/digital_central_gen_ai_assistant/websocket_handler/services/model.py | ModelService: Bedrock Converse streaming |
| src/digital_central_gen_ai_assistant/websocket_handler/services/connection.py | ConnectionManager: DynamoDB and WebSocket send |
| src/digital_central_gen_ai_assistant/websocket_handler/services/transitive_auth.py | TransitiveAuthService (CloudAuth) |
| src/digital_central_gen_ai_assistant/websocket_handler/services/cloud_watch.py | Metrics emission |
| src/digital_central_gen_ai_assistant/websocket_handler/tool/tools.py | ToolsManager: MCP gateway tool orchestration |
| src/digital_central_gen_ai_assistant/websocket_handler/tool/mcp_client.py | MCPClient: persistent async, SigV4 |
| src/digital_central_gen_ai_assistant/websocket_handler/config.py | AppConfig from environment variables |
| src/digital_central_gen_ai_assistant/apigateway_handler/handlers/handler.py | POST /feedback handler |
| src/digital_central_gen_ai_assistant/evaluation_handler/handlers/handler.py | Evaluation pipeline entry point |
| src/digital_central_gen_ai_assistant/evaluation_handler/utils/generation_utils.py | KB retrieval and model streaming for evaluation |
| src/digital_central_gen_ai_assistant/evaluation_handler/utils/io_utils.py | CSV I/O and S3 upload |
| src/digital_central_gen_ai_assistant/history_handler/handlers/handler.py | History handler |
| src/digital_central_gen_ai_assistant/daos/conversation_dao.py, feedback_dao.py | DynamoDB access |
| configuration/aws_lambda/ | BATS handler declarations and lambda-transform config |
| datasets/evaluation_dataset.csv | Evaluation dataset (also gl_ordering_configs.csv, spid_configs.csv) |
| test/evaluation/ragas.ipynb | RAGAS evaluation notebook |
| AGENTS.md | Agent guide: architecture, config variables, WebLab flags, testing rules |

## Dependencies
```
package.DigitalCentralGenAIAssistant = {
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
            Python-aws-lambda-powertools = 3.x;
            Python-default-for-BATS-lambda = 1.0;
            Python-mcp = 1.x;
            Python-pydantic = 2.x;
            Python-pydantic-core = 2.x;
            Python-typing-extensions = 4.x;
            Python-requests-aws4auth = 1.x;
            CloudAuthRequestsPython = 2.0;
            Boto3 = 1.x;
            BotoCore = 1.x;
        };
    };

    test-dependencies = {
        1.0 = {
            # Run tests with py.test in BrazilPython.
            BrazilPython-Pytest = any;
            Pytest = 8.x;
            Pytest-asyncio = 1.x;

            # Coverage for Python tests.
            Python-Pytest-cov = 4.x;
            Coverage = 7.x;

            # Enable the guard command to watch tests and automatically re-run them
            BrazilPython-Pytest-Guard = any;

            # Code analysis
            BrazilPythonBanditSupport = 1.0;

            # Sphinx documentation with Amazon customizations so that
            # links on [code browser page] work
            Python-amazon-doc-utils = 1.0;
            Sphinx = 7.x;

            # Dependencies for formatting checks. Controlled in `setup.cfg` and
            # `pyproject.toml`
            BrazilPython-formatters = 1.0;
            Python-black = no1;
            Python-isort = 8.x;

            # Dependencies for type checking. Controlled in `setup.cfg` and
            # `pyproject.toml`
            BrazilPython-mypy = any;
            Python-mypy = 2.x;

            # Dependencies for build-time linting. Controlled in `setup.cfg`
            BrazilPython-Flake8 = any;
            Python-flake8 = 7.x;
            Python-pep8-naming = 0.x;

            # Dependencies for running RAGAS evaluations
            Python-ragas = 0.x;
            Python-datasets = 2.x;
            Python-pandas = 2.x;
            Python-numpy = 2.x;
            Python-langchain-aws = 0.x;

            # Dependencies for running Jupyter notebooks
            Python-ipykernel = 6.x;
            Python-ipython = 8.x;
            Python-ipywidgets = 8.x;

            Python-types-requests = 2.x;
            Python-requests-aws4auth = 1.x;
        };
    };

    targets = {
        # see setup.py for the actual build logic
        # keep this line for brazil-path to work
        python = { type = python; };
    };

    resolves-conflict-dependencies = {
        1.0 = {
            Python-tenacity = 8.x;
        };
    };
};
```

## README
## DigitalCentralGenAIAssistant

### Overview

This package contains the Lambda handler for the Digital Central chatbot - i.e. ***Parker*** - along with the resources required to test and evaluate the chatbot's response.

This package is a Python Lambda package to use with CDK Pipeline. It doesn't have an API Gateway
definition associated with it. It's most useful when you just want to deploy a lambda function,
perhaps for use as a stream consumer, or invoked by SQS, SNS, or CloudWatch.

In addition to usual Python code and configuration files, this package contains BATS transformation
configurations under `configurations/aws_lambda`. BATS requires these configurations to know how to
transform this package into a deployable Lambda package. If you customize your build system, don't
forget this requirement. Read more about BATS Lambda Transformer here [internal link removed: builderhub.corp].

This package does not contain any deployment logic, they are defined in CDK Package.

### Testing Instructions

For testing with this Lambda package, here's our current recommendation:

* Unit tests. Run good old-fashioned unit tests against your code. 
* **Local testing, Approach 1:** Deploy to your personal stack and validate the functionalities there. This needs to be done in two steps:
   1. Run `brazil-build` in this package.
   1. Run `brazil-build cdk deploy --hotswap $StackName` in your CDK package.
* **Local testing, Approach 2:** Use SAM CLI to test the lambda locally. More instructions in the section below.

**Important:** DO NOT `brazil-build cdk deploy` directly to the Beta stack. With the latest dependencies we have for MCP and cryptography, we run into build artifact mismatches when we perform CDK deploy. Locally, we build artifacts for `AL2_x86_64`, but our Beta and Prod architectures are on `ARM64`. So, artifacts built and packaged locally can't run on Beta. Every time we do `cdk deploy`, we effectively break the interceptors, and therefore tool/agent invocations in Beta, affecting the development of partner teams.

### Using SAM to run and test locally

The [AWS SAM CLI](https://github.com/aws/aws-sam-cli) is an open-source CLI tool
  that helps you test and debug Lambda functions locally. If you don’t already have it,
  go here to install it [AWS docs: install-sam-cli]. 

#### Test Websocket Lambda Locally

To use the SAM CLI with this Lambda package, first make sure
  the CDK package that defines it is also in your workspace.

> **Architecture note for X86_64 dev desktops:** The Lambda is deployed as `arm64` in production. If you're on an X86_64 dev desktop (e.g. most CloudDesks), SAM will fail to start the container because the Python native binaries packaged during `brazil-build` are built for the host architecture. Before running `sam build`, flip the architecture in the CDK service stack:

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-10-23 | helianthus-action | 06ea7792 | fix(security): migrate Feedback.json curl to mcscli (MCS) |
| 2026-10-22 | sindhugi | 6d1e7cde | chore(kb): Remove reranker weblab 1396467 |
| 2026-10-20 | sindhugi | 438da1b9 | chore(eval): Use Opus 4.6 judge and fix ground truths |
| 2026-10-07 | sindhugi | e04333c7 | feat(model): Migrate Parker to Claude Sonnet 4.6 |
| 2026-09-30 | nvchinta | bc8ba65f | Fix eval Lambda prompt bug and align Q7/Q9 ground truths for reliable pipeline pass |
| 2026-09-22 | nitsekar | ddadd1a9 | Improve error logging for tools/list errors |
| 2026-09-15 | sindhugi | da83c98d | Removing dead code |
| 2026-09-14 | sindhugi | 7e76c6af | Removing gateway weblab usage |
| 2026-09-09 | kaztahsi | 82737d8d | Bump Pytest-asyncio and isort for Gordian Knot |
| 2026-08-12 | deloke | e163e9ae | Tighten run_async coroutine type from Awaitable to Coroutine |
| 2026-08-12 | deloke | b5321090 | Bump Python-mypy to 2.x to clear Gordian Knot NEWER_VERSION_AVAILABLE finding |
| 2026-07-28 | vibhuvt | 54266f80 | Strengthen thinking prompt to prevent intermediate text leaking before tool calls |
| 2026-07-28 | nitsekar | 22141dc0 | BugFix: Fix how we handle empty tool input payloads |
| 2026-07-24 | nitsekar | 57020db4 | Bundle missing library in lambda-transform to fix build issues |
| 2026-07-23 | nitsekar | ec603517 | Updating the CRUX template for Parker packages, as reviewed with the team |
| 2026-07-16 | khshort | 47304f95 | Return message status field in GetConversation response |
| 2026-07-15 | vibhuvt | 071565d1 | Filter tool result and tool use messages from conversation history API responses |
| 2026-07-15 | nitsekar | b0f2229e | Updating README to instruct devs to not perform CDK deploy to Beta |
| 2026-07-09 | vibhuvt | f6807393 | Extract userAlias from Amz-Mons-User header instead of query params for history APIs |
| 2026-06-30 | khshort | 6fe708ad | Fix thinking status routing and tighten thinking status format |

## Links found
| Kind | ID or name |
|---|---|
| Package | DigitalCentralGenAIAssistantCDK |
