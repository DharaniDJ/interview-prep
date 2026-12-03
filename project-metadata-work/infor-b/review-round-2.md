# Review round 2 (infor-b, Infor project 2: LFSO defects)

Reviewed: DELIV/infor/02-lfso-defects.md (81,239 bytes, 683 lines, 22 sections plus Glossary and Public references) against ROOT/infor/02-lfso-defects.md (all 1,269 lines), ROOT/infor/00-overview.md (context only), DELIV/infor/00-context.md and README.md (consistency), coverage-map.md, term-map.md, handover-v1.md, review-round-1.md and response-round-1.md.

Checks run: lint (0 violations); number_coverage.py (17 of 325 figures missing; all 17 are section references such as "3.5" or "0.2", or review-log text such as "363 days"; no real figure is missing); 40 coverage-map rows spot-checked against the DELIV text; the DELIV file read fully for rules; every "not recorded" answer of round 1 re-checked against the prep file; every round-1 question re-tested in the DELIV text.

## Counts

| Item | Count |
|---|---|
| Open questions, must | 4 (R2-01 to R2-04) |
| Open questions, should | 9 (R2-05 to R2-13) |
| Open questions, total | 13 |
| Rule violations | 2 (V2-01, V2-02), both minor |
| Earlier questions (R1-01 to R1-23) by status | resolved 18, partly 4, not 1 |
| Earlier violations (V-01 to V-15) | resolved 15 |

Overall: round 1 fixed most gaps and nearly all rule problems. What is left is (a) one fact the writer removed that the prep does hold (Seattle and Oregon rest), (b) one forecasting fact the file lacks (regression forecast method), (c) three places where the text says more or less than the prep (D3 to D6 "planned before the freeze", the rounding threshold sentence, section 22), and (d) smaller facts from the question bank that are missing.

## Open questions

| ID | Severity | DELIV file and section | Prep reference | Question | What would resolve it |
|---|---|---|---|---|---|
| R2-01 | must | 02-lfso-defects.md, 5.5 item 6; 6 (rule configuration row); 8 (minimum rest row); 9.7 fix step 4 (line 416) | 3.10 "Config per location"; P14; 0 fact 6 | The file says "no value other than Chicago's 10 hours is recorded" and gives Seattle and Oregon only a 1.5 times premium. The prep records Seattle and Oregon as 10 hours at 1.5 times (3.10, with a confirm tag) and P14 asks about exactly this ("Seattle and Oregon also have 10-hour rest, at 1.5x. Was 10 hours hard-coded?"). Round 1 asked to drop the 10 hours on the belief that no source gives it; that belief was wrong, and the sentence in 9.7 is now false. A reader cannot answer P14. | Restore "10 hours at 1.5 times" for Seattle and Oregon in 6, 8 and 9.7 (same neutral wording as the prep), delete the sentence "no value other than Chicago's 10 hours is recorded", and add the public Oregon predictive-scheduling link (it is in ROOT/infor/00-overview.md) to the Public references table. Add the answer to P14: the minimum rest and premium come from per-location rule configuration, so 10 hours was not hard-coded. |
| R2-02 | must | 5.1 (forecast row), 5.2 | 0 verdict table ("ToHA, regression, a newer ML model"); 9 Sources; 3.1 diagram first line ("POS / ERP volume data") | The file names two forecast methods: ToHA and an ML option. The prep says LFSO forecasts volume drivers with ToHA, a regression method and a newer ML model. The regression method is not in the file (the word "regression" appears only for defects and tests). The data source line "POS / ERP volume data" is also reduced to "volume data (sales, transactions)". A reader asked "which forecast methods does LFSO have, and which one had the bugs?" cannot answer in full. | Add to 5.1: the three forecast methods (trend of historical averages, regression, ML model) and that the six defects were in the classic path with ToHA, intervals and rules; name the volume source as point-of-sale and ERP data. Add the term to the glossary if used. If the prep gives nothing more on regression, say so in one line. |
| R2-03 | must | 9.2 (status table, lines 249-252, and the paragraph at line 255 and 258) versus 9.1 prioritization table | 3.4 table ("Date to meet: None" for D3, D6, D4); 3.5 last row ("All six fixes were already live") | Three statements disagree. (1) The 9.1 table says D3, D6, D4 have no date to meet. (2) The 9.2 status table says each was "planned before the freeze", and the paragraph says D5, D3, D4, D6 "had to be live before the freeze". No source says they were planned for or had to meet the freeze; the prep only says that by about Nov 15 all six were already live. (3) The paragraph also says a fix not live by then "waits until January"; the prep gives only that the freeze runs to early January. The round-1 question R1-04 (when did D3 to D6 ship) is therefore only partly answered. | Replace "planned before the freeze" and "had to be live before the freeze" with the prep fact: "no date of their own; all six were live by about Nov 15 (the prep's timeline)". Remove or label as derived the "waits until January" sentence. If a derived estimate is wanted, show the math: ticket month plus the median of about 6 working days gives a merge about one to two weeks after the ticket (derived, not a recorded date). |
| R2-04 | must | 9.5 Fix paragraph (line 379) | 3.8 fix and P16; R1-10 | The paragraph says the threshold is applied "to each interval's fractional requirement after the sums are taken" and, two sentences later, that "whether the threshold is applied per interval or per shift block is not recorded". These contradict each other, and "after the sums are taken" does not fit "applied to each interval". The prep says only: keep fractions through the sum, round once when building shifts with a configurable threshold (for example 0.3: a fraction under 0.3 does not add a person). | Rewrite to the prep wording: fractions are summed, the threshold is applied when shifts are built; on which quantity (per interval or per block) is not recorded. Remove "to each interval's fractional requirement after the sums are taken". |
| R2-05 | should | 22 | 9 Sources; 3.5; 0.5 fact 6 | The only row in section 22 (Chicago posting lead: 10 days in 2021, 14 days from July 2022) is a change over time, not two sources that disagree on a figure. Rule 3.6 and the template say the section is only for real differences. Round 1 reduced the section to this one row. | State "Not applicable: no figure differs between sources" or keep the row but name the sources that differ. Keep the 10-day and 14-day facts where they are in section 8. |
| R2-06 | should | 2 ("Before"), 9.5, 9.6, 9.8 | 3.2 last bullet ("D3, D4, D6: came with the upgrade too (new requirement totals, the new business-day path, a new availability import) [CONFIRM which]") | The origin of D3, D4 and D6 is worded three ways. 9.5 says which of the three came with the upgrade "is not recorded exactly". 9.6 and 9.8 state flatly that the upgrade brought the business-day path and the availability import. 9.5 also adds that the new requirement totals are "where the per-interval rounding sat"; the prep does not say that. The one-to-one pairing (requirement totals to D3, business-day path to D4, availability import to D6) follows the order of the list in the prep; the prep does not state the pairing. | Use one wording in all three places: "the prep lists new requirement totals, a new business-day path and a new availability import as changes that came with the upgrade; which defect came from which is not recorded". Remove "which is where the per-interval rounding sat". |
| R2-07 | should | 9.9 step 1 | 3.12 Scope | The text describes what each package holds ("the forecast package holds the trend-of-averages forecast, the holiday lift, and the interval and requirement code; the schedule-rules package holds the rule library... and the rule engine"). The prep gives only the two package names (forecast, schedule rules; marked made up) and the areas of defects. The contents are the writer's design detail and are not in the hand-over or response lists of additions. | Say in one line that the split of code between the two packages is inferred from the areas the defects touched, or reduce to "forecast code and schedule-rule code", and add it to the list of added design details in the response file. |
| R2-08 | should | 9.1 (prioritization) | J1, P24 | J1 gives two facts the file lacks: usually two or three defects were open at once (they arrived over months), and they were worked one at a time, with test work for the next defect done while blocked on data. The file has the ranking rule and "worked on tests for the next defect" but not "two or three open" or "one at a time". P24 (two tickets in one week: the other waited and Support was told when it would start) is also only partly there. | Add the two facts to the prioritization paragraph in 9.1, with P24's waiting rule (the waiting ticket's start was told to Support). |
| R2-09 | should | 19 | O10 | O10 gives two future test items: branch coverage on the rule engine's hard and soft paths, and the interaction of daylight saving with overnight shifts and the rest rule at the same time, over more zones. The file has the first (item 1) but not the second. The coverage map marks O8 to O10 covered. | Add the second item to section 19 and correct the coverage-map row. |
| R2-10 | should | 9.3 or 18; 9.6 | B13, B14 | B13 answers "which defect was hardest": D1, because other code also assumed 96 intervals a day (arrays, maps keyed by clock time, exports), so every place had to be found and many zones and dates tested; the others were more local. The file lists the blast radius but never says D1 was the widest-reaching defect or that the other five were local. The coverage map marks B13 covered. | Add one sentence to 9.3 (blast radius) that D1 had the widest reach and why, and that D2 to D6 were local to one step each. Fix the coverage-map row. |
| R2-11 | should | 2 or 1 | M1, M2, 0 verdict table ("Diagnosed", "critical") | Two bullet words are explained in the prep as facts. "Diagnosed": the client saw symptoms (wrong shifts, over-budget schedules); the cause in code was found by the team (for example the offset read once at midnight, the date-based holiday match). "Critical": severity was set by Support with the client, and all six were in the client's top two severity levels. The second is in 7 and 17. The first is not stated as a definition. The coverage map skips the whole verdict table as coaching, but it holds these facts. | Add one sentence on what "diagnosed" covers (symptom seen by the client, cause found in code) to section 2. Split the coverage-map verdict-table row into skipped (wording advice) and covered (the facts above). |
| R2-12 | should | 9.3 Fix step 5 and step 6 | 3.6 test sketch (Clock.fixed 2021-11-07T06:30:00Z) | Step 5 quotes the prep's fixed clock at 06:30Z and says it gives Nov 7 for the Chicago zone. At 06:30Z the UTC date and the Chicago date are both Nov 7, so that example does not show any difference. Step 6 then adds a new example at 04:30Z (Chicago Nov 6) that does. A reader may take step 5 as the failing case. | Add one clause to step 5: at that instant the UTC date and the Chicago date are the same; the example in step 6 is the one where they differ. |
| R2-13 | should | whole file | section 2 rule: a project file over about 80 KB is split into parts | The file is 81,239 bytes, just over the 80 KB threshold. Round 1 recorded it as "not split". The rule says over about 80 KB is split by sections, and README must then list the parts. | Decide and record: either split into part-1 (sections 1 to 9.3) and part-2 (the rest), or trim duplicated wording (for example the repeated "not recorded in any source" sentences and the double listing of the checklist items in 9.9 and 15) to bring it clearly under 80 KB. The integrator needs the choice for the README. |

## Rule violations

| File:line | Text | Rule |
|---|---|---|
| 02-lfso-defects.md:385 | "Plain explanation for a store manager. If you need 2.4 cashiers every 15 minutes..." | 3.3 (interview-room advice: how to explain). The facts (the 0.4s are added together and rounded once) are already in the cause and fix steps; the framing "for a store manager" is a speaking tip. Reword as a worked fact or delete. |
| 02-lfso-defects.md:519 | "Developers did not deploy to production or talk to the client directly." | 3.1 and 3.3 (who did or did not do what, taken from the prep's "do not claim" list). Production deployment and client contact are already assigned by role in sections 3, 7 and 9.1. Delete the line or write it as a role fact: "Production deployment belongs to the release team and cloud operations; client contact belongs to Support." |

Read for names, identifiers, internal terms and tags: none found beyond these. No person names, ticket or review IDs, internal URLs, class or package names, branch names or confirm tags. Public library names (ZonedDateTime, ZoneId, ZoneOffset, Clock, BigDecimal, HALF_UP, HALF_EVEN, valueOf, plusMinutes, withLaterOffsetAtOverlap, getTransition, getValidOffsets, Mockito, JaCoCo, SonarQube, PIT, JIRA, Jenkins, Infor Concierge, Workbrain) are public. The word "model" appears only for the ML model and "forecast model tuning".

## Earlier questions

| ID | Status | Note |
|---|---|---|
| R1-01 | resolved | 5.5 item 8 and the glossary give the zone-less date-time fact with an example. |
| R1-02 | resolved | 9.3 step 6 has a worked example (04:30Z on Nov 7 is Nov 6 in Chicago). One small clarity point is in R2-12. |
| R1-03 | resolved | Numbered forecast-mapping steps with input, deciding step and output (100 and 92 rows). |
| R1-04 | partly | The status table is there and honest about "not recorded". The new wording "planned before the freeze" is not in any source (see R2-03). The prep does not record D3 to D6 merge or live dates; that part of "not recorded" is correct. |
| R1-05 | partly | D3 and D4 origins added, but worded three ways and with an unsourced pairing (see R2-06). |
| R1-06 | resolved | Metric rows now state meaning, method and period; "model" wording gone. |
| R1-07 | resolved | The forward-look mirror is added and labeled "not recorded". The prep truly gives only "it also looks forward the same way" (R5, 3.10), so "not recorded" is correct. |
| R1-08 | not | The "not recorded" claim is wrong: prep 3.10 and P14 record Seattle and Oregon as 10 hours at 1.5 times. See R2-01. |
| R1-09 | resolved | Week crossing in both directions and the minus 10,080 arithmetic added; "how the weekly pattern is stored and expanded" is truly absent from the prep. The arithmetic (Saturday 22:00 is minute 9,960, which is minus 120 in the next week) is correct. |
| R1-10 | partly | The tolerance value is correctly "not recorded", but the threshold sentence contradicts itself (see R2-04). |
| R1-11 | resolved | D4 cause is now numbered steps with inputs and outputs. |
| R1-12 | partly | Test split, run dates and line counts are truly absent from the prep. The new package-contents description is unsourced (see R2-07). |
| R1-13 | resolved | Run time and gate now say "not recorded". |
| R1-14 | resolved | Role, input, output table added. |
| R1-15 | resolved | D2 diagnosis steps (9.4) and learning by small tests (21 item 2) added. |
| R1-16 | resolved | Repeated-hour and spring-gap shift edges added in 9.3. |
| R1-17 | resolved | Volume-intake steps added; real behavior labeled not recorded (the prep says "should reject", so this is correct). |
| R1-18 | resolved | Release months for "before" stated (early and mid 2021) and for "after" (Dec 2021, Mar 2022); exact dates are absent from the prep. |
| R1-19 | resolved | Checklist items listed in 9.9 step 9; use of the checklist is absent from the prep. |
| R1-20 | resolved | Payroll point (9 paid hours) in 9.3 and 19 item 10. |
| R1-21 | resolved | Date meaning paragraph in 9.2. One unsourced sentence is covered in R2-03. |
| R1-22 | resolved | Thanksgiving rule and 2021 date, Chicago private actions and the notice change are in Public references. |
| R1-23 | resolved | "Proof needed" row in section 3. |
| V-01 to V-15 | resolved | All 15 checked in the text: no "in the model" labels, no "the engineer", no career-start or leaving rows, no review-log rows in section 22, no bullet-rewording paragraph. |

## Design details added beyond the prep files (non-Amazon line)

The response file lists five. Checked against the prep, these are the additions, including ones the response file does not list:

| Addition | Where | Verdict |
|---|---|---|
| Mirrored forward-look bounds for the rest check | 9.7 fix step 3 | Labeled "not recorded"; does not contradict the prep. |
| Worked clock example at 04:30Z (Nov 6 in Chicago) | 9.3 fix step 6 | Correct arithmetic (Chicago is at minus 5 hours on that instant). No contradiction. |
| Forecast-mapping steps and volume-intake steps | 9.3 | Derived from the prep text; no contradiction. |
| Role-by-step table | 9.1 | Assembled from the prep and the context file; the "engineering manager sets priorities" part comes from the context file, not this prep file. |
| Zone-less date-time explanation | 5.5 item 8 | From public Java docs; the prep C1 says the same. |
| Package-contents description (not in the response list) | 9.9 step 1 | Unsourced; see R2-07. |
| "Planned before the freeze", "had to be live before the freeze", "waits until January" (not in the response list) | 9.2 | Conflicts with the prep table ("Date to meet: None"); see R2-03. |
| "Had the D1 patch missed the Oct 20 window, the Nov 7 week would have been posted with shifted intervals" (not in the response list) | 9.2 | A fair inference from the chain (next window Oct 27 is after the Oct 24 posting). Label it derived. |
| "A test built with the old default-zone 'today' passed or failed depending on the laptop" (not in the response list) | 9.3 step 6 | Follows from the prep's "failed on any laptop"; keep, label as derived. |
| "Easter-type moving holidays work too" | 9.4 | From the prep's decisions table; fine. |

No addition contradicts a prep number. The only contradiction with the prep is the removal of the Seattle and Oregon 10 hours (R2-01).

## Spot-check result

40 coverage-map rows checked against the DELIV text. All point to text that exists, except:

- "0. Read this first (verdict table)" is marked skipped, but it holds the forecast-method fact and the meaning of "diagnosed" (R2-02, R2-11).
- "B13, B14" is marked covered; B13 (hardest defect) has no explicit statement (R2-10).
- "O8, O9, O10" is marked covered; O10's second item is missing (R2-09).
- "J1 to J5" is marked covered; J1's "two or three open, one at a time" is missing (R2-08).

Everything else checked is present with the facts the prep gives: all six defect causes, fixes and tests; the D1 blast radius; the D5 query bounds and tests; the D6 merge and minute-of-week arithmetic; all arithmetic checks (92/96/100, 668/672/676, 8%, 20% and 2.5%, 36 and 104, plus or minus 3, 85 working days); the deadline chain dates; the coverage and regression definitions and limits; data safety; shipping to other clients; the Q&A on Java time, numbers, testing, team, deadlines and bar-raiser follow-ups.
