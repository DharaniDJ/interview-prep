# 19. Prioritizing competing work

Index: [00-index](00-index.md) · Related: [06-your-daily-routine](06-your-daily-routine.md), [08-productive-under-pressure](08-productive-under-pressure.md)

## 1. The question

- "How do you prioritize when you have many urgent things?"
- "Tell me about a time you had to choose what to do first."
- "What do you do when two people each say theirs is the top priority?"

## 2. What the interviewer listens for

- A clear rule, not mood.
- You use facts: impact, dates, how many users.
- You say no or "later" out loud, and tell people.
- You keep the safe order: stop the harm, then fix the cause, then improve.
- You check back.

## 3. Best story and source

**Six critical defects for a large retail client (Infor).**
Source: `/Users/nvchinta/.kiro/crew/workspace/interview-prep/infor/02-lfso-defects.md` (Safe 60-second version and Safe STAR). The first row of the prep list: severity, date, and stores hit.

## 4. STAR-style answer (about 2 minutes)

**Situation.** "This was my first job, at Infor, on the Workforce Management team. The product forecasts how busy each store will be, in 15-minute blocks, and builds staff schedules from that. A large US retail client had problems in the forecasting and scheduling module. Support sent the hardest ones to our team."

**Task.** "I was given six defects in the client's top two severity levels. Some had dates. For example, a daylight-saving bug had to be fixed before the schedules for that week were built. [CONFIRM: the prep file's defect types are daylight saving, holiday, and rest between shifts.] The fixes also could not break anything else, and that code had few tests."

**Action.** "First I put the defects in order. I used three questions: how severe is it, is there a date we must meet, and how many stores does it hit? The date-bound one went first. I planned backward from that date.

For every defect, I followed the same steps. I reproduced the problem with the client's setup. I wrote a JUnit test that failed for the same reason. Only then did I change the code. Most root causes were time and edge cases, like code that assumed every day has the same length. I moved the time code to Java's time API with the store's own time zone. A senior engineer reviewed, QA verified, and the client tested before it went live."

**Result.** "All six were fixed and accepted. I added about 140 tests. Line coverage of the forecast and rule code rose from about 42% to about 72%, measured with JaCoCo on the same packages. Regression defects in the module fell about 40% over the next two releases. That last one is a team number."

**Lessons learned.** "A fixed rule beats a gut feeling: severity, date, reach. Reproduce before you fix, because a failing test is proof of the cause. And in old code, add tests around the area first. Then small fixes are safe."

## 5. 30-second version

"I had six critical defects for a retail client. I ordered them by severity, deadline and number of stores hit, and planned backward from the date-bound daylight-saving fix. Each got a failing test first. All six shipped, coverage went from about 42% to about 72%, and I told my lead the order and why."

## 6. Follow-ups

**"What if two things are equally urgent?"**
"I ask each requester what happens if it waits one day. The answers usually separate them. If not, I bring both to my manager with the cost of each and let them decide."

**"How do you say no?"**
"I say what I will do first and when I will look at the other. 'I can start Thursday. Is that fine, or should I swap with this?' I put it in writing."

**"What did you drop?"**
"Optional cleanup. I kept to the six defects and to tests around them."

**"How did you avoid breaking other clients?"**
"The fixes were in shared code, so the new tests protect every client. Each patch went through QA regression testing. [CONFIRM: say the QA part only if true.]"

**"What is your rule on a live problem versus a planned task?"**
"Stop the harm first. A live problem costs money or trust every hour. I tell the owner of the planned task right away, so they can plan."

## 7. Backup story

The Amazon feature-flow work in early September: about eight small changes in nine days to ship the whole client flow on a moving base. See [dynamic-brd.md](/Users/nvchinta/.kiro/crew/workspace/interview-prep/dynamic-brd.md), story S6. I keep each change small and tested.

## 8. [CONFIRM] in this file

1. The three defect types. If yours differ, use: "mostly time and calendar edge cases."
2. "Top two severity levels" and the client's date. Do not name the client or the store count.
3. The 40% is a team number. Say that.
