# SuperPe (Mewt): session facts

Source session: the Mewt chat, 2026-11-04 to 2026-11-08 (5 user messages). Portfolio chat mentions are noted where they apply.

## Confirmed by the user

| Date | Fact | Label |
|---|---|---|
| 2026-11-04 | Company: SuperPe, previously Mewt, Bengaluru. Role: Software Engineer, May 2022 to Nov 2022. | [you said] |
| 2026-11-04 | Four resume bullets: Bank Statements, Onboarding (SNS/SQS), Account Verification log pipeline, Backend Monorepo AWS SAM (wording in `00-overview.md`). | [you said] |
| 2026-11-04 | Worked at Mewt/SuperPe from May 2022 to Nov 2022. | [you said] |
| 2026-11-04 | Full-time. | [you said] |
| 2026-11-04 | Team around 15 including interns. | [you said] |
| 2026-11-04 | Answers 4 to 9 (real technologies and service names, four statement defects and fixes, latency values, conversion and CAC values, logging vendor/bills/query times, SAM counts and setup measurements): "come up with some realistic stories / values". So these are invented for practice, not confirmed facts. | [you said] |
| 2026-11-04 | Gave the behavioral PDF (Amazon_behavioural_dj.pdf) as a reference for anything missing. | [you said] |
| 2026-11-05 | Asked for resume bullets with proper metrics, costs and numbers that sound technically challenging, using an action-verbs PDF. | [you said] |
| 2026-11-08 | "i want p99 to be considered as metrics". | [you said] |
| 2026-11-04 | Company context text pasted: Mewt unifies accounts from state-run, private and neo banks for MSMEs; proprietary QR code; founded 2021; SuperPe is India's first credit-card-focused marketplace. | [you said] |

## Corrections made during prep (wrong, then right)

| Topic | First (wrong or unsafe) | Corrected to | Label |
|---|---|---|---|
| Conversion and CAC | Your bullet: install conversions up 200%, CAC down 80% | Removed. The prep found no support for the 200% and 80%. Team values used instead: activation 8% to 12% (50% up), CAC 375 to 250 INR (33% down). Backend speed is not linked to pre-install conversion. | [prep] |
| PDF library | PDF names both XHTML2PDF and PyPDF2 | XHTML2PDF kept; PyPDF2 edits existing PDFs and does not render HTML tables well. The old path was Pandas plus Matplotlib PDF backend. | [prep] |
| Penny-drop control | PDF says "leaky bucket" | Idempotency lock: conditional DynamoDB record with `expiresAt`; TTL only cleans later. Also do not repeat the older "thousands of dollars" claim. | [prep] |
| Athena timing | PDF says "real time" | Interactive, not real time; Firehose adds a 2 to 5 minute delay. | [prep] |
| Logging cost | "AWS logging costs reduced 63%" | "Logging spend": a third-party tool was removed; CloudWatch ingestion stayed. Vendor name unknown; say "a third-party log tool". | [prep] |
| Logging timeline | PDF treats it as an early team problem | Placed in September 2022 for timeline consistency. | [prep] |
| Statement latency | PDF: 100 ms to 60 ms | Kept 5.0 to 3.0 s (p95) and 8.0 to 4.8 s (p99); same 40%. | [prep] |
| Parquet | First draft allowed claiming Parquet | Claim Parquet only if a transform Lambda existed; final: gzip JSON, Parquet is a next step. | [prep] |
| Firehose in 2022 | | Lambda needed because Firehose lacked native CloudWatch decompression. Public AWS announcement of that feature is dated December 2023, which supports this. | [prep]; [public] |
| Tracing | "Cross-service tracing" | Use "evidence-led" unless distributed tracing really existed (correlation IDs are what the prep describes). | [prep] |
| SAM imports | | Import stateful resources through plain CloudFormation, not SAM. | [prep] |
| Resume p99 for SAM | | No p99; median plus worst observed. | [prep] |

## Ownership facts

| Fact | Label |
|---|---|
| You are the Software Engineer on all four bullets. | [you said] |
| Treat conversion and CAC as team results. | [prep] |
| Bank statements: you took the four defect groups for two sprints; senior engineer reviewed the second release. | [prep] |
| Onboarding: you own the backend event flow, worker, tests, monitoring. Mobile, product steps, copy, acquisition belong to others. | [prep] |
| Log pipeline: you own comparison through runbook; manager approved cutover; senior engineer reviewed IAM and fields; backend on-call owns it afterward. | [prep] |
| SAM: you proposed and piloted; migrated 3 services; two owners migrated their own; 5 of 7 total. | [prep] |
| The project team members and roles are "realistic practice details". | [prep] |

## Numbers the user gave or approved

| Number | Label |
|---|---|
| 50% API response time reduction (original bullet) | [you said] |
| 63% logging cost reduction; under 3 weeks (original bullet) | [you said] |
| "Over 50%" provisioning cut (original bullet) | [you said] |
| 200% conversion and 80% CAC (original bullet) | [you said] but the prep removed them as unsupported |
| P99 should be used as a metric | [you said] |
| All other numbers (p95/p99 values, ticket counts, INR amounts, volumes, setup times) | You asked for invented values; [prep] practice values. Not approved as measured. |

The prep says these come from your behavioral PDF (not re-checked by me): 40% statement gain (100 ms to 60 ms), onboarding average 200 to 100 ms, full onboarding 10 to 6 min, logging 63%, logging deadline under three weeks. [prep]

## Open questions still unanswered

| Question | Status |
|---|---|
| Real service names, real stack, vendor name of the third-party log tool | Not found. You chose invented values. |
| Real four statement defects and causes | Not found; invented. |
| Real latency endpoint, percentile and values | Not found; invented. |
| Real definitions for conversion and CAC | Not found. |
| Real logging bills and query times | Not found. |
| Real SAM service count and setup measurements | Not found. |
| Project dates and order | Prep assumes a sequential order. Unconfirmed. |
| Who your approvers and teammates were | Unconfirmed. |
| The prep says the final resume bullets need confirmation of p99 values before submission | Open. |
| Reason for leaving after about six months | Left as "use your real reason". Open. |
| Exact SuperPe wording on the portfolio | The portfolio chat says SuperPe bullets were set to your one-page resume PDF wording and numbers; the exact text is not in that chat. Not found. |
| Whether the Mewt to SuperPe rename was verified | Prep says LinkedIn blocked automated reading; not confirmed publicly. |

## Session log

| Date | Asked | Produced |
|---|---|---|
| 2026-11-04 19:07 | Explain each resume bullet as spoken STAR answers with lessons, all likely questions, reviewer loop; use company context and web | Public research; four draft files; three review rounds with many [CONFIRM] gaps |
| 2026-11-04 20:14 | Use the behavioral PDF; worked May to Nov 2022, full-time, about 15; invent realistic stories and values | Pack rewritten from the PDF; passed technical, story and final reviews ("PASS ALL"); read-me plus four story files |
| 2026-11-05 18:21 | Bullets with metrics, costs, strong verbs (attached action-verbs PDF) | Four bullets using Overhauled, Engineered, Designed, Standardized |
| 2026-11-08 02:18 | Use p99 as metrics | Four bullets with p99; SAM keeps median; saved as `05-final-resume-bullets.md` |
| Portfolio chat (about 2026-11-09) | Update the GitHub portfolio from the pinned chats | SuperPe bullets updated to resume wording and numbers; Amazon-internal names removed (the SuperPe text itself is not shown) |

Memory notes (2026-11-04 and 2026-11-05 history files) agree with this log: they record the full-time, 15-person, May to Nov 2022 facts, the PDF-based rewrite, the removal of the 200% and 80% claims, and the four polished bullets with practice values that you must confirm. [prep]
