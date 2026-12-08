# 27. Situational questions ("what would you do if...")

Index: [00-index](00-index.md) · Pack: "Resume discussion and situational questions" is a reported hiring-manager topic.

## 1. The question

- "What would you do if you found a serious bug the day before a release?"
- "What would you do if two senior engineers disagree?"
- "What would you do if you were given an impossible deadline?"
- And similar "what would you do" prompts.

## 2. What the interviewer listens for

- A calm order of steps.
- Facts first, then the decision.
- You say who you tell, and when.
- Your answer matches how you really acted before. Use a short proof from your own past.

## 3. Best story and source

For a situational question, answer in two parts: "What I would do" (3 to 4 steps), then "I have done something like this" (one line, with the file). All proofs are in this folder.

## 4. The framework answer (about 2 minutes for one scenario)

Use **Situation, Task, Action, Result, Lessons learned** very short:

- **Situation / Task.** Repeat the scenario in one sentence, and say what you must protect (users, data, the date).
- **Action.** Facts, then smallest safe step, then tell people, then fix the cause.
- **Result.** What a good outcome looks like.
- **Lessons learned.** One habit that comes from a real past event.

### Scenario 1. A serious bug the day before a release

"First I check the facts: how many users, what data, can it be seen by users? I write a failing test that shows it. Then I tell my manager and the release owner, with the facts and two options: delay the release, or ship with the risky path turned off behind a flag. I would not hide it. After the release, I fix the cause and add a test.
*Proof:* Infor, six critical defects. Failing test first, then the fix. [19-prioritizing-competing-work](19-prioritizing-competing-work.md)."

### Scenario 2. Two senior engineers disagree on a design

"I would ask each for the failure they fear most. Then I would propose a small experiment that tests both, with a number to decide. If it stays split, I would bring in a tie-breaker and commit to the result.
*Proof:* SuperPe credit check, prototype with numbers. [10-conflict-with-a-teammate](10-conflict-with-a-teammate.md)."

### Scenario 3. An impossible deadline

"I would split the work. What must be correct by the date? What can follow in a second phase? I would show my manager the plan and the risk, in a one-on-one, and ask which they prefer. Then I would commit and send short status updates.
*Proof:* Rheem two-phase plan. [11-disagree-with-your-manager](11-disagree-with-your-manager.md)."

### Scenario 4. A teammate is stuck and the date is close

"I would ask if they want help, and sit with them to find the next small step. I would split the work so both of us move, and I would not take it over silently. After, we write down what we learned.
*Proof:* SuperPe penny-drop pairing. [08-productive-under-pressure](08-productive-under-pressure.md)."

### Scenario 5. An alarm fires at night on something you own

"I check if users are hurt right now. If yes, I stop the harm first: roll back or turn off the flag. I tell the channel what I see and what I am doing. In the morning I write a short root-cause note. And I check that my alarm rules were real.
*Proof:* Alarms that never fired. [13-production-incident-rca](13-production-incident-rca.md)."

### Scenario 6. You find that your own earlier code caused a problem

"I say it first, clearly, with no excuses. I fix it in a small change, and add a test that would have caught it. I look for the same mistake elsewhere.
*Proof:* A marketplace ID sent where a country was expected, and a gate path that drifted from production. [12-a-mistake-or-failure](12-a-mistake-or-failure.md)."

### Scenario 7. Your manager asks you to skip tests to ship faster

"I would ask what date drives it. Then I offer a smaller scope with the tests kept, or a flag for the risky part with a staged release. If the answer is still 'skip', I raise the risk in writing, do it, and add the test right after.
*Proof:* Skipping docs and tests under a deadline cost teammates time. I learned to put docs and tests in the same sprint. [07-agile-and-estimation](07-agile-and-estimation.md) (behavioral PDF story)."

### Scenario 8. A vague task and nobody to ask

"I write down my assumptions and the three questions that matter most. I pick a design that is cheap to change if an assumption is wrong. I send the assumptions to the owner and move on, and I mark them in the design doc.
*Proof:* Config-driven forms for about 28 features. [14-ambiguous-requirements](14-ambiguous-requirements.md)."

**Lessons learned (for the whole file).** "In every case I do the same four things: facts, smallest safe step, tell people early, then fix the cause and add a check."

## 5. 30-second version (any scenario)

"I get the facts. I take the smallest safe step to protect users. I tell the right people early, with options. Then I fix the cause and add a test or alarm."

## 6. Follow-ups

**"What if your manager disagrees with your plan?"**
"I ask what they weigh that I do not. I show my data once. Then I follow their decision and note the risk."

**"What if there is no time to test?"**
"I test the one path that would hurt most, and I put the rest behind a flag or a staged release."

**"What if the fix needs another team?"**
"I make a small, clear ask and show what they get back. I give them the failing case. See [20-working-across-teams](20-working-across-teams.md)."

**"How do you decide between fixing now and fixing right?"**
"Stop the harm now, with the smallest safe change. Fix the cause right, after, with a test."

**"Give a real example for any one of these."**
"Pick one from the proofs above. Say 'we' for the team, 'I' for your part."

## 7. Backup

If a scenario is not covered, fall back to the four steps: facts, smallest safe step, tell people, fix the cause.

## 8. [CONFIRM] in this file

1. The answers are "what I would do". The proofs are from your stories. Confirm each proof is true before you use it.
2. Scenario 7 uses a story from the behavioral PDF only.
