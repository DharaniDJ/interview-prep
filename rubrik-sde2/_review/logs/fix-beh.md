# Log: fix-beh (apply RV-9 to behavioral 00-28 and 00-start-here)

Date: 2026-12-07. Files changed: `behavioral/00-index.md`, `behavioral/01` to `28` (those listed below), `00-start-here.md`. Files 29-34 were not touched (BEH-2).

## High

| ID | Result | What I did |
|---|---|---|
| H1 | Fixed | 02: Integrity proof now says the change broke complex statements, I rolled it back and fixed it. |
| H2 | Fixed | 22 (table, Action, 30-second version, section 8), 04 (concurrency row, Q6) tagged: the scheduler lock is model only. Safe parts only: order by key, restart from oldest row, processed-ID table. Also added to the 00-index list. |
| H3 | Fixed | 04 Q14: "five times our peak" removed. Now "well above our expected peak". |
| H4 | Fixed | SuperPe files 08, 09, 10, 12, 15, 07, 21, 25 and 01/02/05/24: practice numbers now carry [CONFIRM] before the number. Files 08, 09, 10, 12 have a "Safe version" block with PDF-backed numbers only (63%, under three weeks, 200 to 100 ms, 10 to 6 min, 40% faster). "19 days" replaced by "under three weeks" in spoken text. Start-here rule 2 reworded as asked. |
| H5 | Fixed | 04 now has 30 questions (Q16 to Q30), from the outbox prep doc. Q2 fixed (Kafka transactions vs database write; no XA). Q9 no longer says "was empty". Q18 to Q20 (first-version loss, 180K backlog, 300 repeats) tagged [CONFIRM: model]. Q25 is a [GUESS]. Backup deep dive now links file 31. |

## Medium

| ID | Result | What I did |
|---|---|---|
| M1 | Fixed | 01: "planned" removed; [GUESS] order Infor, SuperPe, master's, Rheem. |
| M2 | Fixed | 11: Situation uses the PDF wording; added the sync-service phase mapping as [CONFIRM]; "improved UI" not used. Index conflict row added (Excel). |
| M3 | Fixed | 15, 17, 25, 26: only "a runbook and a handoff doc" is said; replay command and owner training moved to [CONFIRM]. |
| M4 | Fixed | 15 rewritten: lead is the Rheem sync service owned end to end; SuperPe PDF story is the follow-up and second backup. Story map updated (also bank statements row). |
| M5 | Partly | Trimmed STARs of 01, 04, 05, 08, 10, 14, 19, 21, 26 to about 330 words or fewer, counting without bracket tags and safe-version blocks. 04 stays at about 357, 05 and 21 at about 332, because the count includes labels and Lessons learned; I did not cut honesty lines (pilot, rollout). 27 is a framework file (left). |
| M6 | Fixed | 10 leads with P99, marks it [CONFIRM], then the PDF average. |
| M7 | Fixed | 13 and 14: "Sev-3", "weblab" replaced with generic words. |
| M8 | Fixed | 06: habit sentence tied to the PDF rollback and tagged [CONFIRM]. |
| M9 | Fixed | Start-here row and week 3 reworded (pack lists HLD in the G6 shape; ask the recruiter; light pass of section 6). |
| M10 | Fixed | 02 and 00-index: "About Rubrik" is page 1 of the interview doc; linked pages not opened. |

## Low

| ID | Result | What I did |
|---|---|---|
| L1 | Fixed | 02: Relentless vs Relentlessness clause added (and in index). |
| L2 | Fixed | 01: "about 3 years, counting my internship [CONFIRM]". |
| L3 | Kept | Name flag stays (Dharini or Naga). Only you can settle it. |
| L4 | Fixed | Story map "Also used in" cells updated, files 29-34 added. |
| L5 | Fixed | 00-index notes that 28 has no STAR. |
| L6 | Fixed | 03: "I am not leaving because of a problem" tagged [CONFIRM]. |
| L7 | Fixed | 16: "A review comment suggested ..." |
| Long sentences (3.2) | Fixed | 07:68, 17:47, 27:76 split. |

## Index and start-here rows (section 7)

- 00-index: count 34, rows 29 to 34, row 04 "30 questions", story map, conflicts row, [CONFIRM] list (including files 29 to 34 as read), safety notes. Item 35 is not a file; its questions are in 04.
- 00-start-here: count 34, M9 wording, honesty rule, OSTEP in week 2, week 4 list (29 first, 32 before the recruiter call, 34 before the interview), files 29-34 note. The "28 files" text is gone.
- Steering message: the 3-persistence description in start-here now says "files, disks, crash safety, distribution, security, backups" (row 73), and the lessons row in the index table also names distribution, security and backups.

## Skipped or not done

- Section 5 items that only you can settle stay [CONFIRM] (no source exists).
- I did not re-read the full 124 KB infor/01 or re-check live data. New 04 answers come from its question bank (B, C, D, E, F sections).
- The STAR word target is approximate (see M5).

## Link check

307 relative links in `00-start-here.md` and `behavioral/*.md` (including 29-34 and E01, E02, M01): 0 unresolved. Banned-term grep (internal names, IDs, buzzwords, em-dashes) on my files: clean, except the index sentence that names the two removed terms.
