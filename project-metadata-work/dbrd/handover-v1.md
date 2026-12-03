# Hand-over v1: dbrd

## Files and sizes (DELIV: project-metadata/dynamic-brd)
| File | Bytes |
|---|---|
| README.md | 2768 |
| 00-context.md | 5322 |
| 01-dynamic-brd-part-1.md (sections 1-9) | about 61 KB |
| 01-dynamic-brd-part-2.md (sections 10-22) | about 35 KB |
| glossary.md | 4029 |
The project file is split in two because the whole is about 96 KB.

## Lint
`lint_metadata.py --line dbrd --extra dbrd/extra-terms.txt` prints 0 violations. The --camel list shows only public tokens (TypeScript, TanStack, CloudWatch). number_coverage.py: 20 of 299 prep figures missing; the rest are section numbers, "150 words", "5.13", "7.1" style references and spoken forms; the matters (499,105; 580 ms; 1.3 seconds) were added to section 22.

## Prep points skipped and why
Ownership table (section 0), who-built-what notes, STAR Task wording, the CONFIRM list, the sources and people list, the review log, dropped story S3, the team-collaboration list of names (Q64): all "skipped: ownership or coaching" in coverage-map.md.

## Facts not recorded in any source
- Team size and manager.
- Whether two confirms on the same version can publish SNS twice (no idempotency check found in the lines read; stated as not ruled out).
- Whether a JSON Schema or form library was discussed.
- Whether an accessibility check was done on the dynamic form (none recorded).
- Whether a Feature Hub-only check was considered before putting the required-group rule in the shared engine.
- How many beta create-launch-input calls failed between the development pin (Nov 2) and the shared reader fix (Nov 3), and for how long (one failure at 19:17 on Nov 3 is recorded).
- Whether the production ANY pin change requests merged.
- Whether the feature flag is dialed up in production.
- Which launch website branch serves production BRD traffic and whether the newest branch fetches the launch BRD from the API (two sources disagree; listed in section 22).
- Browser-side page load numbers, cold-start time and run cost (not measured).
- A real disagreement-and-commit story (none recorded; not invented).

## Source conflicts resolved
Wire component ids: 17 in code vs 16 in prep. Production status updated to the November 20, 2026 deployment and the November 18 production snapshot (23 forms). All listed in section 22.

## Design details added beyond sources
None (Amazon line). Live code was not re-read in this pass; facts come from the prep doc, the research flow trace (code read December 2, 2026), session facts and chat text.
