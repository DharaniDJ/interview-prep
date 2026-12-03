# Project metadata

Clean knowledge bases, one folder per work experience. Each one lets a person explain every project or resume bullet of that experience end to end: what it is, why it exists, how each part works, its data, interfaces, numbers, decisions, failures, tests, rollout and lessons. Each describes the whole team's work. There are no names, aliases, code review or ticket IDs, code package names, internal resource names or internal URLs. This folder stays on this laptop.

## Folders

| Folder | Experience | Project files |
|---|---|---|
| federated-kb | Amazon: Federated KB ingestion pipeline and self-service portal | 01-ingestion-pipeline (2 parts), 02-self-service-portal |
| ragas-evaluation | Amazon: RAGAS evaluation gate for Parker, the AI assistant | 01-ragas-evaluation-gate (2 parts) |
| dynamic-brd | Amazon: Dynamic BRD, the launch BRD and feature adoption configuration | 01-dynamic-brd (2 parts) |
| mewt | SuperPe (previously MEWT): four backend projects | 01 to 04 |
| rheem | Rheem internship: three linked projects | 01 Jenkins and Jama sync service, 02 end-to-end test framework, 03 regression pipelines |
| infor | Infor: four projects | 01 Kafka outbox (2 parts), 02 LFSO defects (2 parts), 03 ERP REST APIs and Jenkins (2 parts), 04 Web Workers dashboard |

Every folder also holds README.md (files and resume bullets), 00-context.md (company, team, product, environment) and glossary.md (terms and public links). In rheem and infor, files without their own glossary end with a Glossary section.

## The 22-section template

Each project file has these sections, in this order. "Not applicable" appears where a section does not apply.

1 Summary. 2 Context and problem. 3 Goals, requirements, constraints. 4 Users and use cases. 5 Architecture. 6 Data model. 7 Interfaces. 8 Configuration, flags, environments. 9 End-to-end flows. 10 Reliability and error handling. 11 Security. 12 Performance, scale, cost. 13 Testing. 14 Build, CI/CD, rollout. 15 Monitoring and operations. 16 Incidents, bugs, fixes. 17 Metrics and results. 18 Decisions and trade-offs. 19 Known limits and future work. 20 Timeline. 21 Lessons learned. 22 Where sources give different figures.

## How to use it

1. Start with the folder README, then 00-context.md.
2. Read the project file for the bullet. Section 1 gives the short story. Section 9 gives each flow step by step.
3. Use section 17 for numbers (each has meaning, unit, period and method) and section 22 for figures that differ between sources.
4. Look up terms in glossary.md.

## Read this before using the numbers

- In the rheem, mewt and infor folders, figures beyond the original prep files are derived from the prep numbers, with the math shown in the text. Design detail follows the public documents of the named tools. The owner has not confirmed these figures or details.
- In the three Amazon folders, every fact comes from a source. Where no source gives a fact, the text says so. Those items are listed in the "Needs the owner" table in the work folder.
- A sentence that states a fact has no source marks a fact to confirm before using it.
