# BEH-2 log: behavioral files 29 to 34

Author: BEH-2. Date: 2026-12-07. Root R = `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rubrik-sde2`. Plan source: `R/_review/review-rv-9.md` section 6.
Not edited: `00-index.md`, `00-start-here.md`, files 01 to 28. No git, no subagents.

## Files written (all in R/behavioral/)

| File | Shape | Story source |
|---|---|---|
| `29-your-distributed-systems-experience.md` | STAR + 5 follow-ups + backup | Lead: Kafka outbox, `infor/01-spring-cloud-kafka-outbox.md` (SAFE MODE). Also: `rheem/01-jenkins-jama-sync-service.md` (SAFE), `superpe-mewt/02` and `03` (PDF numbers only), behavioral PDF. Backup: credit-check queue (SuperPe). |
| `30-hardest-bug-you-debugged.md` | STAR + 5 follow-ups + 6-step method for concurrent debugging + 2 backups | Lead: daylight-saving defect, `infor/02-lfso-defects.md` (SAFE). Backups: red gate (`ragas-evaluation-gate.md`, file 05), alarms (`federated-kb-pipeline-portal.md`, file 13). Method from research pack section 7. |
| `31-deep-dive-backup-rheem-sync-service.md` | Deep dive: 2-minute opening, safe numbers table, 18 questions with spoken answers | `rheem/01-jenkins-jama-sync-service.md` SAFE MODE lines 13 to 98 and `rheem/00-overview.md` 0.3 and 0.6. Model-layer answers tagged [CONFIRM: model]. Linked, not copied. |
| `32-recruiter-screen-and-logistics.md` | Screen-prep file (no STAR) | Files 01, 02, 03, 22, 29; research pack section 1 stage 0; Rubrik doc. |
| `33-quality-testing-and-code-review-habits.md` | STAR + 7 follow-ups + backup | Lead: `infor/02-lfso-defects.md` and `infor/03-erp-rest-apis-jenkins.md` (both SAFE). Also `rheem/00-overview.md` 0.6 (retry rule), files 12, 13, 05. |
| `34-ai-tools-and-integrity.md` | STAR + 7 follow-ups + backup | Lead: AI judge in the quality gate, `ragas-evaluation-gate.md` (judge noise test, real pass rate). Rules: Rubrik doc Dos 4 and Don'ts 3. Backup: bank-statement rollback (file 12). |

Checks run: no em-dashes, no banned buzzwords, no teammate names, no Hydra, Parker, IDs or URLs; all relative links resolve.

## Numbers used (all from a SAFE layer, the PDF, or source-backed counts)

- Infor: 5 services, 3 publish; 0 of about 45,000 events lost in a 15-minute Kafka drill; 3 drills; about a second; 96/100/92 blocks per day; coverage about 42% to 72% (about 140 tests); regression defects about 40% (team number); about 180 API tests in about 15 minutes; manual release work about 16 to 8 person-hours (3 sprints before and after).
- Rheem: about 45 jobs, 3 teams (about 30 freestyle, about 15 pipelines); about 85% (about 6 hours a week to under 1; 3 weeks before and after); about 3 minutes; one retry rule.
- PDF: 200 to 100 ms average, 10 to 6 minutes (29 only, as PDF numbers).
- Amazon (counts from the prep file, same as files 05 and 13): 15 golden questions, 10-run judge test, 14 of 15 at 0.79 or higher, about 500 runs, one to two dollars a run, about 40% real pass rate, 27 days of alarm replay with zero false alarms.
- Public pack facts: 3 of 21 customers stuck in the barber-shop debug example (file 30).
- Not used on purpose: every SuperPe practice value (₹, 600 GB, P99 8.0 to 4.8 s and similar), the "five times peak" number, scheduler lock, API-call counts, Rheem rate limits.

## Every [CONFIRM] (also listed at the end of each file)

**29:** (1) credit-check queue story is mine and which parts; PDF numbers only. (2) whether I worked on a service with several instances writing to one store. (3) pilot scale: say "limited rollout". (4) that I used no `synchronized`, executors or lock service. Also the side-by-side log run (table row).
**30:** (1) the daylight-saving bug is one of my six real defects. (2) time-handling checklist and page are mine. (3) no client, store count or tool names. (4) Arizona in the test set. (5) whether I ever debugged a deadlock or race in a job.
**31:** (1) retry gaps and one-day alert (Q5). (2) signed messages and old-message check (Q10). (3) four workers, row claims with a lease, shared call limit (Q13, links to file 22). (4) test tools (Q14). (5) known-gaps list (Q17). (6) the 30/15 job split wording. (7) language and hosting.
**32:** (1) years of experience (about 3 with the internship). (2) real reason for looking. (3) current city and Bangalore office. (4) notice period. (5) earliest start date. (6) current pay, share or not. (7) expected pay or range. (8) other offers and deadlines. (9) work mode. (10) visa or relocation. (11) any gap. (12) time at Amazon.
**33:** (1) defect types and coverage numbers are mine to say. (2) I wrote most of the 180 tests. (3) my real code-review habits at Amazon. (4) small sample behind "about half". (5) the review checklist for time zones and holidays is mine.
**34:** (1) which AI tools I use at work, for what, how often. (2) allowed to describe the gate generically. (3) judge model names. (4) the 40% pass rate and the two-person overrides. (5) judge and prompt-injection answer. (6) I never used AI in a past interview or online assessment.

## What I skipped or did not check

- Did not open `experience-metadata/`, `project-metadata/` pages, or the full model layers of the Infor and Rheem files beyond the sections I quoted (flow, failure handling, decisions, known gaps). Model answers in 31 are tagged.
- Did not re-check numbers against live systems. Did not open the Rubrik public pages again.
- Did not run a spoken-time check. STAR bodies are about 260 to 330 words (under the 330-word trim line RV-9 set); 31 and 32 are not STAR.
- AI use at work (34) is a template with [CONFIRM], because no prep file shows it.
- Index rows for 29 to 34 are for BEH to add. Suggested story-map rows: 29 Kafka outbox (also 04, 22); 30 daylight-saving defect (also 19); 31 Rheem sync service (backup deep dive); 33 Infor tests (also 19, 20); 34 quality gate judge (also 05).
