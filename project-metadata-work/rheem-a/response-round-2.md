# Response to review round 2: rheem-a

Files changed in DELIV/rheem: README.md, 00-context.md, 01-jenkins-jama-sync-service.md, glossary.md. Work files: this file, coverage-map.md (new rows at the end), term-map.md and extra-terms.txt (no new internal terms).

Section numbers are for 01-jenkins-jama-sync-service.md ("01") unless noted. "Added" means a design detail added beyond the prep files (rule 3.4); all are listed at the end.

## Open questions

| ID | What changed | Where | Status |
|---|---|---|---|
| R2-01 | Wrote the plan choice as six ordered steps: override parameter, job pattern, empty version gives the product's Nightly plan, version gives the release row (text before "-rc") with plan id and group ids, no row gives failed plus alert, cycle name rule. Wrote what version 1 used: job name only, release part in the name gives that release row, otherwise the nightly plan | 01 s8 (ordered rule), s9.1, s9.5 step 4 | resolved |
| R2-02 | Separated results (JUnit cases) from runs (one for each Jama case). A big build has about 500 results for at most about 420 runs. Redid the calls: 420 updates + 9 pages + 1 create + about 5 checks = about 435 before comments; the prep's about 520 holds with about 85 comments. Time 4.45 min (435 calls) or 4.7 min (520); both round to about 5. Counts now: cases, distinct keys, runs updated, unmapped, with keys = runs + unmapped. Unit note in 00-context s9. Other figure listed in s22 | 01 s6.2, s6.5, s12, s22; 00-context s9 | resolved |
| R2-03 | "No tests" is set at step 1, so no cycle exists; removed the NOT_RUN sentence. Defined flagged: status failed with the reason "counts do not add up", a chat alert, and replay reruns it. Reconcile skips no-test builds | 01 s6.2, s7.4, s9.3 step 9; glossary | resolved |
| R2-04 | Stated that the cloud team built and provided the simulated heater. Removed it from the not-recorded lists in 00-context and 01 s22 | 00-context s4, s10, s12; 01 s22 | resolved |
| R2-05 | Step 4 now lists the plan's cycles and looks for the cycle by name before creating one; a duplicate is easy to see by its name. Crash row updated | 01 s9.3 step 4, s10 | resolved (added detail) |
| R2-06 | Said what a rebuild covers (builds still in Jenkins, last 30 per job, plus what Jama holds) and that older rows exist only in the backup. Backup kept 90 days, same as the results rows | 01 s10, s8 derivation table | resolved (added detail, 90 days derived by equality) |
| R2-07 | Reconcile uses one Jenkins call for each job marked "events", asking for number, result and test totals. It fits the 12 nightly checks in the 30 calls a day. Polling jobs are left to the poller. It runs after the overnight bench runs (about 10 h) and before morning triage; the exact hour stays open | 01 s9.4, s8 | resolved (exact hour: not recorded in any source) |
| R2-08 | Flow B steps now carry the codes and the order: signature (401), parse (400), time window (401), mapping (202 skip), insert, 202 | 01 s9.2 | resolved |
| R2-09 | Said Jama documents a throttle that answers 429 and that the limit is set by the Jama instance. Added the Named Creator licence need to s5 and s7.2. Added two public references (REST API section with the throttle article, and the REST API help page). The article's number could not be read | 01 s5, s7.2; glossary | resolved; the exact limit is not recorded in any source |
| R2-10 | Readiness interval about 16 s (80 s / about 5 checks; 5 from 45 - 35 - 1 - 1 to 2 pages = about 7 spare calls). Limit lies between 80 s and the 15-minute lease. Added a row in the timing table and in the derivation table | 01 s8, s9.3 step 5, s10 | resolved (added detail); the exact limit value is not recorded in any source |
| R2-11 | Added the bounding rule in words: in-call backoff ends well before the lease and does not hold a thread long; a longer Retry-After goes to the event schedule | 01 s10 | resolved; the count of tries is not recorded in any source |
| R2-12 | Stuck-queue alert: oldest new event older than 15 minutes, or a claimed event older than its lease. Sweeper every 5 seconds on the dispatcher's schedule. 429 counter has no numeric threshold | 01 s8, s15 | resolved (added detail) |
| R2-13 | Secrets: HMAC secret in the Jenkins credentials store; the service gets its three secrets as environment variables from a file on the VM, outside git, readable by the service user. Vault product left in s22 | 01 s8, s22 | resolved (added detail); vault product not recorded in any source |
| R2-14 | Added public constraints: works with vendor-hosted and self-hosted Jama (same flow, different base address); Spring Boot 3 needs Java 17 or later; same image on any Linux VM. Exact versions stay in s22 | 01 s5, s22 | resolved |
| R2-15 | Pilot ready at the end of July (June start + 8 weeks); release candidate in late July or early August. Removed from the list | 01 s3, s22 | resolved |
| R2-16 | Three release teams (firmware, cloud, app), one intern role, QA about 5. Engineering group size stays in s22 | 00-context s4; 01 s22 | resolved; group size not recorded in any source |
| R2-17 | Derived reasons: 45 / 5 = 9 s, 520 / 5 = 104 s; at 1 a second 520 s (about 8.7 min); at 10 a second 52 s; 4 threads fit "a few builds end together" and each worker mostly waits on Jama. Rows in s18 updated | 01 s8, s18 | resolved (added detail) |
| R2-18 | Told the polling version as the story: removed the conditional bullet ending in README, the doubt in 00-context s10 and the conditional text in s22 | README; 00-context s10; 01 s22 | resolved |
| R2-19 | Pilot comparison: firmware only, one team in three, 15 / 3 = about 5 builds a day x 14 days = about 70 cycles (the review's 105 does not follow from 210 / 3, which is 70). Adoption row gives about 45 jobs and about 15 synced builds a day | 01 s17 | resolved (derived) |
| R2-20 | Added why bulk setting does not remove the work (find the run in the right cycle, read a Jenkins report by hand, errors and links on failures). Added that the QA tools owner was trained in the handover | 01 s2, s4 | resolved; the share of time on failures is not recorded in any source |

## Rule violations

| ID | What changed | Where | Status |
|---|---|---|---|
| V2-01 | Removed the conditional sentence | README | resolved |
| V2-02 | Removed the uncertainty list from the sentence | 00-context s10 | resolved |
| V2-03 | Removed the conditional clause | 01 s22 | resolved |
| V2-04 | Removed every inline "not recorded" and "not known" from both files; the one list is in 01 s22 | 01 s2, s5, s6, s7, s8, s9, s10, s12, s13, s14, s15, s17, s18; 00-context s4, s9, s11, s12 | resolved |
| V2-05 | Removed the verdict sentence | 01 s3 | resolved |
| V2-06 | Removed the "what the figures cover" paragraph; the plain facts stay in the s17 table | 01 s17 | resolved |
| V2-07 | Renamed to "Facts behind the numbers" and restated as plain facts | 00-context s9 | resolved |

## Earlier items still open in round 2

| ID | What changed | Where | Status |
|---|---|---|---|
| R1-04 | Interval and limit derived (R2-10) | 01 s8, s9.3 | resolved |
| R1-05 | Cloud team built the simulated heater (R2-04) | 00-context | resolved |
| R1-07 | Polling doubt and scattered notes removed (R2-18, V2-04) | all | resolved |
| R1-13 | Throttle article added, reasons for 5 a second derived (R2-09, R2-17) | 01 s8, s18; glossary | resolved |
| R1-14 | Bounding rule for call-level tries (R2-11) | 01 s10 | resolved |
| R1-20 | Stuck-queue condition derived (R2-12) | 01 s15 | resolved |
| R1-21 | Sweeper tick, reconcile timing, readiness interval derived (R2-07, R2-10, R2-12) | 01 s8 | resolved |
| R1-22 | Public hosting and version constraints (R2-14) | 01 s5 | resolved |
| R1-23 | Three release teams (R2-16) | 00-context s4 | resolved |
| R1-27 | Reasons for 5 a second and 4 threads (R2-17) | 01 s8, s18 | resolved |

## Facts left in "not recorded" (only in 01 s22)

The exact Spring Boot and Java versions, VM and database size, Jama hosting, Jenkins controllers; the vault product; Jama's exact rate limit and the record of how the throttle and thread count were chosen; the reconcile hour, the readiness limit value and the count of tries in one call; line coverage, test count, sandbox size; share of failures in the 1.2 minutes and the "after" study sample; sign-off, compliance, release approver, tools checked, weekly import check; whether the service still runs, chat members, alert thresholds; engineering group size; cost; the missed-build bug detail; the number of comments in a big build. Also dropped from DELIV text because they belong to project 2 or 3 and are not recorded: the framework's language, whether the framework found a real cross-layer bug, and the number of firmware releases on the new pipeline.

## Design details added in this round

- Six-step plan choice rule and the version 1 name-based rule.
- Cycle lookup by name before create (closes the crash window).
- Reconcile: one Jenkins call for each events job with test totals; timing after the overnight runs.
- Flag status definition (failed, reason, chat alert); no-tests builds create no cycle.
- Check order of the event endpoint (signature, parse, time window, mapping).
- Readiness check every about 16 s with a limit between 80 s and the lease; sweeper every 5 s.
- Stuck-queue alert condition from the goal and the lease.
- Secrets as environment variables from a file on the VM.
- Backup kept 90 days; what a rebuild covers.
- Public constraints: Named Creator licence, vendor-hosted or self-hosted Jama, Spring Boot 3 with Java 17 or later.
- Derived figures: about 435 calls before comments, about 85 comments, 4.45 and 4.7 min, 520 s at 1 call a second, 52 s at 10, about 70 pilot cycles, pilot ready end of July.

## Earlier items resolved in round 2 (no change needed)

| ID | What changed | Where | Status |
|---|---|---|---|
| R1-01 | Checked again; the text from round 1 stands | see response-round-1.md | resolved |
| R1-02 | Checked again; the text from round 1 stands | see response-round-1.md | resolved |
| R1-03 | Checked again; the text from round 1 stands | see response-round-1.md | resolved |
| R1-06 | Checked again; the text from round 1 stands | see response-round-1.md | resolved |
| R1-08 | Checked again; the text from round 1 stands | see response-round-1.md | resolved |
| R1-09 | Checked again; the text from round 1 stands | see response-round-1.md | resolved |
| R1-10 | Checked again; the text from round 1 stands | see response-round-1.md | resolved |
| R1-11 | Checked again; the text from round 1 stands | see response-round-1.md | resolved |
| R1-12 | Checked again; the text from round 1 stands | see response-round-1.md | resolved |
| R1-15 | Checked again; the text from round 1 stands | see response-round-1.md | resolved |
| R1-16 | Checked again; the text from round 1 stands | see response-round-1.md | resolved |
| R1-17 | Checked again; the text from round 1 stands | see response-round-1.md | resolved |
| R1-18 | Checked again; the text from round 1 stands | see response-round-1.md | resolved |
| R1-19 | Checked again; the text from round 1 stands | see response-round-1.md | resolved |
| R1-24 | Checked again; the text from round 1 stands | see response-round-1.md | resolved |
| R1-25 | Checked again; the text from round 1 stands | see response-round-1.md | resolved |
| R1-26 | Checked again; the text from round 1 stands | see response-round-1.md | resolved |
| R1-28 | Checked again; the text from round 1 stands | see response-round-1.md | resolved |
| R1-29 | Checked again; the text from round 1 stands | see response-round-1.md | resolved |
| R1-30 | Checked again; the text from round 1 stands | see response-round-1.md | resolved |
| V-01 | Checked again; the fix from round 1 stands | see response-round-1.md | resolved |
| V-02 | Checked again; the fix from round 1 stands | see response-round-1.md | resolved |
| V-03 | Checked again; the fix from round 1 stands | see response-round-1.md | resolved |
| V-04 | Checked again; the fix from round 1 stands | see response-round-1.md | resolved |
| V-05 | Checked again; the fix from round 1 stands | see response-round-1.md | resolved |
| V-06 | Checked again; the fix from round 1 stands | see response-round-1.md | resolved |
| V-07 | Checked again; the fix from round 1 stands | see response-round-1.md | resolved |
| V-08 | Checked again; the fix from round 1 stands | see response-round-1.md | resolved |
| V-09 | Checked again; the fix from round 1 stands | see response-round-1.md | resolved |
| V-10 | Checked again; the fix from round 1 stands | see response-round-1.md | resolved |
| V-11 | Checked again; the fix from round 1 stands | see response-round-1.md | resolved |
| V-12 | Checked again; the fix from round 1 stands | see response-round-1.md | resolved |
