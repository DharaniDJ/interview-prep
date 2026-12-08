# 16. Critical feedback

Index: [00-index](00-index.md) · Related: [12-a-mistake-or-failure](12-a-mistake-or-failure.md), [25-strengths-and-weaknesses](25-strengths-and-weaknesses.md)

## 1. The question

- "Tell me about critical feedback you received."
- "Tell me about a time you changed your mind after pushback."
- "How do you take feedback in code or design reviews?"

## 2. What the interviewer listens for

- You listen first. You do not defend by reflex.
- You ask for the reason behind the feedback.
- You change when the reason is good.
- You are honest if you resisted first.
- You show what changed.

## 3. Best story and source

**Design review feedback on form versioning and a fallback (Amazon).**
Source: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/dynamic-brd.md` (Q66, Q67, S2 and S4). The source says it clearly: "it wasn't a long fight", and I defended the fallback twice before I agreed. I tell it that way.

## 4. STAR-style answer (about 2 minutes)

**Situation.** "I designed a config-driven page for feature requirement forms. In the design review, I got feedback on two choices."

**Task.** "I owned the design. I needed to decide which feedback was right."

**Action.** "The first was versioning. Submitted forms must keep the version a client answered. My first plan was a content hash and a new database table for old versions. A senior engineer asked me one question: what is the trade-off between two stores? I compared them. The config store already had versioned records, approvals and in-memory reads. A second store added a table and an extra read on every page load. So I moved to two tables in the config store: one points to the current version, one keeps every version.

The second was a fallback. My first draft showed a static copy of the form if the API failed. Two reviewers questioned it, and I defended it twice. Then a senior engineer made a point I had missed: each form maps to a workflow run. A static copy can drift from the real form and break that link. I agreed. I dropped the fallback and kept a clear error screen."

**Result.** "No new table, no extra read per page load, and one source of truth for versions. And no stale form can be submitted by mistake."

**Lessons learned.** "Honest answer: I defended the fallback twice before I listened. What changed my mind was a reason about the system, not a rank. Now when I get a question like 'why two stores?', I take it as a real question and compare the options in writing. Often the honest answer is 'we do not need two'."

## 5. 30-second version

"In a design review, I defended a static fallback form twice. A senior engineer pointed out that each form maps to a workflow run, so a stale copy could break that link. I agreed and dropped it. In the same review, I moved from a hash plus a new table to two config tables, after being asked about the trade-off."

## 6. Follow-ups

**"How do you feel when you get feedback in a review?"**
"A small sting, then curiosity. I ask 'what would break?' If the answer is a real failure, I change the design."

**"Was there feedback you did not accept?"**
"Yes. On an AI quality gate, a review comment suggested I skip failed batches. I pushed back: skipping hides missing data. [CONFIRM: the prep file marks this example and asks for a stronger one.]"

**"A time the feedback was about you, not the code?"**
"At SuperPe, my manager and a senior engineer told me my first PDF change was not tested on real statement shapes. They were right. I rolled it back and fixed it. See [12-a-mistake-or-failure](12-a-mistake-or-failure.md)."

**"What do you do when you disagree with feedback?"**
"I ask for the reason, then I say mine once, with data. If it is still open, I propose a small test to settle it."

**"Do you give feedback too?"**
"Yes. I try to ask a question first, then give the reason and the option. [CONFIRM: add a real example.]"

## 7. Backup story

The bank statement feedback: [12-a-mistake-or-failure](12-a-mistake-or-failure.md). In the behavioral PDF, this is the main answer to "critical feedback" (Question 12).

## 8. [CONFIRM] in this file

1. Names of reviewers stay out. Use "a senior engineer".
2. Whether you have a stronger "feedback I did not accept" example.
3. A real example of giving feedback.
