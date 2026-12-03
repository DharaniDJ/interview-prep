# Response round 2, line infor-d

| ID | What changed | Where | Status |
|---|---|---|---|
| R2-01 | LFSO now named as project 2 of the folder; the integration service named as the ERP integration service (project 3) in sections 17 and 18 | 04 sections 2, 17, 18 | resolved |
| R2-02 | Added worker rules: both calls start together and one failure fails the group; non-OK response becomes an error with its status; abort gives cancelled, else error with status or 0 | 04 section 7 (Worker rules) | resolved |
| R2-03 | Variance and coverage-gap formulas: the prep gives no formula, so none added | 04 section 6 unchanged | not recorded in any source |
| R2-04 | Added a character-position table for the parser, why seconds are ignored, and one known format only | 04 section 6 | resolved |
| R2-05 | What the sum does with a missing interval, a null or an out-of-range slot: the prep lists the tests but not the rule | 04 sections 6, 10 unchanged | not recorded in any source |
| R2-06 | Missing core count read as 2; size at least 1, at most 4 | 04 section 8 | resolved |
| R2-07 | Time note reworded to the prep: transforms and tests took most of the time; plan step now "tests and transforms" | 04 sections 14, 20 | resolved |
| R2-08 | Added why plain fetch is used (HTTP client is in Angular's injection on the main thread); added TypeScript 4 | 04 sections 7, 2 | resolved |
| R2-09 | Added the developer-tools check of no large copy task | 04 section 13 item 3 | resolved |
| R2-10 | Added: first open skips the debounce so it is not in the 2.8 s; like Time to Interactive for one view | 04 section 17 | resolved |
| R2-11 | Added Chrome 76 and later; server-side rendering as the no-workers example | 04 sections 15, 9.5 | resolved |
| R2-12 | Added the two Chromium issues and the virtual scroll page to the Public references table | 04 Public references | resolved |
| R2-13 | Added worker rules: map of running loads, unknown type ignored, init and token get no reply, entry removed at end | 04 section 7 | resolved |
| V2-1 | Replaced the earlier-wording sentence by facts | 04 top | resolved |
| V2-2 | Table now Claim and Fact, no verdict column | 04 section 2 | resolved |
| V2-3 | Source-note sentence removed | 04 section 20 | resolved |
| V2-4 | Rounding sentence and "not claimed" sentence removed; replaced by the per-store week length fact | 04 section 2 | resolved |
| V2-5 | Step 1 now starts at profiling | 04 section 20 | resolved |
| R1-01 | No change; reviewer marked resolved in round 2 | 04 | resolved |
| R1-02 | No change; reviewer marked resolved in round 2 | 04 | resolved |
| R1-04 | No change; reviewer marked resolved in round 2 | 04 | resolved |
| R1-05 | No change; reviewer marked resolved in round 2 | 04 | resolved |
| R1-06 | No change; reviewer marked resolved in round 2 | 04 | resolved |
| R1-07 | No change; reviewer marked resolved in round 2 | 04 | resolved |
| R1-08 | No change; reviewer marked resolved in round 2 | 04 | resolved |
| R1-09 | No change; reviewer marked resolved in round 2 | 04 | resolved |
| R1-10 | No change; reviewer marked resolved in round 2 | 04 | resolved |
| R1-11 | No change; reviewer marked resolved in round 2 | 04 | resolved |
| R1-12 | No change; reviewer marked resolved in round 2 | 04 | resolved |
| R1-13 | No change; reviewer marked resolved in round 2 | 04 | resolved |
| R1-14 | No change; reviewer marked resolved in round 2 | 04 | resolved |
| R1-15 | No change; reviewer marked resolved in round 2 | 04 | resolved |
| R1-16 | No change; reviewer marked resolved in round 2 | 04 | resolved |
| R1-17 | No change; reviewer marked resolved in round 2 | 04 | resolved |
| V-1 | No change; reviewer marked resolved in round 2 | 04 | resolved |
| V-2 | No change; reviewer marked resolved in round 2 | 04 | resolved |
| V-3 | No change; reviewer marked resolved in round 2 | 04 | resolved |
| V-4 | No change; reviewer marked resolved in round 2 | 04 | resolved |
| V-5 | No change; reviewer marked resolved in round 2 | 04 | resolved |
| V-6 | No change; reviewer marked resolved in round 2 | 04 | resolved |
| R1-03 | Leftovers fixed (R2-07, V2-3) | 04 sections 14, 20 | resolved |

Not recorded in any source: variance and coverage-gap formulas; handling of missing, null or out-of-range rows in the sums; display rounding; the ship date and per-step dates.

Design details added beyond the prep: none. All additions come from prep sections 3.4, 3.5, 3.7, 4D D4 and D6, 4R R6, 4G G7, section 9. Lint: 0 violations.
