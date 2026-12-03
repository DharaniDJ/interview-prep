# RAGAS evaluation gate (Amazon)

This folder explains one project completely: an automatic quality gate for Parker, the AI assistant of a self-service launch portal. It scores the assistant's answers to 15 fixed golden questions with RAGAS and an LLM judge, and blocks promotion to production when a query fails.

## Project

The gate runs as a required integration-test step in the Beta stage of the knowledge-base ingestion pipeline. Two Lambda functions answer the questions with production's code and score the answers on five metrics. Each query must reach answer correctness 0.75, or answer relevancy 0.8 as a fallback. The folder covers the design, the judge and threshold history, the retry logic, the three red streaks (the longest lasting 100 days), the prompt and reranker parity fix, the metrics and the cost.

## Resume bullet explained

The project explains this resume bullet:

> Built RAGAS evaluation pipeline with Amazon Nova as critic model, enforcing answer correctness ≥ 0.75 across 30+ queries as a mandatory quality gate before every production release.

Facts about the bullet:

- The golden set has 15 queries in every version of the dataset.
- Amazon Nova Micro was the first judge. Claude 3.7 Sonnet replaced it within about two weeks, and later judges were Claude Sonnet 4.5 and Claude Opus 4.6.
- A query also passes if its answer relevancy is at least 0.8.
- The gate is a required step in the Beta stage of the knowledge-base ingestion pipeline. The assistant's own pipeline has no such step. Two people can override it.
- The release gate ran about 515 full evaluations in a year, and the longest red streak lasted 100 days. It ended after the evaluation path was made to match production in prompt construction and retrieval reranking.

## Files

| File | Contents |
|---|---|
| README.md | This overview |
| 00-context.md | The company, the team, the product, the tech environment and how the pieces fit |
| 01-ragas-evaluation-gate-part-1.md | The project in 22 sections, part 1: sections 1 to 9 (summary, context, goals, users, architecture, data model, interfaces, configuration, end-to-end flows) |
| 01-ragas-evaluation-gate-part-2.md | Part 2: sections 10 to 22 (reliability, security, cost, tests, build and rollout, monitoring, incidents, metrics, decisions, limits, timeline, lessons, source differences) |
| glossary.md | Terms and public references |
