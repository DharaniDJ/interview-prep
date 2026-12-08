# 09. A time you met a tight deadline

Index: [00-index](00-index.md) · Related: [07-agile-and-estimation](07-agile-and-estimation.md), [18-learning-something-new-fast](18-learning-something-new-fast.md)

## 1. The question

- "Tell me about a time you worked against a tight deadline."
- "Tell me about a time you thought you would miss a commitment." (Backup story below.)
- "What did you cut, and why?"

## 2. What the interviewer listens for

- A clear plan with dates, not "I worked late".
- What you cut, and who agreed.
- A safe way to ship: prototype, staged rollout, a check before cutover.
- A real result with a number.
- Honest about what was left for later.

## 3. Best story and source

**The three-week log pipeline (SuperPe).** We paid a third-party tool for logs. My manager asked me to replace it for backend logs in three weeks.
Source: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/03-account-verification-log-pipeline.md` (sections 7 and 13). Numbers there are practice values, based on the 63% in the behavioral PDF. [CONFIRM] before you say them.

## 4. STAR-style answer (about 2 minutes)

**Situation.** "In [CONFIRM: September 2022], our logging bill at SuperPe had become too high. We used a third-party tool for search and retention. We made about [CONFIRM: practice value, 600 GB] of logs a month. My manager wanted the cost lower before the next quarter's budget. We could not lose the ability to investigate production failures."

**Task.** "My manager asked me to replace the tool for backend logs in three weeks. I owned the comparison, the prototype, the pipeline, the schema, the saved queries, the rollout and the runbook. A senior engineer reviewed access and data fields."

**Action.** "I started with users, not tools. I listed [CONFIRM: practice value, twelve] investigations that engineers and support really run. That told me what the pipeline must answer.

I compared Kinesis Data Streams and Kinesis Data Firehose. Streams give more control, but I had three weeks. Firehose handles buffering, scaling and retries for us. I picked Firehose. I had little experience with Firehose and Glue, so I built a small prototype first.

The flow: CloudWatch Logs, a subscription filter, a Lambda that keeps only safe fields, Firehose, then S3. Glue holds the schema. Athena runs SQL. My first query was slow because my layout was too broad. I changed it to service, date and hour partitions.

To cut over safely, I ran both systems side by side and compared hourly counts. [CONFIRM: practice values: low-risk services from day 11, the account-verification service from day 15, a difference under 0.1%, ten replayed incidents.] Then my manager approved the switch."

**Result.** "I delivered it in under three weeks [CONFIRM: 19 days is a practice value]. Logging spend fell about 63%. [CONFIRM: practice values, from about ₹125,000 to about ₹46,250 a month, and P99 query time from about 180 seconds to about 24.] No critical investigation was lost in the cutover."

**Lessons learned.** "Start from the questions people ask, not from the tools. A schema is also a security boundary, so unsafe fields never went in. Partition design controls Athena speed and cost. Replacing a vendor also means alarms, access and training. I added the formal alarms after cutover. Next time I would add them first."

**Safe version (say this until you confirm the numbers).** "I had three weeks to replace a third-party log tool. I chose Firehose for speed, built a prototype, and ran old and new side by side before the switch. I finished in under three weeks, and logging spend fell about 63%. I don't remember the exact day counts. What I know is the order I worked in."

## 5. 30-second version

"At SuperPe, I had three weeks to replace a third-party log tool. I listed the investigations people really run, chose Firehose for speed, built a prototype, then ran old and new side by side with counts. I finished in under three weeks. Logging spend fell about 63%."

## 6. Follow-ups

**"What did you cut?"**
"Formal freshness alarms and a health dashboard. I used manual hourly checks during the dual run and added the alarms in October. I would add them first next time."

**"Why not Kinesis Data Streams?"**
"Streams give longer replay and custom consumers. That was more control than a three-week project needed. Firehose was simpler and cheaper to run."

**"How did you keep sensitive data out of S3?"**
"The Lambda uses a field allowlist. Names, phone numbers, bank account numbers and full provider responses never enter the schema."

**"How did you handle stress?"**
"I broke it into stages: users and prototype, then the pipeline, then security and a load test, then the full side-by-side run and cutover. [CONFIRM: practice day ranges: 1 to 4, 5 to 10, 11 to 14, 15 to 19.] I told my manager at each step."

**"What if the new system had failed?"**
"The old tool stayed on until the cutover. [CONFIRM: the practice pack says the vendor plan ended on a fixed date, so we had a margin.] We could move back until then."

## 7. Backup story

**Rheem: phased delivery under a two-week ask.** See [11-disagree-with-your-manager](11-disagree-with-your-manager.md). It shows how I handle a commitment I do not think I can meet in full: first version on time, second phase after.

For "I missed a deadline": the quality gate launch, missed by about four weeks. See [05-most-difficult-task](05-most-difficult-task.md) and [07-agile-and-estimation](07-agile-and-estimation.md).

## 8. [CONFIRM] in this file

1. Dates (September 2022), 600 GB, ₹125,000 and ₹46,250 are practice values from the prep pack. The PDF only gives "under three weeks" and 63%.
2. Which third-party tool it was. Say "a third-party log tool" until you remember it.
3. The day counts (11, 15, 19).
4. The p99 query numbers (180 to 24 seconds).
5. Say "interactive queries", not "real time". Firehose adds a short buffer delay.
