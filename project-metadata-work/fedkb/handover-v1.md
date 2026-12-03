# Hand-over v1 (fedkb)

## Files (DELIV/federated-kb)
README.md, 00-context.md, 01-ingestion-pipeline.md (60 KB), 02-self-service-portal.md (27 KB), glossary.md. Work files: term-map.md, extra-terms.txt, allow-terms.txt, coverage-map.md.

## Lint
`lint_metadata.py --line fedkb` on the folder: 0 violations. `--camel` list: only public AWS and library names, all allowed. number_coverage: 10 of 291 figures missing before edits; the remaining ones are speech-length and reading-time figures (skipped), and the 99%, 3,000 and 143K figures were added afterwards.

## Prep points skipped (ownership or coaching)
Section 0.1 authorship table, the speaker line and "how to use" text, the question-bank speaking rule, M1 to M5, O8, O9, section 7 review log, section 8 questions to the owner.

## Not recorded in any source
- Whether the project hit its date, and how the 50 developer-day estimate was tracked.
- Why adoption went flat in September and October.
- Whether a higher Bedrock quota or a ticket for retries and alarms was requested.
- Whether a separate onboarding document for knowledge base owners exists.
- The causes of several bug-bash bugs (only fixes are recorded). The reply on the control-group blank screen.
- Whether the repair count after the Aug 17 metadata bug is accurate (the Oct 9 re-sync fits the plan).
- The Bedrock quota ticket status and per-stage timestamps.

## Differences between sources (listed in section 22 of files 01 and 02)
P0 bug count (14 in the bug table, 17 in prep notes); a bucket-validation API (mentioned by the prep doc and commit messages, absent from current code); counts of documents (58K scanned, 111,819 tracked, 112,426 listed).

## Facts taken from research beyond the prep doc
Flow details from the code read on December 2, 2026: the register and update API behaviors, listener timeout and memory, skip rules for manifest and metadata files, key layouts, the 500-object checkpoint, worker settings, the sources table columns and delete-link rule, route and flag attachment, retrieval filter and rerank exclusivity, the 1.16 glossary multiplier, and the bug-bash priority counts.
