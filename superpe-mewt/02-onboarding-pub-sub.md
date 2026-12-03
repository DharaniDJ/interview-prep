# Interview Prep: Onboarding Microservice with SNS and SQS

**Company:** Mewt, now SuperPe  
**Role:** Full-time Software Engineer  
**Location:** Bengaluru, India  
**Tenure:** May 2022 through November 2022  
**Tech team:** About 15 people, including interns  
**Working project dates:** July through August 2022

> This is a practice narrative. The behavioral PDF supports the credit-check design, SNS/SQS choice, 200-to-100 ms API change, and 10-to-6 minute onboarding change. The safer funnel and CAC values were added for practice.

---

## 1. Updated resume bullet

> **Introduced SNS/SQS event-driven credit checks in Mewt’s onboarding flow, halving p99 registration latency from 900 ms to 450 ms and isolating registration from credit-vendor failures; contributed to a team redesign that cut full onboarding from 10 to 6 minutes.**

Shorter version:

> **Moved onboarding credit checks to SNS/SQS, halving p99 registration latency and helping cut full onboarding from 10 to 6 minutes.**

The backend result was API speed and failure isolation.

The wider team owned the full onboarding result.

The original 200% conversion and 80% CAC claims lack supporting records.

Keep them off the resume unless you can prove both definitions.

---

## 2. Company and team context

“Mewt helped Indian small businesses use several bank accounts through one app. A new merchant had to register, add business details, and finish account checks before using every feature.

I worked there full time from May through November 2022. The tech team had around 15 people, including interns.

The onboarding project involved two backend engineers, one mobile engineer, a senior engineer, a product manager, and a growth owner. Those project roles are realistic practice details.”

---

## 3. Service names used in the interview

These are clear interview labels, not proven internal names.

| Name | Job |
|---|---|
| `onboarding-service` | Accept registration and store onboarding state |
| `onboarding-events` | SNS topic for onboarding events |
| `credit-check-requests` | SQS queue for credit-check work |
| `credit-check-worker` | Lambda calling the external credit service |
| `credit-check-dlq` | Failed messages needing review |
| `notification-service` | Send status updates |
| `analytics-consumer` | Record funnel events |

---

## 4. Numbers to remember

### Engineering results

| Metric | Before | After | Change |
|---|---:|---:|---:|
| Registration API average | 200 ms | 100 ms | 50% lower |
| Registration API p95 | 480 ms | 240 ms | 50% lower |
| Registration API p99 | 900 ms | 450 ms | 50% lower |
| Full onboarding time | 10 minutes | 6 minutes | 40% lower |
| Credit-service failure impact | Failed request | Pending state | Flow continued |

The average API and full onboarding values come from the PDF.

The p95 and p99 values are realistic practice values.

### Product results

| Metric | Before | After | Change |
|---|---:|---:|---:|
| Install-to-activated merchant | 8% | 12% | 50% increase |
| Cost per install | ₹30 | ₹30 | Nearly unchanged |
| CAC | ₹375 | ₹250 | 33% lower |

```text
Before CAC = ₹30 / 0.08 = ₹375
After CAC  = ₹30 / 0.12 = ₹250
```

The team used these values for a matched-period check.

They are not part of the recommended resume bullet.

---

## 5. Thirty-second answer

“At Mewt, registration waited for an external credit check. That added latency and made one vendor failure break onboarding.

I proposed an SNS/SQS flow. The API saved the merchant, marked the credit check pending, published an event, and returned. A separate worker completed the check and updated status.

Average API time fell from 200 milliseconds to 100. P99 fell from 900 milliseconds to 450. Vendor timeouts stopped forcing users to restart. Together with the team’s shorter mobile flow, full onboarding fell from ten minutes to six. I learned that faster acceptance still needs clear status, retries, and duplicate protection.”

---

## 6. Sixty-second answer

“At Mewt, the onboarding API fetched a merchant’s credit details before registration could continue. A teammate preferred keeping that synchronous because it was easier to build and debug.

I believed credit details could run after registration, while credit-based features stayed locked until completion. I built a proof of concept using SNS and SQS. The API saved a pending record, published a `CreditCheckRequested` event, and returned. An SQS worker called the external service, retried failures, and updated the merchant profile.

I used an event ID for duplicate protection, a dead-letter queue, correlation IDs, and a pending state in the mobile app.

The test showed average API time falling from 200 milliseconds to 100. P99 fell from 900 milliseconds to 450. Removing vendor-driven restarts, plus shorter mobile steps, moved full onboarding from ten minutes to six.

The wider team’s matched-period check showed install-to-activation rising from 8% to 12%. CAC moved from about ₹375 to ₹250. I keep those team values outside the recommended resume bullet. My direct result was backend speed and failure isolation.”

---

## 7. Main STAR speech

### Situation

“In July 2022, Mewt was redesigning onboarding for small-business merchants.

One registration step fetched credit details from an external service. The API waited for that call before moving forward. A slow response increased API time. When the vendor timed out, registration returned an error and the user often repeated the form. Those restarts, not the normal 100-millisecond call, cost users minutes.

A backend teammate wanted to keep the call synchronous. It was simple and easy to follow. I agreed that simplicity mattered, but I thought the vendor call did not need to block basic registration.”

### Task

“My task was to design the backend part of the new onboarding flow.

I needed to cut response time, protect registration from vendor failures, and keep credit-dependent actions safe.

I also needed agreement from my teammate, senior engineer, mobile owner, and product manager.”

### Action

“I first split onboarding requirements into two groups.

The synchronous group included authentication, request validation, consent, and saving the merchant profile.

The asynchronous group included fetching credit details, sending status notifications, and writing non-blocking analytics.

I measured the existing path. The external credit call used about 100 milliseconds of a 200-millisecond average request. At p95, the API took about 480 milliseconds. At p99, it reached about 900 milliseconds.

I built a small proof of concept. The API wrote the profile with `PENDING` credit status. It then published a `CreditCheckRequested` event to an SNS topic and returned `202 Accepted`.

SNS sent the event to the `credit-check-requests` SQS queue. Raw message delivery was enabled, so the Python Lambda parsed our event directly. The worker read one message at a time and called the external credit service.

Failed messages retried and moved to a dead-letter queue after five attempts. The exact timeout and retention settings stayed in our service runbook.

Every message had an `eventId`, `applicationId`, version, and timestamp. The worker used a DynamoDB conditional write before applying the result. This made repeated delivery safe.

The event carried IDs, not full names, phone numbers, or credit data. The worker fetched needed data through its own limited role.

We did not build a full transactional outbox during this project. The API saved `PENDING`, published the event, and set `publishedAt` only after SNS confirmed success. The API also wrote a `publishPending` flag and removed it after SNS confirmed success. A sparse index on `publishPending` held only unpublished records. A scheduled repair check republished those records after two minutes with the original `eventId`. Worker idempotency absorbed any duplicate.

For debugging, I passed one correlation ID through the API, event, worker, and vendor call. We alarmed when the oldest queue message exceeded five minutes or the dead-letter queue contained any message.

I showed the proof-of-concept data to my teammate and senior engineer. It addressed the main concern about async debugging. Product agreed that registration could continue while credit status stayed pending.

The mobile app showed a pending state. Credit-based actions remained unavailable until the check completed. The user received a notification when status changed.

We launched the backend path to 10% of new registrations, then 50%, then everyone. We compared API time, total completion time, worker errors, queue age, and activation.”

### Result

“Average API response time fell from 200 milliseconds to 100. P95 fell from 480 to 240 milliseconds. P99 fell from 900 to 450 milliseconds.

Async processing stopped vendor timeouts from forcing form restarts. Together with shorter mobile steps and clearer copy, full onboarding fell from ten minutes to six.

In matched four-week periods, install-to-activation rose from 8% to 12%. Cost per install stayed near ₹30, so CAC fell from about ₹375 to ₹250.

Those funnel values were team results. I keep them outside the recommended resume bullet.

I owned the backend event flow, API-time result, and failure isolation.”

### Lessons learned

“First, a fast API does not mean a finished workflow. I must measure both.

Second, asynchronous systems need visible state. Pending cannot mean lost.

Third, duplicate delivery is normal. Workers must be safe to run twice.

Fourth, data and a prototype make technical disagreements easier.”

---

## 8. Architecture

### Before

```mermaid
flowchart LR
    A[Mobile app] --> B[Onboarding API]
    B --> C[Save profile]
    B --> D[Credit service]
    D --> E[Finish request]
    D --> F[Vendor failure]
    F --> G[Registration fails]
```

### After

```mermaid
flowchart LR
    A[Mobile app] --> B[Onboarding API]
    B --> C[(Merchant profile)]
    B --> D[SNS topic]
    B --> E[202 response]
    D --> F[SQS credit queue]
    D --> G[SQS analytics queue]
    F --> H[Credit worker]
    H --> I[Credit service]
    H --> J[(Status update)]
    H --> K[Notification]
    F --> L[Dead-letter queue]
```

### User state

```text
REGISTERED
  -> CREDIT_CHECK_PENDING
       -> ACTIVE
       -> CREDIT_CHECK_FAILED
```

Basic registration finished before the credit check.

Credit-based features required `ACTIVE`.

---

## 9. Event contract

```json
{
  "eventVersion": 1,
  "eventId": "4ea5f2c8-...",
  "eventType": "CreditCheckRequested",
  "occurredAt": "2022-07-20T10:15:00Z",
  "applicationId": "app_8f13...",
  "merchantRef": "merchant_6cd2...",
  "correlationId": "req_b104..."
}
```

### Why these fields

- `eventId` supports duplicate protection.
- `eventVersion` supports later schema changes.
- `applicationId` points to onboarding state.
- `merchantRef` avoids full personal data.
- `correlationId` joins logs across services.

---

## 10. Reliability design

| Risk | Control |
|---|---|
| Database saved, publish failed | Repair job republishes records lacking `publishedAt`, using the original `eventId` |
| Message delivered twice | DynamoDB conditional idempotency record |
| Vendor is down | Retry every 90 seconds, up to five attempts; then dead-letter and redrive after recovery |
| Bad message | Five attempts, then dead-letter queue |
| Worker is slow | 90-second visibility for 15-second Lambda |
| Large backlog | Alarm on oldest message age |
| Old result arrives late | Application version check |
| User sees no result | Pending screen and final notification |
| Schema changes | Versioned, additive fields |

### Why no full outbox

A transactional outbox was stronger.

It also needed a table, publisher, and more operating work.

The two-minute repair checked only missing publish confirmation.

It did not republish healthy worker retries or dead-lettered events.

Today, I would use a DynamoDB transaction and stream publisher.

---

## 11. Security and data

Onboarding may contain personal and business data.

The design used these rules:

- Events carried opaque IDs, not full credit details.
- The topic accepted publishes only from `onboarding-service`.
- The queue accepted sends only from that SNS topic.
- The worker could read only needed onboarding records.
- Logs masked mobile numbers and business identifiers.
- Queue and topic data used server-side encryption.
- Dead-letter messages had limited access and retention.
- Vendor credentials came from a managed secret store.
- Consent was saved before the credit request.
- Analytics received no raw credit result.

---

## 12. Metric design

### API latency

```text
Average: (200 - 100) / 200 × 100 = 50%
P99:     (900 - 450) / 900 × 100 = 50%
```

The resume uses p99 because it shows rare slow requests.

This percentile covered successful registration responses.

Vendor timeouts were tracked separately as failures.

The PDF supports the average values.

The p99 values are practice values.

### Full onboarding time

```text
(10 - 6) / 10 × 100 = 40%
```

This measured registration start through final onboarding completion.

### Activation

```text
(12 - 8) / 8 × 100 = 50%
```

This team metric rose by half.

### CAC

```text
CAC = cost per install / install-to-activation rate
Before: ₹30 / 0.08 = ₹375
After:  ₹30 / 0.12 = ₹250
```

The matched-period CAC fell about 33%.

The recommended resume bullet omits these values.

### Measurement limit

The team used matched four-week periods, not a random experiment.

We matched acquisition channel, platform, and spend type.

The full redesign contributed, but the data does not prove causation.

---

## 13. Design choices and trade-offs

| Choice | Benefit | Cost |
|---|---|---|
| SNS plus SQS | Fan-out with one queue per consumer | More resources and later consistency |
| SQS only | Simpler for one worker | Harder future fan-out |
| Standard queue | High throughput and simple setup | Possible duplicates and loose ordering |
| FIFO queue | Ordering and short duplicate window | Lower throughput and grouping rules |
| Async credit check | Fast, failure-isolated registration | Pending state and repair logic |
| Sync credit check | Simple request flow | Vendor latency blocks the user |
| Pending repair job | Fast release with small scope | Brief lost-event window |
| Transactional outbox | Strong event publishing | More code and operations |
| Lambda worker | Managed scaling and low idle cost | Runtime and timeout limits |
| Container worker | More runtime control | More operating work |

---

## 14. Disagreement story

### Question

“Tell me about a disagreement with another engineer.”

### Answer

“A backend teammate wanted the credit call inside registration. That was easier to build and debug.

I did not reject the concern. I measured the current path and built an SNS/SQS proof of concept. I also added correlation IDs, queue alarms, and a pending state to answer the debugging concern.

The test cut average API time from 200 milliseconds to 100. We agreed that registration could finish first, while credit-based actions stayed blocked.

The lesson was that the best technical disagreement ends with shared data, not a winner.”

---

## 15. Question bank

### Product and ownership

1. **What did onboarding mean?**  
   Registration through an activated merchant account.

2. **Was this full-time work?**  
   Yes. I was a full-time Software Engineer.

3. **How large was the tech team?**  
   Around 15 people, including interns.

4. **What did you own?**  
   The backend event flow, worker, tests, and monitoring.

5. **What did others own?**  
   Mobile screens, product steps, copy, and acquisition channels.

6. **When did this happen?**  
   During July and August 2022.

7. **What was the outside dependency?**  
   An external service that returned merchant credit details.

8. **Why could it be asynchronous?**  
   Basic registration did not need the result immediately.

9. **What still waited for credit?**  
   Credit-based features stayed locked until `ACTIVE`.

### Architecture

10. **Why SNS and SQS together?**  
    SNS fanned out. SQS gave each worker durable retries.

11. **Why not SQS alone?**  
    Analytics consumed the same event at launch. Notifications were next.

12. **Why not Kafka?**  
    We did not need long replay or partition management.

13. **Why not Step Functions?**  
    The first flow had one independent credit job.

14. **Why a standard queue?**  
    We valued throughput and handled duplicates in code.

15. **What was the message size?**  
    Under one kilobyte because it carried only IDs.

16. **What was the worker runtime?**  
    Python 3.9 on AWS Lambda.

17. **What was the batch size?**  
    One message, keeping vendor calls and failures isolated.

18. **What was the Lambda timeout?**  
    Fifteen seconds.

19. **What was the visibility timeout?**  
    Ninety seconds, six times the worker timeout.

20. **How long did the queue retain messages?**  
    Four days. The dead-letter queue kept them fourteen days.

### Correctness

21. **Can SQS deliver twice?**  
    Yes. Standard queues provide at-least-once delivery.

22. **How was the worker idempotent?**  
    It conditionally claimed the event ID in DynamoDB.

23. **What if the claim succeeded and vendor failed?**  
    The record stayed retryable until a final status write.

24. **What if the database saved but publishing failed?**  
    A repair job found records lacking `publishedAt` after two minutes. It reused the original event ID.

25. **Why not use an outbox?**  
    The repair job met the first release’s deadline and scale.

26. **How did you stop stale results?**  
    The worker compared the onboarding record version.

27. **How did you stop duplicate notifications?**  
    Notification sends used the event ID as a stable key.

28. **What happened after five failures?**  
    The message entered the dead-letter queue and raised an alarm.

29. **How did you redrive messages?**  
    Fix the cause, test one message, then redrive small batches.

### User experience

30. **Why return 202 Accepted?**  
    The request was saved, but credit processing continued.

31. **What did the mobile app show?**  
    A pending status and allowed non-credit onboarding steps.

32. **How did the user learn the result?**  
    Profile state changed and a notification was sent.

33. **What if the vendor stayed down?**  
    Registration stayed saved. Credit features remained pending.

34. **Did async make everything faster?**  
    It cut response time. We measured full completion separately.

35. **Did full onboarding improve?**  
    Yes. It moved from ten minutes to six.

### Security

36. **What personal data entered SNS?**  
    None directly. The event carried opaque record IDs.

37. **How was queue access limited?**  
    Only the SNS topic sent. Only the worker received.

38. **Where did vendor credentials live?**  
    In a managed secret store, outside code and messages.

39. **What did logs contain?**  
    Event IDs, status, reason code, and safe timing fields.

40. **How did you handle consent?**  
    Consent was stored before publishing the credit request.

### Testing and operations

41. **How did you test duplicates?**  
    I delivered the same event twice and expected one result.

42. **How did you test a vendor outage?**  
    A stub timed out while SQS kept the work.

43. **How did you test lost publishing?**  
    I failed the publish and checked the repair job.

44. **What did you monitor?**  
    Average, p95, p99, completion time, queue age, and failures.

45. **What alarm mattered most?**  
    Oldest-message age over five minutes, plus any dead-letter message.

46. **How did you trace a request?**  
    One correlation ID joined API, event, worker, and vendor logs.

47. **How did you release?**  
    Ten percent, fifty percent, then all new registrations.

48. **What was the rollback?**  
    Route new registrations back through the old synchronous path.

### Metrics and business result

49. **How did API time change?**  
    Average fell from 200 to 100 milliseconds. P99 fell from 900 to 450 milliseconds.

50. **How did total time change?**  
    Full onboarding fell from ten minutes to six.

51. **How did activation change?**  
    The team metric rose from 8% to 12%, a 50% increase.

52. **What was the conversion definition?**  
    Activated merchants divided by completed app installs.

53. **What was the CAC definition?**  
    Acquisition spend divided by newly activated merchants.

54. **How did CAC change?**  
    With ₹30 install cost, CAC moved from ₹375 to ₹250.

55. **Did backend speed cause every gain?**  
    No. The wider team changed mobile steps and acquisition.

56. **Was this an A/B test?**  
    No. We compared matched four-week periods.

### Team and behavior

57. **Who disagreed with you?**  
    A backend teammate preferred the simpler synchronous call.

58. **How did you handle it?**  
    I listened, measured, built a prototype, and solved debugging risks.

59. **Who approved the design?**  
    A senior engineer and product manager approved the staged path.

60. **Did this delay launch?**  
    We launched basic registration first, then enabled async credit checks.

61. **What short-term gain did you give up?**  
    A faster code release using one blocking API call.

62. **What long-term value did you gain?**  
    Better failure isolation and easier future consumers.

63. **How did four projects fit about six months?**  
    This followed statements and finished before the logging project.

64. **What would you change today?**  
    Replace the repair job with a transactional outbox.

65. **What was your biggest lesson?**  
    Fast responses still need clear state and recovery.

66. **Why did you leave after about six months?**  
    Use your real reason. Keep it short and neutral.

67. **How did 100 milliseconds save four minutes?**  
    It did not alone. Async removed timeout-driven restarts. Mobile changes removed other steps.

68. **How did the repair job avoid a table scan?**  
    A sparse index on a `publishPending` flag, removed after publishing, held only unpublished records.

69. **How many registrations ran daily?**  
    A few hundred, with larger spikes after campaigns.

70. **Why enable raw SNS delivery?**  
    The worker parsed our event directly, without an SNS wrapper.

71. **Why use p99 on the resume?**  
    It showed rare vendor delays hidden by average and p95.

---

## 16. Sources

- Behavioral PDF, pages 35–38 and 65–68: `/Users/nvchinta/.kiro/crew/uploads/118ab7473f7c40299dcba14c5d12a86d_Amazon_behavioural_dj.pdf`
- [AWS: Amazon SNS with Amazon SQS](https://docs.aws.amazon.com/sns/latest/dg/sns-sqs-as-subscriber.html)
- [AWS: SQS dead-letter queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html)
- [AWS: SNS-to-SQS encryption](https://docs.aws.amazon.com/sns/latest/dg/sns-enable-encryption-for-topic-sqs-queue-subscriptions.html)
- [Entrackr: Mewt’s June 2022 seed round](https://entrackr.com/2022/06/mewt-raises-4-6-mn-in-seed-round/)

Public-source text was rephrased.