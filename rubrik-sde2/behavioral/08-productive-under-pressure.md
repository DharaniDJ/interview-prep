# 08. How do you stay productive under pressure?

Index: [00-index](00-index.md) · Related: [09-tight-deadline](09-tight-deadline.md), [13-production-incident-rca](13-production-incident-rca.md)

## 1. The question

- "How do you stay productive under pressure?" (The pack lists this as a reported question.)
- "Tell me about a time something urgent landed on you."

## 2. What the interviewer listens for

- A calm method, not "I work harder".
- Look at data before acting.
- Stop the loss first, then fix the cause.
- You pull in others and teach, not just fix alone.
- You prevent a repeat.

## 3. Best story and source

**The duplicate penny drops (SuperPe).** A penny drop is a tiny bank deposit that checks an account is real. Some users sent the verify request many times in seconds, and each one cost money.
Source: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/superpe-mewt/03-account-verification-log-pipeline.md` (section 15) and the behavioral notes PDF (Questions 3 and 13). Where they differ, I use the prep file. Details of the design are in section 15 of the prep file: it is a conditional idempotency record, not a leaky bucket. The old notes said "leaky bucket" and "thousands of dollars". I do not use those.

## 4. STAR-style answer (about 2 minutes)

**Situation.** "At SuperPe, our account-verification service sends a small test deposit to confirm a bank account. In late August, I saw our provider balance dropping faster than expected. In CloudWatch, some users sent several verify requests within seconds. Each request created another paid provider action."

**Task.** "The ticket was assigned to a newer teammate who was still learning the logs. The team could not wait. I stepped in to find the cause, stop the loss, and help my teammate learn it with me."

**Action.** "First, I got the facts. I pulled the logs and traced requests by session. The pattern was clear: users tapped Verify again and again, and our API treated each tap as new.

Second, I split the work. I did the design and code. My teammate checked the logs and ran the tests. We worked in parallel.

Third, I chose the smallest fix that was safe. I added a conditional record in DynamoDB, keyed by merchant and bank account hash. The write succeeds only if no record exists, or the old one has expired. While a check is running or has passed, a repeat request gets the existing verification ID back, and no new penny drop. A failed check releases the record, so a real retry works. A [CONFIRM: 24-hour] TTL cleans old records later.

Fourth, I tested it before the release. We simulated rapid repeats and normal retries, then released and watched CloudWatch."

**Result.** "Duplicate penny drops fell from [CONFIRM: practice value] about 900 a week to fewer than 60. That saved [CONFIRM: practice value] about ₹8,000 a month at our volume. Users stopped seeing several deposits. My teammate learned the logs and the fix, and I wrote a short runbook."

**Lessons learned.** "Pressure is easier when I do things in this order: stop the loss, get the data, pick the smallest safe fix, then write it down. I also learned that the first fix people suggest, like a delay on the button, hides the problem. A server-side check fixes the cause."

**Safe version (say this until you confirm the numbers).** "Repeat penny drops stopped almost right away. Each repeat had cost a paid bank action, and users stopped seeing several deposits. I don't remember the exact count. What I know is the cause: users tapped Verify again and again, and the API treated each tap as new."

## 5. 30-second version

"At SuperPe, users tapped Verify many times and each tap cost a paid bank deposit. I traced it in the logs, paired with a newer teammate, and added a conditional DynamoDB record so repeats return the same verification ID. Duplicates fell from about 900 a week to under 60. Under pressure, I get data first, then the smallest safe fix, then a runbook."

## 6. Follow-ups

**"Why not just disable the button for a few seconds?"**
"That is a client-side hint. A user can still call the API twice, from a retry or a second device. The server must be the one that says no."

**"What about a real retry after a failure?"**
"A failed check releases the record, so a retry works. A running or passed check returns the same verification ID."

**"How do you know your idempotency record is safe if two requests arrive at the same instant?"**
"The write is conditional. DynamoDB decides one winner atomically. The other request sees the condition fail and reads the existing record."

**"How do you stay calm?"**
"I write down what I know and what I do not. I do the next small step. I tell my manager early, with facts. I do not guess in public."

**"What would you do if there were no data?"**
"I would add logging first, with one safe change, then wait for the next case. If the loss is large, I would stop the risky path, for example with a temporary limit, and say clearly what the limit does."

## 7. Backup story

The log pipeline built in under three weeks: [09-tight-deadline](09-tight-deadline.md). It is pressure by calendar, not by incident.

## 8. [CONFIRM] in this file

1. Duplicate counts (900 to under 60) and ₹8,000 are practice values.
2. The "late August" timing is from the prep timeline.
3. The behavioral PDF says "rate limiting" and "leaky bucket". The prep file says it behaves like an idempotency lock. Use the prep version.
4. Pair-work details (who did what) come from the PDF and the prep file. Do not name the teammate.
