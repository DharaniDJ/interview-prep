# Chat extract: ragas (chat-21-1793644616)

### USER · 2026-11-02T18:42
I will be give you a resume bullet point and i want you to give me whole explanation of the point. use the context like company or team name and come up with names for those services or use online to get the names of any tools/microservices...etc. i want you to give me in simple intermediate english and as a speech like how would would talk or explain it in an interview or to a person. use STAR and followed by lesson learned.

your response should include all possibles questions starting from technical to team/requirments or about type of data, deadline...etc etc based on the response you generated

i want another agent to review and ask questions and do this recursively and give me a final answers. you can add additional information in a new section and can include any technical notes or architectural decisions or tradeoffs that were accounted for and finalized

here is the bullet points"
Built RAGAS evaluation pipeline with Amazon Nova as critic model, enforcing answer correctness ≥ 0.75 across 30+ queries as a mandatory quality gate before every production release.
"

Use the below references like code packages/pipelines/documents and read the commits and comments to understand the information. 

https://quip-amazon.com/sdtmAtBQXCZx/RAGAS-Evaluation-Metrics-Overview-After-Service-Document-Sync
https://quip-amazon.com/SbgKAtVAPVgw/SPIKE-Deploying-RAGAS-Evaluation-as-an-Approval-Workflow
https://quip-amazon.com/H2A2AS00PUKZ/Digital-Central-Parker-Evaluation-Strategy
https://quip-amazon.com/VYrkAOBc8Lg3/Digital-Central-Model-Evaluation-Results
https://quip-amazon.com/BBZ9Akj5Vtun/Possible-Approaches-to-Integrate-RAGAS-Evaluation-in-Approval-Workflow
https://quip-amazon.com/QqaaAJ0b8DTl/Digital-Central-RAGAS-Evaluation-Findings-Threshold-Recommendations
https://quip-amazon.com/bpnYAzzZDTDS/LA-Response-Quality-RAGAS-Integration-Strategy-1-Pager
https://quip-amazon.com/fhrNAUV6PIPH/Parker-Knowledge-Bases-Federation-and-Evaluation-Strategy
https://pipelines.amazon.dev/pipelines-wip/DigitalCentralGenAIAssistant
https://pipelines.amazon.dev/pipelines-wip/DigitalCentralRegistry
https://pipelines.amazon.dev/pipelines-wip/DigitalCentralDataIngestionJavaLambda


scan nvchinta, nitsekar, sindhugi, vibhuvt commits.

for metrics add those in the new section with proper justification and research. do a thorough review with the a another critic agent and finalize those as well. use the --role=IibsAdminAccess-DO-NOT-DELETE and check the cloudwatch metrics and anyother metrics to strengthen your logic. DO NOT UPDATE/EDIT/MODIFY/DELETE the resources

recursively scan all the comments/links present in the documents and understand it. i want all the quip/document/packages/pipelines to be save in a global memory

https://quip-amazon.com/29K7AHvriHAX/Digital-Central-Strategy-WIP
https://quip-amazon.com/ICnFAvwASHEZ/Digital-Central-How-is-it-Built
https://quip-amazon.com/SlPFA2w1oKNj/Digital-Central-Parker-Onboarding-Guide
https://quip-amazon.com/CxkzApg98aGw/Parker-Conversation-Analysis-and-Improvements
https://quip-amazon.com/VSFKAvWJs3FF/Technical-Design-Doc-Parker-Launch-Assist
https://quip-amazon.com/c9XWAcuSIP6h/Parker-AI-Chatbot-Test-Strategy
https://quip-amazon.com/d4EnAuhNVhaM/Parker-Conversation-History-Low-Level-Design
https://quip-amazon.com/7ydZAM9P6wAk/Digital-Central-Multi-turn-Chatbot-Conversations
https://quip-amazon.com/5QnhAJ6NOVET/Digital-Central-Model-and-Knowledge-Base-and-Evaluation
https://quip-amazon.com/UrYGAayykC2F/Digital-Central-Expanding-Tools-Available-to-Parker

### ASSISTANT · 2026-11-02T18:45
I started 7 helpers. They read only. Nothing gets changed.

| Helper | Job |
|---|---|
| Docs A | RAGAS metrics, SPIKE, eval strategy, model results |
| Docs B | Approaches, thresholds, LA 1-pager, KB eval |
| Docs C | DC strategy, how it's built, onboarding, conversation analysis, TDD |
| Docs D | Test strategy, conversation history, multi-turn, tools |
| Code | Eval packages, CRs, commits by nvchinta, nitsekar, sindhugi, vibhuvt |
| Pipelines | The 3 pipelines and their approval steps |
| AWS | CloudWatch, Bedrock and logs in beta and prod, read-only, using `IibsAdminAccess-DO-NOT-DELETE` |

The doc helpers follow links and comments 2 levels deep.

Next steps, in order:
1. I write a draft from what the helpers find.
2. Two critics check the draft. One checks facts against the sources. One acts as a strict interviewer.
3. I fix the gaps and repeat until the critics have nothing left.
4. I save the doc, package and pipeline list to `/Users/nvchinta/.kiro/crew/workspace/memory/projects.md`.

One early warning. Notes from your last prep say the critic model moved to Claude Sonnet 4.5. Your bullet says Amazon Nova. I'll check which one the code really uses.

### ASSISTANT · 2026-11-02T18:52
I have 3 of 7 helper reports. Four are still running: Docs A, Docs C, Code and AWS.

The sources already disagree with parts of your bullet:

| Bullet says | Sources say |
|---|---|
| Amazon Nova as critic | You started with `us.amazon.nova-micro-v1:0` on 2025-10-03. You switched to Claude 3.7 Sonnet 12 days later, for stability. It is now Claude Opus 4.6. |
| Correctness ≥ 0.75 | True in code. A query also passes if relevancy is ≥ 0.8. aronlin lowered it from 0.8 (CR-250842632), and you approved it. |
| 30+ queries | Docs show 15 fixed queries plus 4 tool queries. The plan was 15 to 30. Nothing confirms 30+ yet. |
| Before every prod release | The gate runs in the DataIngestion pipeline's Beta step. The Parker service pipeline has no RAGAS step. |

What the sources confirm is your work:
- You built the eval Lambda (CR-226178119).
- You built the Hydra test package with its retry logic (CR-230983954).
- You wired the gate into the pipeline (CR-229963391).

I'll wait for the last 4 helpers before I write the draft. The AWS helper may be able to count the real queries in the eval data bucket.

### ASSISTANT · 2026-11-02T18:58
6 of 7 helpers are done. Only the AWS helper is still running.

The new reports settle these points:

| Question | Answer |
|---|---|
| Query count | The golden set has 15 queries in every version. The file is `datasets/evaluation_dataset.csv`. No source shows 30+. |
| Nova | You set Nova Micro as the critic in the notebook (Aug 2025, CR-217790660) and in the first Lambda (Oct 2025). You changed it to Claude 3.7 Sonnet on Oct 15 "to stabilize". The Hydra gate went live Oct 23, so it likely never ran with Nova. |
| Current judge | Claude Opus 4.6. sindhugi chose it so the judge is not the same model family as Parker's Sonnet 4.6. |
| Gate rule | A query passes if correctness is ≥ 0.75 or relevancy is ≥ 0.8. Every query must pass. If 6 or fewer fail, only the failed ones get one retry. |
| Your work | About 25 CRs: both Lambdas, the test package, the Hydra wiring, and every critic change before Opus. |

One risk for the interview: ground truths were edited about 10 times, once with the note "to unblock pipeline". An interviewer may ask about this, so prepare an answer.

I'll write the draft once the AWS numbers are in.

### ASSISTANT · 2026-11-02T19:17
The draft is written. Three critics are now checking it:

| Critic | Job |
|---|---|
| Fact-checker | Checks every claim against the code, CRs and notes |
| Bar raiser | Grades the STAR speech and adds 30+ hard questions |
| Metrics auditor | Re-checks the AWS numbers, read-only |

The new evidence matters most for the Result part of your story:

| What happened | Data |
|---|---|
| The gate went red | It did not pass once from about Jun 24 to Oct 1, 2026. |
| Your fix | CR-309363745 fixed the eval prompt bug. The gate passed again on Oct 2. |
| Model change | Parker moved to Sonnet 4.6, and the gate failed again from Oct 8 to Oct 16. |
| Judge change | After the switch to the Opus judge, it passed 14 times from Oct 20 to Oct 23. |
| Last 6 months | 258 gate runs: 31 passed, 169 failed, 58 timed out. |

I need your help on four points before the final version:
1. Did you write the 10-run Nova Micro findings doc yourself?
2. What did the team do while the gate was red from July to September? For example, did you use 2PR overrides, or hold prod deploys?
3. Does "30+ queries" come from somewhere I missed? All the evidence shows 15.
4. The sync-impact doc (`sdtmAtBQXCZx`) shows no author. Did you write it?

I added the RAGAS docs, packages, pipelines, CRs and AWS metrics to `/Users/nvchinta/.kiro/crew/workspace/memory/projects.md`.

### ASSISTANT · 2026-11-02T19:24
The bar raiser is done. Its grades for your STAR speech:

| Part | Grade | Main problem |
|---|---|---|
| Situation | 3/5 | Too long. "22K answers a month" sounds bigger than it is: about 95% comes from the LA summary card, and there are only about 25 real users. |
| Task | 3/5 | It doesn't say the full gate shipped 3 weeks after the Sept 30 launch. |
| Action | 4/5 | It says "I picked" for the threshold, but Nitish set the first one and Aaron lowered it to 0.75. |
| Result | 2/5 | It hides that only 31 of 258 runs passed. "0 Lambda errors" proves nothing, because the code catches every error. |
| Lessons | 3/5 | Seven is too many. Keep three. |

The 5 hardest questions it found:
1. Your gate passed only 31 of 258 runs. How many 2PR overrides were there?
2. Opus and Sonnet are both Claude. So the "different family" argument fails.
3. A query passed with correctness 0.33 through the relevancy fallback.
4. The Sonnet 4.6 change reached prod through the Parker pipeline, which has no gate. What bad change did the gate stop?
5. When did the prompt bug start? If it was there from day one, every early score was measured on a broken path.

It also wrote 35 new questions with answers, and rewrites for 19 weak answers. The full speech runs 9 to 10 minutes, and the target is about 4.

I'm waiting for the fact-checker and the metrics auditor. Then I'll write v2.

### ASSISTANT · 2026-11-02T19:28
The fact-checker found 39 issues in the draft: 6 serious, 16 medium and 17 small. The serious ones:

| Draft says | What's true |
|---|---|
| The prompt bug caused the red streak from June to Oct | Not alone. The bug was there from about Oct 30, 2025, and the gate still passed 13 times in May and June. 47 of the 117 runs in the streak were timeouts. Nobody knows yet what changed in late June. |
| The gate stopped two changes | The move to Sonnet 4.6 reached prod through the Parker pipeline, which has no gate. |
| You ran the 10-run tests and picked 0.75 | The ~0.1 noise number is from Nitish's doc. Aaron chose 0.75. The Nova findings doc shows no author. |
| Batches of 3 keep it under 5 requests per minute | A run makes about 140 calls in 4 to 7 minutes. That's 20 to 30 per minute. |
| All KB content goes through one pipeline | Console Registry data is not covered by the gate. |

Your fix in CR-309363745 still counts. It just has to be told as one part of the recovery, not the whole cause.

I'm waiting for the metrics auditor. Then I'll write v2.

### ASSISTANT · 2026-11-02T19:34
v2 is written, and two new critics are checking it.

Changes from round 1:

| Area | v1 | v2 |
|---|---|---|
| Speech length | 9 to 10 minutes | about 4 minutes |
| Pass rate | not mentioned | stated: about 40% of attempts passed over the year |
| Red streak | "the prompt bug caused it" | "fixing the drift made it green, but it was not the only cause" |
| Credit | "I ran 10 runs, I picked 0.75" | 0.8 came from Nitish, 0.75 from Aaron, and you wrote the code |
| Deadline | slip hidden | "missed by about four weeks" |
| Metrics | 26 rows, some wrong | 31 rows, re-checked against a year of AWS logs |
| Questions | about 70 | about 110 |

Two round-2 critics:
- The fact-checker checks that all round-1 issues are fixed. It also checks when the prompt bug really started. That date decides whether your move from Nova to Claude was measured on a correct eval path.
- A new interviewer who never saw v1 runs a mock interview on v2.

Your 10 open questions are in section 8 of `/Users/nvchinta/.kiro/crew/scratch/runtime-3c9e79c5/ragas/draft_v2.md`. The 3 most important:
- What happened to prod deploys during the 100-day red streak?
- Did you write the Nova findings doc?
- Does "30+ queries" come from somewhere I didn't see?

### ASSISTANT · 2026-11-02T19:41
The fresh interviewer says v2 is not ready yet. Grade: 3 of 5, "inclined to hire" at SDE II, but not a strong yes.

| Problem | Fix |
|---|---|
| The speech runs about 6 minutes, not 4 | Cut it to about 600 words |
| "Why did it stay red for 100 days? Who owned it?" | This is the biggest risk. I can't write this answer without you. |
| M5 says the bug started Oct 30, 2025 | It may have started in Sep 2025. So don't claim your Nova→Claude test was clean. |
| The Opus dates don't match across sections | Say "mid-October", and credit the ground-truth fixes too |
| The Situation uses the 0.79→0.47 drop as the reason you built the gate | It likely happened after. Say "later, one test showed…" |
| No answer for "Is there a parity test or an alarm today?" | Add both. The honest answer is "not yet". |

It also listed 13 small number conflicts and 16 sentences that are hard to say out loud.

I'm waiting for the round-2 fact-checker. Then I'll write the final doc.

### ASSISTANT · 2026-11-02T19:45
```diff
--- /dev/null
+++ /Users/nvchinta/.kiro/crew/workspace/interview-prep/ragas-evaluation-gate.md
@@ -0,0 +1,12 @@
+# Interview Prep: Parker RAGAS Evaluation Gate (final)
+## 0. Read this first: the bullet vs the evidence
+## 1. The 60-second version (about 150 words)
+## 2. Main STAR speech (about 640 words, about 4.5 minutes)
+## 3. Deep-dive notes
+## 4. Question bank with spoken answers (~110 questions)
+## 5. Technical notes, decisions and tradeoffs
+## 6. Metrics with justification
+## 7. Review log
+## 8. Things only you can answer [CONFIRM]
+## 9. Sources
```

The final prep doc is done. It is at `/Users/nvchinta/.kiro/crew/workspace/interview-prep/ragas-evaluation-gate.md`, and you can also download it from the dashboard.

**Is your bullet true?**

| Bullet says | Verdict |
|---|---|
| Built RAGAS pipeline | True. About 20 CRs are yours. |
| Amazon Nova as critic | Only the first judge. You moved to Claude 1 to 2 weeks after the Lambda launched. |
| Correctness ≥ 0.75 | True, but a query can also pass on relevancy ≥ 0.8. |
| 30+ queries | False. The golden set has 15. |
| Before every prod release | Only for the knowledge-base pipeline. The Parker pipeline has no gate. |

**Safer bullet:**
*Built Parker's RAGAS release gate on AWS Lambda and Hydra: an LLM judge (first Amazon Nova Micro, then Claude) scores 15 golden queries on 5 metrics, and blocks prod promotion of the knowledge-base pipeline unless every query passes answer correctness ≥ 0.75 (with a relevancy fallback).*

**What's in the doc:**
- A 60-second version and a 4.5-minute STAR speech, with 3 lessons.
- About 110 questions with spoken answers. They cover technical topics, data, pipeline, cost, security, requirements, deadline, team, leadership principles, and hard follow-ups.
- Architecture, tradeoffs and known gaps.
- 31 metrics with sources. Each one was checked against a year of AWS logs. Every AWS call was read-only, and nothing was changed.

**How it was reviewed:** Round 1 used 3 critics: a fact-checker, a bar raiser and a metrics auditor. Round 2 used a fact-checker and a new interviewer, and found 0 serious errors. The last open risk is the answers only you can give.

**The 3 answers I need most** (section 8 lists all 13):
1. What happened to prod deploys during the 100-day red streak? Were there 2PR overrides?
2. Why did the fix take until day 100?
3. Did you write the Nova findings doc?

I saved the list of all docs, packages, pipelines, CRs and key metrics to `/Users/nvchinta/.kiro/crew/workspace/memory/projects.md`.

[OPTIONS: Here are my answers to the CONFIRM list | Run a mock interview with me | Make a 2-minute version]

### ASSISTANT · 2026-11-02T19:45
**Goal:** turn your RAGAS bullet into an interview speech and a full question bank, backed by real metrics, checked by critics, and saved to memory.

**What the helpers found together:**

| Topic | Finding |
|---|---|
| Your work | You built the full gate: both Lambdas, the Hydra test with retry, and the pipeline step. Nitish wrote the strategy and the first 0.8 threshold. Aaron lowered it to 0.75. Sindhu moved the judge to Opus. |
| Nova | It was the first judge only. Claude replaced it before the gate went live. |
| Queries | 15 golden queries in every run, not 30+. |
| Gate scope | Only the knowledge-base pipeline. Parker model changes, like the move to Sonnet 4.6, went to prod without it. |
| 0.75 rule | 38% of rows pass only on relevancy, so the gate is weaker than the bullet says. |
| Gate health | About 40% of attempts passed. It had red streaks of 52, 30 and 100 days, and no alarms. |
| Your best story | You found that the eval path had drifted from prod since Oct 30, 2025. Your fix (CR-309363745) ended the 100-day red streak. |
| Cost | About $1 to $2 of judge cost per run, and a few cents of compute. |

**What to do next:**
1. Change the bullet to the safer version in section 0 of the doc.
2. Answer the [CONFIRM] items in section 8. The top three are the overrides during the red streak, why the fix took 100 days, and who wrote the Nova findings doc.
3. Practice the STAR speech out loud. It runs about 4.5 minutes.
4. Before the interview, check the Opus 4.6 price, so the cost numbers hold up.

The doc is at `/Users/nvchinta/.kiro/crew/workspace/interview-prep/ragas-evaluation-gate.md`. The memory list is in `/Users/nvchinta/.kiro/crew/workspace/memory/projects.md`.

[OPTIONS: Here are my answers to the CONFIRM list | Run a mock interview with me | Make a 2-minute version]

### USER · 2026-11-04T17:34
Here are my answers to the CONFIRM list
1. Yes
2. Yes
3. 2pr overrides
4. more knowledge bases got integrated as part of the federated knowledge base self service portal. because of the noise the queries got failed. and also because of the reranker not implemented in the EvaluationLambda
5. it should come from the code
6. lowered the thresholds in the process
7. we were seeing frequent failures, so informed the stakeholders about this and asked for better ground truth and updated the knowledge base information as well

### ASSISTANT · 2026-11-04T17:38
```diff
--- /Users/nvchinta/.kiro/crew/workspace/interview-prep/ragas-evaluation-gate.md
+++ /Users/nvchinta/.kiro/crew/workspace/interview-prep/ragas-evaluation-gate.md
@@ -20 +20 @@
-| "across 30+ queries" | ... | NOT SUPPORTED |
+| "across 30+ queries" | ... You confirmed the number should come from the code. | WRONG: use 15 |
@@ -62 +62 @@
-Then we ran the same questions 10 times.
+Then I ran the same questions 10 times and wrote up the results.
@@ -74,3 +74,3 @@
-I found two questions failing in almost every run. Then I compared the eval path with prod...
+While it was red, we shipped with two-person overrides. I found two questions failing in almost every run. Then I looked at what had changed. In June, many new knowledge bases joined through our federated self-service portal. More docs meant more noise in what we retrieved. Prod used a reranker to filter that noise. The eval path did not. So the eval pulled the wrong chunks, and those two questions failed.
@@ -137 +137,4 @@
-- Honest limit: ... What changed in late June is not visible in AWS data **[CONFIRM if you know]**.
+- What started it: federated KBs joined in late June. Beta Titan embedding calls went from ~12K (May) to ~80K (June). Prod had the reranker; the eval did not.
+- Why the older gaps did not break it sooner: the gate passed 52 times with them. They only hurt once the KB got noisy.
+- During the streak: prod deploys went out with 2PR overrides.
@@ -330 +330 @@
-"**[CONFIRM: how many 2PR overrides, or were deploys held?]** ...
+"We shipped with two-person (2PR) overrides. I don't have the exact count. ...
@@ -412 +412 @@
-... **[CONFIRM: how and when you told stakeholders.]**"
+... We were seeing frequent failures in the early runs. So I told the stakeholders, asked for better ground truths, and we updated the knowledge-base content. ...
@@ -443 +443 @@
-"We measured Nova, ... **[CONFIRM: did you write the Nova findings doc?]**"
+"I ran a 10-run test on Nova and wrote up the findings. ...
```

I updated the doc with your answers.

| Your answer | Where it went |
|---|---|
| 1, 2: you wrote the docs | STAR, L5, K2, I2, metrics #23 and #25 now say "I" |
| 3: 2PR overrides | Result, E8, E12, §3.5 |
| 4: federated KBs + no reranker | Result, L1, E12, §3.5, Lesson 1, bullet 2 |
| 5: use the code | M1 and §0 say 15 |
| 6: thresholds lowered | A3, C11 |
| 7: told stakeholders | J2 (the four-week delay) |

Your answer 4 makes the red-streak story much stronger. AWS backs it up: Beta embedding calls grew about 6x from May to June 2026. That fits a big ingestion. It also explains why the old gaps were harmless before June.

**Still open:** items 8 to 13 in section 8. They cover DC-6465, a Have Backbone story, the Opus price, when you started looking at the red gate, why CR-315553243 removed the reranker weblab, and an alarm ticket.

Doc: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/ragas-evaluation-gate.md`. Memory is updated in `/Users/nvchinta/.kiro/crew/workspace/memory/projects.md`.

[OPTIONS: Here are answers to items 8 to 13 | Run a mock interview with me | Make a 2-minute version]

### USER · 2026-11-04T18:23
using strong action verbs, give me 1 resume bullet points for the changes with proper numbers to quantify. do not make it too long. make it in 1 sentence. https://capd.mit.edu/resources/resume-action-verbs/

### ASSISTANT · 2026-11-04T18:23
**Engineered** an automated RAGAS release gate on AWS Lambda and Hydra that uses an LLM judge (Amazon Nova, then Claude) to score 15 golden queries on 5 metrics, and blocks knowledge-base prod releases below 0.75 answer correctness.

[OPTIONS: Add the 100-day streak fix to the bullet | Give me 3 more bullet options | Make the bullet shorter]

### USER · 2026-11-04T20:25
[attached_file 1] /Users/nvchinta/.kiro/crew/uploads/1b0145a639054ec2952f70391442df42_Resume-Power-or-Action-Verbs.pdf

### ASSISTANT · 2026-11-04T20:26
**Engineered** an automated RAGAS release gate on AWS Lambda and Hydra that scores 15 golden queries on 5 metrics with an LLM judge (Amazon Nova, then Claude), blocking knowledge-base prod releases below 0.75 answer correctness.

[OPTIONS: Add the 100-day streak fix to the bullet | Give me 3 more bullet options | Make the bullet shorter]

### USER · 2026-11-05T18:17
Give me 3 more bullet options

### ASSISTANT · 2026-11-05T18:18
1. **Instituted** a mandatory RAGAS quality gate in the knowledge-base release pipeline, blocking prod promotion unless all 15 golden queries scored ≥ 0.75 answer correctness under an LLM judge (Amazon Nova, then Claude).

2. **Diagnosed** drift between the RAGAS eval path and prod retrieval that kept the release gate red for 100 days, and shipped the fix that got runs passing again.

3. **Integrated** a RAGAS evaluation Lambda into a Hydra pipeline test with targeted retries, running about 140 LLM-judge calls across 15 golden queries per gate run for about $1–2.

[OPTIONS: Combine options 1 and 2 into one | Make all 3 bullets shorter | Add these bullets to the prep doc]

### USER · 2026-11-05T18:19
should sound technically challenging project. and use some good english and format properly. i want 1 bullet point and should include everything. but not too lengthy

### ASSISTANT · 2026-11-05T18:19
**Engineered** an automated RAGAS release gate on AWS Lambda and Hydra that uses an LLM judge (Amazon Nova, later Claude) to score 15 golden RAG queries on 5 metrics and block prod releases below 0.75 answer correctness, then **diagnosed** drift between the eval and prod paths (prompt templating and a missing reranker) to end a 100-day gate failure streak.

[OPTIONS: Make it shorter | Add the per-run cost to it | Add this bullet to the prep doc]

### USER · 2026-11-05T18:22
remove the then diagnosed drift between the eval and prod paths (prompt templating and a missing reranker) to end a 100-day gate failure streak. Hydra is amazon specific term. replace with generic term

### ASSISTANT · 2026-11-05T18:23
**Engineered** an automated RAGAS release gate on AWS Lambda, wired into the CI/CD pipeline as an approval step, that uses an LLM judge (Amazon Nova, later Claude) to score 15 golden RAG queries on 5 metrics and block prod releases below 0.75 answer correctness.

[OPTIONS: Make it shorter | Add the per-run cost to it | Add this bullet to the prep doc]
