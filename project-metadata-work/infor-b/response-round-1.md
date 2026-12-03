# Response round 1 (infor-b)

File: DELIV/infor/02-lfso-defects.md. Lint: 0 violations. Statuses: resolved, not recorded in any source, disagree.

| ID | What changed | Where | Status |
|---|---|---|---|
| R1-01 | Added why a zone-less date-time is wrong (no day length, adding hours moves the clock face) and when to use a zoned date-time or an instant; added LocalDateTime to the glossary | 5.5 item 8; Glossary | resolved |
| R1-02 | Added what the old default-zone "today" did in a test and a worked example (instant 04:30Z on Nov 7 is Nov 6 in Chicago) | 9.3 Fix step 6 | resolved (example derived from the prep's clock example) |
| R1-03 | Added numbered forecast-mapping steps (input, history lookup step that decides the mapping, 100 and 92 rows) | 9.3 | resolved |
| R1-04 | Added role-free status table for D1 to D6 (ticket month, merged, live) and the basis of "all six live by Nov 15" | 9.2 | not recorded in any source: D3 to D6 merge and live dates and D2 merge date are not recorded in any source; the Nov 15 claim is the planned chain |
| R1-05 | Added the 2021 origin for D3 (new requirement totals) and D4 (new business-day path); D6 already had it | 9.5, 9.6, 9.8 | resolved; which of D3, D4, D6 came with the upgrade stays unconfirmed in the prep |
| R1-06 | Rewrote metric rows: meaning, unit, method, period; median means assignment to merged fix; removed "model" wording; 85-day comparison moved to Meaning | 17 | resolved |
| R1-07 | Added forward query bounds and a worked example (mirror of the backward rule) | 9.7 fix step 3 | not recorded in any source: exact forward bounds; added as the mirror (design detail) |
| R1-08 | Removed "10 hours" for Seattle and Oregon everywhere; kept the 1.5 times premium | 5.5, 6, 8, 9.7 | resolved |
| R1-09 | Added how a week is read from availability and the end-of-week crossing in both directions | 9.8 fix step 4 | not recorded in any source: how the weekly pattern is stored and expanded is not recorded in any source |
| R1-10 | Stated where the threshold applies (shift-building step, on each interval's fraction) and that the tolerance value is not recorded | 9.5 | not recorded in any source: tolerance value, per-interval versus per-block |
| R1-11 | Turned the D4 cause into numbered steps with inputs and outputs (8 on the start day; 2 and 6 split; weekly effect) | 9.6 | resolved |
| R1-12 | Added what each package holds; said the test split, run dates and line counts are not recorded | 9.9 step 1 | not recorded in any source: split, dates, line counts |
| R1-13 | Test run time and gate setup now say they are not recorded | 9.9 step 8, 12, 13 | not recorded in any source |
| R1-14 | Added role, input, output table for the delivery chain | 9.1 | resolved |
| R1-15 | Added how D2 was found (trace of past days used) and how the gap and overlap rules were learned (docs, small tests) | 9.4; 21 lesson 2 | resolved |
| R1-16 | Added shift edges in the repeated hour (earlier offset by default, later by explicit choice) and the spring gap | 9.3 | resolved |
| R1-17 | Added volume-intake step list; real interface behavior marked not recorded | 9.3 | not recorded in any source: real interface behavior |
| R1-18 | Release months for "before" stated; exact dates not recorded | 17 | not recorded in any source: exact release dates |
| R1-19 | Listed the checklist items; use of the checklist marked not recorded | 9.9 step 9 | not recorded in any source: how it was applied |
| R1-20 | Added the payroll point (9 paid hours); item 10 now points to the dashboard file and keeps one line | 9.3 blast radius; 19 | resolved |
| R1-21 | Added what the Oct 24, Oct 28, Oct 31 and Nov 15 dates mean for the schedules | 9.2 | resolved |
| R1-22 | Added public links for the Thanksgiving rule, the 2021 date, Chicago private actions and the notice change | Public references | resolved |
| R1-23 | Added a "proof for done" row | 3 | resolved |
| V-01 | Maven label removed | 8 | resolved |
| V-02 | "model figures" reworded to derived figures | 5.3 | resolved |
| V-03 | "model small department" and "one model department" reworded | 17 | resolved |
| V-04 | Section 22 rows about wording of shorter descriptions removed; only the Chicago lead row stays | 22 | resolved |
| V-05 | "early draft computed 35" row removed | 22 | resolved |
| V-06 | "the engineer reproduced" made neutral | 1 | resolved |
| V-07 | "the engineer" changed to the team, developers or the developer in all listed places | 5.1, 7, 9.1, 9.3, 11, 14 | resolved |
| V-08 | "while the engineer was there" removed | 13 | resolved |
| V-09 | "engineer's tests" changed to "new tests" | 17 | resolved |
| V-10 | Career-start timeline row removed | 20 | resolved |
| V-11 | Leaving-the-company text replaced by a neutral milestone | 20 | resolved |
| V-12 | Seattle and Oregon 10 hours removed | 6, 8, 9.7 | resolved |
| V-13 | "not by the engineer" removed | 5.4 | resolved |
| V-14 | Bullet-rewording paragraph replaced with the meaning of the figures | 2 | resolved |
| V-15 | Review header counts 15; its table lists 14 rows, all fixed | n/a | resolved |

## Design details added beyond the prep files

- The mirrored forward-look bounds for the rest check (R1-07), marked as not recorded.
- The worked clock example with 04:30Z (R1-02), derived by arithmetic from the Chicago offset.
- The forecast-mapping steps (R1-03) and volume-intake steps (R1-17), derived from the prep text; the real interface behavior is not recorded.
- The role-by-step table (R1-14), assembled from the prep's team and chain text.
- The LocalDateTime explanation (R1-01), from public Java documentation.
