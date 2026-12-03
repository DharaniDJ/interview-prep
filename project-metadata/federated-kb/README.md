# Federated KB: project metadata

Federated KB is one system with two resume bullets. It lets teams across a digital launch org contribute their own documents to Parker, the AI assistant, through a self-service portal and an event-driven ingestion pipeline, without the platform team loading content by hand.

## Projects

1. **Ingestion pipeline and architecture.** Files from a browser upload or a team's S3 bucket go through S3, SQS, Lambda and Step Functions into one shared Bedrock knowledge base. It covers the data model, retries, the Bedrock throttling failure, the metadata bug, metrics and decisions.
2. **Self-service portal.** A React/TypeScript app in the admin console: register a knowledge base, upload with pre-signed S3 URLs, connect a bucket, see ingestion status, sync and delete, with tenant-level permissions behind feature flags.

## Resume bullets

> **Bullet 1.** Architected event-driven federated document ingestion pipeline (S3 -> SQS -> Lambda -> Step Functions -> Bedrock KB) enabling cross-organizational teams to contribute domain-specific content to Parker KB, delivering full document lifecycle management with zero platform-team intervention required.

> **Bullet 2.** Delivered Federated KB self-service portal in React/TypeScript, async pre-signed S3 upload, real-time ingestion status polling, and role-based access control, eliminating engineering dependency for internal document contributions.

## Files

| File | What it holds |
|---|---|
| 00-context.md | The company and org, the portal and Parker, users, team, tech environment, how the two bullets fit, project timeline |
| 01-ingestion-pipeline-part-1.md | Whole architecture and the pipeline, sections 1 to 9: summary, context, goals, architecture, data model, interfaces, configuration, flows (ingestion, delete, bucket sync, freshness, retrieval) |
| 01-ingestion-pipeline-part-2.md | Sections 10 to 22: reliability, security, performance, testing, delivery, monitoring, incidents, metrics, decisions, limits, timeline, lessons, differing figures |
| 02-self-service-portal.md | The portal: pages, APIs used, upload, status, access control, feature flags, bug bash, decisions |
| glossary.md | Terms and public references |
