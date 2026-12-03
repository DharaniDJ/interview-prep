# Rheem: Sources

## Prep files used (read in full or by section)

| Path | What it supplied |
|---|---|
| /Users/nvchinta/.kiro/crew/workspace/interview-prep/rheem/00-overview.md | Safe mode rules, bullets with numbers, weightage, timeline, team roles, numbers model N1 to N17, glossary, public source list |
| /Users/nvchinta/.kiro/crew/workspace/interview-prep/rheem/01-jenkins-jama-sync-service.md | Safe answers, flow, Jenkins step code, service sketch, Jama calls, status mapping, failure table, polling vs events, security, tests, decisions, metrics, review log, CONFIRM list. Question bank sections A to Q skimmed by heading only |
| /Users/nvchinta/.kiro/crew/workspace/interview-prep/rheem/02-e2e-test-framework.md | Safe answers, architecture, multi-source data, golden test, verdict rules, false-alarm measurement, decisions, metrics, review log |
| /Users/nvchinta/.kiro/crew/workspace/interview-prep/rheem/03-regression-pipelines.md | Safe answers, before and after, Jenkinsfile, library sketch, bench locking, lanes, triggers, suite growth, migration, decisions, metrics |
| /Users/nvchinta/.kiro/crew/workspace/interview-prep/rheem/full-model/ (four files) | Pre-safe-mode backup. Compared by headings and bullet text only: same model numbers; bullets are the earlier longer wording |

## Sessions

| File | What it supplied |
|---|---|
| rheem.md (pinned session, 2026-11-04 to 2026-11-05) | Your original three bullets, title, dates, location, instructions, "no answers to CONFIRM", requests for numbers and two-line bullets, review round outcomes |
| portfolio.md (2026-11-08 to 2026-11-09) | Rheem title question (Intern vs Engineer), use of prep numbers, PDF resume wording (Rheem text itself not in the session text) |

## Memory

| File | What it supplied |
|---|---|
| /Users/nvchinta/.kiro/crew/workspace/memory/history/2026-11-05.md | Summary of the Rheem prep, safe mode, bullets history. projects.md has no Rheem section. |

## Public docs (listed in the prep overview, section 8)

| Title | Link | Used for |
|---|---|---|
| Jama REST API Cookbook | https://dev.jamasoftware.com/cookbook/ | Test Center objects, test-run flow, PATCH and PUT examples, valid statuses, "do not hard-code configuration" |
| Jama REST API reference | https://rest.jamasoftware.com/ | Endpoints (testruns, testcycles, abstractitems documentKey), maxResults 50 |
| py-jama-rest-client (Jama's Python client) | https://github.com/jamasoftware-ps/py-jama-rest-client | OAuth client credentials at `/rest/oauth/token`, token refresh, 429 handling, `testRunGenerationConfig` |
| Jenkins HTTP Request plugin step (`httpRequest`) | https://www.jenkins.io/doc/pipeline/steps/http_request/ | httpMode, customHeaders with maskValue, validResponseCodes, timeout |
| Jenkins Remote Access API | https://www.jenkins.io/doc/book/using/remote-access-api/ | `/api/json`, `tree`, `depth`, API tokens |
| Jenkins Lockable Resources plugin | https://github.com/jenkinsci/lockable-resources-plugin | `lock` with label and quantity, numbered variables, resource properties, `updateLock`, reservations |
| Rheem EcoNet features page | https://www.rheem.com/econet/ | App features: temperature, hot water availability, Away mode, energy reports, alerts |
| pyeconet (open-source EcoNet client) | https://github.com/w1ll1am23/pyeconet | REST login, MQTT topics `desired` and `reported`, fields and modes |

Not re-fetched in this pass; links and uses are as recorded in the prep docs.

## Not found
No internal Rheem document, code, ticket or colleague name was available. Team size, tool versions, hosts and every number in the numbers model have no source other than the prep docs.
