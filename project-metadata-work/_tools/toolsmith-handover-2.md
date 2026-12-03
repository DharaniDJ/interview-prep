# Toolsmith hand-over 2

## RULES.md changes (edited in place; 192 -> 205 lines, 20834 bytes)
| ID | Done |
|---|---|
| A1 | Section 2 table: rheem, infor-a, infor-b rows replaced by rheem-a, rheem-b, infor-a, infor-b, infor-c, infor-d (placed after the mewt row) |
| A2 | Ownership bullet replaced; section 4.5 wording changed |
| A3 | Rounds bullet added to section 2 |
| A4 | Section 7: stamp and number-coverage commands added |
| A5 | Section 8: step 2 addition; step 7 reworded; new step 8 (stamp); step 9 is work_report |
| A6 | Section 5 item 9 sentences appended |
| A7 | Parker row in the 4.6 table changed |
| A8 | Section 9: steps 3a, 3d and 4 extended |
| A9 | Section 10: step 5 reworded; new step 6 (stamp); step 7 is work_report |
| A10 | Section 11: step 2 reworded, three sub-checks and the "Needs the owner" table added; research note "stays on this laptop only" |
| A11 | Section 12: "rheem-a and rheem-b" note extended; infor note replaced |

Not changed (not in the list): section 11 step 1 still says "infor-a's files with --line infor-a, infor-b's with --line infor-b". With four infor lines it is out of date. Section 1 and the section 7 lint sentence still read as before.

## lint_metadata.py (15034 bytes)
| ID | Done |
|---|---|
| B1 | --line accepts fedkb, ragas, dbrd, rheem-a, rheem-b, mewt, infor-a, infor-b, infor-c, infor-d. Amazon rules for the first three only. |
| B2 | Multi-word TERM phrases (and version set, dev desktop, cloud desktop) are case-insensitive; single words are case-sensitive. EXTRA is case-insensitive by default; "cs:" is case-sensitive; "re:" is a regex. |
| B3 | New --coverage, --stamp, --require, --review, --response, --extra. The stamp is written only when all four checks pass. On failure it prints "STAMP BLOCKED: ...", deletes the old stamp, exits 1. The stamp holds date and time, line, checks passed, and each DELIV file with size and sha256. |
| B4 | Seed moved to TOOLS/selftest/extra-seed.txt. The two extra-terms.txt files were removed with plain rm, and WORK/fedkb, WORK/rheem (and the empty WORK/dbrd I had made) with rmdir. No rm -rf. |
| B5 | TOOLS/selftest/run_selftest.py added. |

## number_coverage.py (4076 bytes)
Standard library only. Finds money, number+unit, thousands-separator, decimal and "count + plural noun" figures. Ignores heading and list numbers, Q numbers, bare years 2000-2099, and numbers after "§". A figure is covered when its number (commas removed) appears in the DELIV text as a whole number. Has --selftest.

## Self-test results (python3 TOOLS/selftest/run_selftest.py): 15 of 15 pass
- dirty.md, fedkb: every rule fires (ACCOUNT 1, CR 4, EXTRA 2, IDENT 5, IDLIKE 3, OWNER 2, PATH 2, PERSON 3, TAG 4, TERM 4, URL 3). clean.md: 0 violations.
- dirty.md, rheem-a: same, no TERM, CR 2. clean.md: 0 violations.
- Case rules: multi-word TERM case-insensitive, single word case-sensitive, cs: entry case-sensitive.
- Stamp: written with all checks passing (sha256 present). Blocked, with the old stamp deleted, for each of: a violation, an uncovered row, an empty map, a missing map, a missing --require file, a review ID missing from the response, a review ID with a bad status.
- number_coverage --selftest: pass (7 figures, 3 missing as expected).

## Sample number_coverage run
Prep: interview-prep/ragas-evaluation-gate.md. DELIV: an empty file. Result: 304 of 304 figures missing. Same file against itself: 0 of 304 figures missing.

## Known limits
- Coverage check reads the LAST column of each table row as the status. A map whose status is not the last column fails.
- Each separate table in the map is checked; its header row is skipped.
- Review IDs are taken from the first column of rows matching R<digits>-<2+ digits>; a response status is read from the last column.
- number_coverage can flag version numbers (for example "Opus 4.6") and misses figures written as words. It counts a figure covered when the number appears anywhere in DELIV, not in the right place.
- The stamp proves the checks ran on those file contents; it does not stop a later edit (the sha256 shows it).
