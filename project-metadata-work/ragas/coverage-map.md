# Coverage map: ragas

Prep file: ragas-evaluation-gate.md. DELIV file F1 = the project file, split in two: 01-ragas-evaluation-gate-part-1.md holds F1 sections 1 to 9 and 01-ragas-evaluation-gate-part-2.md holds F1 sections 10 to 22 (section numbers are unchanged). README = README.md, CTX = 00-context.md.

| Prep file | Section heading or question | Topic in plain words | Where covered | Status |
|---|---|---|---|---|
| ragas-evaluation-gate.md | Title and resume bullet | The bullet and its wording | README (bullet and differences) | covered |
| ragas-evaluation-gate.md | Speaker line | Who speaks | n/a | skipped: ownership or coaching |
| ragas-evaluation-gate.md | Note about [CONFIRM] items | Open items list | F1 section 19, 22 | covered |
| ragas-evaluation-gate.md | 0. Read this first: the bullet vs the evidence | Bullet parts versus facts; 15 not 30; Nova first judge only; fallback; pipeline scope | README; F1 sections 1, 9.5, 9.6, 17 | covered |
| ragas-evaluation-gate.md | 0. Who built what, CR counts and credit | Ownership and CR counts | n/a | skipped: ownership or coaching |
| ragas-evaluation-gate.md | 0. Suggested accurate bullets | Two safer bullets | README | covered |
| ragas-evaluation-gate.md | 1. The 60-second version | Short summary of the project | F1 section 1 | covered |
| ragas-evaluation-gate.md | 2. Main STAR speech: Situation | Portal, Parker, shared docs, notebook by hand | F1 sections 2, 3; CTX | covered |
| ragas-evaluation-gate.md | 2. STAR: Task | Automatic gate, prod prompt, launch date, four-week miss | F1 sections 2, 3, 14 | covered |
| ragas-evaluation-gate.md | 2. STAR: Action | Two container Lambdas, judge, Nova instability, Claude, pass rule, Java test, retry | F1 sections 5, 9.1 to 9.6 | covered |
| ragas-evaluation-gate.md | 2. STAR: Result | 500 runs, cost, 40 percent pass, 100-day streak, fix | F1 sections 9.7, 12, 17 | covered |
| ragas-evaluation-gate.md | 2. STAR: Lessons learned | Three lessons | F1 section 21 | covered |
| ragas-evaluation-gate.md | 3.1 The two Lambdas | Runtime, memory, timeouts, buckets, accounts | F1 sections 5, 6, 8 | covered |
| ragas-evaluation-gate.md | 3.2 The judge timeline | Judges and dates | F1 section 9.5, 16, 20 | covered |
| ragas-evaluation-gate.md | 3.2 Who changed the judge | Authors of judge changes | n/a | skipped: ownership or coaching |
| ragas-evaluation-gate.md | 3.3 The pass rule, in code | Rule per query | F1 sections 7, 9.3 | covered |
| ragas-evaluation-gate.md | 3.4 The retry logic, in code | Retry once, cap 6, 3 step retries | F1 sections 7, 9.4 | covered |
| ragas-evaluation-gate.md | 3.5 The 100-day red streak, step by step | Streak facts, drift, fix, effect, trigger, caveat | F1 section 9.7 | covered |
| ragas-evaluation-gate.md | 3.6 After the fix | Sonnet 4.6, Opus judge, passes, red again | F1 section 9.7 | covered |
| ragas-evaluation-gate.md | 3.7 Other red streaks | 52-day and 30-day streaks | F1 sections 9.7, 16 | covered |
| ragas-evaluation-gate.md | 4. Question bank A1 | What is RAGAS | F1 section 9.3 | covered |
| ragas-evaluation-gate.md | 4. A2, A3 | Five metrics, answer correctness | F1 section 9.3 | covered |
| ragas-evaluation-gate.md | 4. A4, A5, A6, A7 | Why correctness, fallback, wrong answers pass, embeddings | F1 section 9.3 | covered |
| ragas-evaluation-gate.md | 4. A8 | RAGAS versus Bedrock Evaluations | F1 sections 9.5, 18 | covered |
| ragas-evaluation-gate.md | 4. A9, A10, A11, A12 | Judge problems, temperature, human check, drift | F1 sections 9.5, 13 | covered |
| ragas-evaluation-gate.md | 4. A13, A14, A15 | Why Nova, Opus family, earlier signal | F1 sections 9.5, 18, 21 | covered |
| ragas-evaluation-gate.md | 4. B1, B2, B3, B5 | Architecture, two Lambdas, container, ARM64 | F1 section 5 | covered |
| ragas-evaluation-gate.md | 4. B4 | Lambda versus Fargate | F1 sections 12, 18 | covered |
| ragas-evaluation-gate.md | 4. B6 | Beta only | F1 section 5 | covered |
| ragas-evaluation-gate.md | 4. B7, B11 | Matching production, parity test | F1 sections 9.2, 9.7, 13, 19 | covered |
| ragas-evaluation-gate.md | 4. B8 | CSV versus metrics | F1 sections 9.8, 18 | covered |
| ragas-evaluation-gate.md | 4. B9 | Fixed key overlap | F1 sections 9.2, 10, 19 | covered |
| ragas-evaluation-gate.md | 4. B10 | No retry on judge client | F1 section 10 | covered |
| ragas-evaluation-gate.md | 4. C1, C2 | Why 0.75, per query | F1 section 9.6 | covered |
| ragas-evaluation-gate.md | 4. C3, C4, C5 | Probability, better rule, detectable drop | F1 section 9.6 | covered |
| ragas-evaluation-gate.md | 4. C6, C7, C8, C9, C10 | Retry design, rescue rate, cap, stacked retries, std dev | F1 sections 9.4, 10 | covered |
| ragas-evaluation-gate.md | 4. C11 | Lowering the bar | F1 section 9.6 | covered |
| ragas-evaluation-gate.md | 4. D1, D3 | Golden set content and size | F1 sections 6, 12 | covered |
| ragas-evaluation-gate.md | 4. D2 | Who wrote ground truth | F1 section 13 | covered |
| ragas-evaluation-gate.md | 4. D4, D5 | One domain, blind spot; the tag-skipping ingestion bug | F1 sections 13, 16, 22 | differs: see section 22 |
| ragas-evaluation-gate.md | 4. D6 | PII | F1 sections 3, 11 | covered |
| ragas-evaluation-gate.md | 4. D7, D8 | Ground-truth freshness and edits | F1 section 13 | covered |
| ragas-evaluation-gate.md | 4. D9 | Reading faithfulness versus correctness | F1 section 9.8 | covered |
| ragas-evaluation-gate.md | 4. E1, E2, E3 | Where it runs, why ingestion pipeline, what it protects, test order and sync reliability | F1 sections 5.1, 9.1, 10, 18, 19 | covered |
| ragas-evaluation-gate.md | 4. E4 | A bad change stopped | F1 sections 13, 17 | covered |
| ragas-evaluation-gate.md | 4. E5 | Cross-pipeline blocking | F1 section 9.7 | covered |
| ragas-evaluation-gate.md | 4. E6 | CDK wiring | F1 section 14 | covered |
| ragas-evaluation-gate.md | 4. E7, E8, E9 | Failure handling, overrides, mandatory | F1 sections 4, 9.1, 15 | covered |
| ragas-evaluation-gate.md | 4. E10 | Docs blocking code, ticket | F1 section 15 | covered |
| ragas-evaluation-gate.md | 4. E11 | Why an integration-test approval step | F1 section 18 (decision row 'Pipeline mechanism') | covered |
| ragas-evaluation-gate.md | 4. E12 | 100 days and ownership | F1 sections 9.7, 15 | covered |
| ragas-evaluation-gate.md | 4. F1, F2, F3 | Timeouts, other fixes, pacing | F1 section 10 | covered |
| ragas-evaluation-gate.md | 4. F4, F5 | Scale and Bedrock outage | F1 sections 9.10, 10 | covered |
| ragas-evaluation-gate.md | 4. F6 | Alarms | F1 section 15 | covered |
| ragas-evaluation-gate.md | 4. G1, G2, G3, G4 | Cost per run, per decision, design effect, Nova | F1 section 12 | covered |
| ragas-evaluation-gate.md | 4. H1, H2, H3 | Security, wildcards, injection | F1 section 11 | covered |
| ragas-evaluation-gate.md | 4. I1, I3 | Origin of requirement, threshold sign-off | F1 section 3 | covered |
| ragas-evaluation-gate.md | 4. I2 | Proof quality dropped | F1 sections 2, 13 | covered |
| ragas-evaluation-gate.md | 4. I4, I5 | Out of scope, registry content | F1 section 3 | covered |
| ragas-evaluation-gate.md | 4. J1, J2, J3 | Deadline, slip, cuts | F1 section 14 | covered |
| ragas-evaluation-gate.md | 4. K1 | Who did what | n/a | skipped: ownership or coaching |
| ragas-evaluation-gate.md | 4. K2 | Disagreement on manual review versus full delivery | F1 section 18 | covered |
| ragas-evaluation-gate.md | 4. K3 | Getting acceptance of a blocking gate | F1 section 14 | covered |
| ragas-evaluation-gate.md | 4. L1 | Dive Deep story: facts of the diagnosis | F1 section 9.7 | covered |
| ragas-evaluation-gate.md | 4. L2, L5 | Mistake and trust: facts about Nova test and replacement | F1 section 9.5 | covered |
| ragas-evaluation-gate.md | 4. L3, L4 | Frugality and standards facts | F1 sections 5, 12, 13 | covered |
| ragas-evaluation-gate.md | 4. L6 | Pushback on skipping failed batches | F1 section 10 | covered |
| ragas-evaluation-gate.md | 4. L7, L8, L9 | Shared library choice, later maintenance, alarms gap | F1 sections 15, 18, 20 | covered |
| ragas-evaluation-gate.md | 4. L (all) | Leadership-principle framing and interview advice | n/a | skipped: ownership or coaching |
| ragas-evaluation-gate.md | 4. M1, M2, M3 | Bullet versus facts | README; F1 sections 9.5, 17 | covered |
| ragas-evaluation-gate.md | 4. M4 | 40 percent pass rate | F1 section 17, 21 | covered |
| ragas-evaluation-gate.md | 4. M5 | Prompt bug timing and earlier decisions | F1 section 9.7 | covered |
| ragas-evaluation-gate.md | 4. M6 | What to do differently | F1 section 21 | covered |
| ragas-evaluation-gate.md | 4. N1, N2 | Federated KBs, multi-turn and tools | F1 sections 9.10, 19 | covered |
| ragas-evaluation-gate.md | 5. Technical notes: Architecture | Pipeline diagram | F1 section 5 | covered |
| ragas-evaluation-gate.md | 5. Components | Component table | F1 section 5 | covered |
| ragas-evaluation-gate.md | 5. Decisions and tradeoffs | Decision table | F1 section 18 | covered |
| ragas-evaluation-gate.md | 5. Known gaps | Ten gaps | F1 section 19 | covered |
| ragas-evaluation-gate.md | 6. Metrics with justification: metrics 1 to 32 | Numbers with meaning and method | F1 sections 12, 17 | covered |
| ragas-evaluation-gate.md | 6. What a 15-query set can and cannot show | Noise and detectable drop | F1 section 9.6 | covered |
| ragas-evaluation-gate.md | 6. Do not claim | Claims not supported | F1 section 17 | covered |
| ragas-evaluation-gate.md | 6. How to say it column | Interview wording | n/a | skipped: ownership or coaching |
| ragas-evaluation-gate.md | 7. Review log | History of review rounds | n/a | skipped: ownership or coaching |
| ragas-evaluation-gate.md | 8. Things only you can answer: answered items 1 to 7 | Stakeholder and cause answers | F1 sections 9.7, 14 | covered |
| ragas-evaluation-gate.md | 8. Still open items 8 to 13 | Open questions about ticket, backbone story, price, day-100 timing, flag removal, alarm ticket | F1 sections 15, 12, 19, 22 | differs: see section 22 |
| ragas-evaluation-gate.md | 9. Sources | List of source documents | n/a | skipped: ownership or coaching |
| ragas-evaluation-gate.md | Fix round 1 additions | Ingestion pipeline, golden-set history, worked row, placeholders, failure paths, before and after | F1 sections 5.1, 5.2, 6, 9.2, 9.3, 9.7 | covered |
