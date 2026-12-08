# 14. Ambiguous requirements

Index: [00-index](00-index.md) · Related: [07-agile-and-estimation](07-agile-and-estimation.md), [27-situational-questions](27-situational-questions.md)

## 1. The question

- "Tell me about a time the requirements were unclear."
- "How do you start when the problem is vague?"
- The pack says interviewers keep prompts vague on purpose: "Gather requirements and ask clarifying questions, call out all assumptions."

## 2. What the interviewer listens for

- You ask questions before you build.
- You write down assumptions and get them checked.
- You split "must have now" from "can wait".
- You choose a design that survives a change in the answer.
- You say what is still open.

## 3. Best story and source

**Config-driven requirement forms for features (Amazon).** About 28 features were planned. Each needs a requirements form. "A form for each feature" was all I knew at the start.
Source: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/dynamic-brd.md` (sections 2, 3 and 5.14, story S2). The details of other people's work are left out. I say "teammates" and "a senior engineer".

## 4. STAR-style answer (about 2 minutes)

**Situation.** "On my team, a live business can add one feature, like a free trial, without a full new launch. Each feature needs its own requirements form. About 28 features were planned. The request I got was short: make the forms work. A page for each feature would not scale."

**Task.** "I owned the feature-form page. The open questions were big. Who edits the forms? What happens to a client who already submitted when a form changes?"

**Action.** "I asked the feature owners what changes they expected. I turned the answers into three goals. A new feature needs only config, not UI code. A client who submitted keeps the form they answered. The form version matches the workflow version.

Then I chose a design that would survive new answers. I reused the shared API the main launch form already used, so we had one format and one renderer. Forms became records in a config store. A second table pointed to the current version, and old versions stay as records. At workflow start, the workflow records which form version it used. Edits copy the launch to a draft and re-run the workflow.

I first proposed a content hash and a new database table for old versions. In review, a senior engineer asked about the trade-off between two stores. I compared them and moved to two tables in the config store."

**Result.** "Sixteen features, in 21 configs, are set up in beta. One page draws all of them with no per-feature UI code. The page is not in production yet. We have only one form version so far, so reading old versions is still on my list."

**Lessons learned.** "A version is a contract with the workflow. I stored the version, but a later clean-up of mine removed it from the page's request, and nothing caught it. Now I design the read path and the write path together and test with two versions."

## 5. 30-second version

"About 28 features each needed a requirements form, and the request was vague. I asked feature owners what would change, wrote three goals, and built one page driven by config, with versioned form records and the version saved with the workflow. Sixteen features are set up in beta with no per-feature UI code."

## 6. Follow-ups

**"How did you decide what to ask?"**
"I asked three kinds of questions. What changes often? What must never change after submit? Who needs to edit it? Those drive the design."

**"What did you assume without proof?"**
"That the form version could be stored in the workflow record, and that one version would exist at first. I wrote both in the design doc. The second turned out to be true: only version 1.0 exists today."

**"What if the answer had been the opposite?"**
"If forms never changed, I would not need versions. The two-table design still works, so the cost of being wrong was low. I try to pick designs where a wrong assumption is cheap."

**"What did you drop?"**
"A static fallback form if the API failed. A senior engineer pointed out that each form maps to a workflow run, so a static copy could drift. I agreed and showed a clear error instead. See [16-critical-feedback](16-critical-feedback.md)."

**"What is still open?"**
"Reading old versions. Browser-side load numbers. And a full production rollout. I say these before they are asked."

## 7. Backup story

**Replacing a log vendor (SuperPe).** The ask was "replace the tool". I met users and listed twelve investigations they really run. That made the target clear. See [09-tight-deadline](09-tight-deadline.md).

## 8. [CONFIRM] in this file

1. That you asked the feature owners the questions above. The source says feature-owner details fed the records.
2. The feature page is in beta only. Do not say it is launched.
3. Latency numbers for this page are p50/p90 in the source, not P99. I left them out.
