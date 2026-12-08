# 34. AI tools and integrity

Index: [00-index](00-index.md) · Related: [02-why-rubrik](02-why-rubrik.md), [05-most-difficult-task](05-most-difficult-task.md), [12-a-mistake-or-failure](12-a-mistake-or-failure.md), [00-start-here](../00-start-here.md)

## 1. The question

- "How do you use AI tools in your work?"
- "Do you trust code that an AI tool writes?"
- "Tell me about a time you did the right thing when it was hard." (Integrity)
- The Rubrik doc has a hard rule. In its Don'ts: "The use of AI tools, web solutions, online libraries, and similar resources is discouraged. We have a strict policy against plagiarism... Our tools actively monitor for such activities, and any violations will lead to permanent disqualification of your candidature."
- The Rubrik doc has a Do: "Please inform the interviewer if you have seen the exact problem earlier (integrity matters!)"
- Rubrik's public values include Integrity. File [02](02-why-rubrik.md) has the exact wording I opened.

## 2. What the interviewer listens for

- I use AI tools with judgment. I check the output and I own the result.
- I know what I must never paste into a tool (secrets, customer data, private code on a tool that is not approved).
- I follow the rules of the interview, and I say so before they ask.
- I tell the truth about my own limits and my own mistakes.
- I have real experience with AI quality, not only with using a tool.

## 3. Two parts to this file

| Part | What it covers | Source |
|---|---|---|
| A. My rules for the interview day | No AI tools, no web, no notes, say if I have seen the problem | Rubrik doc (Dos 4, Don'ts 3) |
| B. My experience with AI at work | I built an automatic quality gate that uses an AI model as the judge. I do not claim more. | `/Users/nvchinta/.kiro/crew/workspace/interview-prep/ragas-evaluation-gate.md` |

**What the prep files do not show.** They do not say which AI coding tools I use day to day, how often, or for what. Every sentence about my own daily use is [CONFIRM]. I do not make it up.

## 4. STAR-style answer (about 2 minutes)

This answers "How do you use AI, and how do you keep it honest?" with the one real AI story I have.

**Situation.** "On my team at Amazon, we have an AI assistant that answers questions from a knowledge base. Many teams add documents to that base, so one bad document could make answers worse. A person ran a quality check by hand. Nothing stopped a bad change."

**Task.** "I turned that check into an automatic gate that blocks a release when quality drops. The gate uses an AI model as the judge, which scores the answers. So I had a new question: can I trust the judge?"

**Action.** "I picked a small, cheap model as the first judge. I did not test it for stability first. That was my mistake. Then I ran the same 15 questions 10 times. Two questions failed almost every time. But the assistant's answers barely changed between runs. So the judge was adding noise, not finding real problems.

I wrote up the results and moved the judge to a stronger model. On my first run after that, 14 of 15 questions scored 0.79 or higher.

I also did not hide the weak parts. A query can pass on a second rule, and the gate's real pass rate was only about 40%. For a long time it stayed red, and we shipped with two-person overrides. When I talk about the gate, I say these things first."

**Result.** "The gate has run about 500 full evaluations. The judge cost about one to two dollars a run. The honest numbers let the team fix the real causes: the test path had drifted away from production."

**Lessons learned.** "An AI model is a tool that can be wrong, so I test it like any other part: run it many times and look at the spread. I write down what it cannot see. And I tell people the real numbers, even the weak ones."

## 5. 30-second version

"I built an automatic quality gate that uses an AI model as the judge. My first judge was noisy, and I proved it by running the same 15 questions 10 times. I switched to a stronger model. I also say plainly that the gate's real pass rate was about 40%. For AI tools, I check the output and I own it."

## 6. Follow-ups

**"How do you use AI coding tools day to day?"**
"[CONFIRM: say only what is true.] A safe frame: 'I use them for first drafts, for explaining code I do not know, and for test ideas. I read every line before I keep it, and I run the tests. I own the result.' Do not say this unless it is true for me."

**"Do you trust AI-generated code?"**
"I trust it as much as a pull request from someone new. I read it, I run it, and I test the edge cases. A tool does not know my data or my limits. The gate work taught me that an AI model can be confident and wrong."

**"What would you never paste into an AI tool?"**
"Passwords, keys, customer data, and private company code in a tool that my company has not approved. If I must use a tool that is not approved, I remove anything confidential first."

**"Will you use AI tools in this interview?"**
"No. The policy is clear. I will not use AI tools, web search or notes to solve a problem. I will think aloud, ask questions and test my own code."

**"What if you have seen the problem before?"**
"I will say so at the start. The doc says integrity matters. Then we can choose a new problem, or I can solve it and say which parts I remember."

**"What if you get stuck?"**
"I will say where I am stuck, say what I have tried, and ask for a hint. The doc asks me to use hints from the interviewer, and says it is okay to make mistakes."

**"Is it safe to let an AI model judge another model?"**
"It has limits. A judge can be noisy, and it can prefer its own style. In my gate, text from other teams' documents can reach the judge's prompt, and we have no control for that today. [CONFIRM: say this only if I am ready to explain it.] I would add a way to mark that text as quoted data."

## 7. Backup story (integrity)

**The rollback after my change broke complex statements (SuperPe).** I shipped a PDF speed-up with simple tests and no second reviewer. A manager and a senior engineer showed me complex statements that broke. I did not defend it. I rolled it back, asked for the broken cases and fixed them. Full story in [12](12-a-mistake-or-failure.md). Only say the practice numbers after I confirm them.

## 8. [CONFIRM] in this file

1. Which AI tools I use at work, for what, and how often (follow-up 1). The prep files do not say.
2. That I am allowed to describe the gate at this level, in words with no internal names. Keep it generic: "an AI assistant on my team".
3. The first judge: the prep file says a small model, replaced by a stronger one. Keep the model names out unless asked, and confirm them first.
4. The "about 40% real pass rate" and the "two-person overrides". They come from the prep file's log counts. Confirm that I can say them.
5. The judge and prompt-injection answer (last follow-up). The prep file says there is no control today.
6. That I have never used an AI tool in a past interview or an online assessment. This must be true. If not, change the answer before the call.
