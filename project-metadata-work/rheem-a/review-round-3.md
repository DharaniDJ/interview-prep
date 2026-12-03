# Review round 3: rheem-a (Rheem context and project 1)

Reviewed in full: README.md, 00-context.md, 01-jenkins-jama-sync-service.md, glossary.md in DELIV/rheem. Prep read: top-level 00-overview and 01 (SAFE MODE layer skimmed, sections 0 to 8, all question groups A to Q), and the full-model copies by diff (93 changed lines, all in the SAFE MODE block, speech headings, [CONFIRM] tags and review logs). Also read: RULES.md, review-round-1/2.md, response-round-1/2.md, handover-v1.md, term-map.md, coverage-map.md (35 rows spot-checked), and rheem-b's review-round-3.md. Files 02 and 03 (rheem-b, being fixed now) were read only for consistency with 00-context.md and README.md.

## Counts

| Item | Count |
|---|---|
| Open questions, must | 4 (R3-01 to R3-04) |
| Open questions, should | 8 (R3-05 to R3-12) |
| Open questions, total | 12 |
| Rule violations | 12 (V3-01 to V3-12) |
| Earlier questions R2-01 to R2-20 | 19 resolved, 1 partly (R2-10), 0 not |
| Earlier violations V2-01 to V2-07 | 6 resolved, 1 partly (V2-04) |
| Items carried from rheem-b review-round-3.md | 0 violations in files this line owns. 1 consistency question (R3-02). 1 dependency (R3-12) |

Checks run:
- Lint over the four files: 0 violations.
- number_coverage.py (four prep files, four DELIV files): 11 of 596 figures missing. They are section numbers (0.2, 0.3, 3.1, 3.7, 5.5 minutes), a bullet length (195 characters) and a speech length (760 words). No project fact is missing.
- Coverage walk: all sections of both prep files and all question groups A to Q were walked against the text (each question has a place). 35 coverage-map rows spot-checked against the text; all hold.
- Arithmetic from prep numbers, re-done and correct: 1.5 + 5 + 1.9 = 8.4 (about 8.5) and 1.5 + 0.1 + 1.9 = 3.5 (about 3.4); (8.5 - 3.4) / 8.5 = 60%; 250 x 1.2 = 300 min = 5 h, + 1 = 6 h; 20 x 2 min = 40 min, so 0.9 h (54 min) leaves 14 min for unmapped fixes and the summary; 0.9 / 6 = 0.15; 45 x 6 x 24 = 6,480; 30 x 6 x 24 = 4,320; 6 x 24 = 144 (about 150); 10 + 1.5 + 1.9 = 13.4; 45 / 5 = 9 s; 520 / 5 = 104 s; 520 / 1 = 520 s = 8.7 min; 520 / 10 = 52 s; 420 / 50 = 8.4, so 9 pages; 420 + 9 + 1 + 5 = 435; 520 - 435 = 85, and 85 / 420 = 20%; 435 / 5 = 87 s; 1.5 + 0.1 + 1.3 + 1.45 + 0.1 = 4.45; 1.5 + 0.1 + 1.3 + 1.7 + 0.1 = 4.7; 15 x 35 = 525; 525 x 90 = 47,250; 15 x 90 = 1,350; 15 x 7 = 105; 15 x 14 = 210; 250 x 3 = 750; 15 / 3 x 14 = 70; 80 / 5 = 16 s; 45 - 35 - 1 - 2 = 7; 40 + 120 + 50 = 210 and 140 + 200 + 80 = 420; 175 + 35 = 210; 2.5% x 2,400 = 60 and 0.75% x 2,400 = 18; 2.5% x 120 = 3 and 0.75% x 120 = 0.9; 12 h to 3 h = -75%; 0.5 + 2.5 + 1 = 4; 40 + 35 + 25 = 100 (time share). All hold. One derivation has a weak input (R3-03).
- Names, identifiers, URLs: none found in README, 00-context or 01 (grep for team nicknames, test-key prefixes, library and service names, file names, "Teams", URLs). URLs sit only in glossary.md. No "I" or "you".
- README.md names every file in the folder by its real name: README.md, 00-context.md, 01-jenkins-jama-sync-service.md, 02-e2e-test-framework.md, 03-regression-pipelines.md, glossary.md (all six exist). Resolved.
- 00-context.md against 02 and 03 (as they stand now): agrees on the false-alarm figures (2.5 to 0.75 per 100, 20 nights, about 120 cases), 1.5 days to 3 h, 175 of 210 cases by QA, 5 QA engineers, about 45 jobs to about 12, 4 to 1.5 days, 210 to 420 cases, the cloud team building the simulated heater, September and October for the framework, and October to December for the pipelines. One disagreement: R3-02.

## Open questions

| ID | Severity | DELIV file and section | Prep reference | Question | What would resolve it |
|---|---|---|---|---|---|
| R3-01 | must | 01 s22 (heading and the whole "Not recorded in any source" table) | RULES 5 (item 22), owner request, 3.4 | The owner's rule for this round: section 22 lists only figures where two sources differ, never a list of missing facts. The heading still reads "and what is not recorded" and the second table lists 12 groups of missing facts (versions and hosting, secret store, Jama limits, intervals, quality, share of failures, process, operations, people, cost, bug story, comments in a big build). Which of them can rule 3.4 settle, and which can be left out of the text? | Delete the table and the words "and what is not recorded" from the heading. Settle or drop each row: **Versions and hosting**: already stated as public constraints in s5 (Spring Boot 3 needs Java 17 or later; vendor-hosted or self-hosted Jama use the same flow); drop the row. **Secret store**: s8 already says env file on the VM; drop. **Jama limits**: s7.2 item 8 says the limit is set by the instance; drop; the choice of 5 calls a second, 4 threads, 15 min and 90 days is already derived in s8 and s18. **Intervals**: the reconcile hour is "after the overnight runs and before morning triage" (s8, s9.4); the readiness limit lies between 80 s and 15 min (s8); the number of tries in one call is bounded in words (s10); drop the row. **Quality** (line coverage, number of tests, sandbox size): leave out, or derive a lower bound from what s13 lists (nine named negative cases plus the unit areas). **Share of failures**: derive, 20 failed runs a week of about 250 results is 8%, so failures take about 20 x 2 min = 40 min of the 6 h after the service and a small part before; drop the row. **Process** (sign-off, tools checked, import checked): leave out; s18 already gives the reasons against a ready-made tool and against a weekly import. **Operations** (still running, channel members, alert thresholds): leave out; s15 already says no numeric threshold for the 429 counter. **People**: three release teams and about 5 QA are stated; drop. **Cost**: drop. **Bug story**: leave out. **Comments in a big build**: about 85, derived in s12; drop. Keep s22 as the differences table only (add the rows R3-03 and R3-05 if the figures differ). Also remove the matching words "Not measured as a percentage" (s3 table, Availability row), "No dollar figure was computed" (s12 table, Cost row) and "None stated" (s18, Why Spring Boot row) |
| R3-02 | must | 00-context s7 (last sentence) against 02 (technology table, row "Language") | 02 (rheem-b) language row; 00-overview tech list | 00-context says "The language of the framework (Java or Python) is not confirmed in the sources". 02 now states Java with JUnit 5 and gives reasons (the team's services were Java, the Appium Java client is mature, QA knew some Java). The two files disagree, and the sentence is a source note | State the language as in 02 (Java with JUnit 5) and delete the "not confirmed" sentence. Re-check this line against 02 and 03 again after rheem-b's fix round 3 ends (R3-12 lists the figures to re-check) |
| R3-03 | must | 01 s8 (readiness row and derivation), s9.3 step 5, s10 (retry table), s12 (call split), s17 | 01 Q9, 3.7 table, "Where the ~1.9 min goes" | Prep Q9 says the worker checks "every few seconds, with a time limit". The text says about every 16 seconds, derived as 80 s / about 5 checks. 16 seconds is not "a few seconds". Also the call count has a gap: each check "lists the cycle's runs", and a list is paged at 50. For a big build (about 420 runs, 9 pages) one check by list would take 9 calls, so 5 checks would take 45 calls, but the big-build split counts "about 5 readiness checks" as 5 calls (420 + 9 + 1 + 5 = 435). Which is it: a short check call that reads only a total count, or a full list? And is the "few seconds" spacing compatible with the median budget of about 7 spare calls? | Say what one check is (for example one list call with page size 1 that returns the total count, so a check is 1 call for any size), and say the interval that fits the budget: 5 checks in about 80 s is one check every 16 s; "a few seconds" gives 16 or more checks, which does not fit about 7 spare calls. Put prep's "every few seconds" and the derived 16 s as a row in s22 (a difference between two figures), or choose one reading and redo the median split (35 + 1 + 2 + checks + comments = 45) and the big-build split with the check count shown |
| R3-04 | must | 01 s3 (Who asked for it), s9.5 heading, s14 (rollout order), s20; 00-context s8, N2, N6 | 01 3.7 rollout, K1, K3, M2, I3; 00-overview section on timeline | The July to August timeline has four conflicting readings. (a) s3 derives "the pilot was ready at the end of July (June start + 8 weeks)", but s20 puts the pilot and its two-week hand comparison of every cycle in July, and cloud and app joining version 1 in late July, with the 2-week version 1 latency window "late July to early August". A pilot ready at the end of July cannot also have finished a 2-week hand comparison in July. (b) s9.5 heading says the freestyle jobs polled "until the fall"; its body, s14 and s20 say until October to December, and s14 says polling went off in December. (c) 4,320 calls a day is given for mid-August to December while the same text says jobs left polling from October as they moved; the figure holds only while all 30 were still polled. (d) 00-context s8 says weeks 5 to 8 (July) held version 1 and the pilot; s3 says the pilot "ran in weeks 5 to 8 and was ready at the end of July". Which dates are right? | Give one ordered date list used everywhere: June weeks 1 to 4 onboarding; July weeks 5 to 8 version 1 and the firmware pilot (the two-week hand comparison inside July, ready at the end of July); late July cloud and app join version 1; late July to early August the version 1 latency window; mid-August version 2. Change the heading of s9.5 to "from mid-August until the jobs moved, October to December". Say 4,320 calls a day is the figure while all 30 freestyle jobs were still polled (mid-August to the first moves in October), then fell as jobs moved. Move the one disagreement (end of July against "within July") to s22 only if two sources differ |
| R3-05 | should | 01 s6.5, s12 (big build time), s17 | 01 G1, 3.7 | The big-build time derivation assumes Jama builds about 420 runs in the same 80 s as about 35 runs ("if it takes as long as for a median plan"). The 80 s is the median wait for a plan of about 35 cases. Run generation in Jama can grow with the number of runs, so 4.45 to 4.7 minutes rests on an untested assumption, and the prep's "about 5 min" is the only direct figure | Say the big build's run-building time is taken as the figure that makes the prep total (about 5 min) fit: 5 min - (1.5 + 0.1 + 0.1 + 1.7) = about 1.6 min, so run building for 420 runs is about 1.3 to 1.6 min, which is the same order as 80 s. Show that math and drop the "if" wording |
| R3-06 | should | 01 s2 (before and after table), s9.4, s8 (mapping rows) | 01 3.5, B11b, P9 | "Nightly runs go to a Nightly plan for each product" and "release-candidate runs go to that release's plan" appear in s2, s8 and s9. But s9.1 and s8 say the event carries no version for a nightly build. What does a manager see for a release-candidate nightly (a nightly run of a release branch)? Is there such a build, and which plan does it use? | Add one sentence: a nightly job has no release version, so it goes to the product's Nightly plan; a release-candidate build has a version, so it goes to the release plan. If a nightly of a release branch exists, say which rule applies |
| R3-07 | should | 01 s9.3 step 7 and 10 (unmapped list), s16 | 01 B9, E3, P10 | Unmapped tests (no key, or a key not in the plan) are covered. The opposite gap is not: what happens to a Jama run in the cycle that has no JUnit result in the build (a case in the included groups that did not run)? Does QA see it, or only the unmapped tests? | Add one sentence in s9.3 step 7 or s9.9: runs in the cycle with no matching result stay NOT_RUN; the summary lists only the unmapped tests, and the counts show the gap (runs in cycle against runs updated) |
| R3-08 | should | 01 s7.2 item 8, s8 (Throttle row), glossary Public references | 01 C6 | The text cites Jama's throttle article but gives no figure; the article's text was not readable from the support page. A public figure may exist | Try to read the article (the support page of the REST API section) once more. If a figure is public, add it and compare 5 calls a second with it in words. If not, the current wording is enough: delete "(see the public references)" doubt from s7.2 item 8 only if the text stays neutral |
| R3-09 | should | 00-context s9 (N10 "who wrote them"), s4 (QA row), s6 (last sentence) | 00-overview N10 | N10 and the QA row say how many cases QA wrote and how many "the framework engineers" wrote ("about 175 by QA, about 35 by the framework engineers"). This is a team-level split behind the 525-hour math in 02, so it stays, but the column title "and who wrote them" and the sentence "About 35 of the about 210 new test cases were written by the framework engineers" read as authorship | Rename the metric "New automated cases by December" and keep the split as two team-level numbers, stated as "QA wrote about 175 (one day a week each, October to December); the first about 35 were written while the step library was built". No change to the numbers |
| R3-10 | should | README (bullets), 00-context s11 | 00-overview 0.2, 0.3 | README lists three groups of bullets (original, reworded two-line, longer model bullets) and a "wording without numbers" line. The owner asked for "the bullet(s) the prep doc explains, word for word"; the longer model bullets and the no-numbers line are not resume bullets but prep speech material | Keep the original three bullets and the reworded two-line bullets (both are resume text in the overview). Drop the "longer model bullets" and "wording without numbers" paragraphs, or move their facts into 00-context s11 as plain differences |
| R3-11 | should | 01 s2, s17 ("Adoption" row), 00-context N1 | 00-overview N1; 01 N5 | The "after" figure 0.9 h is described as "link bugs to about 20 failed runs, fix a few unmapped tests, read the summary". The text never says how the 20 failed runs a week relate to about 15 synced builds a day and about 380 results a night. 20 failed runs against hundreds of weekly results is a failure rate of well under 1%, but the false-alarm rate in project 2 is 0.75 per 100 results. Which failed runs does QA link: only release-candidate failures? | State the scope: QA links bugs only on release-candidate cycles (the cycles release reviews read) or on all cycles, and say the 20 is a count of runs per week in that scope. If it is only release candidates, 20 of about 250 is 8% |
| R3-12 | should | 00-context s9 (N13, N15, N16), s12 | rheem-b review-round-3 R3-04, R3-06, R3-12 | rheem-b's round 3 asks 03's writer to change the job count rule (R3-04), the scope of the 70% bench time (R3-06) and the "before" 8 of 24 hours (R3-12). 00-context N15 (about 12 jobs), N16 (about a third to about 70%) and s5 repeat these figures | After rheem-b's fix round 3, check that N15 and N16 and the 12-job statement still match 03. N16 should state the same scope of the average as 03 |

## Rule violations

| DELIV file:line | Text | Rule |
|---|---|---|
| V3-01 01:728 | "## 22. Where sources give different figures and what is not recorded" and the "Not recorded in any source (one list for the whole project file)" table, lines 744 to 756 | 3.7 and the owner's rule for section 22 (R3-01) |
| V3-02 01:55 | "Not measured as a percentage" | 3.7 (a label about what is missing) |
| V3-03 01:546 | "No dollar figure was computed" | 3.7 |
| V3-04 01:681 | "None stated" (Why Spring Boot, trade-off cell) | 3.7 |
| V3-05 01:674 | "Derived from those times; the plan gives no other reason" | 3.7 (source note; "the plan" names a prep file) |
| V3-06 01:315, 548 | "The other values follow from the prep numbers" and "(derived from the prep figures)" | 3.7 and 4 (names the prep files). Say "follow from the figures in section 17" and "(derived from the median and big-build figures)" |
| V3-07 01:548, 550, 552, 644 and 626 | "(derived ...)", "Storage (derived)", "Sample sizes (derived)" and the "Derived" cell in the s17 table | 3.7 (label). Keep the math, drop the label word |
| V3-08 00-context:7 | "(One later profile page lists the title as 'Systems Software Engineer'; see section 11.)" | 3.7 (source note in the facts list; s11 already has the row) |
| V3-09 00-context:24, 37 | "These facts describe EcoNet as an outside client sees it. If the 2024 internals differed, the internals win." and "...they come from outside observation, not from the team's own systems." | 3.7 (source notes). Say "The facts below come from the public client library of EcoNet" once, in the table intro, and drop the rest |
| V3-10 00-context:89, 161, 162; 01 s22 row "Suggested resume bullet"; README:23, 37 | "not confirmed in the sources"; "the title question was left open"; "appears as a label before bullet 1; it is not used as a team name here"; "the 60-second speech in the full-model files"; "(the numbers model)" | 3.7 (source notes; names prep structure). Use "an alternative bullet and speech" and plain statements |
| V3-11 00-context:104, 153; glossary:61; README:3 | "The numbers model", "The figures are one consistent model", "Every number is part of one consistent set (the numbers model)", glossary term "Numbers model" | 3.7 (authoring note about how the file was built; a reader needs the numbers, not the note). Rename section 9 "Shared numbers" and drop the glossary row |
| V3-12 01:48, 520 | "(the first column is the target; the last says whether it was measured)" is wrong (the table's columns are Requirement, Value, Result), and the last line of s10 "Read the build result: the service never makes..." is a stray fragment | 3.8 (plain, correct text). Fix the column note; delete "Read the build result:" |

Not violations, checked: no names, aliases, logins; no class, file, branch or resource names; no code review or ticket IDs; no coaching or interview-room text in README, 00-context or 01; lessons learned are project lessons, not advice on what to say.

## Earlier questions

| ID | Status | Note |
|---|---|---|
| R2-01 | resolved | Six ordered steps in s8 and the version 1 rule. See R3-06 for the nightly of a release branch |
| R2-02 | resolved | Results against runs kept apart (500 results, at most 420 runs, 435 calls before comments, 520 with 85 comments). Time input: R3-05 |
| R2-03 | resolved | "No tests" has no cycle; flagged is defined |
| R2-04 | resolved | The cloud team built the simulated heater, in 00-context s4 and s12 |
| R2-05 | resolved | Cycle lookup by name before create |
| R2-06 | resolved | Rebuild coverage and 90-day backup stated |
| R2-07 | resolved | Reconcile call per events job, fits the 12 nightly checks |
| R2-08 | resolved | Codes and order of checks in 9.2 |
| R2-09 | resolved | Named Creator licence and throttle article in glossary; limit figure open: R3-08 |
| R2-10 | partly | Interval derived as 16 s; conflicts with "every few seconds": R3-03 |
| R2-11 | resolved | Bounding rule in words |
| R2-12 | resolved | Stuck-queue condition and sweeper tick |
| R2-13 | resolved | Secrets as environment variables from a file on the VM |
| R2-14 | resolved | Public constraints in s5 |
| R2-15 | resolved | Math shown; dates need to agree across the file: R3-04 |
| R2-16 | resolved | Three release teams, about 5 QA |
| R2-17 | resolved | Reasons for 5 calls a second and 4 threads with the math |
| R2-18 | resolved | Polling version told as fact in README, 00-context, 01 |
| R2-19 | resolved | 70 cycles compared, 210 / 3 = 70 (the writer's reading is right; the round-2 figure of 105 did not follow) |
| R2-20 | resolved | Bulk set and trained owner added |
| V2-01 to V2-03, V2-05 to V2-07 | resolved | Text checked |
| V2-04 | partly | Inline "not recorded" is gone from the body, but the labels in V3-02 to V3-04 and the s22 table (V3-01) remain |
| Earlier R1 items | resolved | R1-04, R1-05, R1-07, R1-13, R1-14, R1-20 to R1-23 and R1-27 were settled in round 2 as the response says; the text agrees |

## Reopened "not recorded" items under rule 3.4

All items below were listed in 01 s22 or in handover and response files. None may stay in the DELIV text as a "not recorded" label. Every one can be settled or dropped.

| Item | Settle how |
|---|---|
| Exact Spring Boot and Java versions, hosting of Jama | Public constraints already in s5 (Spring Boot 3 needs Java 17 or later; either Jama hosting works the same). Drop the row |
| Vault product | The secret reaches the service as an environment variable from a file on the VM (s8). Drop |
| Jama's exact rate limit | The limit is set by the Jama instance; the text uses 5 calls a second with the math (R3-08 for a public figure) |
| Reconcile hour | After the overnight bench runs (about 10 h) and before morning triage. Stated in s8 and s9.4. Drop the row |
| Readiness limit value | Between the 80 s median wait and the 15-minute lease. Stated. Drop the row |
| Number of tries in one call | Bounded in words in s10. Drop |
| Line coverage, test count, sandbox size | Leave out of the text (no prep figure) |
| Share of failures in the 1.2 min | Derive from the "after" work: 20 failed runs a week x 2 min = 40 min; failures take longer than passes (s2); no new number |
| Size of the "after" study | Same people as the before study (about 5 QA), 3 weeks (s17 sample sizes). Drop |
| Sign-off, compliance, release approver, tools checked, import check | Leave out; the reasons against a ready-made tool and a weekly import are in s18 |
| Whether the service still runs, chat members, thresholds | Leave out; s15 gives the alert conditions that follow from the 15-minute goal |
| Engineering group size, cost | Leave out |
| Missed-build bug detail | Leave out; the cause and the fix are in s16 |

## Design details the writer added beyond the prep files (non-Amazon line)

Each fits the prep numbers and the public behavior of Jenkins, Jama, Spring Boot and Docker. None contradicts a prep file, except the one in row 5.

| # | Detail | Where | Fits the prep? |
|---|---|---|---|
| 1 | Reply table: 202 saved, 202 duplicate, 401 bad or missing signature, 401 stale event, 400 bad body, 202 unmapped job; check order signature, parse, time window, mapping | 01 s7.1, s9.2 | Fits (prep gives 401 for a bad signature and "rejected" for old events) |
| 2 | Six-step plan choice, group ids in config, version 1 name-based rule | 01 s8 | Fits |
| 3 | Cycle lookup by name before create; "no tests" creates no cycle; "flagged" status | 01 s9.3, s6.2, s7.4 | Fits (prep Q4, F2) |
| 4 | Reconcile call per events job with test totals | 01 s9.4 | Fits the 12 nightly checks in the 30 calls a day |
| 5 | Readiness check about every 16 s with a limit between 80 s and 15 min | 01 s8, s9.3 | Conflicts with prep Q9 "every few seconds": R3-03 |
| 6 | Sweeper every 5 s; stuck-queue alert condition | 01 s8, s15 | Fits |
| 7 | Secrets as environment variables from a file on the VM; 90-day backup | 01 s8, s10 | Fits |
| 8 | Poller state and the fixed poller (highest stored build number) | 01 s9.5 | Fits prep M2 and P2 |
| 9 | Flows G to J (replay, new job or plan, QA after a sync, manager reading a cycle) | 01 s9.7 to s9.10 | Fits |
| 10 | Image tag with the pipeline build number; rollback by the earlier image | 01 s14 | Fits |
| 11 | Derived figures (4.45 and 4.7 min, 435 calls, 85 comments, 47,250 rows, 210 builds, 750 results, 70 cycles, 4,320 calls) | 01 s12, s17 | Fit the prep numbers; the 80 s assumption in R3-05 |
| 12 | Public constraints: Named Creator licence, vendor-hosted or self-hosted Jama, Java 17 | 01 s5, s7.2 | Fits |

## Final read for leftover names, identifiers, tags, authorship and coaching

| Check | Result |
|---|---|
| Person names, aliases, emails | None |
| Class, file, library, service and key-prefix names | None. Test keys are described as "a product prefix, TC and a number" |
| Tags ([CONFIRM], [GUESS], [inferred], "Verified in code", "(made up)") | None |
| Authorship and contribution share | Team-level split of new cases (R3-09). No individual share |
| Coaching, interview-room text, "do not claim" lists | None remain in 01. README and 00-context have prep-structure words (V3-10, V3-11) |
| URLs | Only in glossary.md Public references |
| Internal or Amazon terms | None (non-Amazon line) |
| Source and gap notes in the text | s22 table and eight short labels (V3-01 to V3-12) |

## Verdict for the final fix round

The facts and the arithmetic are sound, and the file covers every prep section and question. Fix round 3 needs: delete the not-recorded table and its labels (R3-01 with V3-01 to V3-04), align the language statement with file 02 (R3-02), settle the readiness interval against prep Q9 and the call count per check (R3-03), and make the July to December dates agree (R3-04). Then clean the remaining wording (V3-05 to V3-12) and answer R3-05 to R3-12. Re-check 00-context against 02 and 03 once rheem-b's final files are stamped.
