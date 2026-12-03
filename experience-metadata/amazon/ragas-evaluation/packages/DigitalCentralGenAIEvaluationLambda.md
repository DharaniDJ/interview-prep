# DigitalCentralGenAIEvaluationLambda

| Field | Value |
|---|---|
| What it is | Python Lambda (ARM64 container) that runs the RAGAS evaluation of Parker answers and applies the pass/fail gate |
| Project | RAGAS gate |
| Language / build | Python (BrazilPython 3.0; Docker container image for Lambda, Dockerfile Python 3.12 per commit log) |
| Created | 2025-09-29 |
| Last commit | 2026-09-30 (cdfb20d0) |
| Branches | mainline |
| Owners | owner bisib, team DA-Launch-Acceleration, bindle DigitalCentralGenAIAssistant |
| Version sets | DigitalCentralGenAIAssistant/development |
| Pipelines | DigitalCentralGenAIAssistant (inferred from name; version set shared with that pipeline) |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
Runs the RAGAS evaluation for the Parker chatbot. The handler calls the evaluation-data Lambda to get the S3 key of the evaluation file (optionally limited to query_indexes), reads questions, answers, contexts and ground truths from S3, scores them in batches of 3 with RAGAS metrics (faithfulness, context precision, context recall, answer relevancy, answer correctness) using a Bedrock critic LLM and embeddings, and saves results to an S3 results bucket. It then validates the scores: a query passes if answer correctness is at least 0.75, or else answer relevancy is at least 0.8. The response reports evaluation_successful and the failed indexes.

## Layout
```
/ : .gitignore, AUTOSDE.yaml, Config, DEVELOPMENT.md, README.md, pyproject.toml, setup.cfg, setup.py
configuration/ : Dockerfile, requirements.txt
configuration/aws_lambda/ : handlers.py, lambda-transform.yml
doc/ : conf.py, index.rst
src/digital_central_gen_ai_evaluation_lambda/ : __init__.py, py.typed
src/digital_central_gen_ai_evaluation_lambda/evaluation_handler/ : __init__.py, config.py
src/digital_central_gen_ai_evaluation_lambda/evaluation_handler/handlers/
src/digital_central_gen_ai_evaluation_lambda/evaluation_handler/utils/
test/ : README.md
test/digital_central_gen_ai_evaluation_lambda/evaluation_handler/handlers/
test/digital_central_gen_ai_evaluation_lambda/evaluation_handler/ : test_config.py
test/digital_central_gen_ai_evaluation_lambda/evaluation_handler/utils/
```

## Key files
| Path | What it does |
|---|---|
| src/digital_central_gen_ai_evaluation_lambda/evaluation_handler/handlers/handler.py | lambda_handler and run_evaluation_process (orchestrates the evaluation) |
| src/digital_central_gen_ai_evaluation_lambda/evaluation_handler/config.py | AppConfig, validates required environment variables (results and data buckets, evaluation data Lambda, critic model, embedding model, max tokens) |
| src/digital_central_gen_ai_evaluation_lambda/evaluation_handler/utils/evaluation_utils.py | Bedrock clients, RAGAS setup, batch evaluation with 60 s pacing, validate_evaluation_metrics (0.75 correctness / 0.8 relevancy) |
| src/digital_central_gen_ai_evaluation_lambda/evaluation_handler/utils/lambda_utils.py | get_evaluation_file_details: calls the evaluation-data Lambda |
| src/digital_central_gen_ai_evaluation_lambda/evaluation_handler/utils/s3_utils.py | Reads evaluation data from S3 and saves results to S3 |
| configuration/Dockerfile | Container image build for the Lambda |
| configuration/requirements.txt | Python requirements for the image |
| configuration/aws_lambda/handlers.py, lambda-transform.yml | BATS Lambda handler and transform config |
| test/digital_central_gen_ai_evaluation_lambda/evaluation_handler/test_config.py | Config tests |
| DEVELOPMENT.md | Development notes |

## Dependencies
```
package.DigitalCentralGenAIEvaluationLambda = {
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
            # Deploy the default python interpreter for your versionset. This
            # guarantees `$ENVROOT/bin/python` and the specific interpreter
            # version it resolves to will exist in your deployment.
            #
            # This is only needed for application packages that will be run
            # from the CLI; if you are making a library, this is not needed.
            #
            # Python = default;

            # Uncomment if you want working auto-created bin wrapper scripts.
            # See setup.py
            #
            # Python-setuptools = default;
            Python-aws-lambda-powertools = 3.x;
        };
    };

    test-dependencies = {
        1.0 = {
            # Run tests with py.test in BrazilPython.
            BrazilPython-Pytest = any;
            Pytest = 8.x;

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
            # Uncomment if you want to make flake8 check docstrings
            # Python-flake8-docstrings = 1.x;

            # Dependencies for running RAGAS evaluations
            Python-ragas = 0.x;
            Python-datasets = 2.x;
            Python-pandas = 2.x;
            Python-langchain-aws = 0.x;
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
# DigitalCentralGenAIEvaluationLambda

** Describe DigitalCentralGenAIEvaluationLambda here **

## Documentation

Generated documentation for the latest released version can be accessed here:
[internal link removed: devcentral]

## Local Development Setup

### Prerequisites for Cross-Platform Development

This Lambda function is deployed on ARM64 architecture (`AL2_AARCH64`) but may be developed on x86_64 machines. To test locally with the correct architecture, you need to set up cross-platform Docker builds.

#### 1. Install QEMU (First Time Setup)

If this is your first time setting up cross-platform builds, install QEMU for Docker:

```bash
docker run --rm --privileged multiarch/qemu-user-static --reset -p yes
```

#### 2. Setup AWS Credentials

Before building and running the ARM64 image, ensure you have proper AWS credentials:

```bash
ada credentials update --account=148761638044 --provider=conduit --role=IibsAdminAccess-DO-NOT-DELETE --once
```

### Local Testing with Docker

#### 3. Build ARM64 Image

Build the Docker image for ARM64 architecture:

```bash
brazil-build
cd src/DigitalCentralGenAIEvaluationLambda/build
docker buildx build --platform linux/arm64 --load -t myimage:arm64 .
```

#### 4. Run Lambda Container Locally

Run the Lambda function locally with AWS credentials mounted:

```bash
docker run --stop-timeout 900 --platform linux/arm64 -p 9000:8080 -v ~/.aws:/root/.aws:ro -e AWS_LAMBDA_FUNCTION_TIMEOUT=900 myimage:arm64
```

#### 5. Test Lambda Function

Test the Lambda function with a sample invocation:

```bash
curl -s http://localhost:9000/2015-03-31/functions/function/invocations \
  -d '{}'
```

```bash
curl -s http://localhost:9000/2015-03-31/functions/function/invocations \
  -d '{"query_indexes":"2,5"}'
```

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-10-01 | nvchinta | cdfb20d0 | Upgrade EvaluationLambda Dockerfile from Python 3.10 to 3.12 |
| 2026-09-09 | kaztahsi | fb9935fb | Bump Python-isort to 8.x for Gordian Knot |
| 2026-08-12 | deloke | d36c7e88 | Bump Python-mypy to 2.x to clear Gordian Knot NEWER_VERSION_AVAILABLE finding |
| 2026-07-24 | nitsekar | 39fd8eb7 | Bundle missing library in lambda-transform to fix build issues |
| 2026-01-30 | aronlin | 8aff3d58 | Lowered correctness score minimum to .75 |
| 2026-01-08 | jainrain | e7eae568 | Update AutoSDE rule URL to use mainline instead of specific commit |
| 2025-12-10 | nvchinta | bcae7b00 | upgrade to Python 3.10 and increase bedrock read timeout |
| 2025-11-13 | jainrain | 2340a863 | feat: add AUTOSDE.yaml file and import DA Code Review AutoSDE rules |
| 2025-10-28 | nvchinta | b241229e | reset dataframe index and add logging for failed indexes in validation |
| 2025-10-22 | nvchinta | 0d1d08de | add selective query evaluation and failed query reporting |
| 2025-10-15 | nvchinta | 9d7ed466 | Configure custom boto3 config for bedrock-runtime client |
| 2025-10-13 | nvchinta | f18d8e10 | update Dockerfile for ARM64 compatibility |
| 2025-10-07 | nvchinta | 8b8da134 | Add ragas evaluation lambda with handlers and utilities |
| 2025-09-29 | hub-team | 538f6276 | BuilderHub Create populated this content. |

## Links found
| Kind | ID or name |
|---|---|
| Package | DigitalCentralGenAIAssistant |
| Package | DigitalCentralGenAIAssistantCDK |
