# Hand-over, rheem-a, version 1

## Files and sizes (DELIV/rheem)
| File | Bytes |
|---|---|
| README.md | 6629 |
| 00-context.md | 17980 |
| 01-jenkins-jama-sync-service.md | 50828 |
| glossary.md | 4641 |

README.md lists rheem-b's 02-e2e-test-framework.md and 03-regression-pipelines.md. I did not write them. The shared numbers model N1-N17 is in 00-context.md section 9 for rheem-b to reuse.

## Lint
`lint_metadata.py --line rheem-a` on the four files: 0 violations. The --camel list holds only public names (EcoNet, WireMock, OAuth, NOT_RUN, startAt, maxResults, ClearBlade, UiAutomator2, JenkinsPipelineUnit and the like), all in allow-terms.txt.
number_coverage.py over the four prep files: 11 of 596 figures missing. All 11 are section references ("0.2", "3.1", "3.7"), a resume-bullet length ("195 characters") and the spoken-speech length ("760 words, 5.5 minutes"). None is a project fact.

## Prep points skipped, and why
- Section 0 of the top-level overview (rules for the room, who did what, never-say list) and the SAFE MODE layer of the top-level file 01: interview coaching and ownership. Facts inside them (numbers and how measured, claims the figures do not support) are covered.
- Section 7 review log of file 01: process history of the prep.
- L1 and the "my part vs others' part" tables: ownership. Roles are kept without who-did-what.
- Spoken STAR speeches and the 60-second version: not copied; the facts behind them are in sections 1, 2, 9, 17 and 21.

## Facts not recorded in any source
Real Spring Boot and Java versions; where the service really ran; the secret store; line coverage; Jama's real rate limit; whether a polling version 1 existed in this form; whether the missed-build bug, the pilot worst-result bug and the first steps mistake really happened (section 16 states they are described as possible); what existing tools were checked; who formally signed off on writing to Jama; whether the service still runs; the real meaning of the "Advanced Technology Integration" label; the real job title (intern or engineer on a profile page); who built the simulated heater; number of firmware releases on the new pipeline; the real deadline month.

## Design details added beyond the prep files (rule 3.4)
- Status names for the events table (new, claimed, done, failed, dead, no tests) are inferred from the prep text (claimed, done, failed, dead, "no tests").
- A duplicate event also gets 202 (the prep says the insert is a no-op; the 202 is implied by "duplicate message does nothing").
- The mapping file's "Nightly" plan wording and the "sync in progress" cycle text are from the prep; the tables of data fields in section 6.1 restate the prep's event JSON.
- Section 16 frames prep stories as a table with dates "Pilot" and "Version 1"; the prep gives no exact dates.
- The "complexity of the design" decision row restates Q7.
- No new numbers were added. Derived figures show the math (0.9 / 6.0 = 0.15; 3.4 / 8.5 = 0.40; 6 - 0.9 = about 5).
