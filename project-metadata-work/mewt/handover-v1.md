# Handover, version 1 (mewt)

## Files and sizes (bytes)
README 3616; 00-context 2845; 01 bank statements 19144; 02 onboarding 20916; 03 log pipeline 22206; 04 SAM 18021; glossary 5397. Folder: project-metadata/mewt.

## Lint
0 violations (lint with --line mewt over the folder). Number coverage: 0 of 353 prep figures missing.

## Prep points skipped
- Reasons for leaving (Q57 in 01, Q66 in 02, Q73 in 03, Q77 in 04): coaching.
- 00 "Use rule" and 05 "Evidence note": coaching.
- Who-did-what wording (own versus others' work), speeches' first-person phrasing, interview advice.
- Behavioral file name and page numbers: source notes, not included.

## Facts not recorded in any source
Third-party log vendor name; real service names; real statement defect data; exact queue and timeout settings beyond those stated (also in a runbook); cost figure for onboarding and statements; real reason for the rename.

## Design detail added beyond the prep files
None of substance. Only wording that restates prep facts: tables per section, the public meaning of SAM and Firehose, the "no p99" explanation, and that SAM is not a separate deployment engine (from prep). Derived: CAC fall 33.3% (math shown).

## Added in fix round 1
- Design detail added beyond the prep files (all fit the prep numbers and public AWS behavior): claim record states and claim expiry equal to the visibility timeout (02); record version meaning and stale-result drop (02); repair job retry and race rule (02); failure rows for the statement path (01); presigned link meaning (01); penny-drop record fields, hashed key reason and state table (03); Firehose buffer arithmetic with the public 64 MB minimum (03); derived calendar dates for the 19 days (03); non-verification service columns (03); list of recorded manual setup steps (04).
- Sourced outside the prep files: company facts in 00-context (founded 2021, state-run, private and neo banks, QR payments, tier-2 and tier-3 cities, January 2022 launch, SuperPe as a credit-card marketplace) came from research and the owner's pasted company text; the December 2023 note on native Firehose decompression in 03 section 5 came from research (a search snippet only; the claim is kept soft). CAC fall 33.3% is derived with math shown.
