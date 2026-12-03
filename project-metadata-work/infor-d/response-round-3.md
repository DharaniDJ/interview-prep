# Response round 3, line infor-d

| ID | What changed | Where | Status |
|---|---|---|---|
| R3-01 | Added "Derived measures": coverage gap = forecast minus scheduled when scheduled is below forecast; variance % = (actual minus forecast) / forecast x 100 from 64-bit sums, 2 decimals, blank when base is 0; both produced in the worker per store | 04 section 6 (Buffers) | resolved |
| R3-02 | Added bad-row rules: missing interval stays 0; null skipped; out-of-range slot skipped; unreadable start time skipped; skipped rows are not errors. Pointer added in section 10 | 04 sections 6, 10 | resolved |
| R3-03 | Added the week-start and hour mapping: first-Sunday clock changes, 676 shifts after 1 a.m., 668 after 2 a.m., week length tells the case | 04 section 6 (Chart points) | resolved |
| R3-04 | Longest task row now says it is mostly chart draw and first grid rows | 04 section 17 | resolved |
| R3-05 | Added scope sentence: data path of one screen, not a frontend redesign | 04 section 3 (Constraints) | resolved |
| R3-06 | Design details listed below; handover-v1.md lines "none" and "Jan 2022 approximation" are superseded by this response | this file | resolved |
| V3-1 | Lesson 7 rewritten as a fact about what the number measures | 04 section 21 | resolved |
| V3-2 | Lesson 8 rewritten as a neutral lesson | 04 section 21 | resolved |
| V3-3 | Source-note sentence removed from kill switch row | 04 section 8 | resolved |
| V3-4 | Code-font field names replaced by plain words | 04 section 6 | resolved |
| V3-5 | forkJoin replaced by "a join of 8 HttpClient calls (wait for all)" | 04 section 9.1 | resolved |
| V3-6 | Lead-in renamed "How the work splits between waiting and computing" | 04 section 2 | resolved |
| R2-01 | Closed by the reviewer in round 3; no change (R2-03 and R2-05 are answered as R3-01 and R3-02) | 04 | resolved |
| R2-02 | Closed by the reviewer in round 3; no change (R2-03 and R2-05 are answered as R3-01 and R3-02) | 04 | resolved |
| R2-03 | Closed by the reviewer in round 3; no change (R2-03 and R2-05 are answered as R3-01 and R3-02) | 04 | resolved |
| R2-04 | Closed by the reviewer in round 3; no change (R2-03 and R2-05 are answered as R3-01 and R3-02) | 04 | resolved |
| R2-05 | Closed by the reviewer in round 3; no change (R2-03 and R2-05 are answered as R3-01 and R3-02) | 04 | resolved |
| R2-06 | Closed by the reviewer in round 3; no change (R2-03 and R2-05 are answered as R3-01 and R3-02) | 04 | resolved |
| R2-07 | Closed by the reviewer in round 3; no change (R2-03 and R2-05 are answered as R3-01 and R3-02) | 04 | resolved |
| R2-08 | Closed by the reviewer in round 3; no change (R2-03 and R2-05 are answered as R3-01 and R3-02) | 04 | resolved |
| R2-09 | Closed by the reviewer in round 3; no change (R2-03 and R2-05 are answered as R3-01 and R3-02) | 04 | resolved |
| R2-10 | Closed by the reviewer in round 3; no change (R2-03 and R2-05 are answered as R3-01 and R3-02) | 04 | resolved |
| R2-11 | Closed by the reviewer in round 3; no change (R2-03 and R2-05 are answered as R3-01 and R3-02) | 04 | resolved |
| R2-12 | Closed by the reviewer in round 3; no change (R2-03 and R2-05 are answered as R3-01 and R3-02) | 04 | resolved |
| R2-13 | Closed by the reviewer in round 3; no change (R2-03 and R2-05 are answered as R3-01 and R3-02) | 04 | resolved |
| V2-1 | Closed by the reviewer in round 3; no change (R2-03 and R2-05 are answered as R3-01 and R3-02) | 04 | resolved |
| V2-2 | Closed by the reviewer in round 3; no change (R2-03 and R2-05 are answered as R3-01 and R3-02) | 04 | resolved |
| V2-3 | Closed by the reviewer in round 3; no change (R2-03 and R2-05 are answered as R3-01 and R3-02) | 04 | resolved |
| V2-4 | Closed by the reviewer in round 3; no change (R2-03 and R2-05 are answered as R3-01 and R3-02) | 04 | resolved |
| V2-5 | Closed by the reviewer in round 3; no change (R2-03 and R2-05 are answered as R3-01 and R3-02) | 04 | resolved |

Counts: resolved 12 new items plus 18 earlier items closed, not recorded 0, disagree 0.

Design details added (rule 3.4, no new numbers): the coverage-gap and variance formulas; the bad-row rules; the hour-of-week mapping for 668 and 676 slot weeks; the bad-rows bullet in section 10.
