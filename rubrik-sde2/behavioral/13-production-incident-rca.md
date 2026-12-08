# 13. A production incident and your root cause analysis (RCA)

Index: [00-index](00-index.md) · Related: [08-productive-under-pressure](08-productive-under-pressure.md), [12-a-mistake-or-failure](12-a-mistake-or-failure.md)

## 1. The question

- "Tell me about a production issue you debugged."
- "Walk me through an RCA."
- The Rubrik doc says the project discussion includes "RCA situations, examples with data, observations, and learning".

## 2. What the interviewer listens for

- You start from a symptom and narrow with evidence.
- You separate "what broke" from "why we did not know".
- You fix the cause, not only the symptom.
- You say what your fix does **not** catch.
- You check your fix with data before you trust it.

## 3. Best story and source

**The alarms that could never fire (Amazon).** A user said a menu in one team's app was empty. No alarm had fired. I found that our service's alarms watched metric names that were never published.
Source: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/federated-kb-pipeline-portal.md` (section 3.9, "your strongest story") and `/Users/nvchinta/.kiro/crew/workspace/interview-prep/project-metadata/federated-kb/01-ingestion-pipeline-part-2.md` (section 16). This work is fully mine.

## 4. STAR-style answer (about 2 minutes)

**Situation.** "Our team owns a backend service that powers an admin console and the knowledge-base APIs. In early October, a user told us a menu in one team's app was empty. We learned this from a person, not from an alarm."

**Task.** "I had two questions. Why was the menu empty? And why did we not know?"

**Action.** "I started with the second question, because it was about our service. I listed every alarm on the service and read what each one watched. Then I checked in the metrics system whether those metric names had ever received data. They had not. The alarms watched names that were never published. So they could never go off. They looked fine on a dashboard, and they were useless.

I moved the alarms to the metrics the service really publishes: total time and faults. P90 time above 300 ms, which is about 2.5 times normal. Fault rate above 0.2%. Both raise a low-priority ticket.

Before I trusted them, I replayed 27 days of past data through the new rules. I got zero false alarms.

For the empty menu itself, the cause was blocked requests, not backend faults. So I wrote down plainly that the new alarms would not have caught that issue."

**Result.** "The service has alarms that can fire, and they are checked against 27 days of data. I was honest that blocked requests are still a gap. Earlier, in February, I had moved the same service to full continuous deployment with health-alarm gates. The gates are only as good as these alarms, so fixing the alarms made that work safer too."

**Lessons learned.** "An alarm is only as good as the metric under it. After I create an alarm, I check it can fire. I test it on past data. And I write down what it cannot see."

## 5. 30-second version

"A user told us a menu was empty and no alarm fired. I checked our alarms and found they watched metric names that were never published, so they could never fire. I moved them to the real latency and fault metrics, replayed 27 days of data with zero false alarms, and noted that blocked requests are still not caught."

## 6. Follow-ups

**"How did you find that the metrics did not exist?"**
"I opened each alarm's metric and namespace and looked for data points over the last weeks. No data meant the name was wrong or never emitted. Then I compared with the metrics the service actually publishes."

**"Why P90 above 300 ms and not P99?"**
"P90 above 300 ms was about 2.5 times normal for this service, and it was a stable signal for a low-priority ticket. For high-volume services, I prefer P99. [CONFIRM: why you chose P90 here. The source says P90 above 300 ms.]"

**"How do you know the new alarms are not noisy?"**
"I replayed 27 days of data. Zero false alarms. The alarms raise a low-priority ticket, so a false alarm costs a ticket, not a page."

**"What was the real cause of the empty menu?"**
"Blocked requests, which are not backend faults. [CONFIRM the full cause. The source says only that it came from blocked requests.] So I kept that as an open gap."

**"How would you prevent this in new services?"**
"A checklist: every alarm must have a metric that has data. A test that publishes a bad value and checks the alarm state. And a monthly review of alarms that never fired."

## 7. Backup story

**Duplicate penny drops (SuperPe)**: an RCA that started from a cost symptom and went through logs. See [08-productive-under-pressure](08-productive-under-pressure.md). Or the 100-day red gate: [05-most-difficult-task](05-most-difficult-task.md).

## 8. [CONFIRM] in this file

1. The month (early October) and that you can say "27 days of data".
2. The cause of the empty menu beyond "blocked requests".
3. Whether the service is the one that also serves the knowledge-base APIs. Say "a backend service on our team" if unsure.
4. Do not give the team's or app's real name. Say "one team's app".
