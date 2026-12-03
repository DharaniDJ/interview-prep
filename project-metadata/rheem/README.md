# Rheem: project metadata

This folder holds the clean knowledge base for the Rheem Manufacturing internship (Systems Software Engineering Intern, June to December 2024, Montgomery, Alabama). It covers the whole work of the team on three linked projects, not one person's part. The numbers agree across all files. Section 17 of each project file says how each number was measured.

## The three projects

| # | Project | One-paragraph summary |
|---|---|---|
| 1 | Jenkins to Jama sync service | A Spring Boot service that sends automated Jenkins test results into Jama Connect, the official test record. When a Jenkins build ends, a shared pipeline step sends a small signed event. The service answers at once, then a background worker reads the test report from Jenkins, finds the Jama key in each test name, creates one Jama test cycle per build and updates every test run. It cut the weekly manual Jama reporting time from about 6 hours to under 1 hour, and cut the delay from "next business day" to about 3.4 minutes. |
| 2 | End-to-end test framework | One test drives the mobile app (Appium), watches cloud messages (REST and MQTT) and checks the water heater (a lab bench or a simulator). It puts evidence from all three on one timeline. It cut false alarms by about 70% on the migrated cloud tests and the time to automate a test from about 1.5 days to about 3 hours. |
| 3 | Regression pipelines | One Jenkins shared library with a standard test pipeline for every team, with test-bench locking, firmware flash and health-check steps, nightly and release-candidate runs. Automated regression cases doubled (about 210 to about 420), about 45 jobs became about 12, and the firmware regression phase fell from about 4 to about 1.5 working days. |

The projects form one chain: the framework (2) produces test results, the standard pipelines (3) run them the same way for every team, and the sync service (1) puts the results into Jama.

## Resume bullets explained by this folder

Original resume bullets:

1. Advanced Technology Integration: Designed and implemented a Spring Boot CI/CD integration service connecting Jenkins pipelines to Jama test management via event-driven REST callbacks, cutting manual QA workflow time by 85% and reducing test status update latency by 60%.
2. Built end-to-end test automation framework processing multi-source test data for mobile apps, cloud integrations, and IoT water heaters, improving test accuracy by 70% and enabling QA teams to scale coverage without additional headcount.
3. Expanded automated regression test suites across hardware and cloud release pipelines, eliminating manual bottlenecks and accelerating release cycles by standardizing test execution through Jenkins CI/CD.

Reworded two-line bullets:

1. Engineered a Spring Boot service linking 45 Jenkins jobs to Jama Connect via event-driven REST callbacks, cutting QA's manual reporting time by 85% and status delay from next day to ~3 minutes.
2. Architected an Appium/REST/MQTT end-to-end framework testing the EcoNet app, cloud and water heaters in one flow, cutting false alarms by 70% and test-writing time by 75% with no new QA hires.
3. Doubled automated regression coverage (210 → 420 cases) and consolidated 45 Jenkins jobs into 12 on one shared library with automatic test-bench locking, cutting firmware regression time by 60%.

Facts behind the bullet figures: the 60% in the original first bullet holds against the earlier polling version (about 8.5 to about 3.4 minutes); against the manual way the change is from the next business day to about 3.4 minutes. The "70% test accuracy" is false alarms per 100 results, about 2.5 to about 0.75. The "60%" in the third reworded bullet is the firmware regression phase, about 4 to about 1.5 working days.

## Files

| File | What it holds |
|---|---|
| README.md | This page: the three projects, the resume bullets and the file list |
| 00-context.md | The company, the product, the team, the role and dates, the tech environment, the timeline, the shared numbers for all three projects and how the projects fit together |
| 01-jenkins-jama-sync-service.md | Project 1, in the 22-section template: architecture, Jama API rules, flows, failure handling, security, testing, decisions, metrics |
| 02-e2e-test-framework.md | Project 2: the end-to-end test framework |
| 03-regression-pipelines.md | Project 3: the regression suites and standard pipelines |
| glossary.md | Terms in simple words, plus the public references |

Files 02 and 03 each end with their own Glossary section.
