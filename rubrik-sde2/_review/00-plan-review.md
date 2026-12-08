# Plan review: Rubrik SDE2 prep build

Reviewer only. Nothing in the plan was changed. Checked: Rubrik PDF (92 lines), SDE2 pack (443 lines), the handoff (630 lines, Python), the rules file (159 lines), and the live OSTEP page.

## Findings

1. **High. Naming and file map are not fixed, so same-round items cannot link or index each other.**
   Evidence: only ALG lesson names are given (items 6, 7). SC lesson file names (items 1-3) and every question-file name are undefined ("one file per question"). Item 2 writes `system-coding/lessons/00-index.md` while items 1 and 3 write the files it must list. Items 4/5 and 8/9 each share one `00-index.md` (items 4 and 8 own it). Round 3 says each author "updates its index", so items 5 and 9 would edit a file owned by 4 and 8.
   Change: before round 1, publish one manifest: exact file names for all lessons and questions, a pattern like `A05-bounded-queue-and-thread-pool.md`, and one index owner per folder. Only the owner edits the index. Q2 authors send index rows to the owner in a text file `_review/index-rows-<slug>.md`, and the owner merges them in round 3.

2. **High. Same problem appears in three or four places, with no owner.**
   Evidence (pack): A6 = D1 (parking lot). A16 = D3 (two queues in one array). A17 (snapshot map) = B18 (LC 1146) = D8 (KV store with snapshot and rollback), plus lesson 23 "snapshots" and `D02`. B10 LRU is also in lesson 23.
   Change: one file per problem. A17 stays in SC-Q2 and is the only snapshot question. B18 becomes a short "Snapshot Array, array version" that links to A17. D8 is merged into A17 as a follow-up (rollback). Lesson 23 teaches the idea and links to the question files, not duplicate code. Drop D1 and D3 as separate files.

3. **High. Item 10 depends on files that may not exist, and rule 1 is bent.**
   Evidence: "Stories come only from the person's prep files under interview-prep/". The tree has rheem, superpe-mewt, infor, federated-kb, dynamic-brd, ragas, project-metadata. Several hold modelled numbers, and memory says some need a SAFE MODE layer. Rules file section 3 needs `[CONFIRM]` and `(invented)` marks.
   Change: tell BEH to read each project's SAFE MODE section first, use only SAFE numbers, name the source file per story in its log, and list every `[CONFIRM]` in `00-index.md`. Add a rule: a story about multithreading must match what the project file really says, since the Rubrik doc warns of deep follow-ups (Rubrik PDF, "Resume & Projects", item 2).

4. **High. Wrong or loose premise: "basic thread constructs".**
   Evidence: Rubrik PDF says "Use of libraries are not allowed... basic thread construct". The plan says Java with Thread, synchronized, wait/notifyAll. That fits. But A5 asks for a thread pool, A4 for a reader-writer lock, A11/A12 for pread/pwrite (FileChannel is a library class), A1 asks for a pool plus `Future`-like results. The pack's own spec (pack p.11) is lock/condition and deque only.
   Change: state allowed list explicitly: `Thread`, `synchronized`, `wait/notify`, `ArrayDeque`/`LinkedList`/`HashMap` (non-concurrent), `System.nanoTime`, `FileChannel` only for A11/A12. Tell A5 to build its own `Future`. Add "interview tip: ask the interviewer which classes are allowed" to every SC file.

5. **Medium. OSTEP fetch method: the page works but a naive crawl will miss links.**
   Evidence: I fetched the page (HTTP 200). Links are written `href=cpu-intro.pdf` with no quotes, so a `href="..."` grep finds only Amazon links. Chapter PDFs return 200 (checked `cpu-intro.pdf`). The `code` links point to `github.com/remzi-arpacidusseau/ostep-code/tree/master/<chapter>`. Homework is a separate page (`Homework/homework.html`) and its simulators live elsewhere. There is also `combined.html`.
   Change: tell authors to match `href=([^ >]+)` and give them the chapter-to-file table (use the page's own names: vm-intro, threads-locks, file-devices, security-intro, dialogue-vm...). Allow GitHub `ostep-code` and `ostep-homework` as sources and log each.

6. **Medium. Chapter lists in items 1-3 do not match the page.**
   Evidence (page TOC): Virtualization = chs 3-24 (3 Dialogue, 4 Processes, 5 Process API, 6 Direct Execution, 7 CPU Scheduling, 8 MLFQ, 9 Lottery, 10 Multi-CPU, 11 Summary, 12 Dialogue, 13-24 memory). Item 1 omits the Intro (chs 1-2 and Preface), summaries (11, 24, 34, 46, 51) and names "smaller page tables" for ch 20 "Advanced Page Tables". Item 3 says "distributed chapters", but there are two: 48-50 (Distributed Systems, NFS, AFS) under Persistence, and 57 "Distributed" under Security (53 Intro, 54 Authentication, 55 Access Control, 56 Cryptography). Appendices: Dialogue, Virtual Machines, Monitors, Lab Tutorial; also Systems Labs and xv6 Labs.
   Change: give each item the exact chapter numbers. Give ch 1-2 to SC-L1. Give ch 57 and the security block to the persistence split (see 9). Tell them to skim xv6 Labs and mention it in the log.

7. **Medium. Coverage gaps against the Rubrik doc and pack.**
   Evidence: Rubrik PDF "System Design" sample (unique ID generator) and the pack's C1-C9 HLD bank (pack s.6) have no home. The person asked only for algorithm, system coding and behavioral, so this may be intended. Also missing: pack D8 (see 2); F4 "10 MCQs on multithreading and OS" (pack s.7), pack Tier 2 "minimum absolute difference in a stream" (B2 is in B01-B18, ok), "Ping Log" B14 (named only), and Rubrik "Dos/Don'ts" (no AI tools, say if you have seen the problem, test camera, ask clarifying questions).
   Change: add one file `behavioral/..` or `_review` note is not enough: add `system-coding/example-questions/H01-unique-id-generator.md` and one short `00-how-the-loop-works.md` in R root with the round list and Dos/Don'ts. Add `F04-os-threading-mcqs.md` (30-40 MCQs, Java-free) to ALG-Q2 or SC-Q2. Ask the person whether to include the rest of HLD (C2-C9) or leave it out; default: leave out, note it in the root file.

8. **Medium. Pack numbering vs plan numbering is inconsistent.**
   Evidence: plan says "F01, F02 (trees + partition DP), F03-F06 (the campus set...)". Pack: F1 = minimum swaps to make a binary string a palindrome, F2 = four DSA questions (trees, partition DP, arrays; exact problems not shared), F3 = campus set of 4, F4 = MCQs. F2's problems are unnamed, so any file would be invented.
   Change: F01 = min swaps palindrome; F02 = a pattern note, labelled `[GUESS]` examples; F03-F06 = the four campus problems; F04 MCQs moves to its own name (see 7). Fix the numbering in the manifest so F4 does not clash.

9. **Medium. Items too big for their budgets; better split.**
   Evidence: SC-L1 has ~22 chapters, ~4 dialogues, VM appendix, lab, simulators, plus three extras in 120m. SC-L3 has 10 persistence chapters, 3 distributed, 5 security, plus Java mapping and compiled code, in 120m. ALG-L2 has 11 lessons including segment tree and DP in 150m (about 13 min each, with compiled and run code). ALG-Q1 is 19 files and ALG-Q2 is about 21 files in 150m each (about 7-8 min per file with 12 sections, code, dry run, tests). SC-Q1/Q2 have 10 and 11 files in 150m.
   Change: split into more items, 8-10 files each: SC-L1a CPU (ch 1-11, JVM stack/heap, time-keeping), SC-L1b memory (12-24, VMs, caches); SC-L3a storage (35-46), SC-L3b distributed + security (47-57); ALG-L2a (13-18) and ALG-L2b (19-23); ALG-Q1 into S00+B01-B09 and B10-B18; ALG-Q2 into F+T and D. Keep BEH as is. Round 1 then has about 14 authors, which still runs in parallel.

10. **Medium. "Compile and run every code block" is unsafe in parallel.**
    Evidence: all authors compile Java in "their scratch dir" with the same class names (`Solution`, `Main`). Scratch is per session; the earlier read of another session's scratch path failed ("Operation not permitted"), so reviewers in round 2 cannot reuse author scratch.
    Change: each file's code goes in a `code/` block that carries its own `main` and unique class name (`A05_BoundedQueue`). Reviewers extract blocks from the `.md` and recompile in their own scratch. Ask authors to paste real test output into the file. Add a thread-test rule: every run uses a timeout (`timeout 30 java ...`) so a deadlock cannot hang a session.

11. **Medium. The plan conflicts with, or ignores, parts of the rules file.**
    Evidence: rules file s.5 (22-section doc template) is for resume-bullet prep and does not fit lessons; the plan does not say which sections apply. s.6 wants 100+ questions for a big project; BEH has about 30 files. s.3 requires `(invented)` marks and `[CONFIRM]` lists; the plan only says `[CONFIRM]`. s.4 bans buzzwords (leverage, robust, seamless); the plan's lesson rules do not. s.9 caps review at 3 rounds with a fact-checker and a strict interviewer; the plan has one review pass, which matches the person's "1 review iteration", so keep it. s.7 wants cost and P99 and "numbers that hurt the story"; BEH needs it for performance wins. s.11 says no internal names; the plan says so for BEH only.
    Change: add a line to every author prompt: "follow `00-ai-rules.md` sections 3, 4, 10, 11; sections 5-9 apply only to BEH where noted." Give BEH a target of about 30 files, not 100.

12. **Low. Python handoff conflict.**
    Evidence: the handoff and the pack's spec (pack p.11) use Python; plan and rules file s.10 use Java. The handoff says "Python 3 (HackerRank-style)". Not an error, but the person may expect a Python note.
    Change: keep Java. Add one line in the root file: Rubrik allows "language of your choice" (Rubrik PDF) and the handoff's Python lessons are separate. Use the handoff only to cross-check topic coverage (its 12 lessons and drills) and list any topic missing from SC lessons.

13. **Low. Folder and tool details.**
    Evidence: `$KIROCREW_SCRATCH` works; paths under another session's scratch fail. `javac` is Java 24 (openjdk 24.0.2 confirmed). `osascript` PDFKit extraction worked for both PDFs. The plan puts `_review/logs/` under R, but round 3 logs are named `fix-<slug>.md` while round 1 logs are `<slug>.md`.
    Change: pass the text extracts by copying them into `R/_review/sources/` (PDF text only, no internet needed). Keep the log names as stated.

14. **Low. Questions to drop or merge.**
    Evidence: B8, B9, B15, B17 are "secondary" in the pack; B14 is named only; B11 and B12 have no exact problem. Tier-3 items are "OA-pattern breadth" (pack s.3).
    Change: keep B8, B9, B15, B17 as short files marked `secondary`. Merge B11/B12/B14 into one `B11-unnamed-oa-patterns.md` marked `[GUESS]`. Keep T01-T10 short (breadth). Add LC 1236 (single-threaded crawler, pack A7) as a step inside A7, and add LC 1242 follow-ups (robots, depth limit).

## Verdict
Plan is workable, but fix the file manifest, duplicate questions, allowed-library rule and the oversized items (1, 2, 4, 9) before round 1 starts.
