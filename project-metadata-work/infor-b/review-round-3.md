# Review round 3 (infor-b, Infor project 2: LFSO defects) - last review round

Reviewed: DELIV/infor/02-lfso-defects-part-1.md (39,512 bytes) and 02-lfso-defects-part-2.md (44,119 bytes) against ROOT/infor/02-lfso-defects.md (all 1,269 lines), ROOT/infor/00-overview.md (context only), DELIV/infor/README.md and 00-context.md (consistency), coverage-map.md, term-map.md, handover-v1.md, review-round-1/2.md and response-round-1/2.md.

Checks run: lint on both part files (0 violations); number_coverage.py (17 of 325 figures listed; all 17 are section references such as "3.5" or "0.2", or review-log text such as "363 days"; no real figure is missing); 42 coverage-map rows checked against the DELIV text; both files read fully for names, identifiers, tags and coaching (grep for brackets, CONFIRM, made-up, first and second person: none); a full walk of the prep file (safe-mode part, sections 0 to 9, all question groups A to R); arithmetic re-checked (92/96/100, 668/672/676, 8%, 20% and 2.5%, 36 and 104, 9,960 and minus 120, 04:30Z is Nov 6 in Chicago, 06:30Z is Nov 7 in both, Oct 13/20/27 are Wednesdays, 845K).

## Counts

| Item | Count |
|---|---|
| Open questions, must | 2 (R3-01, R3-03) |
| Open questions, should | 3 (R3-02, R3-04, R3-05) |
| Open questions, total | 5 |
| Rule violations | 2 (V3-01, V3-02), both stale file names in the sibling files |
| Earlier questions (R2-01 to R2-13) by status | resolved 11, partly 2, not 0 |
| Earlier violations (V2-01, V2-02) | resolved 2 |

Overall: the file is complete against the prep. Every section, flow and question group A to R can be answered from the two parts, and the lint is clean. What is left is the three items the owner asked to reopen (merge dates, threshold quantity, test split), which rule 3.4 lets the writer settle with derived numbers or design detail, and two stale file-name references outside the part files.

## Open questions

| ID | Severity | DELIV file and section | Prep reference | Question | What would resolve it |
|---|---|---|---|---|---|
| R3-01 | must | part-1, 9.2 status table and the paragraph under it | 3.4 table (arrival month and order); 3.4 last paragraph ("in July I worked D3 and D6, in August D5 then D4"); 3.5 (D1: merged about Oct 5, live Oct 20); N11 (median about 6 working days) | The status table says "not recorded" for the merge and live dates of D3, D6, D5 and D4. The prep gives enough to derive a range under rule 3.4: arrival month, the working order, one defect at a time, a median of about 6 working days each, and the D1 lag from merge to production (Oct 5 to Oct 20 is 15 days). The text gives only a loose "one to two weeks after the ticket". The owner asked for these to be reopened. A reader asked "when did each of the six ship?" cannot give a date range for four of them. | Replace "not recorded" in the four rows with a derived range and show the math. Suggested: July is D3 then D6, one at a time, so two defects at about 6 working days each is about 12 working days, so D6 is merged by about the end of July at the latest, and D3 about 6 working days after work began. August is D5 then D4, same math, so D4 is merged by about the end of August at the latest. Production date is merge plus a lag; using D1's lag of 15 days (Oct 5 to Oct 20) and the Wednesday window rule, D3 and D6 are live about mid-August at the latest and D5 and D4 about mid-September at the latest. All six are live by about Nov 15, which is the prep fact. Mark each cell "derived, not a recorded date". |
| R3-02 | should | part-1, 9.2 status table, D2 row | 3.4 (D2 ticket early Oct); 3.5 (D2 live about Oct 27); D1 lag in 3.5 | The D2 row says the merge date is "not recorded". It can be derived with the same lag: live about Oct 27 minus 15 days (the D1 gap from merge to production) is about Oct 12. A check from the other side: a ticket in early Oct (about Oct 1 to 7) plus about 6 working days gives a merge about Oct 8 to 15. The two agree. | Put "about Oct 12 (derived: Oct 27 minus the 15-day lag D1 had; cross-check: early-Oct ticket plus about 6 working days is Oct 8 to 15)" in the merge cell and mark it derived. |
| R3-03 | must | part-2, 9.5 fix paragraph; part-1, 8 (rounding threshold row) | 3.8 fix ("with a 0.3 threshold, a fraction under 0.3 does not add a person"); P16 ("a small fraction doesn't add a person"); 3.8 "You can't schedule 0.4 of a person" | The text says "on which quantity the threshold is applied (each interval or each shift block) is not recorded". The prep example and P16 both read the threshold as a test on one fraction: the fractional part of a need decides whether it adds a person. The prep also says the required-hours and budget figure stays fractional and the rounding happens only when shifts are built. These two facts settle the quantity under rule 3.4. The reader asked P16 gets no worked example. | State it as a design detail that fits the prep: the budget and required-hours figure is the sum of the unrounded needs; when shifts are built, the need of each interval is split into whole people plus a fraction, and the fraction adds one person only if it is at or above the threshold. Worked example with the prep value 0.3: a need of 2.4 gives 3 people (0.4 is not under 0.3); a need of 2.2 gives 2 people (0.2 is under 0.3). Say once that how a fraction exactly equal to the threshold is treated is not recorded. Remove the "which quantity is not recorded" sentence and the matching line in the response file's list. |
| R3-04 | should | part-2, 9.9 step 1 and section 13 "Test split" row; handover and response lists | T11; 3.12; N13 | 9.9 step 1 says "the split of the 140 tests between the two packages ... not recorded", and the response file lists "test split" as not recorded. Section 13 already gives the defect-test split as a derived figure (about 36 and about 104, with the math). The two places read as a contradiction, and the per-package split is derivable. | In 9.9 step 1 point to the derived defect-test split in section 13 and say only what is truly absent (line counts, run dates). Add the per-package split as derived: D1, D2 and D3 touch forecast code and D4, D5 and D6 touch schedule-rule code (the prep's defect-to-step map), so about 18 defect tests in each package (36 / 2; derived, at about 6 per defect). Leave the 104 other tests unsplit and say so. Correct the response and handover lists: the test split is derived, not "not recorded". |
| R3-05 | should | part-1, 9.2 status table (all "not recorded" cells) | 3.5 last row; 3.4 "Date to meet: None" | The cells read "not recorded; no date of its own; live by about Nov 15". That mixes two facts in one cell and reads as a gap even where the prep gives a fact. | After R3-01 and R3-02, use separate columns or cells: "Date to meet" (none, or the recorded one), "Fix merged (derived range)", "Live in production (derived range)". Keep "recorded" or "derived" in the column heading, not in each cell. |

## Rule violations

| File:line | Text | Rule |
|---|---|---|
| DELIV/infor/README.md:36 | "02-lfso-defects.md" in the file table | Section 2: a split file's README lists the parts. The part names are 02-lfso-defects-part-1.md and 02-lfso-defects-part-2.md, and the name in the table does not exist. The integrator must list both parts, with the section ranges (1 to 9.3 and 9.4 to 22). |
| DELIV/infor/00-context.md:109 | "02-lfso-defects.md" in the project table | Same cause; a reader following the link finds no such file. Name both parts. |

Read for names, identifiers, tags, internal terms and coaching: none found in the two part files. No person names, ticket or review IDs, internal URLs, class, package or file names, branch names, or tags. No "I", "you" or "my". Public names (ZonedDateTime, ZoneId, ZoneOffset, Clock, BigDecimal, HALF_UP, HALF_EVEN, valueOf, plusMinutes, withLaterOffsetAtOverlap, getTransition, getValidOffsets, Mockito, JaCoCo, SonarQube, PIT, JIRA, Jenkins, Maven, JUnit, Infor Concierge, Workbrain) are public. The one Infor-internal-looking phrase, "Infor Concierge", is the company's own public support portal and the file's employer is allowed. The place name "Hyderabad" is a location, not an internal name. The phrase "the dashboard project file of this folder" is a cross-reference to the sibling file, not an identifier.

## Earlier questions

| ID | Status | Note |
|---|---|---|
| R2-01 | resolved | Seattle and Oregon 10 hours at 1.5 times are in 5.5, 6, 8, 9.7 and 19; the hard-coded answer is in 9.7 step 4; the Oregon link is in the public references. |
| R2-02 | resolved | Three forecast methods in 5.1 and the glossary; point-of-sale and ERP source in 5.2. |
| R2-03 | partly | The wrong "planned before the freeze" wording is gone and the Oct 20 and Oct 27 facts agree. The derived estimate is only prose and loose. Carried as R3-01, R3-02, R3-05. |
| R2-04 | partly | The self-contradiction is fixed. The quantity the threshold applies to is still open, and the prep supports a worked answer. Carried as R3-03. |
| R2-05 | resolved | Section 22 says not applicable. |
| R2-06 | resolved | One wording for the upgrade origin of D3, D4 and D6 in 2, 9.5, 9.6 and 9.8; the rounding-location claim is removed. |
| R2-07 | resolved | The package contents are reduced to "forecast code and schedule-rule code", marked inferred. |
| R2-08 | resolved | Two or three open, one at a time, the same-week rule and Support told the start date are in 9.1. |
| R2-09 | resolved | The second future test item is in 19 item 1. |
| R2-10 | resolved | The widest reach of D1 and the local scope of D2 to D6 are in the 9.3 blast radius. |
| R2-11 | resolved | "Diagnosed" and "critical" are explained in 2; the coverage-map row is split. |
| R2-12 | resolved | The 06:30Z example is explained in 9.3 step 5; the 04:30Z case is step 6. Both instants check out. |
| R2-13 | resolved | The file is split into two parts of 39.5 KB and 44.1 KB. The README row is stale (V3-01). |
| V2-01 | resolved | The "plain explanation for a store manager" is now a worked fact. |
| V2-02 | resolved | The line is now a role fact in section 14. |

## Items settled as final "not recorded" (no further question)

These cannot be settled from the prep file or by rule 3.4 without inventing a number or a behavior, so the response file may keep them as final.

| Item | Why it stays open |
|---|---|
| Exact merge dates of the six defects | Only a derived range is possible (R3-01, R3-02). |
| Tolerance value for double comparisons | No prep number; a value would be a new number. |
| Line counts of the two packages; the date and build of the July and November coverage runs | The prep says the count is in the JaCoCo report and "I won't guess one". |
| Branch coverage figures | The prep gives only "lower than line coverage". |
| Unit-test run time; exact gate setup | The prep says "seconds" and tags the rest for confirmation. |
| Release dates of the "before" releases | The prep gives only "early and mid 2021". |
| What the screen did for a manager's edit in the spring gap | The prep tags it for confirmation. |
| Whether the real volume interface rejects an offset-less time | The prep says "should reject". |
| How the weekly availability pattern is stored and expanded | Not in the prep. |

## Design details the writer added beyond the prep files (non-Amazon line)

| Addition | Where | Verdict |
|---|---|---|
| Mirrored forward-look bounds for the rest check | part-2, 9.7 step 3 | Labeled as not recorded; consistent with the prep. |
| Worked clock example at 04:30Z | part-1, 9.3 step 6 | Arithmetic correct; no conflict. |
| Forecast-mapping steps and volume-intake steps | part-1, 9.3 | Derived from the prep text; no conflict. |
| Role-by-step table | part-1, 9.1 | Assembled from the prep and the context file; no conflict. |
| Zone-less date-time explanation | part-1, 5.5 item 8 | Public Java docs; same as the prep. |
| Derived estimate of merge timing (ticket month plus about 6 working days) | part-1, 9.2 | Math shown; too loose, see R3-01. |
| "Had the D1 patch missed the Oct 20 window, the Nov 7 week would have been posted with shifted intervals" | part-1, 9.2 | A correct inference: the next window, Oct 27, is after the Oct 24 posting. Labeled derived. |
| Package split "inferred from the areas the defects touched" | part-2, 9.9 | Labeled; consistent with the prep's defect-to-step map. |
| Regression forecast method: "no more detail in the source" | part-1, 5.1 | Correct; the prep gives none. |
| Fall-week blocks and 9 paid hours | part-1, 9.3 | From the prep (P27, P28, R7). |

No addition contradicts a prep number or statement. The only conflicts are the stale file names in the two sibling files.

## Final walk of the prep file

Checked: safe-mode section (facts behind every answer are in sections 1, 2, 9 and 17; the answers themselves are skipped as coaching); section 0 (bullet check, nine design facts, all in 5.5 and 13); sections 1 and 2 (summary, Situation, Task, Action, Result, Lessons); 3.1 to 3.15; question groups A to R (all rows of the coverage map checked, spot-checked 42, with the text found for each); section 5 (components, decision table, known gaps); section 6 (every metric and every derived number has its math in the text); the "do not claim" list (coaching, skipped; the facts in it, such as no money measured and the 40% as a team number, are in 12 and 17); sections 7 to 9 (review log and confirm list skipped as ownership or coaching; sources are in the public references). No prep point lacks an answer in the metadata, apart from the items in the table above.
