# DigitalCentralChatbotApplication

| Field | Value |
|---|---|
| What it is | Early Python Lambda package for the Digital Central chatbot: proof-of-concept WebSocket Lambda plus RAGAS, multi-turn and query-normalization notebooks |
| Project | RAGAS gate |
| Language / build | Python (BrazilPython 3.0, BATS Lambda transform) |
| Created | 2025-02-24 |
| Last commit | 2025-03-19 (ac08cc0d) |
| Branches | mainline |
| Owners | owner bisib, team DA-Launch-Acceleration, bindle DigitalCentralChatBot |
| Version sets | primary DigitalCentralChatBot/development; no version set consumes it; no build shown |
| Pipelines | not shown |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
Created from the BuilderHub Create "basic-python-lambda" template on 2025-02-24. Commit history shows the proof-of-concept WebSocket Lambda implementation (`handler.py`) and a Jupyter notebook for a RAGAS proof of concept were added here, followed by notebooks for multi-turn conversation and query normalization. The evaluation README says the notebook evaluates Bedrock Knowledge Bases for the Digital Central chatbot and is in a proof-of-concept phase. Later work moved to DigitalCentralGenAIAssistant; the last commit here is from March 2025.

## Layout
```
/ : .gitignore, Config, README.md, pyproject.toml, setup.cfg, setup.py
configuration/aws_lambda/ : handlers.py, lambda-transform.yml
doc/ : conf.py, index.rst
src/digital_central_chatbot_application/ : __init__.py, handler.py
test/ : README.md, test_digital_central_chatbot_application.py
test/evaluation/ : README.md, multi_turn_conversation.ipynb, query_normalization.ipynb, ragas.ipynb
```

## Key files
| Path | What it does |
|---|---|
| src/digital_central_chatbot_application/handler.py | POC WebSocket Lambda handler (115 lines when added) |
| test/evaluation/ragas.ipynb | RAGAS proof-of-concept notebook |
| test/evaluation/multi_turn_conversation.ipynb | Multi-turn conversation POC notebook |
| test/evaluation/query_normalization.ipynb | Query normalization POC notebook |
| test/evaluation/README.md | How to run the notebook (rodar, Jupyter kernel, ssh tunnel on port 8888) |
| configuration/aws_lambda/handlers.py, lambda-transform.yml | BATS Lambda handler and transform config |
| Config | Brazil build config |

## Dependencies
```
build-system = brazilpython; BrazilPython 3.0
dependencies: Python-aws-lambda-powertools 2.x, Python-default-for-BATS-lambda 1.0, Python-pydantic 2.x
test-dependencies: BrazilPython-Pytest, Pytest 6.x, Python-Pytest-cov 4.x, Coverage 7.x, BrazilPythonTestSupport 3.0, Sphinx 7.x, Python-black, Python-isort 5.x, Python-mypy 1.x, Python-flake8 7.x, Python-ragas 0.x, Python-datasets 2.x, Python-pandas 2.x, Python-ipykernel 6.x, Python-ipython 8.x, Python-ipywidgets 8.x
resolves-conflict-dependencies: Python-pydantic 2.x
```

## README
The README is the BuilderHub Create template for a Python Lambda package (placeholder "Describe DigitalCentralChatbotApplication here"). It says the package has no API Gateway definition and no deployment logic (those belong in a CDK package), shows how to add the Lambda to a CDK stack, and recommends: unit tests, deploy to a personal stack with `brazil-build cdk deploy --hotswap`, then integration tests in the pipeline.

Evaluation README (test/evaluation/README.md): RAGAS is a framework for evaluation metrics on RAG applications. The package holds a Jupyter notebook for evaluating Bedrock Knowledge Bases for the Digital Central chatbot, in a proof-of-concept phase. To run it, install rodar and Python-notebook, create a Brazil Python Jupyter kernel, run jupyter-notebook (port 8888) and open it through an ssh tunnel from the Mac.

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2025-03-19 | nitsekar | ac08cc0d | Add additional notebooks for multi-turn and query normalization POCs |
| 2025-03-17 | nitsekar | 8db59b97 | Update RAGAS poc notebook |
| 2025-02-26 | nitsekar | 9c151d14 | Creating a Jupyter notebook for RAGAS proof-of-concept, and moving the POC WebSocket Lambda implementation to this package |
| 2025-02-24 | hub-team | 181fc001 | BuilderHub Create populated this content. |

## Links found
| Kind | ID or name |
|---|---|
| Package | DigitalCentralGenAIAssistant |
