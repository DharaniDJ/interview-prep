# Plan review, round 0

Verdict: **ready with changes**. Plan and RULES.md match the request. Must-fix items are line sizing (Rheem, Infor) and weak bars.

Sizes read: fedkb prep 87 KB, ragas 58 KB, dbrd 96 KB, rheem 205 KB (+ full-model 177 KB), mewt 103 KB, infor 511 KB (00: 43, 01: 124, 02: 114, 03: 123, 04: 107). RULES.md is 17 KB and exists.

| ID | Sev | Area | Finding | Suggested change |
|---|---|---|---|---|
| P-01 | must | Rheem size | Rheem line reads ~380 KB (prep + full-model) and writes 5 project files. Context will run out in v1. Relation of full-model/ to the main files is not stated. | Say which wins on conflict and whether full-model is a superset. Split in two lines: rheem-a (00, 01), rheem-b (02, 03), same pattern as Infor. |
| P-02 | must | Infor size | infor-a reads ~280 KB, infor-b ~230 KB, each ~115 KB per project. Still too big for 75 min. | Use 4 Infor lines (one per project; 00-overview read by all). infor-a keeps README/00-context/glossary. |
| P-03 | must | Bars | Bar "file exists" proves nothing. A stub passes. | Bar for v1: handover-v1.md plus lint "0 violations" pasted, plus coverage-map.md with no uncovered row. Fix rounds: response file lists every review ID with a status. |
| P-04 | must | Round numbering | Plan says rounds 2-4, RULES says N=1..3 and "fix round 3". The third response is never reviewed. | Fix one scheme: reviews R1-R3, responses R1-R3. State that the third response is checked only by lint plus the integrator. |
| P-05 | should | Coverage check | Reviewer spot-checks 30 map rows. Prep docs hold hundreds of numbers; the map can be right at heading level and still miss figures. | Add a script that extracts every number and question number from each prep file and greps the DELIV text. Reviewers run it and list misses. |
| P-06 | should | Integrator | Mechanical replacement after round 3 can break sentences or meaning, and nobody reviews after it. | Integrator logs every replacement, then re-runs lint. Keep replacements to a reviewed term map. Spot-read 10% of changed lines. |
| P-07 | should | Infor cross-file | infor-a's README lists infor-b's files. Two writers, one folder. Nobody checks Infor as a whole. | Integrator checks Infor README against actual files. One reviewer reads all Infor files for the overview. |
| P-08 | should | Open questions | Amazon "not recorded" facts may stay open after 3 rounds. The owner asked that open questions be addressed. | Add a final list "unresolved, needs owner" in the integrator output (final-lint.md). Writers must try live code first. |
| P-09 | should | Rule 4.2 too strict | Dropping all names may flatten the rendering path (Dynamic BRD) into vague text. | Keep the rule, but require each flow step to give component job, input, output and the key condition. Reviewer asks for "which step decides X". |
| P-10 | should | Rule 4.6 / "Parker" | Parker is Amazon-internal. Assumption 3 keeps it. The owner banned Amazon-specific terms. | Keep, but confirm in the final summary to the owner. Add "the AI assistant" on first use. |
| P-11 | should | Non-Amazon additions | Rule 3.4 lets writers add public tool behavior. This can drift from the prep story. | Only add if it does not contradict prep. List additions in the handover so reviewers check them. |
| P-12 | should | Loose leaks | Lint cannot catch internal names written as plain words (e.g. team nicknames, product code names in lowercase). | Reviewers read the first and last 10% of every file for such words. Add the term map of Amazon lines to the lint list as lowercase matches. |
| P-13 | should | Load | 7 writers at once under memory WARN. | Start Amazon lines and mewt first, then the Infor and Rheem lines as slots free. |
| P-14 | could | Assumption 1 | "Prep doc as is" is read as "never edit". Fine. The owner may also mean the metadata matches the prep doc's figures. | Covered by section 22 (different figures). Keep. |
| P-15 | could | Assumption 2 | Research folder keeps internal IDs. | Fine. Add the README note, and mention it stays on the laptop only. |
| P-16 | could | Round 0 gap | The lint must exist before round 1. | Gate round 1 on: lint selftest passes and extra alias list exists. |

Risks: none of these edit prep docs. Not checked: lint script behavior, research folder content, full-model vs main diff.
