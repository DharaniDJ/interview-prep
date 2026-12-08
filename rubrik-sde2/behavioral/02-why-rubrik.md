# 02. Why Rubrik?

Index: [00-index](00-index.md) · Related: [24-team-and-culture-you-thrive-in](24-team-and-culture-you-thrive-in.md), [23-career-goals](23-career-goals.md)

## 1. The question

- "Why Rubrik?"
- "Why do you want to join us?"
- "What do you know about our culture?"

## 2. What the interviewer listens for

- Did you read about the company, or do you give a generic answer?
- Do your reasons match the real values and the real work?
- Do you connect your own stories to those values?
- Is the answer about what you will give, not only what you will get?

## 3. What I opened (only these pages are cited)

| Page | What it says (in my words) |
|---|---|
| [Rubrik Manifesto (CEO letter)](https://www.rubrik.com/blog/company/24/4/rubrik-manifesto) | The mission is to secure the most critical asset of an organization: data. The culture is called RIVET: Relentless, Integrity, Velocity, Excellence, Transparency. The letter says RIVET encourages debate and constructive conflict to make better decisions at speed. |
| [Rubrik Careers](https://www.rubrik.com/company/careers) | Three beliefs: the work should matter, your potential should have no limits, your impact should outlast you. It says Rubrik protects 6,100+ organizations and has offices in 27 places in 17 countries, including Bangalore. It also says strong opinions are welcome and the best idea wins, whoever it comes from. |
| [Global Code of Conduct (PDF, May 2025)](https://s203.q4cdn.com/667520861/files/doc_downloads/Rubrik-Global-Code-of-Conduct-05-08-2025.pdf) | One-line meaning of each value (below). |
| Rubrik interview doc (Dharini's own file) | "Rubrik's mission is to secure the world's data." Zero Trust Data Security. Rubrik Security Cloud. |

Note: the Careers page lists "Inclusion & Belonging" as the first value heading. The manifesto and the Code of Conduct list Integrity as the second RIVET value. The Code of Conduct says "Relentlessness"; the manifesto says "Relentless". [CONFIRM which wording the recruiter uses. All three pages are Rubrik's own.] "About Rubrik" is the first page of the interview doc, cited above. The doc also links an introduction, an architecture blog, a Medium page and news. I did not open those.

### The five values and my proof

| Value (Code of Conduct meaning, paraphrased) | My story | File |
|---|---|---|
| **Relentless**: strong will and curiosity for the hardest problems | The quality gate stayed red for 100 days. I kept digging until I found three gaps between the test path and production. | [05-most-difficult-task](05-most-difficult-task.md) |
| **Integrity**: do what you say and do the right thing | When my change broke complex statements, I did not defend it. I rolled it back, asked for the broken cases and fixed them. I also say plainly which part of a project was mine. | [12-a-mistake-or-failure](12-a-mistake-or-failure.md) |
| **Velocity**: get clarity, decide fast, move fast | I built a log pipeline in under three weeks and cut logging spend about 63%, using a prototype and a dual-run check. | [09-tight-deadline](09-tight-deadline.md) |
| **Excellence**: set a high standard | A Kafka outbox with outage drills and a row count, not just a claim. Tests before fixes on 6 critical defects. | [04-walk-me-through-your-project](04-walk-me-through-your-project.md) |
| **Transparency**: trust and smart decisions through open communication | I say the real pass rate of my own gate (about 40%). I changed a design after review and said why. | [16-critical-feedback](16-critical-feedback.md) |

## 4. STAR-style answer (about 2 minutes)

This question has no Situation and Task. Use Reason 1, Reason 2, Reason 3, then Close. Add Lessons learned at the end.

**Reason 1: the work.** "Rubrik's mission is to secure the world's data. The CEO's letter says data is the most critical asset of an organization. For a backup and security company, the hard part is the failure case. Restore has to work when everything else is on fire. I like that kind of problem. At Infor, I built a Kafka outbox and tested it by cutting Kafka off for 15 minutes. We counted every event. That is how I like to work."

**Reason 2: the values.** "I read the five RIVET values. Two match how I already work. Relentless: my quality gate stayed red for 100 days, and I kept going until I found why. Transparency: I tell the real numbers, even when they are not flattering. The careers page says strong opinions are welcome and the best idea wins. At SuperPe, I disagreed with a teammate about a credit check. We settled it with a prototype, not with rank. I want that kind of room."

**Reason 3: the role.** "This SDE2 loop tests system coding, threads and locks, and a deep dive on a real project. I want to write that kind of code every day. My work so far is event pipelines, queues and idempotency. I want to go one layer down, to concurrency and storage."

**Close.** "So it is the mission, the culture of debate with respect, and the depth of the engineering. I think I can add reliability thinking and measurement from day one."

**Lessons learned.** "I learned to pick a team for the problems it works on, and for how it makes decisions. Those two things decide how much I grow."

## 5. 30-second version

"Rubrik's job is to keep data safe and recoverable. I like systems where the failure case is the product. I have tested that kind of design with outage drills and counts. I also like the RIVET values, especially relentless and transparent. And this role lets me go deeper into concurrency and storage."

## 6. Follow-ups

**"What do you know about our product?"**
"From the interview doc, Rubrik Security Cloud secures data across enterprise, cloud and SaaS, with Zero Trust Data Security. I have not used it. I would not pretend to know the internals. I would like to learn how the metadata and the backup data fit together, which the CEO's letter calls out as a core idea."

**"Which value is hardest for you?"**
"Velocity. I like to measure first, and that can feel slow. I learned to time-box it. In the log pipeline, I built a small prototype in the first days, then measured. [CONFIRM: pick a value you honestly find hardest.]"

**"What would you do in your first 90 days?"**
"Read the code and the on-call history. Ship a small fix early. Then take a task with a clear failure mode, and add a test or a drill for it. [GUESS: I do not know the team's real onboarding plan. Ask.]"

**"What other companies are you talking to?"**
"I am talking to a few teams. I would say the same thing about Rubrik. The mission and the depth of the engineering are why I am here. [CONFIRM what you want to say.]"

**"What worries you about joining?"**
"My experience is with pipelines in the cloud, less with storage internals. I will need to ramp up on that. I have done this before: I learned Kafka for the outbox by reading the docs, building a demo and testing outages first."

## 7. Backup story

If they want one story for "fit", use the Kafka outbox: [04-walk-me-through-your-project](04-walk-me-through-your-project.md). If they want a "culture" story, use the credit-check disagreement: [10-conflict-with-a-teammate](10-conflict-with-a-teammate.md).

## 8. [CONFIRM] in this file

1. Value wording (Integrity vs Inclusion & Belonging on the careers page).
2. Which value you find hardest.
3. What you say about other offers.
4. SuperPe and Infor numbers are from the prep packs (SuperPe values are practice values).
