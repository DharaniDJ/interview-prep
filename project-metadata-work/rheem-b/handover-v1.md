# Hand-over, version 1 (rheem-b)

## Files and sizes
| File | Bytes |
|---|---|
| project-metadata/rheem/02-e2e-test-framework.md | 50535 |
| project-metadata/rheem/03-regression-pipelines.md | 43920 |
Work files: term-map.md, extra-terms.txt, allow-terms.txt (NOT_RUN, UiAutomator2, JenkinsPipelineUnit), coverage-map.md.

## Lint
`lint_metadata.py --line rheem-b` on both files: 0 violations. `--camel` shows no flagged tokens. number_coverage.py: 12 of 444 figures not in DELIV, all section cross-references (3.6, 3.7), word counts of speeches (150, 700) or the "150 tests" figure, which was then added to 02 section 9.10.

## Prep points skipped and why
- Ownership and coaching: who built what and the per-person split (L1, N2, I1), "Things only you can answer", the review logs, safe-mode speech wording. Marked "skipped: ownership or coaching" in the coverage map. The facts the review logs fixed are in the text.
- The spoken answers were not copied; the facts behind them were written.

## Facts not recorded in any source
- Real counts of benches, bench pools, phones and models; the flash tool name; the lab layout (one PC per several benches is stated as the design reason only).
- A real cross-layer bug the framework found (no source records one; the Wi-Fi reconnect example is only an illustration of the bug class).
- The real number of firmware releases that ran on the new pipeline.
- Real time limits from requirements; real time per test; tests per night.
- Dates of incidents (clock mistake, Monday-night deploys, false pass, library breakage).
- Whether the cloud regression later became a hard gate.
- Language choice, simulator builder and the no-deploy window are in the prep as model facts; stated as such without a separate source.

## Design details added beyond the prep files (rule 3.4)
- Public definitions: what QoS 1 means; that Jenkins stash is for different agent workspaces; Groovy sandbox meaning; build discarder; Jenkins shared library layout (vars and source folders, from the prep's own text).
- Derived math: 440 h + 55 h = 495 h for QA test-writing effort (5 x 8 h x 11 weeks, plus about 5 h x 11 weeks of Jama time), from the prep's own review log; bench-lane math kept as in the prep.
- Glossary rows and a public references table (Appium, MQTT, Eclipse Paho, Jenkins shared libraries, declarative syntax, JenkinsPipelineUnit links), added as reference.
- Section 22 tables list figure differences found inside the prep (for example "2 or 3 in 100" versus 2.5; 525 versus 495 hours).
- Top-level and full-model files differ only in the safe-mode layer and two heading labels; no figure differs between them.
