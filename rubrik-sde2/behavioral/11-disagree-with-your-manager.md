# 11. Disagree with your manager

Index: [00-index](00-index.md) · Related: [10-conflict-with-a-teammate](10-conflict-with-a-teammate.md), [07-agile-and-estimation](07-agile-and-estimation.md)

## 1. The question

- "Tell me about a time you disagreed with your manager."
- "Tell me about a time you pushed back on a deadline."
- "Tell me about a time you changed a person's direction."

## 2. What the interviewer listens for

- You disagree with facts and a plan, not with feelings.
- You disagree in private first, with a better option.
- You commit after the decision.
- The outcome was good for the team, and the relationship stayed good.
- Rubrik values transparency and debate that ends in a decision. Show both.

## 3. Best story and source

**Two weeks, or two phases (Rheem).** My manager wanted a Jama automation done in two weeks, before a product milestone. I thought a full build in two weeks risked wrong data. I proposed two phases.
Source: the behavioral notes PDF (Questions 2 and 9, "Rheem"). **This story is not in the Rheem prep files.** The prep files describe the Jenkins-to-Jama sync service: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rheem/01-jenkins-jama-sync-service.md`. [CONFIRM] the milestone story is the same project, or a part of it. The PDF also gives numbers (80% adoption, 60% time saved, "20 to 30% more errors"). The Rheem prep says to use only the safe numbers, so **I do not use those PDF numbers**.

## 4. STAR-style answer (about 2 minutes)

**Situation.** "At Rheem, I was building an automation feature for the Jama test process. Jama is where QA keeps the official test record. A big product milestone was coming. My manager wanted the full automation in two weeks. The mapping between requirements, tests and test runs was complex. A mistake would put wrong results in the official record."

**Task.** "I had to decide whether to say yes, say no, or find a third path. I did not want to just say 'I need more time'. I wanted to show my manager why."

**Action.** "I asked for a one-on-one. I explained the risk in simple words. If we rush the full build, tests may map to the wrong place, and fixing wrong data later takes longer than doing it right. I broke the work into steps and asked a senior engineer how long similar work took. I said the full build with testing needed about four weeks. [CONFIRM: the PDF says about four weeks.]

Then I offered a plan. Phase one in two weeks: the core path only. Link requirements to verifications and let teams update test runs. I would test the critical flows with unit tests and manual checks. Phase two in the next weeks: better logging, error handling and documentation. [CONFIRM: if this was the sync service, phase one could be results from one team, and phase two the other teams, retries and the nightly check.]

I also talked to the teams who would use it, to confirm the core path was what they needed first. I sent a short status note three times a week, so nobody was surprised."

**Result.** "My manager agreed. We delivered phase one in two weeks, in time for the milestone. Phase two followed. My manager said he liked that I did not just follow the date blindly, and did not just say no."

**Lessons learned.** "Bring data and an option, not only a worry. Be clear about what the first version does not do. And talk to the real users early. If I did it again, I would ask the users a week earlier."

## 5. 30-second version

"My manager wanted a full Jama automation in two weeks for a milestone. I thought rushing risked wrong data in the official record. I met him one-on-one and proposed two phases: a core version in two weeks with focused tests, then logging, error handling and docs. He agreed and we hit the milestone."

## 6. Follow-ups

**"What if he had said no?"**
"I would have asked what he needed most by the milestone and tried to cover that. If he still wanted the full build, I would do it, write the risks down in a short note, and add checks to catch wrong mappings fast. I would commit, not complain."

**"How did you decide what went into phase one?"**
"I asked users what they could not do without. They said the mapping and a reliable way to update test runs. That became phase one."

**"What data did you show?"**
"The task broken into steps, and the time similar work took, from a senior engineer. [CONFIRM: use only what you really showed. Do not repeat the PDF's error-rate estimate.]"

**"Another time you pushed back?"**
"In the test framework, I argued for one retry only, and only for setup errors, with every retry logged. Retrying every failure makes runs green, but it hides real bugs. The team agreed." This comes from the Rheem safe answers.

**"Did you ever just follow a decision you disagreed with?"**
"Yes. [CONFIRM: pick a real one.] My rule is to say my view once, with data, and then commit fully. I log the concern so we can check later."

## 7. Backup story

**One retry, not retry-all (Rheem).** See above. It is safe, short, and in the prep files: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/rheem/00-overview.md` section 0.6. Or: [16-critical-feedback](16-critical-feedback.md), where I changed my own design after a review.

## 8. [CONFIRM] in this file

1. That the two-week milestone story is true and is part of the Jama work.
2. Who the "senior engineer" source was. Do not name them.
3. No numbers are used from the PDF's follow-ups (80%, 60%, 20 to 30%).
4. A real "I disagreed and committed" example.
