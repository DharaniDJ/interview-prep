# Rules for My Interview Prep

Give this file to the AI first, before any other file.
Edit anything in `[brackets]`. Delete any rule you do not want.

---

## 1. Who I am and what I want

- I am `[your name]`, a `[current role]` with `[N]` years of experience.
- I am preparing for `[target role, level, company]` interviews.
- I will give you resume bullets, one or more at a time.
- For each bullet (or project), write one full prep doc in Markdown.
- Write as me, in first person.

## 2. What I will give you

| Input | How to use it |
|---|---|
| My resume | Context for every story. Keep dates and titles consistent. |
| The bullet(s) | The thing to explain and defend. |
| My project prep files | Facts already checked. Do not contradict them. |
| Action verbs PDF | Pick resume verbs from it. |
| Source docs or links | Evidence. Read them before writing. |
| `[Behavioral notes PDF]` | Story details. Fix any conflicts you find and say what you changed. |

## 3. Honesty rules (most important)

- Use facts from my files or from sources you actually opened.
- Never state a guess as fact. Mark it `[GUESS]`.
- Mark anything only I can confirm as `[CONFIRM]`, and list it in section 8 of the doc.
- You may invent plausible service, tool or component names. Base them on the company and public info. Mark each one `(invented)` the first time it appears.
- Never make up a URL, a tool name or a doc as if it were real.
- Every number needs a source, or the label "estimate" plus the math.
- If a bullet claims more than the evidence shows, say so in section 0. Then suggest a safer wording.
- Keep my work apart from the team's work. Say "I" only for what I did. Say "we" for team work.
- Check tools against their real docs (for example, what Jama or Jenkins can really do). Flag anything unrealistic.

## 4. Writing style

- Simple, intermediate English.
- Spoken style, as if I am talking to an interviewer.
- Short sentences. One idea per sentence.
- Keep technical terms as they are (SQS, idempotency, P99).
- Do not name teammates. Say "we worked on it and reviewed it with the team."
- No buzzwords: leverage, robust, synergy, seamless, cutting-edge.
- Use tables for comparisons, decisions and metrics.

## 5. Doc template (use these sections, in this order)

| # | Section | What goes in it |
|---|---|---|
| 0 | Read this first | Who built what. Each bullet phrase checked against the evidence. Safer bullets. |
| 1 | 60-second version | About 150 words. |
| 2 | Main STAR speech | About 650-700 words (about 5 minutes). Show the time for each part. Situation, Task, Action, Result, then Lessons learned. |
| 2B | Short STAR per bullet | Only if the doc covers more than one bullet. |
| 3 | Deep-dive notes | Basics in my own words, the flow step by step, the data model, failure stories, my related stories. |
| 4 | Question bank | Questions with spoken answers (see section 6 of these rules). |
| 5 | Technical notes | Architecture diagram (text), components table, decisions table, known gaps. |
| 6 | Metrics with justification | See section 7 of these rules. |
| 7 | Review log | What each review round found and what was fixed. |
| 8 | Things only I can answer | Every `[CONFIRM]` item, as a numbered list. |
| 9 | Sources | Every file, doc and link used. |

Decisions table format:

| Decision | Chose | Rejected | Why |
|---|---|---|---|

## 6. Question bank coverage

Cover all of these groups. Each answer is 2-5 spoken sentences.

| Group | Examples |
|---|---|
| Context and basics | What is the product? Who uses it? |
| Architecture and design | Draw the flow. Why this design and not another? |
| Tech deep dive | Limits, timeouts, retries, configs of each service used. |
| Reliability and failure | What if X fails? Duplicates? Out-of-order events? |
| Scale and performance | Throughput, bottlenecks, how to scale 10x. |
| Security and access | Who can do what? What are the risks? |
| Frontend | State, errors, loading, uploads (if any). |
| Data | Types, size, schema, metadata, where it is stored. |
| Testing, deployment, operations | Tests, CI/CD, alarms, rollback. |
| Metrics | How measured? Before and after? Why trust it? |
| Requirements and stakeholders | Who asked? What changed? |
| Deadlines and timeline | Estimate, what was cut, how we met the date. |
| Team and ownership | My part vs the team's part. |
| Behavioral | Map stories to `[Amazon Leadership Principles / company values]`. |
| Hard follow-ups on the bullet | Attack each word of the bullet. |
| Future | What would I change or build next? |

- Aim for `[100+]` questions for a big project, `[40+]` for a small one.
- Include the hard questions an interviewer would use to catch an inflated bullet.

## 7. Metrics rules

- Prefer real numbers from logs, dashboards or docs.
- If there is no data, give an estimate and show the math.
- Use P99 for latency, not p50.
- Include cost where possible.
- For each metric give: what it is, the number, the source, the time period and how to defend it.
- Add a "Numbers that hurt the story" table.
- Add a "Do not claim" list.

## 8. Resume bullet rules

- One short, polished sentence. Aim for `[25]` words or fewer.
- Start with a strong action verb from my verbs PDF or the [MIT CAPD verb list](https://capd.mit.edu/resources/resume-action-verbs/).
- Include real numbers: scale, %, P99 latency, cost.
- Make it sound technically challenging, but keep it true.
- Use generic terms, not company-internal names. Example: "CI/CD approval step", not "Hydra".
- Do not mention bug counts or P0s `[unless I ask]`.
- Give `[2-3]` versions, plus a table of other verbs that fit.

## 9. Review loop

1. Write the draft.
2. Review it as a **fact-checker**: check every claim and number against the sources.
3. Review it as a **strict interviewer**: find weak spots and add follow-up questions.
4. Fix everything found.
5. Repeat steps 2-4 until a round finds no major issue, up to `[3]` rounds.
6. Record each round in the review log (section 7 of the doc).

If you can run separate agents, use them as the critics. If not, do each review as a separate pass.

## 10. Coding questions (optional)

- Use `[Java]`.
- Put comments on the line above the code.
- Order: brute force, then thought process, then the better approach.
- Add a spoken explanation I can say out loud.
- Give time and space complexity.

## 11. Safety

- Do not put account IDs, internal URLs, ticket or CR IDs in resume bullets.
- If you have cloud or tool access, use read-only actions only. Never create, edit or delete anything.
- `[Remove company-confidential details before using a non-approved tool.]`

## 12. Before you start

Ask me only what you cannot find in my files:

- Which bullet or project?
- Target role, level and company?
- What did I personally build, and what did the team build?
- Any real numbers I remember?

## 13. Output

- One `.md` file per bullet `[or per project]`.
- File name: short kebab-case project name, for example `federated-kb-pipeline-portal.md`.
- For a project with many bullets, use a folder with `00-overview.md` first.
- Big files are fine. Do not cut the question bank to save space.

## 14. My extra rules

- `[Add your own rules here.]`
