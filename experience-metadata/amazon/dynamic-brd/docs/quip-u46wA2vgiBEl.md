# \[2024-04-29\] Samurai Review Comments: Architecture for Digital Central using Katal + Mons

| Field | Value |
|---|---|
| Type | Quip document |
| ID | u46wA2vgiBEl |
| Project | Federated KB / Dynamic BRD (linked) |
| Words | 946 |
| Depth | 1 |
| Found from | linked from isIkAotX8iBQ |

## Outline

- Comments
  - Other Comments

## Content

||A|B|C|D|
|---|---|---|---|---|
|1|_Samurai Request SIM_: [SIM P127191774]|​|​|​|
|2|_Document to review_: Digital Central: UI Architecture and Federation \(WIP\) [Quip doc isIkAotX8iBQ]|​|​|​|
|3|​|​|​|​|
|4|_Note_: For quip docs, enable line numbers (View -> Show Line Numbers)|​|​|​|
|5|​|​|​|​|
|6|Line #  
from doc|Comment From (alias)|Comment|Response (to fill during discussion only)|
|7|65|ajith|Do we have the requirements to say that Digital Central home and tenant applications would have same look and feel (beyond header and nav bar)? If yes, any high level thoughts on achieving it?|Yes. I've called this out as one of the tenets. The vision for DC is to provide a unified experience to users, which means having similar look and feel across the website. The proposal is to leverage Meridian as the framework of choice to render the UI. My recommendation would be for the DC team to provide common resources built on top of Meridian that tenants can consume (similar to DAIS-Meridian).|
|8|65|ajith|I think we need some requirements listed around handshake between application data and tenant data?|Within a federated model, tenant teams would own data specific to their domain, and the platform team should own common data that might be required by all tenant applications. This common data would be vended via backend APIs.   
But this isn’t within the scope of this document. From a UI architecture point of view, relevant context would be persisted through to all tenant applications via Mons Protocol V2 [wiki: Mons / Protocol / v2], which would be required to invoke the aforementioned backend APIs.   
Hope this answers the question.|
|9|45|wes|Most of the tenets everyone agrees on, would be nice to have them help us with decision-making and what we're going to tradeoff for each. The last one does just that and I like that one: "Enable and extend capabilities through hardened interfaces, as opposed to Away Team contributions."|Duly noted. I'll keep this in mind while writing/updating tenets in the future.|
|10|26|barbti|We should be careful. There is a one way door deciding if Digital Central is a single federated application or a collection of federated application_**s**_. Earlier thinking was that MONS was not the right solution because it maintains the status quo of application proliferation that we have today.|To address application proliferation, I don’t think Mons is a worse choice than DAIS. DAIS encourages component level federation, with loose coupling between components. With increased adoption, it could’ve easily led to a scenario where teams publish components with overlapping features.   
DAIS’ recommendation was to provide ongoing oversight of the catalog, and provide training (via opt-in design reviews, documentation and office hours) to onboarding teams. This is what the platform team would do with the proposed architecture as well. Irrespective of the framework chosen, ongoing oversight would be required to address proliferation in the short-to-medium term.|
|11|196|wes|Would be good to call out testing ownership as well. What is the expectation from tenants and us as the platform team. Want to make sure the design/federated model enable tenants to fully test their code in isolation and don't affect the experience for others.|Yes, the benefit of having a federated model is that tenants can test their code in isolation. I've added some information in the appendix [Quip doc isIkAotX8iBQ] on how tenant applications can be tested in isolation. I'll make a note to ensure that the platform team provides clear guidelines on testing ownership in their SOP, especially when it comes to situations like testing federated modules. [Quip doc isIkAotX8iBQ]|
|12|​|​|Information on how component level federation could be achieved, should the requirements ask for it.   
  
**Note:** This was brought up by multiple folks during the review, so I'm including it here for reference.|From a Launch Acceleration point of view, there are no requirements for component-level federation. For the use cases brought up during the review, the vision would be to integrate with backend APIs vended by partner teams, as opposed to consuming UI components vended by them.  
For Digital Central as a whole, we do envisage a need for component level federation, though the requirements for that aren’t finalized yet. Appendix 5: Module Federation in Katal Applications: Digital Central: UI Architecture and Federation [Quip doc isIkAotX8iBQ] documents how component level federation can be achieved within the proposed architecture.|
|13|​|​|​|​|
|14|​|​|​|​|
|15|​|​|​|​|
|16|​|​|​|​|
|17|​|​|​|​|
|18|​|​|​|​|
|19|​|​|​|​|
|20|​|​|​|​|
|21|​|​|​|​|
|22|​|​|​|​|
|23|​|​|​|​|
|24|​|​|​|​|
|25|​|​|​|​|
|26|​|​|​|​|
|27|​|​|​|​|
|28|​|​|​|​|
|29|​|​|​|​|
|30|​|​|​|​|
|31|​|​|​|​|
|32|​|​|​|​|


## Comments


### Other Comments

> Thread 1

Sai Sundeep Karanam: Q1 : As you are planning to enforce Meridian, did you run a survey with potential DA applications on whether they are okay to use Meridian components going forward/migrate their existing components to Meridian? Do you have any data points regarding their responses? ?

Q2 : Suppose if we have a situation where, a team is already using a different UI framework than Meridian framework and they may have a pain point of migrating the UI components to Meridian. . In such a case, how is the adoption/migration plan going to be? What if there's a push back from the team due to technical complexities involved with adoption or they cannot adopt immediately because of lack of prioritization?

Nitish Sekar: The requirement of leveraging Meridian to build a unified experience across Digital Central comes from the DA UX team. It was a guidance from OP1 last year.

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | isIkAotX8iBQ |
| Wiki page | Mons/Protocol/v2 |
| SIM | P127191774 |
