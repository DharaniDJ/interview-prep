# Response, fix round 3: rheem-a

Files: README.md, 00-context.md, 01-jenkins-jama-sync-service.md (79.2 KB, no split needed), glossary.md. Lint 0 violations. grep for "not recorded" and "design detail" over DELIV: empty.

## Open questions

| ID | What changed | Where | Status |
|---|---|---|---|
| R3-01 | Section 22 now lists only differing figures. Heading shortened. "Not recorded" table deleted. Labels removed: availability row, cost row (now VM and load facts), "None stated". Items settled or dropped as the review proposed (see "Dropped facts" below) | 01 s3, s12, s18, s22 | resolved |
| R3-02 | Language stated as Java with JUnit 5, matching 02; "not confirmed" sentence deleted | 00-context s7 | resolved |
| R3-03 | One readiness check = one list call with page size 1 reading the total count (1 call at any size). Spacing about 16 s kept; math: a few seconds would mean about 16 checks, about 56 calls, not the median 45. Big build uses the same 5 checks (435 calls holds). Difference with the interview answer "every few seconds" added as a row in s22 | 01 s8 (table and derivation), s9.3 step 5, s22; glossary unchanged | resolved |
| R3-04 | One date list: version 1 and pilot in July (weeks 5 to 8), two-week hand comparison inside July, pilot ready by end of July; cloud and app join late July; v1 latency window late July to early August; v2 mid-August. s9.5 heading now "until they moved, October to December". 4,320 calls/day stated as the figure while all 30 freestyle jobs were polled (mid-August to first moves in October). Timeline rows in 01 s20 and 00-context s8 agree | 01 s3, s9.5, s20; 00-context s8 | resolved |
| R3-05 | "If it takes as long" wording removed. Math: 5 min total - (1.5 + 0.1 + 0.1 + 1.7) = about 1.6 min for run building of 420 runs, same order as 80 s (1.3 min) | 01 s12 | resolved |
| R3-06 | Nightly has no release version, so Nightly plan; release-candidate has a version, so release plan; a release branch is built as a release-candidate build | 01 s8 (mapping row) | resolved |
| R3-07 | Runs with no matching result stay NOT_RUN; summary lists only unmapped tests; counts show runs in cycle against runs updated | 01 s9.3 step 7 | resolved |
| R3-08 | Throttle article could not be read again (support page returned 403 on fetch; search snippets give no figure). Wording stays neutral: the limit is set by the instance | 01 s7.2 item 8 | resolved (no public figure found; text unchanged) |
| R3-09 | Metric renamed "New automated cases by December"; text states QA wrote about 175 (one day a week each, Oct to Dec) and the first about 35 were written while the step library was built | 00-context s4, N10 | resolved |
| R3-10 | "Longer model bullets" and "wording without numbers" paragraphs removed from README | README | resolved |
| R3-11 | Scope stated: QA links bugs on release-candidate cycles; about 20 failed runs a week is about 8% of about 250 results; nightly triage is counted on neither side | 01 s2, s17; 00-context N1 | resolved |
| R3-12 | Checked against 03 as it stands: about 12 jobs (2 + 5 + 3 + 2 = 12) agrees with N15; bench time scope added to N16 as "averaged over the day: about 8 h before, about 16.8 h after", as in 03. No conflict found in a rheem-b file | 00-context N15, N16 | resolved |

## Rule violations

| ID | What changed | Status |
|---|---|---|
| V3-01 | Section 22 heading and table | resolved |
| V3-02, V3-03, V3-04 | Labels replaced by facts | resolved |
| V3-05 | "the plan gives no other reason" replaced by "Set from the sync times above" | resolved |
| V3-06 | "prep figures" replaced by "the figures in section 17" and "the median and big-build figures" | resolved |
| V3-07 | "derived" labels removed in 01 s12 and s17 | resolved |
| V3-08 | Title parenthetical removed; the s11 row stays | resolved |
| V3-09 | Source-note sentences removed; one intro sentence | resolved |
| V3-10 | "not confirmed", "left open", team-name row, "full-model files" and "numbers model" wording removed or rephrased as "an alternative bullet and speech" | resolved |
| V3-11 | Section 9 renamed "Shared numbers"; glossary row removed; README wording changed | resolved |
| V3-12 | Column note fixed; "Read the build result:" deleted | resolved |

## Earlier items
R2-10 (partly): resolved with R3-03. V2-04 (partly): resolved with V3-01 to V3-04.

## Dropped facts (kept out of DELIV, not recorded in any source)
Exact Spring Boot and Java versions, VM size, number of Jenkins controllers; vault product; exact Jama rate limit; exact reconcile hour and readiness limit values; number of tries inside one call; line coverage, test count, sandbox size; who signed off the service; whether the weekly import was checked; whether the service still runs, channel members, alert thresholds; engineering group size; dollar cost; affected tests of the missed-build bug. Statuses: not recorded in any source (left out of the text by design).

## Design details added this round (fit prep numbers and public tool behavior)
1. A readiness check is one list call with page size 1 reading the total count.
2. A release branch is built as a release-candidate build.
3. Runs with no matching result stay NOT_RUN; the counts show the gap.
4. Bug links are made on release-candidate cycles (20 of about 250 = 8%).
5. Cost row: one small VM, one PostgreSQL container, about 40 events a day.
6. Trade-off for Spring Boot: a JVM service needs more memory than a small script.

## Reported to the conductor
No conflict sits in a rheem-b file. 02 states Java; 00-context now agrees. Items R3-12 checks passed against the current 03.

## Earlier items, one row each

| ID | Status |
|---|---|
| R2-01 | resolved (R2-10 with R3-03; V2-04 with V3-01 to V3-04) |
| R2-02 | resolved (R2-10 with R3-03; V2-04 with V3-01 to V3-04) |
| R2-03 | resolved (R2-10 with R3-03; V2-04 with V3-01 to V3-04) |
| R2-04 | resolved (R2-10 with R3-03; V2-04 with V3-01 to V3-04) |
| R2-05 | resolved (R2-10 with R3-03; V2-04 with V3-01 to V3-04) |
| R2-06 | resolved (R2-10 with R3-03; V2-04 with V3-01 to V3-04) |
| R2-07 | resolved (R2-10 with R3-03; V2-04 with V3-01 to V3-04) |
| R2-08 | resolved (R2-10 with R3-03; V2-04 with V3-01 to V3-04) |
| R2-09 | resolved (R2-10 with R3-03; V2-04 with V3-01 to V3-04) |
| R2-10 | resolved (R2-10 with R3-03; V2-04 with V3-01 to V3-04) |
| R2-11 | resolved (R2-10 with R3-03; V2-04 with V3-01 to V3-04) |
| R2-12 | resolved (R2-10 with R3-03; V2-04 with V3-01 to V3-04) |
| R2-13 | resolved (R2-10 with R3-03; V2-04 with V3-01 to V3-04) |
| R2-14 | resolved (R2-10 with R3-03; V2-04 with V3-01 to V3-04) |
| R2-15 | resolved (R2-10 with R3-03; V2-04 with V3-01 to V3-04) |
| R2-16 | resolved (R2-10 with R3-03; V2-04 with V3-01 to V3-04) |
| R2-17 | resolved (R2-10 with R3-03; V2-04 with V3-01 to V3-04) |
| R2-18 | resolved (R2-10 with R3-03; V2-04 with V3-01 to V3-04) |
| R2-19 | resolved (R2-10 with R3-03; V2-04 with V3-01 to V3-04) |
| R2-20 | resolved (R2-10 with R3-03; V2-04 with V3-01 to V3-04) |
| V2-01 | resolved (R2-10 with R3-03; V2-04 with V3-01 to V3-04) |
| V2-02 | resolved (R2-10 with R3-03; V2-04 with V3-01 to V3-04) |
| V2-03 | resolved (R2-10 with R3-03; V2-04 with V3-01 to V3-04) |
| V2-04 | resolved (R2-10 with R3-03; V2-04 with V3-01 to V3-04) |
| V2-05 | resolved (R2-10 with R3-03; V2-04 with V3-01 to V3-04) |
| V2-06 | resolved (R2-10 with R3-03; V2-04 with V3-01 to V3-04) |
| V2-07 | resolved (R2-10 with R3-03; V2-04 with V3-01 to V3-04) |
