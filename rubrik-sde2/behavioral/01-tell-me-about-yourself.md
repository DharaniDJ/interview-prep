# 01. Tell me about yourself

Index: [00-index](00-index.md) · Start: [00-start-here](../00-start-here.md)

## 1. The question

- "Tell me about yourself."
- "Walk me through your resume."
- "Give me a short background." (Same question. Same answer.)

## 2. What the interviewer listens for

- Can you speak clearly in about 2 minutes?
- Do you have a thread: what you build, and why you want to build it here?
- Do you say "I" for your part and "we" for the team?
- Do you give one or two real numbers, not a long list?
- Do you finish with why this role. The Rubrik hiring manager decides on depth, so show depth early.

## 3. Best story and source

Not one story. A short path through your jobs. Pick one proof from each job.

| Job | One proof to mention | Source file |
|---|---|---|
| Amazon (now) | A pipeline gate that scores an AI assistant before release, and a config-driven form page | `/Users/nvchinta/.kiro/crew/workspace/interview-prep/ragas-evaluation-gate.md`, `/Users/nvchinta/.kiro/crew/workspace/interview-prep/dynamic-brd.md` |
| Rheem (intern, 2024) | A service that sends Jenkins results to Jama on its own | `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rheem/00-overview.md` |
| SuperPe (2022) | Event-driven credit check, log pipeline | `/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/00-read-me-first.md` |
| Infor (2021-22) | Kafka outbox, 6 critical defects | `/Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/00-overview.md` |

## 4. STAR-style answer (about 2 minutes)

For this question the shape is Present, Past, Future. Say it like this.

**Situation (who I am now).** "Hi, I'm Dharini. I'm a software engineer at Amazon. I work on a portal that helps Amazon's digital businesses launch products. I have about 3 years of experience, counting my internship. [CONFIRM]"

**Task (what I do).** "I build backend services on AWS, and I make release pipelines safer. Lately I work on checking the quality of an AI assistant before it ships."

**Action (the path, one proof each).**
"At Amazon, I built an automatic quality gate. It asks the assistant 15 golden questions and scores the answers with an LLM judge. If a query fails, the change cannot go to production. I also built a config-driven form page, so a new feature needs config and not new UI code.

Before that, I was a Systems Software Engineering intern at Rheem. I built a Spring Boot service that sends Jenkins test results to Jama on its own. It cut QA's manual reporting time by about 85%.

Before my master's, I worked at SuperPe, a fintech. I moved a credit check off the request path with SNS and SQS. I built a log pipeline in under three weeks that cut logging spend by about 63%. Before that, at Infor, I built a Kafka transactional outbox. In a 15-minute Kafka outage drill, we lost zero of about 45,000 events."

**Result (what the path shows).** "The same thread runs through all of it. I like systems that fail in known ways, with counts and alarms to prove it. I measure first, and I test failure on purpose."

**Why Rubrik (future).** "Rubrik protects data, so the failure cases are the product. I want to work closer to storage and concurrency."

**Lessons learned.** "Early in my career I shipped a change with weak tests and had to roll it back. Now I test real shapes of data before I call something done. I also learned to say what I built and what the team built."

## 5. 30-second version

"I'm Dharini, a software engineer at Amazon. I build backend services and release pipelines on AWS. My best-known work is a quality gate for an AI assistant, and before that a service that sends Jenkins results to Jama. Earlier, at a fintech and at Infor, I built event pipelines and a Kafka outbox. I like reliable systems with proof, so Rubrik's data-protection work is a strong fit."

## 6. Follow-ups

**"Which of these did you own most?"**
"The Rheem sync service was fully mine: design, code, tests and rollout. My mentor reviewed it. At Amazon, the quality gate was mine. Both Lambdas, the test step and the pipeline step."

**"You said 'we' a lot. What was your own part?"**
"At Infor, a senior engineer led the design. I owned the outbox library, the relay, the consumer helper and the outage drills. I say 'we' for the services, and 'I' for those parts."

**"Why so many job changes?"**
"[GUESS] My first two jobs were Infor and SuperPe. Then I did my master's, and Rheem was my internship. [CONFIRM: your real reasons for leaving Infor and SuperPe. Do not invent them.]"

**"What do you want next?"**
"Deeper systems work: concurrency, storage and failure handling. I have built event pipelines. I want to build the layers under them."

## 7. Backup story

If they interrupt the path, jump straight to the Kafka outbox. It is your strongest backend proof and it has a clean number. See [04-walk-me-through-your-project](04-walk-me-through-your-project.md).

## 8. [CONFIRM] in this file

1. Years of experience (3 or 4?).
2. Your reasons for leaving Infor and SuperPe.
3. Your preferred name. The behavioral PDF intro says "call me Naga". These files use Dharini.
4. The 63% and "under three weeks" come from the behavioral PDF. Other SuperPe numbers are practice values, so I left them out.
5. Years: about 3 with the internship, from the dates in the prep files (Infor Jun 2021 to May 2022, SuperPe May to Nov 2022, Rheem Jun to Dec 2024, Amazon since at least Aug 2025).
