from rep import apply, P
apply([
("the engineer worked on tests for the next defect.","the team worked on tests for the next defect."),
("(Seattle and Oregon pay 1.5 times), so the value","(Seattle and Oregon pay 1.5 times for such shifts), so the value"),
("Chicago: 10 hours at 1.25 times. Seattle and Oregon: 10 hours at 1.5 times. |","Chicago: 10 hours at 1.25 times. Seattle and Oregon: premium of 1.5 times. |"),
("(Chicago 10 hours at 1.25 times; Seattle and Oregon 10 hours at 1.5 times). Rule can","(Chicago 10 hours at 1.25 times; Seattle and Oregon premium of 1.5 times). Rule can"),
("(Chicago 10 hours at 1.25 times; Seattle and Oregon 10 hours at 1.5 times). The rule stays","(Chicago 10 hours at 1.25 times; Seattle and Oregon premium of 1.5 times; no value other than Chicago's 10 hours is recorded). The rule stays"),
])
t=open(P).read()
a=t.index("**What the bullet means")
b=t.index("\n",a)
t=t[:a]+"**What the figures mean.** The coverage figure is +30 percentage points (from about 42% to about 72%), not a relative 30%; a relative 30% would be 42% to about 55% (42 x 1.3 = 54.6). The regression figure counts regression defects (JIRA tickets with a \"regression\" label on the LFSO component) per release, not failed test runs, which change every day."+t[b:]
a=t.index("## 22. Where sources give different figures")
b=t.index("## Glossary")
t=t[:a]+"""## 22. Where sources give different figures

| Topic | Figure used in this file | Other figure in the sources |
|---|---|---|
| Chicago posting lead | 14 days (client rule); Chicago required 10 days in 2021 | Chicago required 14 days from July 1, 2022. |

"""+t[b:]
open(P,'w').write(t)
