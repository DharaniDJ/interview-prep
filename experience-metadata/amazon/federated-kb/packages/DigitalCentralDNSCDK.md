# DigitalCentralDNSCDK

| Field | Value |
|---|---|
| What it is | CDK package and pipeline that manage the Digital Central public DNS hosted zone and the cross-account DNS delegation access role |
| Project | Federated KB |
| Language / build | TypeScript CDK (NpmPrettyMuch, tsc, ESLint, Prettier) |
| Created | 2024-05-08 |
| Last commit | 2026-09-04 (985a5440) |
| Branches | mainline (protected) |
| Owners | Bindle DigitalCentralApplication; owner bisib; team DA-Launch-Acceleration |
| Version sets | Primary DigitalCentralDNS/development (1.0.161.0); consumed by DigitalCentralDNS/development |
| Pipelines | DigitalCentralDNS (named in the first commit message) |
| Depth | 0 |
| Found from | seed: projects.md index |

## Purpose
This package defines a public Route53 hosted zone for the Digital Central domain and the IAM role that other accounts use for DNS delegation (`DnsDelegationRole`). Other Digital Central teams add their account IDs to its allowlist so they can create delegated sub-zones. The commit log shows allowlist and NS-record changes for the navbar, search service, DBPS and DC service accounts, and a DevOpsAgentSourceRole added in April 2026. The hosted zone stack has a retain removal policy. The package was created by BuilderHub Create (application `cdk-pipeline`, AWS account 339712883278, pipeline DigitalCentralDNS).

## Layout
```
.eslintrc.cjs, .gitignore, .prettierignore, .prettierrc, Config, README.md,
cdk.json, package-lock.json, package.json, tsconfig.json
lib/
  app.ts, constants.ts, hosted-zone-access-stack.ts, hosted-zone-stack.ts
```

## Key files
| Path | What it does |
|---|---|
| lib/app.ts | CDK app entry point; sets up the pipeline |
| lib/constants.ts | Digital Central domain and the allowlisted accounts for DNS delegation |
| lib/hosted-zone-stack.ts | `HostedZoneStack`: PublicHostedZone for the Digital Central domain (retained) and an NS record for the personal-stacks subdomain |
| lib/hosted-zone-access-stack.ts | Cross-account access role for zone delegation; DevOpsAgentSourceRole |
| package.json | Dependencies and scripts |
| cdk.json | CDK app configuration |

## Dependencies
From package.json (name @amzn/digital-central-dnscdk 1.0.0): @amzn/pipelines ~4.0.151, aws-cdk-lib ^2.87.0, constructs ^10.0.97. Dev: typescript ^5.0.4, eslint ^8.36.0, prettier ^2.8.4, @tsconfig/node18, @types/node ^18.15.11. The Config file was not read.

## README
~~~~markdown
## Welcome!

This package will help you manage Pipelines and your AWS infrastructure with the power of CDK!

## Useful links:

- NativeAWS's how-to guides [internal link removed: builderhub.corp]
- Pipelines constructs references [package PipelinesConstructs, file README.md]
- CDK constructs references [AWS docs: versions]
- Catalogue of CDK libraries [internal link removed: builderhub.corp]
~~~~

## Recent commits
| Date | Author | Commit | Subject |
|---|---|---|---|
| 2026-09-04 | kaztahsi | 985a5440 | Comment out SearchPersonalStacksDNS to unblock Prod deployment |
| 2026-04-29 | jainrain | 4a2dff31 | feat: Add DevOpsAgentSourceRole for AWS DevOps Agent cross-account monitoring |
| 2026-03-23 | khshort | 1b745444 | Removed DC navbar accounts from allowlist and added DC service prod account. |
| 2026-03-20 | khshort | 7f1f5a06 | Added DC Navbar Prod account to cross account domain permissions. |
| 2026-02-06 | khshort | 17ada686 | Added Navbar Beta account to cross domain permissions. |
| 2026-02-04 | aronlin | 12b7e330 | Added DBPS accounts for DnsDelegationRole |
| 2025-11-13 | egbot | 0a6a55ab | chore: add files created by build |
| 2025-11-13 | egbot | d06416e1 | chore: PipelineUpdateTargetStaticNotes |
| 2025-09-23 | skariyat | 73c5d2b0 | Adding search service prod account for DNS delegation |
| 2025-09-11 | skariyat | 62dd2a71 | Adding NS records for search service personal stack |
| 2025-09-08 | skariyat | 6e4c2a06 | Adding search service beta account for DNS delegation |
| 2025-05-08 | nvchinta | 3b6c2a15 | Add NS record delegation for personal stacks development subdomain |
| 2024-08-22 | aadimish | 0df30bf6 | Add hosted zone infra |
| 2024-05-08 | nitsekar | 7d6d753d | initial commit: set up pipeline and Super Nova IAM role |
| 2024-05-08 | hub-team | 1f54ee38 | BuilderHub Create populated this content. |

## Links found
| Kind | ID or name |
|---|---|
| Package | PipelinesConstructs |
| Package | DigitalCentralNavbarCDK (consumer of the delegation, inferred from commit subjects) |
| Pipeline | DigitalCentralDNS |
| SIM | P126605953 (from the initial commit message) |
