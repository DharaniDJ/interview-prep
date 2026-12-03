# Final lint (integrator)

Date: 2026-12-03. DELIV = interview-prep/project-metadata. All paths below are relative to DELIV.

## 1. Lint results

Every line re-run after the edits, each with its own --line:

| Line | Violations |
|---|---|
| fedkb | 0 |
| ragas | 0 |
| dbrd | 0 |
| mewt | 0 |
| rheem-a | 0 |
| rheem-b | 0 |
| infor-a | 0 |
| infor-b | 0 |
| infor-c | 0 |
| infor-d | 0 |

## 2. Folders, files and sizes

### federated-kb (lines: fedkb; lint 0)

| File | Bytes |
|---|---|
| 00-context.md | 7,811 |
| 01-ingestion-pipeline-part-1.md | 47,213 |
| 01-ingestion-pipeline-part-2.md | 44,090 |
| 02-self-service-portal.md | 32,200 |
| README.md | 2,223 |
| glossary.md | 6,630 |
| total | 140,167 |

### ragas-evaluation (lines: ragas; lint 0)

| File | Bytes |
|---|---|
| 00-context.md | 3,707 |
| 01-ragas-evaluation-gate-part-1.md | 62,692 |
| 01-ragas-evaluation-gate-part-2.md | 35,367 |
| README.md | 2,399 |
| glossary.md | 3,824 |
| total | 107,989 |

### dynamic-brd (lines: dbrd; lint 0)

| File | Bytes |
|---|---|
| 00-context.md | 5,558 |
| 01-dynamic-brd-part-1.md | 78,258 |
| 01-dynamic-brd-part-2.md | 56,678 |
| README.md | 2,558 |
| glossary.md | 4,774 |
| total | 147,826 |

### mewt (lines: mewt; lint 0)

| File | Bytes |
|---|---|
| 00-context.md | 2,390 |
| 01-bank-statements-microservice.md | 23,132 |
| 02-onboarding-pub-sub.md | 31,463 |
| 03-account-verification-log-pipeline.md | 35,541 |
| 04-backend-monorepo-aws-sam.md | 25,535 |
| README.md | 2,887 |
| glossary.md | 9,002 |
| total | 129,950 |

### rheem (lines: rheem-a, rheem-b; lint 0)

| File | Bytes |
|---|---|
| 00-context.md | 17,816 |
| 01-jenkins-jama-sync-service.md | 79,237 |
| 02-e2e-test-framework.md | 59,003 |
| 03-regression-pipelines.md | 54,180 |
| README.md | 4,558 |
| glossary.md | 7,010 |
| total | 221,804 |

### infor (lines: infor-a to infor-d; lint 0)

| File | Bytes |
|---|---|
| 00-context.md | 12,846 |
| 01-spring-cloud-kafka-outbox-part-1.md | 36,282 |
| 01-spring-cloud-kafka-outbox-part-2.md | 65,593 |
| 02-lfso-defects-part-1.md | 40,741 |
| 02-lfso-defects-part-2.md | 44,602 |
| 03-erp-rest-apis-jenkins-part-1.md | 55,776 |
| 03-erp-rest-apis-jenkins-part-2.md | 36,100 |
| 04-web-workers-dashboard.md | 67,405 |
| README.md | 4,949 |
| glossary.md | 14,786 |
| total | 379,080 |

DELIV/README.md: 3,127 bytes (new, written by the integrator).

## 3. Replacement log (29 replacements)

Only wording was changed. No fact was added, changed or dropped. Tag: M = results review mechanical item, C = content item treated as a wording fix, P1 = hit of the four extra greps. Columns: tag | file:line | old | new.

| Tag | file:line | old | new |
|---|---|---|---|
| M1 | infor/00-context.md:76 | master's degree | graduate degree |
| M2 | infor/03-erp-rest-apis-jenkins-part-1.md:36 | master data | reference data |
| M4 | mewt/03-account-verification-log-pipeline.md:413 | The prep names no percentile | The goal names no percentile |
| M5 | mewt/04-backend-monorepo-aws-sam.md:315 | The final resume note speaks of | The final summary says |
| M6 | mewt/04-backend-monorepo-aws-sam.md:314 | Another figure in circulation | Another figure given |
| P1 | mewt/03-account-verification-log-pipeline.md:412 | Another figure in circulation | Another figure given |
| P1 | mewt/02-onboarding-pub-sub.md:370 | Other figures in circulation | Other figures given |
| M7 | rheem/01-jenkins-jama-sync-service.md:744 | The interview answer says every few seconds | A shorter description says every few seconds |
| P1 | rheem/01-jenkins-jama-sync-service.md:745 | The prep figure of about 520 calls | The figure of about 520 calls |
| M8 | dynamic-brd/01-dynamic-brd-part-2.md:421 |  (recorded in the project work log, not in the design notes) | (deleted) |
| M8 | dynamic-brd/01-dynamic-brd-part-2.md:422 |  (recorded in the project work log) | (deleted) |
| M9 | federated-kb/01-ingestion-pipeline-part-2.md:202 | Index team buckets, copy to ours | Copy to ours | Data source limit; our metadata | Index team buckets, copy to the pipeline's buckets | Copy to the pipeline's buckets | Data source limit; the pipeline's metadata |
| M9 | infor/03-erp-rest-apis-jenkins-part-2.md:200 | Our internal id | The service's internal id |
| M10 | infor/01-spring-cloud-kafka-outbox-part-2.md:534 | from your own event | from its own event |
| M10 | infor/01-spring-cloud-kafka-outbox-part-2.md:534 | reading your own writes | reading its own writes |
| M11 | federated-kb/01-ingestion-pipeline-part-2.md:271 | input you do not own | input from another team |
| M11 | dynamic-brd/01-dynamic-brd-part-2.md:432 | keys you use | keys in use |
| M12 | infor/04-web-workers-dashboard.md:182 | This mapping is a design detail that fits the data. | This mapping fits the data. |
| C1 | infor/02-lfso-defects-part-2.md:112 | ; which classes sit in which is inferred from the areas the six defects touched | (deleted) |
| C2 | rheem/00-context.md:159 | The original resume bullet says "reducing test status update latency by 60%". The reworded bullet says "next day to ~3 minutes". The 60% is against | One statement gives next day to about 3 minutes; the other gives 60% lower latency. The 60% is against |
| C2 | rheem/01-jenkins-jama-sync-service.md:734 | The reworded bullet says about 3 minutes; the original resume bullet says 60% | One statement gives about 3 minutes; the other gives 60% lower latency, against the polling version (about 8.5 to about 3.4 minutes) |
| P1 | ragas-evaluation/01-ragas-evaluation-gate-part-2.md:74 | ; this is inferred from those two facts | (deleted) |
| P1 | ragas-evaluation/01-ragas-evaluation-gate-part-2.md:266 |  (inferred) | (deleted) |
| P1 | infor/02-lfso-defects-part-2.md:48 | You cannot schedule | A team cannot schedule |
| C2 | rheem/00-context.md:165 | Latency in an alternative bullet and speech | Latency in another description |
| C2 | rheem/00-context.md:165 | An alternative bullet and speech say | Another description says |
| C2 | rheem/01-jenkins-jama-sync-service.md:743 | Latency in an alternative bullet and speech | Latency in another description |
| C2 | rheem/01-jenkins-jama-sync-service.md:743 | An alternative bullet and speech say | Another description says |
| M2 | infor/03-erp-rest-apis-jenkins-part-2.md:231 | master data | reference data |

Also added (not a replacement): one sentence at the end of infor/README.md saying which files end with their own Glossary section (P3).

C1: dropped the words "which classes sit in which is inferred from the areas the six defects touched"; the facts (two packages; the defect-test split derived in section 13) stay.
C2: both figures and what each measures stay (about 3 minutes against the manual next-day check; 60% against the polling version, about 8.5 to about 3.4 minutes); the "original bullet" and "reworded bullet" wording is gone.
Greps run before and after: non-inclusive words; we, our, you, your, my; the prep, resume note, interview answer, work log; design detail, inferred. Hits that were only the word "preprocessor" matched the loose pattern "the prep" and are not violations.

## 4. Exempt items

| # | file:line | what | why |
|---|---|---|---|
| 1 | infor/03-erp-rest-apis-jenkins-part-2.md:346 | public link with /blob/master/ | M3: changing it breaks the link |
| 2 | dynamic-brd/01-dynamic-brd-part-1.md:504, 662; dynamic-brd/01-dynamic-brd-part-2.md:218 | quoted on-screen message "We couldn't load this configuration..." | quoted product text, not the writer's voice |
| 3 | dynamic-brd/01-dynamic-brd-part-1.md:571 | quoted toggle label "customize my tasks" | quoted product text |
| 4 | dynamic-brd/01-dynamic-brd-part-1.md:583 | quoted message "Your launch is still being set up..." | quoted product text |
| 5 | federated-kb/02-self-service-portal.md:179 | quoted dialog "Are you sure you want to delete ...?" | quoted product text |

Exempt: 7 lines (1 public link, 6 quoted product messages). Replacements: 29.

## 5. README check (P3)

| Folder | Files that exist | Listed in README | Description check |
|---|---|---|---|
| federated-kb | 6 | 5 (README does not list itself) | part 1 sections 1 to 9, part 2 sections 10 to 22: match |
| ragas-evaluation | 5 | 5 | part split 1 to 9 / 10 to 22: match |
| dynamic-brd | 5 | 5 | part 2 opens with section 9 continued: match |
| mewt | 7 | 6 (README does not list itself) | match |
| rheem | 6 | 6 | files 02 and 03 end with their own Glossary section: true (Glossary then Public references) |
| infor | 10 | 10 | descriptions match the section ranges (01 1-8 / 9-22; 02 1-9.3 / 9.4-22; 03 1-9 / 10-22). The README did not say which files end with a Glossary section; one line added: 02 part 2, 03 part 1 and 2, and 04 |

Whole-folder checks: rheem and infor figures agree across README, 00-context and project files (rheem 8.5 to 3.4 min, 6 h to under 1 h, 210 to 420 cases, 45 jobs to 12; infor 45,000 events, 87% lost in the drill, 650K values, 3 s to 150 ms, 42% to 72%, 140 and 180 tests, 12 endpoints). No contradiction found after the edits.

## 6. Gap lines (P4)

Grep: not specified | in no source | no source | not in any source | not measured | unknown | inferred | not recorded. Lines per file (the gap sentences stay in place):

| File | Lines |
|---|---|
| ragas-evaluation/01-ragas-evaluation-gate-part-1.md | 2 |
| ragas-evaluation/01-ragas-evaluation-gate-part-2.md | 1 |
| rheem/02-e2e-test-framework.md | 2 |
| rheem/03-regression-pipelines.md | 1 |
| mewt/01-bank-statements-microservice.md | 1 |
| mewt/03-account-verification-log-pipeline.md | 2 |
| README.md | 2 |
| dynamic-brd/01-dynamic-brd-part-1.md | 11 |
| dynamic-brd/01-dynamic-brd-part-2.md | 8 |
| infor/02-lfso-defects-part-2.md | 17 |
| infor/01-spring-cloud-kafka-outbox-part-1.md | 5 |
| infor/03-erp-rest-apis-jenkins-part-2.md | 2 |
| infor/01-spring-cloud-kafka-outbox-part-2.md | 9 |
| infor/03-erp-rest-apis-jenkins-part-1.md | 12 |
| infor/04-web-workers-dashboard.md | 3 |
| infor/02-lfso-defects-part-1.md | 2 |
| federated-kb/01-ingestion-pipeline-part-2.md | 7 |
| federated-kb/01-ingestion-pipeline-part-1.md | 3 |
| federated-kb/02-self-service-portal.md | 3 |

Total: 91 lines in 18 files. "not recorded" alone: infor/02-lfso-defects-part-2.md 16, infor/02-lfso-defects-part-1.md 1.

## 7. ID check (P5)

Every R3, V3 and C3 ID in each review-round-3.md has a status row in the same line's response-round-3.md (all 10 lines, 0 missing). Earlier-round IDs without a row there are closed in the review's "earlier questions" table: ragas R1-06, R1-22, R1-32; dbrd R1-11, R1-35; rheem-a R1-04, R1-05, R1-07, R1-13, R1-14, R1-20, R1-23, R1-27; infor-c R1-01, R1-04, R1-06, R1-19, V2-01, V2-09. Not treated as missing.

## 8. C5 math check (infor-b R3-01 derived bounds)

Checked against the prep file (infor/02-lfso-defects.md): order D3 and D6 in July, D5 then D4 in August (rule: severity, then date, then store count); median about 6 working days (about 8 calendar days); D1 merged about Oct 5 and live about Oct 20 (15 days); D2 live about Oct 27; all six live by about Nov 15.

| Bound | Math | Holds |
|---|---|---|
| D3 merged by Jul 22 | D6 merged by Jul 31, minus 8 days = start Jul 23, D3 before it | yes |
| D3 live by Aug 6, D6 by Aug 15 | Jul 22 + 15 = Aug 6; Jul 31 + 15 = Aug 15 | yes |
| D5 merged by Aug 22 | D4 merged by Aug 31, minus 8 days | yes |
| D5 live by Sep 6, D4 by Sep 15 | Aug 22 + 15 = Sep 6; Aug 31 + 15 = Sep 15 | yes |
| D2 merged about Oct 12 | Oct 27 minus 15 | yes |
| D2 cross-check Oct 8 to 15 | ticket Oct 1 to 7 plus 6 working days | holds if the ticket day counts as day 1; the D1 row (Sep 27 to Oct 5) counts it as day 0, so the range is loose by one working day |
| All bounds before Nov 15 | latest is Sep 15 | yes |

The arithmetic holds. One caution for the owner: the text also says production moves only on Wednesdays. Aug 6, Aug 15, Sep 6 and Sep 15 are not Wednesdays, so the "by" dates are upper bounds from the 15-day rule only, and a Wednesday rounding could move a live date by a few days. The bounds are derived, not recorded, and the text says so.

## 9. Needs the owner

Latest status per ID, from the response files of rounds 1 to 3, by line. Type: "AWS metrics or logs" needs read-only AWS access; "person" needs the owner or a colleague; "code not on this machine" needs the launch website source. Rows for an earlier ID that points to a later ID (for example fedkb R1-03 to R2-11, ragas R1-06 to R2-07) are kept so no earlier ID is lost. Rows are grouped by line. Amazon lines (fedkb, ragas, dbrd) come first, then the non-Amazon lines (mewt, rheem, infor). Rows for rheem-a that read "resolved (... not recorded)" are included.

Rows: 62 (AWS metrics or logs: 29; code not on this machine: 3; person: 30).

| Line | ID | What is missing | Type |
|---|---|---|---|
| fedkb | C3-02 | not recorded in any source (see R3-08) | AWS metrics or logs |
| fedkb | R1-03 | not recorded in any source (workflow run counts) | AWS metrics or logs |
| fedkb | R1-09 | not recorded in any source (measured split of the failed status writes) | AWS metrics or logs |
| fedkb | R1-23 | not recorded in any source (flag ramp and state) | AWS metrics or logs |
| fedkb | R1-33 | not recorded in any source (per-API calls and P90 or P99) | AWS metrics or logs |
| fedkb | R1-35 | not recorded in any source (other buckets' counts) | AWS metrics or logs |
| fedkb | R1-38 | not recorded in any source (window of 143,263) | AWS metrics or logs |
| fedkb | R2-09 | not recorded in any source: whether the orphan cleanup ran and the extra 42,621 objects (needs the repair run logs) | AWS metrics or logs |
| fedkb | R2-11 | not recorded in any source: needs live metrics or logs, see R3-08 | AWS metrics or logs |
| fedkb | R2-19 | not recorded in any source: needs live metrics or logs, see R3-12 | AWS metrics or logs |
| fedkb | R2-20 | not recorded in any source: needs live metrics or logs, see R3-12 | AWS metrics or logs |
| fedkb | R2-21 | not recorded in any source: needs live metrics or logs, see R3-12 | AWS metrics or logs |
| fedkb | R2-22 | not recorded in any source: needs live metrics or logs, see R3-12 | AWS metrics or logs |
| fedkb | R2-24 | not recorded in any source: needs live metrics or logs, see R3-11 | AWS metrics or logs |
| fedkb | R2-31 | not recorded in any source: needs live metrics or logs, see R3-12 | AWS metrics or logs |
| fedkb | R3-06 | resolved (reason for the priority change is not recorded in any source; the dates are given) | person |
| fedkb | R3-07 | not recorded in any source (target date; the owner can settle) | person |
| fedkb | R3-08 | not recorded in any source (needs workflow execution metrics for Jul 30 to Oct 28 with a daily split) | AWS metrics or logs |
| fedkb | R3-09 | resolved in part; whether it is the same bucket needs the per-bucket sync log lines (not recorded in any source) | AWS metrics or logs |
| fedkb | R3-11 | resolved; the measured split of the 14,509 by source needs a log query (not recorded in any source) | AWS metrics or logs |
| fedkb | R3-12 | not recorded in any source: 143,263 window query, flag ramp and second flag state, per-API counts with P90/P99, other buckets' counts and active-team definition, Oct 9 event count, workflow run counts, split of 14,509. Would be settled by: workflow and service metrics, Parker response metrics, sync log lines, listener metric, experiment console (read-only) | AWS metrics or logs |
| ragas | R1-06 | not recorded in any source | AWS metrics or logs |
| ragas | R1-22 | not recorded in any source | AWS metrics or logs |
| ragas | R1-32 | not recorded in any source | AWS metrics or logs |
| ragas | R2-07 | not recorded in any source (needs test and evaluation logs) | AWS metrics or logs |
| ragas | R2-10 | not recorded in any source (needs pipeline approval history) | AWS metrics or logs |
| ragas | R2-11 | not recorded in any source (account quota needs a quota read; price part resolved, see R3-03) | AWS metrics or logs |
| ragas | R3-01 | resolved. Exact count of finished runs needs the evaluation logs: not recorded in any source | AWS metrics or logs |
| ragas | R3-04 | resolved (test Lambda memory: not recorded in any source; needs the pipeline test code or Lambda config) | AWS metrics or logs |
| ragas | R3-09 | resolved. Override count: not recorded in any source (needs pipeline approval history) | AWS metrics or logs |
| dbrd | R1-35 | not recorded in any source | person |
| dbrd | R1-42 | not recorded in any source | person |
| dbrd | R2-11 | not recorded in any source | code not on this machine (website source) |
| dbrd | R3-05 | resolved for the multiplier. What the 100,000 limit counts: not recorded in any source | person |
| dbrd | R3-06 | resolved. Who builds the flag list for the launch website provider: not recorded (the website source is not on this machine) | person |
| dbrd | R3-10 | not recorded in any source. Would settle it: the launch website source, which is not checked out here | code not on this machine (website source) |
| mewt | R1-03 | Per-service field mapping for the non-verification services | person |
| mewt | R1-06 | Which old point gives 8 hours; the individual sample values | person |
| mewt | R1-07 | The full list of twelve old setup steps and the counting rule | person |
| mewt | R1-11 | Memory, timeout and package size settings; the flag stage store | person |
| rheem-a | R2-07 | resolved (exact hour: not recorded in any source) | person |
| rheem-a | R2-09 | resolved; the exact limit is not recorded in any source | person |
| rheem-a | R2-10 | resolved (added detail); the exact limit value is not recorded in any source | person |
| rheem-a | R2-11 | resolved; the count of tries is not recorded in any source | person |
| rheem-a | R2-13 | resolved (added detail); vault product not recorded in any source | person |
| rheem-a | R2-16 | resolved; group size not recorded in any source | person |
| rheem-a | R2-20 | resolved; the share of time on failures is not recorded in any source | person |
| rheem-b | R1-04 | not recorded in any source | person |
| rheem-b | R1-14 | not recorded in any source | person |
| rheem-b | R2-04 | State of the cloud result gate in December | person |
| rheem-b | R2-11 | Number of rows spot-checked in disputes | person |
| infor-b | R1-04 | not recorded in any source: D3 to D6 and D2 merge dates | person |
| infor-b | R1-07 | Exact forward query bounds (the text gives the mirror of the backward rule) | person |
| infor-b | R1-09 | How the weekly availability pattern is stored and expanded | person |
| infor-b | R1-10 | not recorded in any source: tolerance value, quantity for the threshold | person |
| infor-b | R1-12 | not recorded in any source: test split, run dates, line counts | person |
| infor-b | R1-13 | Test run time and gate setup | person |
| infor-b | R1-17 | Real behavior of the volume-intake interface | person |
| infor-b | R2-04 | Equal-to-threshold case of the rounding rule (R3-03 settled the rest) | person |
| infor-b | R2-06 | Which change fixed which defect (the pairing) | person |
| fedkb | C3 | Same as R3-12: the counts that need AWS metrics (143,263 window, flag ramp, per-API counts with P90 and P99, other buckets' counts, workflow run counts, split of 14,509). Needs read-only AWS credentials | AWS metrics or logs |
| dbrd | C4 | Same as R3-10: launch BRD wizard step order and section-to-step map; the website source is not on this machine | code not on this machine (website source) |
