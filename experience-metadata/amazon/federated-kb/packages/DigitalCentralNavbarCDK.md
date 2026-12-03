# DigitalCentralNavbarCDK

| Field | Value |
|---|---|
| What it is | CDK infrastructure and pipeline for the Digital Central Navbar, a Next.js SSR app on ECS Fargate with CloudFront, API Gateway, Route53 and Valkey |
| Project | Federated KB |
| Language / build | TypeScript CDK (cdk-build with NpmPrettyMuch, ESLint 9, Prettier) |
| Created | 2025-12-04 |
| Last commit | 2026-09-02 (3f69ed09) |
| Branches | mainline (the only branch shown in the commit log) |
| Owners | Bindle DigitalCentralService; owner bisib; team DA-Launch-Acceleration |
| Version sets | Primary DigitalCentralNavbar/development (1.0.353.0); consumed by DigitalCentralNavbar/development |
| Pipelines | Pipeline ID 8877495 on version set DigitalCentralNavbar/development (AGENTS.md); pipeline name not shown (inferred from name: DigitalCentralNavbar) |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
This package deploys the Digital Central Navbar onto ECS Fargate. Static assets go through CloudFront to S3, and SSR requests go through API Gateway and a VPC Link to a private ALB and the Fargate service on port 3000, with a Valkey serverless cache. The self-mutating pipeline has Beta (us-west-2) and Prod (us-east-1) stages. Beta also runs Cypress end-to-end tests on Fargate through Hydra. The commit log shows the app moved from DC navbar AWS accounts to DC service accounts in March 2026 and that it calls the registry capabilities API through an assume-role.

## Layout
```
.gitignore, .prettierignore, .prettierrc, AGENTS.md, Config, README.md,
cdk.context.json, cdk.json, eslint.config.mjs, package-lock.json,
package.json, tsconfig.json
lib/
  api-gateway-stack.ts, app.ts, cdn-dns-stack.ts, cdn-stack.ts, constants.ts,
  cypress-hydra-stack.ts, dns-stack.ts, ecs-cluster-stack.ts, ecs-service-stack.ts
```

## Key files
| Path | What it does |
|---|---|
| lib/app.ts | Entry point; wires all stacks and the pipeline |
| lib/constants.ts | Accounts, VPCs, domains, access-control and capabilities endpoints, assume-role ARNs, pipeline config |
| lib/api-gateway-stack.ts | HTTP API Gateway with a VPC Link to the ALB |
| lib/cdn-dns-stack.ts | CloudFront DNS hosted zone and ACM certificate (us-east-1) |
| lib/cdn-stack.ts | CloudFront distribution and S3 static asset deployment |
| lib/dns-stack.ts | Service DNS hosted zone and ACM certificate |
| lib/ecs-cluster-stack.ts | ECS Fargate cluster with Container Insights |
| lib/ecs-service-stack.ts | Fargate service, ALB, auto-scaling, Valkey cache |
| lib/cypress-hydra-stack.ts | Cypress E2E test infrastructure (Fargate-based Hydra) |
| package.json | Dependencies and scripts, including an `authenticate` script |
| AGENTS.md | Architecture, pipeline and configuration reference |

Facts from AGENTS.md: Beta is account 654654362268 in us-west-2 (1 task) and Prod is account 058264097602 in us-east-1 (2 to 4 tasks). Approval gates are Code Review Verification, Beta deploy, Awoke Analysis plus Cypress Nav Tests, then Prod deploy. The health check path is `/ssr/nav/health-check`. DNS delegation uses a role in the shared DNS account 339712883278.

## Dependencies
From package.json: @amzn/brazil ^1.0.0, @amzn/cdo-common-constructs-community ^4.6.0, @amzn/hydra ^4, @amzn/katal-infrastructure *, @amzn/motecdk *, @amzn/pipelines ^4.0.121, aws-cdk-lib ^2.162.1, constructs ^10.4.1. Dev: eslint ^9.12.0, prettier ^3.3.3, typescript ^5.6.3, typescript-eslint ^8.44.0. The Config file was not read.

## README
~~~~markdown
## Welcome!

This package will help you manage Pipelines and your AWS infrastructure with the power of CDK!

## Useful links:

- Adding stages to your pipeline [internal link removed: docs.hub]
- NativeAWS's how-to guides [internal link removed: builderhub.corp]
- Pipelines constructs references [package PipelinesConstructs, file README.md]
- CDK constructs references [AWS docs: versions]
- Catalogue of CDK libraries [internal link removed: builderhub.corp]
~~~~

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-09-02 | raise-ai-svc | 3f69ed09 | Enforce IAM auth on Navbar HTTP API catch-all route |
| 2026-06-01 | khshort | 5cf8a6a2 | Upgrade NpmPrettyMuch from 1.1 to 1.10 |
| 2026-05-20 | khshort | 252ee187 | Add NS delegation for CDN hosted zone in navbar hosted zone to fix DNS resolution shadowed by longes |
| 2026-05-19 | khshort | ae14ec4d | Updated autobuild dependenices to point to 2.0 versions for core components and facades packages. |
| 2026-05-04 | egbot | 46259896 | chore: Generate_AGENTS_MD |
| 2026-04-08 | khshort | 1db78c1c | Simplify Hydra IAM role trust policies by using direct ArnPrincipal in composite principals, update  |
| 2026-04-07 | jainrain | 9463a04b | feat(pipeline): Add CodeReviewVerification workflow |
| 2026-04-03 | khshort | 962e336e | Added cypress e2e test configurations. |
| 2026-03-27 | khshort | b89cd4f3 | Uppercase STAGE enum values and fix references across all CDK stacks, add REGION enum, and pass runt |
| 2026-03-26 | khshort | 24a53f23 | Moved stage based constants to ECS environmental variables. |
| 2026-03-23 | khshort | eb3e980e | Migrated application from the DC navbar aws accounts to the DC services aws accounts. |
| 2026-03-20 | khshort | 39acce4f | Attempting to fix deployment issue. |
| 2026-03-19 | khshort | efa3ac94 | Added docker image packages to dependencies. |
| 2026-03-17 | khshort | d3bf172b | Setup prod stack for navbar. |
| 2026-02-24 | khshort | 71a442ab | Added valkey elasticache setup and assume role ARN for access control API. |
| 2026-02-20 | khshort | acfb4aa0 | Added custom cache-control headers to cloudfront distribution. |
| 2026-02-17 | khshort | 491dc393 | Added assume role permissions to access registry APIG endpoint. |
| 2026-02-09 | khshort | 867408ff | Setup beta application stack with Fargate and CDN services. |
| 2025-12-04 | hub-team | 2371fb99 | BuilderHub Create populated this content. |

## Links found
| Kind | ID or name |
|---|---|
| Package | PipelinesConstructs |
| Package | DigitalCentralDNSCDK (DNS delegation role in the shared DNS account, inferred from AGENTS.md and the DNS package commit log) |
| Pipeline | DigitalCentralNavbar (inferred from the version set name) |
