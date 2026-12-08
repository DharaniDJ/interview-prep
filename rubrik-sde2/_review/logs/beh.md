# Log: BEH (behavioral and culture answers, plus the root start-here file)

Written last. Date: 2026-12-07.

## Files written (30)

Under `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rubrik-sde2/`:

- `00-start-here.md`
- `behavioral/00-index.md` (question list, story map, PDF-vs-prep conflict table, one [CONFIRM] list)
- `behavioral/01-tell-me-about-yourself.md` to `behavioral/28-questions-to-ask-the-interviewer.md` (28 files, names as in the manifest)

Each question file has: question, what the interviewer listens for, best story and source, STAR-style answer (about 2 spoken minutes) with Lessons learned, 30-second version, follow-ups with spoken answers, backup story, [CONFIRM] list.

## Sources read

Inputs:
- Rubrik interview doc PDF (extracted with PDFKit via osascript). It has no culture text, only a "Rubrik's Core Values" link. I noted this in 00-start-here.
- SDE2 research pack PDF (tiers, question banks, HM questions, 4-week plan).
- Behavioral notes PDF `118ab7473f7c40299dcba14c5d12a86d_Amazon_behavioural_dj.pdf` (read Questions 1 to 19 and the intro; long follow-ups skimmed).
- `interview-prep/00-ai-rules.md`.
- `project-metadata/README.md` (read first, as asked). Metadata files were opened by name only to confirm folder content; the facts I used came from the prep files below.
- `infor/00-overview.md` (sections 0 to 1), `infor/01` (safe section, risky answers, sections 0, 3.1, 3.4, 3.6, 3.11 to 3.13), safe STARs of `infor/02`, `03`, `04`.
- `rheem/00-overview.md` (section 0 to 2), safe sections of `rheem/01`, `02`, `03`, plus grep of `01` for threads, handoff.
- `superpe-mewt/00-read-me-first.md`, `05-final-resume-bullets.md`, main STARs and key sections of `01`, `02`, `03`, `04`.
- `ragas-evaluation-gate.md` (sections 0 to 3.2, J, K, L, M), `federated-kb-pipeline-portal.md` (sections 0 and 3.9), `dynamic-brd.md` (cheat card, sections 0 to 3, 5.11, 5.14).
- `project-metadata/federated-kb/01-ingestion-pipeline-part-1.md` and `part-2.md` (summary, incidents, lessons).
- `experience-metadata/`: not opened. Not needed.

Public pages opened for file 02 and 24 (all fetched by me):
- https://www.rubrik.com/blog/company/24/4/rubrik-manifesto
- https://www.rubrik.com/company/careers
- https://s203.q4cdn.com/667520861/files/doc_downloads/Rubrik-Global-Code-of-Conduct-05-08-2025.pdf (downloaded and extracted; gives the one-line meaning of each RIVET value)
- One web search for RIVET (result snippets only, used to cross-check the value names).
- Not opened: the "About Rubrik" PDF on rubrik.com (the download returned 478 bytes, not a PDF). Nothing in the files cites it.

## Scripts run

None. These are prose files. There is no code, so no "Test run". Checks I did run:
- Link check over all 30 files: 242 relative links, 0 broken inside my own files. 3 links point to other authors' files that did not exist yet when I checked: `system-coding/example-questions/E01-debug-barber-shop.md`, `E02-debug-buggy-concurrent-code.md`, `M01-os-and-threading-mcqs.md`. Names follow the manifest.
- Banned-term grep (internal tool names, teammate names, CR IDs, account IDs, buzzwords, non-inclusive terms): 0 hits.

Result: PASS for both checks.

## Decisions and flags for the conductor

1. **04 project deep dive**: picked the Infor Kafka transactional outbox. Reasons are in the file. Backup: Rheem sync service. The file has 15 questions with answers and links the prep doc instead of copying it.
2. **22 multithreading**: the prep files show Web Worker pools, a single active relay with idempotent consumers, conditional writes and queued lab devices. They do not show Dharini writing locks, condition variables or thread pools from scratch. The file says so, and bridges to the system-coding lessons and A05.
3. **Federated KB**: the prep file says Dharini was a bug-bash tester and owned the backend service's deployment and alarms, not the pipeline or portal code. I did not use it as a lead story. I used the alarms story (file 13) which is fully hers.
4. **PDF vs prep conflicts** (full table in `behavioral/00-index.md` section 3): XHTML2PDF vs PyPDF2, 100 to 60 ms vs P99 8.0 to 4.8 s, leaky bucket vs conditional idempotency record, "real time" Athena, the name Naga vs Dharini, and a Spring Cloud Config story that conflicts with the Infor prep (platform team owned the Config Server). I followed the prep files. I did not use the Spring Cloud Config story.
5. **Rheem phased-delivery story** (file 11) is from the PDF only and is not in the Rheem prep files. Marked [CONFIRM]. I did not use the PDF's 80%, 60% and 20-30% numbers.
6. **SuperPe numbers** are "practice values" in their prep pack. They are used and marked [CONFIRM] in each file and in the index.
7. **File 03 (why leaving) and 06 (daily routine) and 23 (career goals)**: no prep file gives the real answers. These files are frames with [CONFIRM] and [GUESS] marks, not invented facts.
8. **Rubrik values**: the Careers page lists "Inclusion & Belonging" first in its values section, while the manifesto and Code of Conduct list RIVET as Relentless, Integrity, Velocity, Excellence, Transparency. File 02 uses the second and flags the first.
9. **Rubrik doc "Culture" and "Resume & Projects" sections**: the doc has a "Resume & Projects Discussion" section but no Culture section. Culture is only a link to core values. Noted in 00-start-here.
10. System Design is marked "for senior engineers only" in the Rubrik doc. 00-start-here says it is not in this pack and that the pack's HLD prompts are not mapped to files.

## Skipped or not checked

- I did not re-verify any number against live systems. Numbers come from the prep files' safe sections, or are marked.
- Long follow-up Q&A in the behavioral PDF (Questions 11, 16 to 19) were only skimmed. I did not use them except as noted.
- I did not open the OSTEP site. Not in my scope.
- No file was run through a second critic pass. One self-check: grep for banned terms and a link check.
- Files 06, 23, 24 and 28 rest on public pages and on your answers. They need your edits.
- Risk: the answers are drafts built from your prep files. Anything marked [CONFIRM] must be checked by Dharini before it is said in the room.
