# Parker Conversation Analysis and Improvements

| Field | Value |
|---|---|
| Type | Quip document |
| ID | CxkzApg98aGw |
| Project | Federated KB |
| Words | 4895 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- Overview
- Action Items
- Analyses and Observations
  - October 30, 2026
  - September 15, 2026
  - July 30, 2026
  - July 9, 2026
  - June 18, 2026
  - June 4, 2026
  - Apr 23, 2026
  - Mar 19, 2026
  - Feb 26, 2026
  - Feb 12, 2026
- Comments
  - Comment Thread 1 {#comment-1}
  - Comment Thread 2 {#comment-2}
  - Comment Thread 3 {#comment-3}
  - Comment Thread 4 {#comment-4}
  - Comment Thread 5 {#comment-5}
  - Comment Thread 6 {#comment-6}
  - Comment Thread 7 {#comment-7}
  - Comment Thread 8 {#comment-8}
  - Comment Thread 9 {#comment-9}

## Content

## Overview
This document tracks the bi-weekly analyses conducted on Parker’s conversation history in production. The goal is to identify the recurring topics that users ask questions about, and the topics that Parker doesn’t handle well. To conduct the analyses, we will export data from the conversation dashboard  [internal link removed: us-east-1.quicksight.aws]set up by the MIDAS team and use Kiro to generate insights.
​
The sections below contain the action items identified, tied to the corresponding analysis.
## Action Items
|#|Task|Description|SIM/Asana|Status|Owner|Comments|
|---|---|---|---|---|---|---|
|1|Add pricing documentation to Parker's KB|Pricing team needs to add documentation to Parker's KB. This is related to the pricing audit. This could perhaps be ingested via the Orbit console registry, once we're aligned on a path forward regarding that application's prod readiness.  
  
Feb 12, 2026 [Quip doc CxkzApg98aGw]|​|In Progress|DCI|Pending alignment regarding Orbit and the audit tool's integration with Parker.  
  
**Update:** Alignment reached with the DCI team on integrating the Prexa agent with Parker as a tool, at least in the short term, while we look into the long-term integration approach.|
|2|Handle questions around ownership|A recurring theme has been users asking Parker about which team to reach out for their questions/needs. Currently, Parker's KB doesn't have this information.  
  
Feb 12, 2026 [Quip doc CxkzApg98aGw]|​|Not Started|[Quip doc fGZ9EAMFFkX]Hesham Darwish [Quip doc fGZ9EAMFFkX]|Hesham to circle back on this, as this ties into his vision for DA intake as well, i.e. how to redirect users to the right team when Parker can't answer a question adequately.|
|3|Handle questions around native application permissions|Users frequently ask Parker how to get access to a DC app that they don't have permissions for.   
  
Feb 12, 2026 [Quip doc CxkzApg98aGw]|[Asana](https://app.asana.com/1/8442528107068/task/1213270893809262)|Completed|[Quip doc KMd9EAYFiL0]Nitish Sekar [Quip doc KMd9EAYFiL0]|[image: Screenshot 2026-02-24 at 6.30.30 PM.png]|
|4|Improve CX for launch summary CX when users ask for "all launch statuses"|Currently, we only provide launch summary info for a single launch, so the user needs to be very specific.  
  
Feb 12, 2026 [Quip doc CxkzApg98aGw]|[Asana](https://app.asana.com/1/8442528107068/task/1213270893809261)|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|​|
|5|Update LA documentation to contain information around technical inputs and the onboarding journey in general.|Update LA documentation with SOPs for client owned action items  
  
Add documentation for additional LA related acronyms such as PCESIL, DSPM etc.  
  
Feb 12, 2026 [Quip doc CxkzApg98aGw]|[Asana](https://app.asana.com/1/8442528107068/project/1213270600575875/task/1213194437108458)|Completed|[Quip doc KMd9EAYFiL0]Nitish Sekar [Quip doc KMd9EAYFiL0]|​|
|6|Update the ReGen and DocHub docs to highlight artifacts can be accessed using them.|Need to edit the content ingested for these apps.  
  
Feb 12, 2026 [Quip doc CxkzApg98aGw]|[Asana](https://app.asana.com/1/8442528107068/task/1213270893809260)|Completed|[Quip doc KMd9EAYFiL0]Nitish Sekar [Quip doc KMd9EAYFiL0]|​|
|7|Fix UI styling when Parker response contains SQL, code or similar markdown content|Refer to the task for screeenshots  
  
Feb 26, 2026 [Quip doc CxkzApg98aGw]|[Asana](https://app.asana.com/1/8442528107068/project/1211632763523695/task/1213444502253408?focus=true)|Not Started|[Quip doc MWe9EAuVE7W]Kyle Short [Quip doc MWe9EAuVE7W]|​|
|8|Update FRK Console documentation on the console registry|Use Case description should be rephrased to answer prod queries  
  
Feb 26, 2026 [Quip doc CxkzApg98aGw]|[Asana](https://app.asana.com/1/8442528107068/project/1211632763523695/task/1213444502253413?focus=true)|Completed|[Quip doc KMd9EAYFiL0]Nitish Sekar [Quip doc KMd9EAYFiL0]|[image: Screenshot 2026-02-26 at 3.24.47 PM.png]|
|9|Create LA troubleshooting runbook and ingest it to the KB|The knowledge should be available to Parker even while the actual troubleshooting CX is being built.  
  
Feb 26, 2026 [Quip doc CxkzApg98aGw]|[Asana](https://app.asana.com/1/8442528107068/project/1211632763523695/task/1213444502253414?focus=true)|Completed|[Quip doc KMd9EAYFiL0]Nitish Sekar [Quip doc KMd9EAYFiL0]|​|
|10|Fix normalized query regression|We see a regression since we moved from titan to nova. We should fix the prompt, and think about a better SOP to follow when models need to be upgraded.  
  
Feb 26, 2026 [Quip doc CxkzApg98aGw]|[Asana](https://app.asana.com/1/8442528107068/project/1211632763523695/task/1213443281719166?focus=true)|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|​|
|11|Update prompt to avoid returning code snippets|This could be prioritized over Fix UI styling when Parker response contains SQL, code or similar markdown content [Quip doc CxkzApg98aGw].  
Hesham's feedback is to not return code snippets and SQL queries as a part of Parker's response.  
  
Feb 26, 2026 [Quip doc CxkzApg98aGw]|[Asana](https://app.asana.com/1/8442528107068/project/1211632763523695/task/1213461433400445?focus=true)|Not Started|​|​|
|12|Ingest application URLs as a part of application details, so that Parker can respond to questions like "what is the URL for X?"|Similar changes to the permissions and ownership info would be required.  
  
Feb 26, 2026 [Quip doc CxkzApg98aGw]|[Asana](https://app.asana.com/1/8442528107068/project/1211632763523695/task/1213461433400448?focus=true)|Not Started|​|​|
|13|Parker reasoning: Look into chain of thought prompting|We have some preliminary mocks from Hesham and Rodrigo. We need to review it, and work backwards to come up with a solution that leverages chain of thought prompting.  
  
Non-trivial effort required.  
  
Feb 26, 2026 [Quip doc CxkzApg98aGw]|[Asana](https://app.asana.com/1/8442528107068/project/1211632763523695/task/1213461433400451?focus=true)|Completed|[Quip doc MWe9EAuVE7W]Kyle Short [Quip doc MWe9EAuVE7W]|Kyle has implemented this already. Pending dialup. Weblab: [weblab DIGITAL_CENTRAL_CHAIN_OF_THOUGHT_1406955]|
|14|Have Parker fallback to DA Intake when a response can't be provided.|Look into updating capability registry, and the prompt to Bedrock.  
  
Mar 19, 2026 [Quip doc CxkzApg98aGw]|[Asana](https://app.asana.com/1/8442528107068/project/1211632763523695/task/1213742075181719?focus=true)|Completed|[Quip doc KMd9EAYFiL0]Nitish Sekar [Quip doc KMd9EAYFiL0]|​|
|15|Update the glossary available to Parker.|Acronyms that couldn't be answered: "what is DPMC?", "what is PSAA?", "What is PE_DOTD Deal", "What is Biz insights?", "what is DA", "what is bpas setup"   
  
June 4, 2026 [Quip doc CxkzApg98aGw]|​|Not Started|​|​|
|16|Update launch documentation with brief descriptions about each system onboarding. Example: SPID creation.|July 9, 2026 [Quip doc CxkzApg98aGw]|​|Not Started|​|​|
|17|Update Parker KB to have instructions on business level permissions, and how to create new business lines|July 9, 2026 [Quip doc CxkzApg98aGw]|​|Completed|[Quip doc KMd9EAYFiL0]Nitish Sekar [Quip doc KMd9EAYFiL0]|Screen Recording 2026-12-01 at 5.40.22 PM.mov [Quip doc -: blob DIb9AAV1zoO xCNXgu3ZacZiIwSLUQDPVg]|
|18|Fixing Parker response styling. There has been increased whitespace since we upgraded models.|​|​|Not Started|[Quip doc MWe9EAuVE7W]Kyle Short [Quip doc MWe9EAuVE7W]|​|

## Analyses and Observations
### October 30, 2026
Sept to Oct: parker\_report\_20261030\_164451.html [Quip doc -: blob DIb9AAV1zoO VejH2gY6TPZulfow21lArA]
Consolidated with Mar to Sept: ParkerConversationAnalysis\_MarThroughOct2026.html [Quip doc -: blob DIb9AAV1zoO khTzBuLfdkCn1i4iLw09oQ]
​
**Analysis Notes:**
* Overall helpfulness score dropped to **68.5%**.
* Despite adding federated data sources, queries on Systems, teams and ownership knowledge - >9% of queries - received 42% unhelpful answers.
* ReGen and Greenlight are areas of improvement as well.
* Regression in some categories of launch related query responses, such as why is task X not started for my launch.
* Subs-related queries made for features that don’t yet exist.
### September 15, 2026
Aug to Sept: parker\_report\_20260915\_115718.html [Quip doc -: blob DIb9AAV1zoO C1auW6obqfaSl7VgQwHLog]
Consolidated with June to July: parker\_report\_consolidated\_20260915\_121544.html [Quip doc -: blob DIb9AAV1zoO  NbxwoJHNJAH1QiTti6mpg]
​
**Changes made since last analysis:**
* Subscription query tools have been launched in production.
* Greenlight integrated a UAT status tool/agent with Parker. Prod status: unknown
* The launch status tool was expanded to support waves.
**Analysis Notes:**
* Analysis done for August and Sept 2026.
 * Overall helpfulness score: **88.9****%.** A **23.1%** increase as compared to the previous analysis.
 * MoM change in num. of queries from July to August:**134.9%. **This can be attributed to a reduction in queries in July and a spike in queries in August.
 * MoM change in num. of conversations from July to August:**171.9%.**
 * Average queries per conversation reduced further in Aug to **1.61**. This could be because a large % of queries were for subscription details and launch status.
* Since the launch status tool was expanded to support waves, the number of queries might be bloated because we aren’t filtering out the embedded launch summary component to account for PV wave launches.   
**AI:** confirm if this is the case and work with MIDAS if required to filter the additional wave summary embedded queries.
### July 30, 2026
parker\_report\_20260730.html [Quip doc -: blob DIb9AAV1zoO j7yCcXdTHmjj5crPpEG2Hg]
​
**Changes made since last analysis:**
* The Subs LW team has integrated initial tools with Parker in beta, which handles queries about subscription IDs. Planned to be integrated with Parker prod next week, but no clear date for prod launch.
[image: CleanShot 2026-07-29 at 01.55.40@2x.png]**Analysis Notes:**
* Analysis done for June and July 2026, to get the MoM metrics for July.
 * Overall helpfulness score: **72%.** MoM change: **-10.2%**
 * MoM change in num. of queries: **-30%**
 * MoM change in num. of conversations: **-22.3%**
 * Average queries per conversation reduced to **1.86**.
* Breakdown of queries per category:

```
  ┌─────────────────────────────┬──────────────┬──────────────────────────────────┐  
  │ Theme                       │ % of Queries │ Helpfulness Score                    │  
  ├─────────────────────────────┼──────────────┼──────────────────────────────────┤  
  │ Pricing Analysis            │ 47.9%        │ 84.4% — Parker's clear strength  │  
  ├─────────────────────────────┼──────────────┼──────────────────────────────────┤  
  │ Launch Status & Management  │ 16.2%        │ 85.2% — strong when name matches │  
  ├─────────────────────────────┼──────────────┼──────────────────────────────────┤  
  │ Process & Onboarding        │ 12.6%        │ 61.9% — room to improve          │  
  ├─────────────────────────────┼──────────────┼──────────────────────────────────┤  
  │ General Knowledge / Other   │ 12.3%        │ 29.3% — biggest drag on scores   │  
  ├─────────────────────────────┼──────────────┼──────────────────────────────────┤  
  │ Parker Feature / Capability │ 5.4%         │ mixed quality                    │  
  ├─────────────────────────────┼──────────────┼──────────────────────────────────┤  
  │ Subscription Data Lookup    │ 4.8%         │ 25.0% — consistently fails       │  
  └─────────────────────────────┴──────────────┴──────────────────────────────────┘  
  
```
[image: Screenshot 2026-07-30 at 2.06.57 PM.png]* The "General Knowledge / Other" bucket at 12.3% of queries with only 29.3% helpfulness is actually the largest single contributor to the "Cannot Answer" total - things like team ownership questions, ORCA flows, out-of-scope requests.
* Subscription Data Lookup is also a clear area of improvement, but the new subscription tools should have an immediate impact once the subs team dials them up. Testing some of those queries in beta yields better results.  
_Refer to the image._
### July 9, 2026
**Analysis Notes:**[link](https://app.asana.com/1/8442528107068/project/1216311846092604/task/1216438856636576?focus=true)
​
**Notes:**
* Conversation history analyzed for data from June 18 to July 9. There were a total of 201 queries made by users.
* What Parker handles well: Pricing analysis, Launch status & configuration, Subscription lifecycle context, General DA knowledge.
* Where Parker falls short:
 * Business name resolution failures: Repeatedly cannot identify the correct exact business name string when users provide partial or colloquial names. Leads to multi-turn loops with no resolution.
  * Example: User asking about "DSV subscription" spent 6+ turns cycling through name variants; Parker never resolved it.
  * Example: "Business Prime", "PVC / PV Channels" — both ended with deflection to DA Intake Console.
 * Subscription ID lookups: Cannot look up individual subscription IDs (e.g., `PV8GAH0CWQFYAFPRMQB0`, `3HRlXeTsimdhQgEZos3Y`). Asks for `clientOnboardingId` format, because Parker doesn’t support subs use cases yet.
  * Example: "What went wrong with subscription `PV8GAH0CWQFYAFPRMQB0`?" — 6 turns, never resolved.
  * This could be addressed once the Subs LW intern project is completed, i.e. Subs AI agent integration with Parker.
 * Workflow/process questions: Cannot answer procedural questions like "how to create a service provider", "how to add a tag to a subscription", "SEHS.NotifyOrderFulfilledActivity - who triggers this?", "how to create new SPIDs step by step." Consistently defers to DA Intake Console.
 * Org/ownership questions: "Who owns SubsLifecycleEventWorkflow?", "Who is the POC for Audible?", "Where can I see feature requests?" — all unanswerable.
 * Non-DA domain queries: Questions about account migration (Audible CS), ORCA flows, BillerRequestedCancel callers, MCP for Kiro, and cancellation triggers for subscription IDs returned no useful information.
* **Overall Helpfulness Score:** 70%

```
  ┌─────────────────────────┬───────┬──────┐  
  │ Category                │ Count │ %    │  
  ├─────────────────────────┼───────┼──────┤  
  │ Helpful / Substantive   │ ~115  │ ~57% │  
  ├─────────────────────────┼───────┼──────┤  
  │ Asked for Clarification │ ~38   │ ~19% │  
  ├─────────────────────────┼───────┼──────┤  
  │ Could Not Answer        │ ~48   │ ~24% │  
  └─────────────────────────┴───────┴──────┘
```
* Primary engagement is from SDEs (69.7% of queries), followed by PMs (12%).
* Here’s the comparison of Parker’s performance in July (so far) as compared to previous months:

```
Overall Helpfulness Rate:    
  
  ┌─────────────────────────┬──────────┬──────────┬──────────┬──────────┬──────────┬──────────┐  
  │ Category                │ Feb 2026 │ Mar 2026 │ Apr 2026 │ May 2026 │ Jun 2026 │ Jul 2026 │  
  ├─────────────────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼──────────┤  
  │ Helpful/Substantive     │ 42.4%    │ 67.5%    │ 63.2%    │ 79.1%    │ 88%      │ 73.7%    │  
  ├─────────────────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼──────────┤  
  │ Could Not Answer        │ 45.7%    │ 24.7%    │ 31.6%    │ 16.0%    │ 8%       │ 19.7%    │  
  ├─────────────────────────┼──────────┼──────────┼──────────┼──────────┼──────────┼──────────┤  
  │ Asked for Clarification │ 12.0%    │ 7.8%     │ 5.3%     │ 4.9%     │ 4%       │ 6.6%     │  
  └─────────────────────────┴──────────┴──────────┴──────────┴──────────┴──────────┴──────────┘
```
* **Metrics Overview: [internal link removed: us-east-1.quicksight.aws]**
 * There was a 36% increase in total users in June as compared to May.
 * There was a 91% increase in total messages in June as compared to May, discounting noisy queries like greetings. _Refer to the table below._
 * July is on track to reach a similar number of messages as June, but through significantly more conversations. This is because avg. message count per conversation has dropped to 1.23 so far in July, as compared to 2.64 in June. This could be attributed to a gradual decrease in weekly usage of the Pricing agent.
[image: Screenshot 2026-07-09 at 4.17.32 PM.png]
```
User Queries Month-over-Month (Feb–July 2026)  
    
  ┌───────┬─────────┬────────────┬───────┐  
  │ Month │ Queries │ MoM Change │ MoM % │  
  ├───────┼─────────┼────────────┼───────┤  
  │ Feb   │ 86      │ —          │ —     │  
  ├───────┼─────────┼────────────┼───────┤  
  │ Mar   │ 65      │ -21        │ -24%  │  
  ├───────┼─────────┼────────────┼───────┤  
  │ Apr   │ 76      │ +11        │ +17%  │  
  ├───────┼─────────┼────────────┼───────┤  
  │ May   │ 167     │ +91        │ +120% │  
  ├───────┼─────────┼────────────┼───────┤  
  │ Jun   │ 319     │ +152       │ +91%  │  
  ├───────┼─────────┼────────────┼───────┤  
  │ Jul*  │ 76      │ -243       │ -76%  │  
  └───────┴─────────┴────────────┴───────┘  
    
    
  Feb ████████████████████ 86  
  Mar ███████████████ 65  
  Apr ██████████████████ 76  
  May ████████████████████████████████████████ 167  
  Jun ████████████████████████████████████████████████████████████████████████████ 319  
  Jul ██████████████████ 76*
```
### June 18, 2026
**Analysis Notes: **[link](https://app.asana.com/1/8442528107068/project/1215460896875610/task/1215849273586517?focus=true)
​
**Changes Made since Last Analysis:**
* The Pricing agent has been dialed up in production (without streaming support, currently).
**Notes:**
* Conversation history analyzed for data from June 1 to June 18. There were a total of 269 queries made by users.
* **Overall Helpfulness Score:** 91.1%
* Strong areas:
 * **Pricing queries supported via Prexa integration \(46.5% of all queries\).** Parker via Prexa resolves ASINs to offers, retrieves computation documents, explains pricing drivers, and correctly prompts for missing parameters (territory, quality tier, consumption type) before proceeding.
 * **Launch status & marketplace queries \(16% of all queries\).** Reliably retrieves launch progress, onboarding task status, and marketplace presence. Soft-lands gracefully when users lack permissions.
 * **Onboarding guidance \(10.4% of all queries\).** Subscription launch steps, feature selection, BRD processes, and commerce onboarding flows.
 * **Testing/DevEx questions \(8.9%\)**. Generally handled adequately.
* Weak areas (2.6% of turns, 7 queries):

```
  ┌──────────────────────────────────────┬────────────────────────────────────────────────────────────────────────────────────────────────────────────┬────────────────────────────────────────────────────────────────────────────────────────┐  
  │ Category                             │ Example Queries                                                                                            │ Failure Mode                                                                           │  
  ├──────────────────────────────────────┼────────────────────────────────────────────────────────────────────────────────────────────────────────────┼────────────────────────────────────────────────────────────────────────────────────────┤  
  │ Out-of-scope domains                 │ "was there any competitor matching activity for vendor UXDY1", "do you store any DSAR translation mapping" │ Correctly declines but exposes a capability gap for users who expect broader coverage  │  
  ├──────────────────────────────────────┼────────────────────────────────────────────────────────────────────────────────────────────────────────────┼────────────────────────────────────────────────────────────────────────────────────────┤  
  │ Incomplete launches                  │ FireTVTyrell refund policy (launch at 49.6%)                                                               │ Config doesn't exist yet; Parker explains why but can't answer the underlying question │  
  ├──────────────────────────────────────┼────────────────────────────────────────────────────────────────────────────────────────────────────────────┼────────────────────────────────────────────────────────────────────────────────────────┤  
  │ Ambiguous follow-ups without context │ "is there a hard override set for this offerid?" (no prior offer ID)                                       │ Blocks with "no data found" instead of recognizing the missing context                 │  
  └──────────────────────────────────────┴────────────────────────────────────────────────────────────────────────────────────────────────────────────┴────────────────────────────────────────────────────────────────────────────────────────┘
```
* Here’s the comparison of Parker’s performance in June (so far) as compared to previous months:

```
Overall Helpfulness Rate:  
    
  ┌─────────────────────────┬──────────┬──────────┬──────────┬──────────┬──────────┐  
  │ Category                │ Feb 2026 │ Mar 2026 │ Apr 2026 │ May 2026 │ Jun 2026*│  
  ├─────────────────────────┼──────────┼──────────┼──────────┼──────────┼──────────┤  
  │ Helpful/substantive     │ 42.4%    │ 67.5%    │ 63.2%    │ 79.1%    │ 91.1%    │  
  ├─────────────────────────┼──────────┼──────────┼──────────┼──────────┼──────────┤  
  │ Could not answer        │ 45.7%    │ 24.7%    │ 31.6%    │ 16.0%    │ 2.6%     │  
  ├─────────────────────────┼──────────┼──────────┼──────────┼──────────┼──────────┤  
  │ Asked for clarification │ 12.0%    │ 7.8%     │ 5.3%     │ 4.9%     │ 6.3%     │  
  └─────────────────────────┴──────────┴──────────┴──────────┴──────────┴──────────┘
```
* **Metrics Overview [internal link removed: us-east-1.quicksight.aws]:**
 * Avg. messages per conversation has increased from 1.64 to 3.22 MoM, while there has been a ~62% increase in the number of messages, as of June 18th. A large part of this can be attributed to the Pricing integration. _Refer to the table below. _
 * Avg. response time and user perceived latency (p90) have increased for the same reason, but the upcoming streaming support for agent integration should help with that.

```
Topic Breakdown of Multi-turn Conversations (3+ turns)  
    
  ┌────────────────────────────────────┬───────┬───────┐  
  │ Topic                              │ Count │ %     │  
  ├────────────────────────────────────┼───────┼───────┤  
  │ Pricing analysis (DIPS/GTI/offers) │ 23    │ 67.6% │  
  ├────────────────────────────────────┼───────┼───────┤  
  │ Launch status / marketplace        │ 5     │ 14.7% │  
  ├────────────────────────────────────┼───────┼───────┤  
  │ How-to / process guidance          │ 3     │ 8.8%  │  
  ├────────────────────────────────────┼───────┼───────┤  
  │ Subscription config / features     │ 2     │ 5.9%  │  
  ├────────────────────────────────────┼───────┼───────┤  
  │ Other                              │ 1     │ 2.9%  │  
  └────────────────────────────────────┴───────┴───────┘
```
* Queries by department:

```
By Department  
    
  ┌────────────────────────────────┬─────────┬───────┐  
  │ Department                     │ Queries │ %     │  
  ├────────────────────────────────┼─────────┼───────┤  
  │ Digital Acceleration           │ 192     │ 71.4% │  
  ├────────────────────────────────┼─────────┼───────┤  
  │ PV US Marketplace (Non-Tech)   │ 29      │ 10.8% │  
  ├────────────────────────────────┼─────────┼───────┤  
  │ US PV Away Heads               │ 20      │ 7.4%  │  
  ├────────────────────────────────┼─────────┼───────┤  
  │ PV Experience Tech             │ 12      │ 4.5%  │  
  ├────────────────────────────────┼─────────┼───────┤  
  │ PV Content & Partner Lifecycle │ 6       │ 2.2%  │  
  ├────────────────────────────────┼─────────┼───────┤  
  │ PV Commerce                    │ 5       │ 1.9%  │  
  ├────────────────────────────────┼─────────┼───────┤  
  │ PVI CAM & Partnerships         │ 3       │ 1.1%  │  
  ├────────────────────────────────┼─────────┼───────┤  
  │ SW-DeviceSales,Inv,FinSysAutom │ 1       │ 0.4%  │  
  ├────────────────────────────────┼─────────┼───────┤  
  │ Accounting                     │ 1       │ 0.4%  │  
  └────────────────────────────────┴─────────┴───────┘
```
* **Ad Hoc Q: **Should we expand Parker to full screen by default? A question surfaced by Senthil in the Promos syncup.
### June 4, 2026
**Analysis Notes: **[link](https://app.asana.com/1/8442528107068/project/1215069431676120/task/1215439524578354?focus=true)
​
**Changes Made since Last Analysis:**
* The Parker conversation dashboard has radio buttons to filter out traffic from the LA dashboard summary component (which is >95% of all traffic). Thanks to [Quip doc MTC9EAb0Kdt]Soujanya Subbaiah [Quip doc MTC9EAb0Kdt].
* We’ve updated the Parker KB with documents describing the launch workflows. These were generated using Claude skills that read the workflow modeled in code, and generate structured documents that would result in better context retrieval. Though this can use some more testing and feedback.
**Notes:**
Here’s the comparison of Parker’s performance in May as compared to previous months:

```
Overall Helpfulness Rate:  
    
  ┌─────────────────────────┬──────────┬──────────┬──────────┬──────────┐  
  │ Category                │ Feb 2026 │ Mar 2026 │ Apr 2026 │ May 2026 │  
  ├─────────────────────────┼──────────┼──────────┼──────────┼──────────┤  
  │ Helpful/substantive     │ 42.4%    │ 67.5%    │ 63.2%    │ 79.1%    │  
  ├─────────────────────────┼──────────┼──────────┼──────────┼──────────┤  
  │ Could not answer        │ 45.7%    │ 24.7%    │ 31.6%    │ 16.0%    │  
  ├─────────────────────────┼──────────┼──────────┼──────────┼──────────┤  
  │ Asked for clarification │ 12.0%    │ 7.8%     │ 5.3%     │ 4.9%     │  
  └─────────────────────────┴──────────┴──────────┴──────────┴──────────┘
```
The trend is clear: May shows significant improvement, with helpful responses jumping from ~63% to ~79%, "could not answer" being cut nearly in half (32% → 16%), and with clarification requests staying stable around 5%. _More information on the previous comparison __here_ [Quip doc Ae6fA4Qrb2v8: Parker Usage and Use Case Guidelines]_. I re-ran the analysis for April with the latest dataset [internal link removed: us-east-1.quicksight.aws]._
​
Key takeaways:
* Here are the "could not answer" queries in May grouped by type:

```
  
  ┌────────────────────────┬───────┬─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┐  
  │ Category               │ Count │ Examples                                                                                                                                                │  
  ├────────────────────────┼───────┼─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤  
  │ Offer pricing/details  │ 11    │ "explain pricing of amzn1.dv.offer.xxx", "Can you tell me the pricing drivers for this offer id?", "Get offer details for ASIN B0GB4VNBDW"              │  
  ├────────────────────────┼───────┼─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤  
  │ Unknown acronyms/terms │ 6     │ "what is DPMC?", "what is PSAA?", "What is PE_DOTD Deal", "What is Biz insights?", "what is DA", "what is bpas setup"                                   │  
  ├────────────────────────┼───────┼─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤  
  │ Process/how-to         │ 4     │ "How do I create a new business name?", "how can I create a new tier for my product?", "what do I need to do to add more data to parker about my tools" │  
  ├────────────────────────┼───────┼─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤  
  │ Configuration lookups  │ 3     │ "how did Music configure fulfillment in UK?", "how did Prime configure its subscription in ES", "what is the bindle for Prime"                          │  
  ├────────────────────────┼───────┼─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤  
  │ Out-of-scope/ambiguous │ 2     │ "I don't understand why I'm being asked to review this request", "give me the list of all project names and GLPG"                                       │  
  └────────────────────────┴───────┴─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘  

```
* Offer-level pricing queries remain the #1 gap (42% of failures), consistent with April. The second biggest gap is internal acronym/term definitions. Both suggest clear opportunities: a pricing lookup tool integration and an expanded glossary/knowledge base.
 * As of June 4, we have dialed up JWTs in production, which now unblocks the Pricing team from dialing up the short-term integration approach for the Prexa agent, i.e. Parker will be able to answer the pricing-related queries with high user-perceived latency. Work is underway to support the long-term integration with streaming, that would reduce the UPL. Weblab: PREXA\_PARKER\_INTEGRATION\_1402800 [weblab PREXA_PARKER_INTEGRATION_1402800]
 * **Action item:** Update’s the glossary available to Parker.
* User engagement increase:

```
User Queries Month-over-Month (Feb–May 2026)  
    
  ┌───────┬─────────┬────────────┬───────┐  
  │ Month │ Queries │ MoM Change │ MoM % │  
  ├───────┼─────────┼────────────┼───────┤  
  │ Feb   │ 86      │ —          │ —     │  
  ├───────┼─────────┼────────────┼───────┤  
  │ Mar   │ 65      │ -21        │ -24%  │  
  ├───────┼─────────┼────────────┼───────┤  
  │ Apr   │ 76      │ +11        │ +17%  │  
  ├───────┼─────────┼────────────┼───────┤  
  │ May   │ 167     │ +91        │ +120% │  
  └───────┴─────────┴────────────┴───────┘  
    
    Feb ████████████████████ 86  
    Mar ███████████████ 65  
    Apr ██████████████████ 76  
    May ████████████████████████████████████████ 167
```
* Usage is heavily concentrated in the Digital Acceleration department (78%) and among SDEs (80%), suggesting the tool is primarily used by the team building/testing it, with limited organic adoption from other business stakeholders so far.
### Apr 23, 2026
**Analysis Notes: **[Asana link](https://app.asana.com/1/8442528107068/project/1214007490160755/task/1214206999224243?focus=true)
### Mar 19, 2026
**Analysis Notes:**[Asana link](https://app.asana.com/1/8442528107068/project/1213647119393191/task/1213731006680617?focus=true)
**Notes:**
* Overall response quality:
 * **Helpful or partially helpful:** 54.8%
 * **Not helpful:** 45.2%
* Primary usage is still by DA users (62% of queries), with a handful of queries from PV, FireTV, Accounting and Payments.
* Topics where Parker fails:
 * Pricing & Offer Lookups (4 questions, 0% fully helpful)
  * Next steps? We will have a follow-up discussion internally with Rodrigo, before we reach out to DCI.
 * [💬](#comment-1)System Onboarding Status (6 questions, 0% helpful)
  * Updating the LA documentation with SOPs for client owned action items might help here.
 * Acronyms & Terminology (4 questions, 0% helpful)
  * Need to update our glossary.
   * maybe we can use this wiki too - [wiki: DSOA / Team_Content / Glossary]
 * [💬](#comment-2)Internal Tool URLs (2 questions, 0% fully helpful)
 * System Capabilities & Feature Coverage (3 questions, 0% fully helpful)
 * Source Attribution & Transparency (2 questions, 0% fully helpful)
 * Team Ownership & Org Structure (1 question, 0% helpful)
  * This should improve for teams owning UI applications. Need to look into the same for service documentation.
 * Person Lookups (1 question, 0% helpful)
  * Should this even be supported?
* Repeated failures without escalation remains an issue, similar to the previous review. I’ve added an action item [Quip doc CxkzApg98aGw: Parker Conversation Analysis and Improvements] to address this.
* Questions asked about the following terms that Parker couldn’t respond to:
 * cmt_tier_segment rule execution
 * [💬](#comment-3)Is concession Refund no cancel a supported use case for Accounting for 1P and IAP apple/google?
 * DFS devo onboarding
### Feb 26, 2026
**Analysis Notes: **[Asana link](https://app.asana.com/1/8442528107068/project/1213270600575875/task/1213444043589693?focus=true)
**Notes:**
* [💬](#comment-4)Not from the conversation analysis, but I identified a bug with the data ingestion pipeline that prevented docs from being sync'd when applications had tags - which would've been most docs. I fixed the issue, and now the prod KB should be in a better state.
* Folks still ask pricing detail questions. Discuss next steps for the DCI tool. We haven't had follow-up discussions with them after the initial consult. In the meantime, we will start implementation for the MCP gateway.
* [💬](#comment-5)Users were asking troubleshooting questions around JEM failures. We didn't ingest the knowledge to the KB after the hackathon. While we work on the troubleshooting CX, we can ingest the troubleshooting runbook to the KB.
* [💬](#comment-6)Do we want to support questions like "what is the URL for FRK console?". Users will be redirected to the the app if they ask questions around the use cases.
* [💬](#comment-7)How do we want to support historical data/metrics queries?
* More questions around LA dependencies (like DiCE) not answered well. We need to continue updating LA documentation, and hope the DiCE folks also update service docs.
* Need to update FRK console use case documentation.
* [💬](#comment-8)Found a UI bug when Parker returns SQL queries in the response. We should fix the bug, but should guardrails prevent SQL queries from being returned?
* [💬](#comment-9)Analysis also recommended having a better fallback CX for when Parker can't respond to the user's query. I can look into the fallback to DA Intake again.
* We identified that multi-turn queries could have low quality responses after we had to upgrade the model. We need to fix the normalization prompt to fix the regression.
**Product OH Notes:**
* https://www.figma.com/design/KqMIk4NCMoKjOWVHfgVhiu/0105-DC-%7C-Parker-Reasoning-XP---Mockup?node-id=4001-10141&m=dev -Mocks for Parker reasoning
### Feb 12, 2026
**Analysis Notes:**[Asana link](https://app.asana.com/1/8442528107068/task/1213194437108458/comment/1213194437108463?focus=true)
**Open Questions:**[Asana link](https://app.asana.com/1/8442528107068/task/1213194437108458/comment/1213194437108465?focus=true)
**Product OH Notes:**
* AI: Pricing team needs to add documentation to Parker's KB. This is related to the pricing audit. This could perhaps be ingested via the Orbit console registry.
* AI: Handle questions around ownership. Hesham to circle back on this.
* AI: For questions around native app permissions, respond with bindles or team information.
* AI: For bulk launch summary queries, we need to provide a list of launches if a user asks general queries or status of "all", and then have them specify one launch for more info.
* AI: Nitish to own bi-weekly reviews on Parker conversations and areas of improvement.


## Comments

### Comment Thread 1 {#comment-1}

> System Onboarding Status (6 questions,

Hesham Darwish: interested to dive deeper in these - we should prioritize updating our SOPs

### Comment Thread 2 {#comment-2}

> Internal Tool URLs

Hesham Darwish: Is it the same thing? user asking specifically for the URL?

Nitish Sekar: Yup same as last time, but only a couple such queries. I didn't have the bandwidth to prioritize the fix for this.

### Comment Thread 3 {#comment-3}

> Is concession Refund no cancel a supported use case for Accounting for 1P and IAP apple/google?

Hesham Darwish: I actually got feedback from accounting that parker did respond to this

Nitish Sekar: Hmmm, okay. Maybe Kiro didn't have the right context to classify it as helpful.

### Comment Thread 4 {#comment-4}

> Not from the conversation analysis, but I identified a bug with the data ingestion pipeline that prevented docs from being sync'd when applications had tags - which would've been most docs. I fixed the issue, and now the prod KB should be in a better state.

Hesham Darwish: interesting - how did this not affect the accuracy before? Do you think we need to update our ground truth questions?

Nitish Sekar: Our ground truth was LA-specific, for which we had manually ingested the quip. When I tried removing the manual override and ingest the doc via the pipeline, I noticed the bug. So the LA accuracy wouldn't have been affected, but the actual scope of the KB was lower than what we'd have assumed.

### Comment Thread 5 {#comment-5}

> Users were asking troubleshooting questions around JEM failures. We didn't ingest the knowledge to the KB after the hackathon. While we work on the troubleshooting CX, we can ingest the troubleshooting runbook to the KB

Hesham Darwish: JEM failures in LA ?

### Comment Thread 6 {#comment-6}

> Do we want to support questions like "what is the URL for FRK console?". Users will be redirected to the the app if they ask questions around the use cases.

Hesham Darwish: what is the current response for that?

Nitish Sekar: `I don't have the URL for FRK Console in the information available to me. For access to FRK Console and specific URL details, you'll need to reach out to the FRK Automation team at frk-automation@amazon.com. They own and maintain the application and can provide you with the proper access information and URL.`

You'd get the URL (or the navigation for it) if you ask about FRK Console

### Comment Thread 7 {#comment-7}

> How do we want to support historical data/metrics queries?

Hesham Darwish: We have a call on Monday with Stargate that should help us with this
👍 1

### Comment Thread 8 {#comment-8}

> Found a UI bug when Parker returns SQL queries in the response. We should fix the bug, but should guardrails prevent SQL queries from being returned?

Nitish Sekar: Update prompt to avoid returning code snippets

### Comment Thread 9 {#comment-9}

> Analysis also recommended having a better fallback CX for when Parker can't respond to the user's query. I can look into the fallback to DA Intake again.

Hesham Darwish: what are the cases where user did not have a fallback?

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | fGZ9EAMFFkX |
| Quip doc | KMd9EAYFiL0 |
| Quip doc | DdL9EAlqYct |
| Quip doc | MWe9EAuVE7W |
| Quip doc | MTC9EAb0Kdt |
| Quip doc | Ae6fA4Qrb2v8 |
| Wiki page | DSOA/Team\_Content/Glossary |
| Wiki page | DSOA/Team_Content/Glossary |
| Figma file | KqMIk4NCMoKjOWVHfgVhiu |
