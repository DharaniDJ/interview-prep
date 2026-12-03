# Parker Usage and Use Case Guidelines

| Field | Value |
|---|---|
| Type | Quip document |
| ID | Ae6fA4Qrb2v8 |
| Project | RAGAS gate |
| Words | 723 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- How is Parker currently being used?
- How are we bridging the gap?
- \(Once we deliver\) How should teams build their experiences on Parker?
- How do we educate users and drive engagement?
- Open Questions

## Content

## How is Parker currently being used?
As previously discussed, Parker currently has limited repeat engagement. We average 25 monthly users who ask questions of Parker organically. A vast majority of the traffic to Parker currently - 95.4% of all user queries over the past 3 months - is being driven by the launch summary component on the LA dashboard.
​
Analyzing the conversation history between Feb 1 and May 1, we get the following insights:

```
Overall Helpfulness Rate: 57.0%  
    
  ┌──────────────────────────────────┬───────┬───────┐  
  │ Category                         │ Count │ %     │  
  ├──────────────────────────────────┼───────┼───────┤  
  │ Helpful/substantive answers      │ 167   │ 57.0% │  
  ├──────────────────────────────────┼───────┼───────┤  
  │ Could not answer (no info/tools) │ 101   │ 34.5% │  
  ├──────────────────────────────────┼───────┼───────┤  
  │ Asked for clarification          │ 25    │ 8.5%  │  
  └──────────────────────────────────┴───────┴───────┘  
    
  Topics the Assistant Handles Well:  
    
  - Digital Central / Launch Acceleration — clear, detailed explanations of the platform, features, and onboarding process  
  - Accounting / ReGen / FRK — supported use cases, ARK vs Axon, accounting requirements  
  - Subscription features — standard/non-standard features, grace periods, free trials  
  - ASIN creation / DPMC — tool recommendations and workflows  
  - Digital ordering (DiCE/DOX) — pipeline architecture, plugin creation  
    
  Topics the Assistant Cannot Answer Adequately:  
    
  ┌─────────────────────────────────────────────┬───────────────────────────────────────────────────────────────────────────────────────────────┐  
  │ Category                                    │ Examples                                                                                      │  
  ├─────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────────────────────┤  
  │ Pricing/Offer lookups (24 queries)          │ "explain pricing of amzn1.dv.offer.e14dcbce...", "what is the price driver of B01CRJ54V6?"    │  
  ├─────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────────────────────┤  
  │ Access/Permissions/URLs (10 queries)        │ "How can I provide access to the LA Console?", "what is the URL for FRK consoles?"            │  
  ├─────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────────────────────┤  
  │ Internal team/system specifics (11 queries) │ "What is the difference between DiCE PW and FW?", "Tell me more about DiCE plugins for FILCA" │  
  ├─────────────────────────────────────────────┼───────────────────────────────────────────────────────────────────────────────────────────────┤  
  │ Debugging/errors (blocked by guardrails)    │ "JEM File generation failed because framesDataObject is null"                                 │  
  └─────────────────────────────────────────────┴───────────────────────────────────────────────────────────────────────────────────────────────┘
```
Another observation is the types of users interacting with Parker:

```
By Job Family  
    
  ┌────────────┬─────────┬───────┐  
  │ Job Family │ Queries │ %     │  
  ├────────────┼─────────┼───────┤  
  │ SDE        │ 156     │ 63.9% │  
  ├────────────┼─────────┼───────┤  
  │ PMT        │ 43      │ 17.6% │  
  ├────────────┼─────────┼───────┤  
  │ TPM        │ 18      │ 7.4%  │  
  ├────────────┼─────────┼───────┤  
  │ PRGMGT     │ 10      │ 4.1%  │  
  ├────────────┼─────────┼───────┤  
  │ FINPLN     │ 8       │ 3.3%  │  
  ├────────────┼─────────┼───────┤  
  │ PRDMGT     │ 4       │ 1.6%  │  
  ├────────────┼─────────┼───────┤  
  │ BIENG      │ 2       │ 0.8%  │  
  ├────────────┼─────────┼───────┤  
  │ DATENG     │ 1       │ 0.4%  │  
  ├────────────┼─────────┼───────┤  
  │ SUPENG     │ 1       │ 0.4%  │  
  ├────────────┼─────────┼───────┤  
  │ TEMP       │ 1       │ 0.4%  │  
  └────────────┴─────────┴───────┘
```

```
By Department  
    
  ┌────────────────────────────────┬─────────┬───────┐  
  │ Department                     │ Queries │ %     │  
  ├────────────────────────────────┼─────────┼───────┤  
  │ Digital Acceleration           │ 170     │ 69.7% │  
  ├────────────────────────────────┼─────────┼───────┤  
  │ SW-DeviceSales,Inv,FinSysAutom │ 11      │ 4.5%  │  
  ├────────────────────────────────┼─────────┼───────┤  
  │ PV US Marketplace (Non-Tech)   │ 10      │ 4.1%  │  
  ├────────────────────────────────┼─────────┼───────┤  
  │ Accounting                     │ 8       │ 3.3%  │  
  ├────────────────────────────────┼─────────┼───────┤  
  │ Amazon Device Products -Tahoe  │ 7       │ 2.9%  │  
  ├────────────────────────────────┼─────────┼───────┤  
  │ PV Commerce                    │ 7       │ 2.9%  │  
  ├────────────────────────────────┼─────────┼───────┤  
  │ FireTV Devices Organization    │ 5       │ 2.0%  │  
  ├────────────────────────────────┼─────────┼───────┤  
  │ Amazon MX Player (fka 7291)    │ 5       │ 2.0%  │  
  ├────────────────────────────────┼─────────┼───────┤  
  │ PVI CAM & Partnerships         │ 4       │ 1.6%  │  
  ├────────────────────────────────┼─────────┼───────┤  
  │ AWS Infrastructure as Code     │ 4       │ 1.6%  │  
  ├────────────────────────────────┼─────────┼───────┤  
  │ Music Growth and Marketing     │ 3       │ 1.2%  │  
  ├────────────────────────────────┼─────────┼───────┤  
  │ Others (9 departments)         │ 10      │ 4.1%  │  
  └────────────────────────────────┴─────────┴───────┘
```
Despite the initial target persona being external business clients, who might not be technically-inclined, a majority of queries to Parker is from SDEs within DA.
## How are we bridging the gap?
Through our bi-weekly review of Parker’s conversation history, we identify action items that would improve Parker’s responses. We can see the impact of the action items when we do a month-on-month comparison:

```
Overall Helpfulness Rate:  
    
  ┌─────────────────────────┬──────────┬──────────┬──────────┐  
  │ Category                │ Feb 2026 │ Mar 2026 │ Apr 2026 │  
  ├─────────────────────────┼──────────┼──────────┼──────────┤  
  │ Helpful/substantive     │ 42.4%    │ 67.5%    │ 62.9%    │  
  ├─────────────────────────┼──────────┼──────────┼──────────┤  
  │ Could not answer        │ 45.7%    │ 24.7%    │ 28.9%    │  
  ├─────────────────────────┼──────────┼──────────┼──────────┤  
  │ Asked for clarification │ 12.0%    │ 7.8%     │ 8.2%     │  
  └─────────────────────────┴──────────┴──────────┴──────────┘
```
But as identified above, there remain gaps in Parker’s knowledge and capabilities that we have not bridged, resulting in it not being able to answer **28.9%** of queries in April. As highlighted above, the main gaps are:
* Pricing analysis capability.
* Domain knowledge that isn’t directly related to digital product launches.
* Troubleshooting/debugging queries.
To bridge this gap, we have the following initiatives underway:
* **Integrating Federated Tools with Parker \[IN PROGRESS\] \[ETA:** 5/15**\]**
 * Integrating Federated Agents with Parker **\[PENDING\] **[**ETA**: ?]
* **Uploading Documentation to Parker’s KB via self-service console [Digital Central prod page /admin/home]**
 * Without access control and discovery via search **\[COMPLETED\]**
 * With access control** \[IN PROGRESS\]** [**ETA**: 5/30]
* **Integrating Federated S3 buckets with Parker’s KB \[PENDING\]** [**ETA**: ?]
* **“Ask Parker” to troubleshoot errors encountered on DC applications \[IN PROGRESS\] \[ETA:** Q2]
## \(Once we deliver\) How should teams build their experiences on Parker?
Review the drafted Parker Experience Guardrails [here](https://amazon-my.sharepoint.com/:w:/r/personal/heshamid_amazon_com/_layouts/15/Doc.aspx?sourcedoc=%7B20DF4938-CA46-40FC-87E4-EF7B7F62AB4F%7D&file=Parker%20Experience%20Guardrails.docx&wdLOR=c636677F9-C182-B844-B766-C982578D3AFB&fromShare=true&action=default&mobileredirect=true).
## How do we educate users and drive engagement?
​
## Open Questions
* Do we stick with the same mental model around Parker primarily being intended for external business clients? If not, should we integrate more technical knowledge and capabilities with Parker, targeting the SDEs?


## Links found

_No links found._
