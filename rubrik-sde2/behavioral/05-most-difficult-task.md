# 05. The most difficult task you have taken on

Index: [00-index](00-index.md) · Backup: [09-tight-deadline](09-tight-deadline.md)

## 1. The question

- "What is the most difficult task you have taken on?" (The pack lists it as a reported question.)
- "Tell me about a hard problem you solved."
- "Tell me about a time you had to dig into a complex problem."

## 2. What the interviewer listens for

- Is it hard in a real, technical way, not only "long"?
- How do you break an unclear problem into parts?
- Do you use data, not guesses?
- Do you stay with it, and do you finish?
- Do you tell the truth about what stayed unfixed?

## 3. Best story and source

**The quality gate that stayed red for about 100 days (Amazon).**
Source: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/ragas-evaluation-gate.md` (sections 2 and L1). Clean facts: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/project-metadata/ragas-evaluation/`.

What it is, in plain words: our AI assistant answers questions from a knowledge base. Many teams add documents to that base. I built an automatic gate in the release pipeline. It asks the assistant 15 golden questions and scores the answers with an LLM judge. If a query fails, the change cannot go to production.

## 4. STAR-style answer (about 2 minutes)

**Situation.** "Our team owns an AI assistant. It answers from a knowledge base, and many teams add documents to it. So one team's document could make the answers worse. A notebook that someone ran by hand checked quality. Nothing stopped a bad change."

**Task.** "I turned that notebook into an automatic gate in the release pipeline. It had to run with no person, score the real assistant with production's prompt and retrieval, and block production when quality dropped. I owned it end to end."

**Action.** "I built two Lambdas. One asks the assistant 15 golden questions with the assistant's own code. The other scores the answers with RAGAS, using an LLM as the judge. They are separate because RAGAS is too big for a zip Lambda. A query passes if answer correctness is at least 0.75, or if relevancy is high.

The hard part came later. About 40% of attempts passed. From late June 2026 it did not pass once, for about 100 days. We shipped with two-person overrides.

I looked at which queries failed. The same two failed almost every run. I matched the start of the streak to a change: many new knowledge bases had joined. More documents meant noisier retrieval. Production uses a reranker to filter that noise. My evaluation path did not. I also found an unfilled placeholder in the prompt and two old ground-truth answers. I fixed all three."

**Result.** "The gate passed again after the fixes. It has run about 500 full evaluations, at one to two dollars of judge cost each. I also missed the launch date by about four weeks."

**Lessons learned.** "One: the evaluation harness is production code. Mine drifted from production, and it only broke when noise arrived. I would add a parity test. Two: a gate needs its own alarm and an owner. Mine was red for 100 days and nobody was paged. Three: design for judge noise. If all 15 queries must pass, a little noise on each adds up."

## 5. 30-second version

"I built an automatic quality gate for our AI assistant. It stayed red for about 100 days. I found the same two queries failing. I matched the start to new knowledge bases adding noise, then found my test path had no reranker, which production has. I fixed that and two other gaps, and the gate passed. The lesson: the test harness is production code, and a gate needs an alarm."

## 6. Follow-ups

**"How did you find the cause?"**
"I started with data, not guesses. Which queries failed? Always the same two. When did the red streak start? When new knowledge bases joined. Then I compared my evaluation path with production, step by step. Retrieval and prompt both differed."

**"Why did you use a cheap judge first, and what did you learn?"**
"I started with Amazon Nova Micro because it was cheap and fast. I ran the same questions 10 times. Two questions failed almost every time, but the assistant's answers barely changed. So the judge was adding noise. I moved to a Claude judge. On my first run after that, 14 of 15 questions scored 0.79 or higher. A 10-run test before choosing would have saved a cycle."

**"A gate that passes 40% of the time. Is it a good gate?"**
"Not yet. Some blocks were real, many were noise, timeouts or our own drift. A trusted gate needs fewer false failures. I would set judge temperature to 0, write fuller ground truths, and add a per-query floor with an average. I tell people the real pass rate on purpose."

**"What did you cut to ship?"**
"A standard deviation check, a gate in the assistant's own pipeline, cloud metrics and a cost estimate. I told the stakeholders."

**"Did you work alone?"**
"No. A teammate built the earlier notebook and wrote the first thresholds. I built the Lambdas, the test step, the pipeline step and the fixes. Others changed the pass threshold and the model upgrades later. I say 'I' only for my part."

## 7. Backup story

The log pipeline built in under three weeks: [09-tight-deadline](09-tight-deadline.md). It is hard because of the learning curve and the deadline.

## 8. [CONFIRM] in this file

1. The date the gate passed again. The prep doc says the red streak ran to October 1 and the gate passed on October 2 (year 2026). I did not re-check the logs.
2. The "late June to October" streak, from prep doc logs.
3. The cost figure (one to two dollars) is from the prep doc. Re-check before quoting.
4. Do not say "30+ queries" or "Nova as the judge" in a resume bullet. The code has 15 queries, and the gate most likely never ran with Nova.
