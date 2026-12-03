# Response round 3: line rheem-b

D2 = rheem/02-e2e-test-framework.md, D3 = rheem/03-regression-pipelines.md. Lint: 0 violations. grep for 'not recorded|design detail' over D2 and D3 prints nothing.

Design details added this round (rule 3.4, all derived from prep numbers with the math in the text): lower bounds for phones (2) and benches (4); the job-count table by team and lane (12); the 70% scope (benches that firmware jobs lock); the attended-time split example (5+5+4+4); the 120 / 80 split of simulator and app results; the 2-hour timeout margin.

Not recorded in any source (kept out of the DELIV text): the exact number of rows the QA lead spot-checked; the exact number of firmware releases on the new pipeline; the December state of the cloud gate (both outcomes given in section 22).

| ID | What changed | Where | Status |
|---|---|---|---|
| R3-01 | Removed every 'not recorded', 'working design', 'working rule', 'illustration' and '(derived; ...)' label; facts stated plainly; assumption kept in words | D2 5.4, 6.1, 8, 9.1, 9.6, 9.7, 9.8, 12, 16, 17, 22 | resolved |
| R3-02 | Same label removal; 18-minute split reworded; release date stated as a Q4 2024 release candidate; flash tool named as the board vendor's command-line programmer | D3 3.3, 5.6, 5.7, 6, 8, 9.3, 9.6, 9.7, 12, 16, 17, 18, 20, 22 | resolved |
| R3-03 | Date columns filled from prep periods: September, September to November, autumn 2024; October, October (before pools), October to December. Intro lines deleted | D2 16, D3 16 | resolved |
| R3-04 | One table-in-words count: firmware 2, cloud 5, app 3, plus sandbox and quarantine jobs = 12; 1 - 12/45 = 73% kept; 3 x 3 rule removed | D3 5.6, 17, 18 | resolved |
| R3-05 | Derived lower bounds: at least 2 phones (80 x 5 = 400 min, 400/300 = 1.3, one per OS); at least 4 benches (2 + 1 + 1). All 'not recorded' count sentences removed | D2 5.4, 12, 17; D3 5.4, 8, 12 | resolved |
| R3-06 | Picked one reading: the 70% averages the benches firmware jobs lock; nightly job locks 2 benches (180 x 5 / 2 = 7.5 h); 42%, 48%, 22% kept on that scope | D3 12 | resolved |
| R3-07 | Cloud result stated as report first with a gate planned; section 22 row gives both outcomes neutrally; 'not recorded' removed | D3 5.6, 9.6, 18, 22 | resolved |
| R3-08 | Bounds with math: reset wait above 4.8 min; weekly set at most 140 / 330 cases; spot-check as a sample of about 2,400; inner timeout 2 h above the 10 h lane (20%) | D2 9.1, 9.7, 12; D3 8 | resolved |
| R3-09 | Reset time stated as 'up to about 4.8 / 1.8 minutes'; rest is checks and teardown | D2 9.1 | resolved |
| R3-10 | Smoke size now 'about 22 cases at most', upper bound | D2 12 | resolved |
| R3-11 | Overhead scoping: 25% applied to all 16.8 h gives 12.6 h (52%); applied to nightly plus release lane gives about 8.6 h (36%); hand-started runs a separate range | D3 12 | resolved |
| R3-12 | Before figure written as 24 / 3 = 8 hours, same as an office day, from booked hours | D3 2.1, 12, 17 | resolved |
| R3-13 | 18-minute example replaced by attended parts (start 5, watch 5, logs 4, restart 4); flashing and booking in the separate 0.5 day | D3 17 | resolved |
| R3-14 | 200 split into about 120 simulator results (240 min) and about 80 app results (400 min, at least 2 phones); lower bound | D2 9.8 | resolved |
| R3-15 | Third source stated: 495 is the whole sum; attended bench time freed is a separate saving | D2 17 | resolved |
| R3-16 | Added port 1884 for MQTT over TLS | D2 7.1 | resolved |
| R3-17 | Deleted the 'file layout is not recorded' sentence | D2 6.1 | resolved |
| V3-01 | Reworded to the 2 days of manual checks that the deploy hold replaces; one figure | D3 9.6 | resolved |
| V3-02 | Reworded to 'Another description of the deploy hold gives the same about 2 days' | D3 22 | resolved |
| V3-03 | Reworded to a large job the QA team could not decide alone | D3 18 | resolved |
| V3-04 | Reworded to 'The 1.5 days is an estimate; the 3 hours is a timing.' | D2 21 | resolved |
| V3-05 | Deleted the source-note sentence | D2 17 | resolved |
| V3-06 | Renamed paragraphs 'Scope of the figures', 'What drove the 70%', 'What drove the 4 to 1.5 days' | D2 17, D3 17 | resolved |
| V3-07 | Deleted both authoring-note sentences | D2 1, D3 1 | resolved |
| V3-08 | Bug class written as 'A typical cross-layer bug is ...' without disclaimer | D2 16 | resolved |
| V3-09 | Section 22 rows for the cloud result reworded neutrally with both outcomes | D3 22 | resolved |
| R2-01 | Earlier item; open parts were addressed under R3-01 to R3-17 (see those rows) | D2, D3 | resolved |
| R2-02 | Earlier item; open parts were addressed under R3-01 to R3-17 (see those rows) | D2, D3 | resolved |
| R2-03 | Earlier item; open parts were addressed under R3-01 to R3-17 (see those rows) | D2, D3 | resolved |
| R2-04 | Earlier item; open parts were addressed under R3-01 to R3-17 (see those rows) | D2, D3 | resolved |
| R2-05 | Earlier item; open parts were addressed under R3-01 to R3-17 (see those rows) | D2, D3 | resolved |
| R2-06 | Earlier item; open parts were addressed under R3-01 to R3-17 (see those rows) | D2, D3 | resolved |
| R2-07 | Earlier item; open parts were addressed under R3-01 to R3-17 (see those rows) | D2, D3 | resolved |
| R2-08 | Earlier item; open parts were addressed under R3-01 to R3-17 (see those rows) | D2, D3 | resolved |
| R2-09 | Earlier item; open parts were addressed under R3-01 to R3-17 (see those rows) | D2, D3 | resolved |
| R2-10 | Earlier item; open parts were addressed under R3-01 to R3-17 (see those rows) | D2, D3 | resolved |
| R2-11 | Earlier item; open parts were addressed under R3-01 to R3-17 (see those rows) | D2, D3 | resolved |
| R2-12 | Earlier item; open parts were addressed under R3-01 to R3-17 (see those rows) | D2, D3 | resolved |
| R2-13 | Earlier item; open parts were addressed under R3-01 to R3-17 (see those rows) | D2, D3 | resolved |
| R2-14 | Earlier item; open parts were addressed under R3-01 to R3-17 (see those rows) | D2, D3 | resolved |
| R2-15 | Earlier item; open parts were addressed under R3-01 to R3-17 (see those rows) | D2, D3 | resolved |
| R2-16 | Earlier item; open parts were addressed under R3-01 to R3-17 (see those rows) | D2, D3 | resolved |
| R2-17 | Earlier item; open parts were addressed under R3-01 to R3-17 (see those rows) | D2, D3 | resolved |
| R2-18 | Earlier item; open parts were addressed under R3-01 to R3-17 (see those rows) | D2, D3 | resolved |
| R2-19 | Earlier item; open parts were addressed under R3-01 to R3-17 (see those rows) | D2, D3 | resolved |
| R2-20 | Earlier item; open parts were addressed under R3-01 to R3-17 (see those rows) | D2, D3 | resolved |
| R2-21 | Earlier item; open parts were addressed under R3-01 to R3-17 (see those rows) | D2, D3 | resolved |
| R2-22 | Earlier item; open parts were addressed under R3-01 to R3-17 (see those rows) | D2, D3 | resolved |
| R2-23 | Earlier item; open parts were addressed under R3-01 to R3-17 (see those rows) | D2, D3 | resolved |
| R2-24 | Earlier item; open parts were addressed under R3-01 to R3-17 (see those rows) | D2, D3 | resolved |
| R2-25 | Earlier item; open parts were addressed under R3-01 to R3-17 (see those rows) | D2, D3 | resolved |
| R2-26 | Earlier item; open parts were addressed under R3-01 to R3-17 (see those rows) | D2, D3 | resolved |
| Round-2 violations | Remaining items fixed under V3-01 to V3-09; none in files owned by rheem-a | D2, D3 | resolved |
