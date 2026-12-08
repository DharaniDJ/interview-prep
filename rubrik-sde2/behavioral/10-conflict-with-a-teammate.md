# 10. A conflict with a teammate

Index: [00-index](00-index.md) · Related: [11-disagree-with-your-manager](11-disagree-with-your-manager.md), [24-team-and-culture-you-thrive-in](24-team-and-culture-you-thrive-in.md)

## 1. The question

- "Tell me about a disagreement with another engineer."
- "How do you work with someone who sees it differently?"
- "Tell me about a time you changed someone's mind."

## 2. What the interviewer listens for

- You respect the other view and name what was right in it.
- You use data or a prototype, not rank or volume.
- You end with a shared decision, and the relationship is fine.
- Rubrik's careers page says strong opinions are welcome and the best idea wins. Show that you can debate and still work well together.

## 3. Best story and source

**Synchronous vs asynchronous credit check (SuperPe).** A teammate wanted to keep a credit check inside registration. I wanted it in the background.
Source: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/02-onboarding-pub-sub.md` (sections 7 and 14) and the behavioral notes PDF (Question 9b). Only the average API time (200 ms to 100 ms) and onboarding time (10 to 6 minutes) come from the PDF. The P99 numbers are practice values [CONFIRM].

## 4. STAR-style answer (about 2 minutes)

**Situation.** "In July 2022, SuperPe was redesigning merchant onboarding. One registration step fetched credit details from an external service, and the API waited for that call. A backend teammate wanted to keep it that way. It was simple and easy to debug. I agreed simplicity mattered. But when the vendor was slow or timed out, registration failed, and users restarted the form."

**Task.** "I had to design the backend part of the new flow. I needed to cut response time, protect registration from vendor failures, and keep credit-based actions safe. And I needed everyone to agree."

**Action.** "I did not argue in the abstract. I measured the current path. [CONFIRM: practice values] At P99, the API took about 900 ms, and the credit call was a big part of it.

I built a small proof of concept. The API saved the profile with a pending credit status, published an event to SNS, and returned 202 Accepted. A queue and a worker made the credit call, with retries.

My teammate's real worry was debugging, and he was right that async is harder. So I added a correlation ID across the API, event and worker, alarms on queue age and dead letters, and a clear pending state in the app. I showed the data and the proof of concept to him and a senior engineer. Product agreed that registration could continue while credit stayed pending."

**Result.** "P99 API time fell from about 900 ms to about 450 ms [CONFIRM: practice values]. The average fell from 200 ms to 100 ms. Together with shorter app steps, full onboarding fell from ten minutes to six. Those were team results. I owned the backend event flow. We launched in stages [CONFIRM: 10%, 50%, then everyone]. My teammate and I kept working together."

**Lessons learned.** "I learned to take the other person's worry and answer it with a design, not a speech. The best disagreement ends with shared data, not a winner. And async needs visible state: pending must never mean lost."

**Safe version (say this until you confirm the numbers).** "The credit call made registration slow and fragile. We moved it to the background with SNS and SQS. The average API time fell from 200 ms to 100 ms, and full onboarding fell from ten minutes to six. I don't remember the exact P99. What I know is why we chose async, and how we answered the debugging worry."

## 5. 30-second version

"A teammate wanted a credit check inside registration because it was simpler. I measured the path, built a small prototype with SNS and SQS, and answered his debugging worry with correlation IDs, alarms and a pending state. We agreed on async. The average API time went from 200 ms to 100 ms."

## 6. Follow-ups

**"What was right about his idea?"**
"Sync is simpler to build and to debug. If the vendor were fast and reliable, I would have kept it. The data showed the vendor call, not the logic, was the problem."

**"What if he still disagreed?"**
"I would ask what data would change my mind, and run that test. If we were still split, I would bring a senior engineer in as a tie-breaker and commit to the result."

**"How did you handle duplicates in async?"**
"The worker did a conditional write before applying the result, so a repeat message was safe. See [04-walk-me-through-your-project](04-walk-me-through-your-project.md) for the same idea in the Kafka outbox."

**"What did the app show during the pending state?"**
"A pending message. Credit-based actions stayed unavailable until the check finished, then the user got a notification."

**"What would you do differently?"**
"I would show the prototype to him before the meeting, not at it. He would have had time to think, and the meeting would be shorter."

## 7. Backup story

**Two features that broke each other (Infor).** Notes in the behavioral PDF (Question 5): another engineer's scheduling-prediction change overrode my shift-constraint rules after a merge. We sat together, found that predictions ran before constraint checks, and fixed the order. I added JUnit tests for the two features together and suggested that every change check feature interactions. I said, "Our features are interfering. Let's make them work together." [CONFIRM: this story is in the PDF, not in the Infor prep files. Check it matches the six-defects project before telling it.]

## 8. [CONFIRM] in this file

1. P99 900 ms to 450 ms, and the 10%/50%/everyone rollout, are practice values from the SuperPe pack. The PDF has 200 to 100 ms and 10 to 6 minutes.
2. The funnel results (activation, cost per install) were team results. I left them out.
3. The Infor backup story is from the PDF only.
