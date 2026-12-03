from rep import apply
apply([
("**Prioritization.** When a new ticket arrived",
"""**Who does what at each step (role, input, output).**

| Step | Role | Input | Output |
|---|---|---|---|
| Incident | Client store operations or IT | A wrong forecast or schedule seen in a store | Incident in the support portal |
| Triage | Support | The incident | Severity (agreed with the client) and a defect ticket with store IDs, dates, expected and actual numbers, config export |
| Data | Support | Request for a snapshot | Approved masked snapshot of the problem stores and dates |
| Reproduce, test, fix | Developer | Ticket and snapshot | Failing test, fix, pull request, root-cause note |
| Behavior choice | Product owner | Written options with examples and their effect | A decision (for example the rounding default, the overnight-shift day, how to forecast the repeated hour) |
| Review | Senior engineer | Pull request | Review questions (for example what about Arizona) and approval |
| Verify | QA | Fix, snapshot, test tenants | Before-and-after diff, full regression suite result |
| Build and deploy | Release team and cloud operations | Reviewed, verified fix | Patch in the client's test environment, then production in the Wednesday window |
| Accept | Client | Patch in its test environment | UAT result |
| Close | Support | Root-cause note and UAT result | Answer to the client; ticket closed |
| Priorities and status | Engineering manager | New tickets, dates | Ranked queue; daily status for Support |

**Prioritization.** When a new ticket arrived"""),
("Lead times: weekly forecast about 3 weeks ahead; schedules posted about 14 days ahead.",
"""Status of each defect (months are the ticket month; \"not recorded\" means no source gives the date).

| Defect | Ticket | Fix merged | Live in production |
|---|---|---|---|
| D3 rounding | Jul 2021 | not recorded | not recorded; planned before the holiday change freeze |
| D6 split availability | Jul 2021 | not recorded | not recorded; planned before the freeze |
| D5 rest across the week edge | Aug 2021 (ticket order: Aug, after D3 and D6, before D4) | not recorded | not recorded; planned before the freeze |
| D4 overnight shifts | Aug 2021 (after D5) | not recorded | not recorded; planned before the freeze |
| D1 daylight saving | about Sep 27 | about Oct 5 | about Oct 20 |
| D2 moving holidays | early Oct | not recorded | about Oct 27 |

The statement \"all six fixes were already live by about Nov 15\" comes from the planned deadline chain above (D1 and D2 dated, D3 to D6 ticketed in Jul and Aug with a median of about 6 working days to merge). No source records the merge or live dates of D3 to D6.

What the dates mean for the schedules: the Oct 24 posting is 14 days before Nov 7, so it met both the client's 14-day rule and Chicago's 10-day notice date of about Oct 28; had the D1 patch missed the Oct 20 window, the Nov 7 week would have been posted with shifted intervals. The Oct 31 forecast run for Thanksgiving week is why D2 had to be live on Oct 27. The holiday change freeze from about Nov 15 means any fix not live by then waits until January; D5 and D3, D4, D6 had no calendar date of their own but had to be live before the freeze.

Lead times: weekly forecast about 3 weeks ahead; schedules posted about 14 days ahead."""),
("**Cause (steps).**\n1. ToHA uses \"same holiday last year\"",
"""**How the cause was found (steps).** The forecast looked a little off, not clearly wrong. 1. Trace, for one store, which past days the forecast used for Thanksgiving 2021. 2. The trace showed Nov 25, 2020, the Wednesday before Thanksgiving 2020, was used. 3. That pointed to the way last year's date was matched.

**Cause (steps).**
1. ToHA uses "same holiday last year\""""),
])
