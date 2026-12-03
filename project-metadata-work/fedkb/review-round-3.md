# Review round 3: fedkb (Federated KB)

Reviewer: separate agent (not the writer, not the round-1 or round-2 reviewer). Short names: 01-1 = 01-ingestion-pipeline-part-1.md, 01-2 = 01-ingestion-pipeline-part-2.md, 02 = 02-self-service-portal.md, 00 = 00-context.md, G = glossary.md, R = README.md. "s" = section number. Line numbers come from the files as read on 2026-12-03.

Read in full: RULES.md; review-round-1/2.md and response-round-1/2.md; coverage-map.md; all six DELIV files; the prep file (all sections, question bank A to P, sections 5 to 9 by heading and spot reads). Live sources read with read-only tools: the Parker code (origin/mainline: prompt constants, config, websocket handler, retrieval service), the ingestion infrastructure package (code search: stack files, pipeline stages), the research store (design doc, repair analysis, overview), public AWS pages. No AWS calls, no sign-in.

## Counts

| Item | Count |
|---|---|
| New open questions | 12 (must: 1, should: 11) |
| Rule violations | 6 (labelled V3-01 to V3-06) |
| Consistency findings | 3 (C3-01 to C3-03) |
| Earlier questions R2-01 to R2-31 | resolved 20, partly 4, not 7 (the "not" items need live metrics, logs or the flag console; they stay with the owner) |
| Earlier "not recorded" items reopened because a source settles them | 3 (R2-05 empty-context prompt, R2-10 metadata-file limit, plus the normalization detail inside R2-04) |
| Earlier rule violations V2-01, V2-02 | resolved 2 of 2 |
| Earlier consistency findings C2-01 to C2-05 | resolved 3 (C2-03, C2-04, C2-05), partly 2 (C2-01, C2-02) |

Checks run:
- Lint (`--line fedkb` on the folder): 0 violations.
- number_coverage.py (prep file against all six DELIV files): 4 of 291 figures missing. All four are speech-length figures (650 words, 4.5 minutes, 840 words). None matters.
- Coverage spot check: 38 coverage-map rows checked against the DELIV text (3.2, 3.3, 3.4, 3.5, 3.8, A9, A11, B13, C1, C15, E4, E8, F2, G1, G12, H3, H5, H8, J4, J14, J17, K1 to K6, L1 to L5, N3, N9, N10, O4, P2 and others). 35 hold. Three do not: L3 (see R3-07), L4 (the row cites "00 s4 (not recorded)", but 00 s4 says nothing about meeting the date; see R3-08) and J4 (the text says an active team is "not defined in any measure", which leaves the question unanswered; it needs the owner, see R2-20).
- Question-bank walk (A1 to P5, 160 questions): every question can be answered from the metadata except L3 and L4 (above) and the owner-held items listed in the earlier-question table.
- Labels: no "not recorded", "design detail", "[...]" tags or "(made up)" appear in any DELIV file. R names both part files (rows for 01-ingestion-pipeline-part-1.md and 01-ingestion-pipeline-part-2.md). The sentence "Parker, the AI assistant" appears in 00, 01-1, 02 and R, but not at the first use in 00, 01-2 and G (see V3-01).

Overall: the files are close to done. The round 2 additions that I spot-checked hold: Lambda timeouts, memory and provisioned concurrency (stack files), the bake-time value of 1, the 900 s defaults, the three-attempt retry settings, the 10 / 4 / 0.41 / 1.16 / 1000 / 0.5 retrieval settings in the Parker code, the 25 documents per call and the 50 MB file limit on the public pages, and the no-consumer finding for the knowledge base table stream (the only stream consumer in the ingestion infrastructure belongs to another table). One round 2 statement is wrong for the live code (R3-01). Three "not recorded" items can be settled from sources.

## Open questions

| ID | Severity | DELIV file and section | Prep reference | Question | What would resolve it |
|---|---|---|---|---|---|
| R3-01 | must | 01-1 s9.5 (intro and step 0); 00 s2 (models bullet and "normalizes each question") | 3.1 Parker, H4 (reopens R2-04) | The text says that for each message the handler first normalizes the query and that retrieval runs on every message. The live Parker code is narrower. The handler skips history and normalization when no conversation id comes with the message. When there is one, it normalizes only if the conversation already holds more than one message, and the normalizer receives the user's message and the recent history, not the message alone. For a first message, the raw message is the search query. Retrieval itself does run for every message after that step, with the normalized or raw query. Which statement should the metadata keep? What is the input of step 0? | Rewrite step 0 and the intro in 01-1 s9.5 and the two sentences in 00 s2: normalization runs only for a follow-up turn, takes the message plus recent turns, and returns a standalone search query; a first turn uses the message as is. Source: the websocket handler (history check, then normalize, then retrieve), read on the main branch. |
| R3-02 | should | 01-1 s9.5 step 8 | 3.1, H4 (reopens R2-05, closed there as "not recorded") | The empty-context behavior is settled by the live Parker code. The answer prompt has one placeholder inside a context tag, filled with the joined chunk text, so an empty retrieval gives an empty string. The prompt has no separate branch for it. Its general rules say to answer briefly, to say so when the information is not enough, and to define an acronym only when the context defines it. Does the text state this? | Add one sentence to step 8: with no chunk above 0.41, the context tag is empty; the prompt then tells the model to say it does not have enough information, and not to define acronyms from general knowledge. Source: the prompt constants file. |
| R3-03 | should | 01-1 s3 (constraints); 01-2 s12 (file size limit row); G | C6, E3 (reopens R2-10) | Both places say a metadata file has "a small size limit" and cite a community post for 10 KB, with an instruction to "check the quotas page". The public Amazon Bedrock S3 data source page states the limit directly: the metadata file must not exceed 10 KB. Can the text state the figure and its source? | Replace "a community post quotes 10 KB; check the quotas page" with "10 KB per metadata file", and add the S3 data source page to the Public references table in G (https://docs.aws.amazon.com/bedrock/latest/userguide/s3-data-source-connector.html). Note that the pipeline's merge of a team's metadata file can grow the file past 10 KB and the pipeline does not check it (already stated in 01-1 s6). |
| R3-04 | should | 01-2 s14 (sentence after the pipeline stage table, line 98) | I2, I4 | "The time-window blockers mean a hotfix cannot start inside those windows without an override." No source shows that an override exists or how it works. The stage file names the two blockers and the bake time only. Is the sentence supported? | State only what the config shows: two inbound time-window blockers on the prod stage (US working hours, a regional availability window). Drop "without an override", or name the source that describes the override. |
| R3-05 | should | 01-1 s3 (constraints) against G (row "Throttling") | C6 (reopens C2-02) | G says Bedrock throttling is "10 documents per call and 10 concurrent ingest and delete calls". 01-1 s3 and 01-2 s22 say the API takes up to 25 documents per call and 10 is the pipeline's batch size. The glossary still carries the old figure. | Change the G row to: calls above the quota, which is 10 concurrent ingest and delete calls per account and Region, plus a rate limit. |
| R3-06 | should | 01-1 s3, s4, s18; 01-2 s18, s20; 00 s4; 02 s18 | K3, L3 (new; coverage row says covered) | Prep L3 says S3 buckets "moved to the next priority, then came back as the main path". The metadata says only that manual upload came first and S3 came next. The design document in the research store lists registering S3 buckets as a P1 story (setup instructions and removal also P1), while upload and delete are P0, and a design comment says the S3 flow is out of scope for phase 1 and is a phase 2 spike. Can the text say that S3 started as a lower-priority, phase 2 item and why it became the main path? | Add to 01-1 s4 (the "Why manual upload came first" paragraph) and 01-1 s18 (source decision row): in the design, manual upload was P0 and phase 1; S3 registration was P1 with a spike planned for phase 2; S3 became the main path once teams with buckets onboarded (18 of 19 knowledge bases). Source: the design document's user-story list and its scope comment. The reason for the change in priority is not in that source; say what the dates show (S3 sync work June 2026, Sync Now July 29). |
| R3-07 | should | 00 s4 or 01-2 s20 | L4 (new; coverage row cites text that is not there) | Whether the project met its date has no sentence in any DELIV file. The coverage row for L4 says "00 s4 (not recorded)", but 00 s4 does not mention it. The files hold a 50 day estimate and dates (design early March, core merged March 18 to 26, bug bash April 16, first prod knowledge base July 16, first traffic July 30), but no target date. Is any target date in a source? I searched the research store and the design document and found none. | Either state in 01-2 s20 that the files hold the estimate and the milestone dates and no committed target date (so on-time cannot be judged), or find a target date. The owner can settle it; no source here does. Fix the coverage row. |
| R3-08 | should | 01-2 s17 ("Reading the workflow and synchronizer figures together") | J7, 6 metrics (reopens R2-11 in part) | The text says about 41% of workflow runs end at "no documents to sync" and that this is above the 39.5% success figure, so the 41% "must cover a different window or measure". That leaves two figures in the same file that cannot both hold on one window. Can the window of the 41% be named? | Needs the workflow's execution metrics (started, succeeded, failed) for July 30 to October 28 and the daily split; stays with the owner. Meanwhile, say plainly that the 41% window is unknown and drop the "must" inference. |
| R3-09 | should | 01-2 s12 (volume skew), s17 (rows "100,731 of 112,426" and "98,101 then 49,053") | E7, J1 | The biggest bucket holds 100,731 files in the Monday listing; the largest knowledge base listed 98,101 objects on October 9. Is that one bucket? If yes, what explains 2,630 more objects a few days later (new uploads)? | One sentence in s17 saying whether the two figures describe the same bucket on different days. Source: the sync log lines "N objects listed" per bucket per run (needs logs; owner). |
| R3-10 | should | 01-2 s16 (first row, "March 2026 (first version of the preprocessor ...)") | C16, H2 | The research overview dates the string-reading PDF and DOCX failure to April 2026, tied to a bug-bash test case; the DELIV row says March 2026. The core pipeline was merged March 18 to 26, so March is possible. Which source gives March? | Check the bug-bash test case and the commit date of the byte-copy change; use the dated source and keep one date in 01-1 s9.1 step 9 and 01-2 s16 and s20. |
| R3-11 | should | 01-2 s16 (status drift row), s22 | D5, J15 (reopens R2-24, still open) | The likely source of the 14,509 failed writes is stated as "likely" with a log query named. Nothing new is available without log access. Is the mechanism claim ("a bucket-synced file never has a document row") supported by code? The research overview marks it "inferred: no such row". | Confirm in the synchronizer's data access code that the status write needs an existing row (a condition check) and that the ingestion step creates document rows for manual uploads only (the ingestion step in 01-1 s9.1 5f suggests so). Then state the mechanism as code fact and keep only the measured split open. |
| R3-12 | should | 01-2 s17, 00 s2 | A12, J20 (reopens R2-21, R2-22, R2-19, R2-20, R2-31) | The figures and states that need live metrics, logs or the flag console stay open: the 143,263 window and counting query; flag ramp, allocation and the second flag's state; per-API call counts with P90 and P99; other buckets' file counts and what counts as an active team; the real October 9 event count; the workflow run counts; the measured split of the 14,509 writes. I searched the research store, the chats and the live code for each; none holds the figure. | Owner reads them with a read-only role: the workflow execution metrics, the service metrics for the four APIs, the Parker response metrics, the sync log lines per bucket, the listener event metric for October 9, and the experiment console. Nothing to change in DELIV until then. |

## Earlier questions (round 2)

| ID | Status | Note |
|---|---|---|
| R2-01 | resolved | Per-Lambda table matches the stack files (manager 30 s, preprocessor and synchronizer 900 s, 1024 MB, scaling flag on). |
| R2-02 | resolved | Retention table filled; no consumer of the knowledge base table stream appears in the ingestion stacks (only the capability registry table stream has one, for another Lambda). |
| R2-03 | resolved | Expiry raises no event; public S3 page listed in G. |
| R2-04 | partly | Retrieval is unconditional per turn (correct), but normalization is conditional (R3-01). |
| R2-05 | partly | All facts present except the empty-context text, which a live source settles (R3-02). |
| R2-06 | resolved | Stage table present. Bake-time value 1 matches the stage file. One unsupported sentence remains (R3-04). |
| R2-07 | resolved | Seven steps, pass rule, wait budget in 01-2 s13. |
| R2-08 | resolved | Caller roles and managed policies in 01-2 s11. |
| R2-09 | partly | Two-pass repair is exact against the repair analysis (98,101 / 49,224 / 24,658 / 24,569 / 49,053 / 49,048 / 5). The extra 42,621 objects in 189,775 and whether the 50,546 orphans were deleted are in no source: the research overview and the repair runbook list "delete orphans" as a step and never record that it ran. Stays with the owner. |
| R2-10 | partly | 25 per call and 50 MB are confirmed on public pages. The metadata-file limit is settled by a public page (R3-03). |
| R2-11 | not | Needs the workflow metrics (R3-08, R3-12). |
| R2-12 | resolved | 6 x 900 + 155 = 5,555 s per task, checked. |
| R2-13 | resolved | |
| R2-14 | resolved | |
| R2-15 | resolved | |
| R2-16 | resolved | |
| R2-17 | resolved | Status counts and theme table present in 02 s16. |
| R2-18 | resolved | 3 + 10 + 5 + 12 + 3 + 2 + 5 + 10 = 50, checked. |
| R2-19 | not | Needs the service metrics (R3-12). |
| R2-20 | not | Needs the sync logs (R3-12). |
| R2-21 | not | Needs the Parker metrics (R3-12). |
| R2-22 | not | Needs the experiment console (R3-12). |
| R2-23 | resolved | Planned two roles against two built permissions, denial redirect, open point on cross-team updates. The "within 15 minutes" statement is derived from the 15 minute cookie, not read from a source; fine as stated. |
| R2-24 | not | Needs the synchronizer logs (R3-11). |
| R2-25 | resolved | |
| R2-26 | resolved | The sync delete step in 01-1 s9.3 states the missing empty-listing guard. |
| R2-27 | resolved | |
| R2-28 | resolved | Dashboard columns, filters and sources table in 02 s5. |
| R2-29 | resolved | Model table in 01-1 s9.5. |
| R2-30 | resolved | |
| R2-31 | not | Needs the listener event metric (R3-12). |
| V2-01 | resolved | No "sync-metadata" left. |
| V2-02 | resolved | 00 s6 no longer names the bullets. |
| C2-01 | partly | See R3-01. |
| C2-02 | partly | Glossary still has the old figure (R3-05). |
| C2-03, C2-04, C2-05 | resolved | |

## Facts added in fix round 2 that I could not support from a source

| DELIV file and section | Text | Finding |
|---|---|---|
| 01-2 s14 | "a hotfix cannot start inside those windows without an override" | No source for an override (R3-04). |
| 01-1 s9.5 step 0, 00 s2 | normalization on every message | Contradicted by the live code (R3-01). |
| 01-2 s16 first row | "March 2026" | The research overview gives April 2026 (R3-10). |
| 01-2 s12 | "SnapStart would help if needed" | Design advice, not a fact from a source. Fine to keep as an option; not a claim about the system. |

Spot checks that held: per-Lambda memory, timeout and scaling; bake time 1 and the prod stage steps; retry settings on both workflow tasks (6 attempts, 5 s, factor 2); queue visibility 720 s, 3 receives, batch 10 and 1 s window; the listener's 512 MB; the sync Lambda's 900 s and 2,048 MB; the two-pass repair figures; 10 retrieved and 4 used, 0.41 threshold, 1.16 glossary factor, 1000 token cap, temperature 0.5; the 25 documents per call, 50 MB and 10 concurrent limits on public pages.

## Rule violations

| DELIV file:line | Text | Rule |
|---|---|---|
| 00:11-13; G:5; 01-2:46 | First use of "Parker" in 00 is the section 2 heading ("The product: the portal and Parker"), and the bullet at line 13 reads "Parker, the AI assistant" after it. In G the row for Parker starts "The AI assistant of ..." (not the phrase). In 01-2 the first use (line 46, "every Parker user") has no phrase. | RULES 4.6: on first use in each file write "Parker, the AI assistant". Put the phrase in the 00 heading or the first sentence of its section, use it in the G row, and in 01-2 at line 46 (V3-01). |
| 01-2:192 ("Figures the data does not support"); 01-2:220 ("'Full lifecycle' is not quite true"); 01-2:289-290 and 02:375-376 rows whose "other figure" is a resume-bullet phrase ("Role-based access control", "Real-time polling", "The whole upload described as asynchronous", "Labels synced, processing and error") | These sentences judge the wording of the resume bullets and prep claims. Section 22 should list conflicting figures only; the facts they rest on stay in sections 6, 9 and 17. | RULES 3.3: no bullet-wording verdicts (V3-02). Keep the facts (708 stuck deletes, no polling, tenant permissions, five manual full jobs) and drop the sentences that grade a claim. |
| 01-2:68, 86, 112, 129 ("the capabilities API", "capabilities APIs") | The name of an internal API of the registry service. | RULES 4.6: use "another API of the same service (the one that lists registered apps)", or similar plain words (V3-03). |
| 01-2:100; 01-1:404; 02:118, 120, 133, 220, 262; G:16, 38 | "T1" and "C" as experiment treatment tags. | RULES 4.3 and 3.7: no flag or experiment names or tags. Say "the treatment group" and "the control group" (V3-04). |
| 01-2:120, 152, 186 ("the repair analysis"); 01-2:287 ("the code review record"); 01-2:169, 172, 173 ("Shared bug table", "Strategy doc estimate", "Design document") | Source notes that name internal documents or records ("the repair analysis does not say ...", "(the code review record)", "Strategy doc estimate"). | RULES 3.7: no source notes that name internal items. State the fact ("whether the orphan cleanup ran is unknown") and in the "How measured" column use generic words ("planning estimate", "bug list") (V3-05). |
| 01-2:261 (timeline) | The row "February 12 to 16, 2026" sits after October 7 and before October 9, out of date order. | Readability, RULES 5 timeline (V3-06). |

Names, aliases, hostnames, account IDs, code review and ticket IDs, package, class, function, table, bucket and Lambda names: none found. Public product names (Kendra, GuardDuty, Macie, Comprehend, Cohere Rerank, Titan, Claude Sonnet, Nova, Cypress, Nightwatch) are allowed. The glossary holds the only URL block. No coaching text found ("what to say", "do not claim" advice) beyond V3-02.

## Consistency findings

| ID | Where | Finding |
|---|---|---|
| C3-01 | G ("Throttling") against 01-1 s3, 01-2 s22 | Documents per call: 10 in G, 25 (API) with a 10 pipeline batch elsewhere (R3-05). |
| C3-02 | 01-2 s17 (41%) against 39.5% | Two figures the text itself says cannot both hold on one window (R3-08). |
| C3-03 | 01-2 s16 first row against the research overview | March against April 2026 (R3-10). |

## Source-gap statements in DELIV text

No DELIV file carries a "not recorded" or "design detail" label. Facts that no source holds are written as plain gap sentences. They are:
- 00 s4: the number of engineers is not stated in the design.
- 01-2 s12: a daily sync cost estimate was not made; cost, upload-to-searchable time and per-stage timestamps are not measured.
- 01-2 s16 and s17: whether the orphan cleanup ran; the 42,621 extra objects in the 189,775 count; the measured split of the 14,509 writes (query not run); no quota request shown.
- 01-2 s17: the 41% window; the 143,263 window; adoption reasons not measured.
- 01-1 s9.3a: how many teams set up bucket access without help was not measured.
These match the "needs the owner" items above and are reasonable as plain facts once V3-05 is applied.
