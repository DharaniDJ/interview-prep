# Fix log: index pass for RV-5 (system-coding index, algorithm index, start-here)

Counts come from the files on disk, not from logs. No git commands, no subagents. Only the three named files changed (backups of the old versions are in my scratch dir).

## Changes

### `system-coding/example-questions/00-index.md`
| Change | Source |
|---|---|
| Owner column text: removed "files may not exist yet". It now says every file in the table is on disk | check script below |
| A03 row: added "also FairGate, the fair version with no starvation; see also A21" (A03 section 14A is "The fair version: FairGate") | RV-5 section 7 |
| A04 row: added "also write-to-read downgrade" (`downgrade()` is in A04's API, section 5, and code, section 8) | brief |
| A13 row: added "also the ordered sink" (A13 section 14A is "The ordered sink") | brief |
| A13 difficulty: left "Not rated". I read the pack page row by row earlier (A13 = Not rated), so no [GUESS] is needed | RV-5 section 7 |
| E01 cell: added "my drill: 165 lines buggy, 169 fixed, 7 bugs" next to the pack's 170-180 (counted the first two python blocks) | RV-5 section 7 |
| E02 cell: added "226 lines buggy, 234 fixed, 6 bugs" (counted the same way) | brief |
| New row E03 (Debug: deadlock between two locks): pack E2 story, my drill 80 lines buggy, 1 bug, 15 minutes; Tier 2 (debugging); owner "added in review". Counted 80 lines in its first python block | brief |
| M01 title cell: "49 numbered questions; Q27 has two parts" (from M01's own title; its answer key runs 1-49, with 27a and 27b) | brief |
| Note under the table: "Rows E03 and A19 to A21 were added in review" (removed "files may not exist yet") | check script |
| Practice step 12: "E03, then E02, then E01" with E03 as a 15-minute warm-up | brief |
| Practice step 16: A09 `_Ticket` idea (one small object per waiter, so `deque.remove` matches by identity, not `==`) | RV-5 section 7 |
| Not changed: reading order rows 5 and 6 (A04 then A03), as RV-5 says they are right | RV-5 section 7 |

### `algorithm-coding/example-questions/00-index.md`
| Change | Source |
|---|---|
| Removed "G07 is being written by another author, so its link may not resolve yet" (note under the table). Now: "G01 to G07 are all on disk" | brief |
| Rubrik doc Algo topics table, bit manipulation row: "G07 being written; partly covered until it exists" became "G07 file on disk, plus the light use in the other files" | brief |
| Honesty notes: new line with G07's six numbers from its first lines (136 Single Number, 231 Power of Two, 338 Counting Bits, 190 Reverse Bits, 191 Number of 1 Bits, 78 Subsets). It says G07 checked them in the doocs/leetcode mirror, not leetcode.com, and that the review did not re-check them | G07 lines 3 |

### `00-start-here.md`
| Change | Source |
|---|---|
| Section 6: removed the sentence that other authors are still writing files | brief |
| Tier 2 debugging row: added E03 beside E01 and E02 | brief |
| New short part "Extra practice (files the pack's tiers do not rate)" after Tier 2: A19, A20, A21, and G01 to G07 | brief |
| Week 3: E03 added beside E02 | brief |
| Everything else unchanged. I found no file counts in the page to update | grep |

## Check results (script `chk.py`, real output)

```text
system-coding/example-questions/00-index.md: 31 links, 0 missing []
algorithm-coding/example-questions/00-index.md: 73 links, 0 missing []
00-start-here.md: 89 links, 0 missing []
system-coding/example-questions: 27 question files, 0 not linked from 00-index []
algorithm-coding/example-questions: 44 question files, 0 not linked from 00-index []
RESULT OK
```

The script checks: every relative link in the three files exists on disk; every question file in each example-questions folder is linked from that folder's `00-index.md`; none of the phrases "being written", "not yet written", "may not exist", "not finished", "still writing" remains.

## Not done or not checked
- RV-5 asked to mark A13 difficulty [GUESS] only if it could not be read; I read it from the pack, so it stays "Not rated".
- I did not re-verify other rows' prose in the three files beyond the lines named in the brief.
- The G07 numbers are copied from G07's own first lines. I did not open the mirror.
