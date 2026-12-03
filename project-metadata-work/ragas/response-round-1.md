# Response round 1: ragas

Sources read this round, read-only: the evaluation Lambda and assistant packages on origin mainline (code and dataset history), saved code reviews, saved docs, public AWS and model pages. No AWS credentials were available, so logs, quotas and pipeline history were not read.

| ID | What changed | Where | Status |
|---|---|---|---|
| R1-01 | Added the knowledge base queried, the test order and the fact that the test does not wait for sync | 01 s5.1, s9.1 | resolved (whether the three tests run in sequence is in "not recorded" below) |
| R1-02 | Added the ingestion pipeline: sources, trigger, deploy contents, steps, knowledge base setup | 01 s5.1 | resolved |
| R1-03 | Defined the streak counts; said 112 has no recorded unit and cannot be rebuilt from 66 | 01 s9.4, s9.7 | not recorded in any source |
| R1-04 | Gave the code dates (first reranking code 9 Mar 2026, flag 15 Apr, removal 22 Oct) and the 100% month | 01 s9.7 step 3 | not recorded in any source (rollout percent before the last month) |
| R1-05 | Added before and after tables for both queries with all five metrics and the reason the chunks missed | 01 s9.7 | resolved (chunk text and ranks are not recorded) |
| R1-06 | Listed code changes in both windows; said which queries failed is not in the sources | 01 s9.7 | not recorded in any source |
| R1-07 | Added the failure-path table: NaN, timeouts, refusal, empty context, Lambda limit | 01 s9.3 | resolved |
| R1-08 | Added the reused and evaluation-only table | 01 s5.2 | resolved |
| R1-09 | Added data Lambda run time 44 to 56 s | 01 s12 | resolved |
| R1-10 | Added 49 of 82 first-run passes and 33 of 82 after a re-run | 01 s9.4 | resolved |
| R1-11 | Replaced the conflict row: both figures are two metrics of one run; added full before and after table | 01 s9.7, s22 | resolved |
| R1-12 | Added rows for the fix effect and the 11 golden-set edits; defined the summary block | 01 s17, 00-context | resolved |
| R1-13 | Defined the launch summary block, its share (95.4%) and that it is counted | 00-context, 01 s12 | resolved (the query it sends is not recorded) |
| R1-14 | Added a worked golden row and three rule outcomes | 01 s6 | resolved |
| R1-15 | Added the full edit history from the dataset history (11 edits) | 01 s6 | resolved |
| R1-16 | Added the placeholder table with dates and values | 01 s9.2 | resolved |
| R1-17 | Said the per-metric split is not in any source | 01 s9.3 | not recorded in any source |
| R1-18 | Added public prices and the arithmetic ($1.96) and monthly runs | 01 s12 | resolved |
| R1-19 | Described the pacing floor: 5 batches, 4 waits, at least about 4 minutes | 01 s9.3 | resolved |
| R1-20 | Said the values are in the generated pipeline structure; defaults not recorded | 01 s14, s22 | not recorded in any source |
| R1-21 | Explained consistent revisions and the coverage step | 01 s14 | resolved |
| R1-22 | Fixed the manual approval contradiction; override procedure and count not in sources | 01 s4, s9.1 | not recorded in any source |
| R1-23 | Added log, encryption, golden-set trust and guardrail facts | 01 s11 | resolved (log contents not recorded) |
| R1-24 | Said tools may be offered if a gateway address is set; no tool call recorded | 01 s9.2 | not recorded in any source |
| R1-25 | Made an incident row; details of what was skipped are not in the sources | 01 s16 | not recorded in any source |
| R1-26 | Described the report setup and said it has no date | 01 s13 | resolved |
| R1-27 | Added the public GA date (20 Mar 2025) against the preview reason | 01 s9.5, s22, glossary | disagree: the public record says generally available before the decision |
| R1-28 | Gave the evidence known in Jan 2026 and the Sep 2025 noise figure | 01 s9.6 | resolved |
| R1-29 | Derived the 0.03 and 0.06 from per-query spread | 01 s9.6 | resolved (derived, not measured) |
| R1-30 | Added the design of the 10-run Nova test | 01 s9.5 | resolved |
| R1-31 | Added Lambda cost arithmetic and the early estimate formula | 01 s12 | resolved |
| R1-32 | Stated that the quota is not recorded | 01 s3 | not recorded in any source |
| R1-33 | Added the Sonnet 4 against 4.6 means | 01 s9.8 | resolved |
| R1-34 | Added notebook inputs and softened the prediction claim | 01 s9.9 | resolved |
| R1-35 | Said no design exists; added the strategy aim and counts | 01 s9.10 | resolved |
| R1-36 | Added dated steps and the early pass counts | 01 s14 | resolved |
| R1-37 | Added missing timeline events | 01 s20 | resolved |
| R1-38 | Added scale facts; team size and document counts stated as not recorded | 00-context | resolved |
| R1-39 | Added decision rows for temperature, embeddings, RAGAS pin, token cap, chunk counts | 01 s18 | resolved |
| R1-40 | Stated the embedding model and what the calls are; counts not recorded | 01 s9.3 | resolved |

## Rule breaches

All 12 fixed: ownership and credit text (s3, s9.4, s9.5, s15, s18, 00-context), the experiment name (s9.7, s22), the tag-like label (s22), the guardrail version (s8, s9.7), interview advice (s17, s21), the README bullet verdicts and rewritten bullets (replaced by a neutral list of facts), and the approval inconsistency (s4). Lint: 0 violations.

## Design details added

None beyond sourced facts. Derived figures (0.02 to 0.03 noise, Lambda cost check, monthly runs) show their arithmetic. Public facts used: RAGAS library defaults, Bedrock evaluation availability, model prices.

## Not recorded after searching code and docs

Test order inside the approval workflow, rollout percent before the last month, the unit of 112, per-metric judge calls, override count and procedure, judge quota, tool use in evaluation answers, what the early-2026 ingestion bug skipped.
