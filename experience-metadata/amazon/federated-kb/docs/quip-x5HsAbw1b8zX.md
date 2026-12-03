# 2026 Proposed ClientX STeam and VP Goals

| Field | Value |
|---|---|
| Type | Quip document |
| ID | x5HsAbw1b8zX |
| Project | Federated KB (linked) |
| Words | 2591 |
| Depth | 2 |
| Found from | linked from J39vAAm05l5d |

## Outline

- Goal Update Action Items \(1/15\)
- Artifacts
- Comments
  - Other Comments

## Content

**Goal Dependencies and OP1/OP2 Mappings** : Eywa VP Goal: 2026 ClientX Goals Dependencies [Quip doc 1m9bAn3CRHnF]
||Goals Type|Product|Owner|Title|Kingpin Link|Description|Measurement Criteria|Why is this important|Dependencies|Additional Information|
|---|---|---|---|---|---|---|---|---|---|---|
|1|STeam Goal|LA|[Quip doc TVM9EAR4Myz]Bhubaneswar Bisi [Quip doc TVM9EAR4Myz]|Scale Digital Central|[Kingpin goal 1090661]|Scale Digital Central (DC) to enable at least 50% of all digital launches supported by Parker, DC's virtual assistant, delivering agentic onboarding and contextual launch guidance.|1] Deliver at least 4 new launch workflows (e.g., Al a carte, new Feature Adoptions, Royalties, etc). [2] At least 50% of digital launch requests received in Q4 2026 will go through DC. [3] Deliver Parker's onboarding agent to reduce Client SDE effort in DA systems for Standard Subscription Launches from 12 SDE weeks (current baseline) to 2 SDE weeks. [4] Deliver 3 new features in Parker for contextual launch guidance (e.g., BRD upload, Launch summary and Troubleshooting).|​|​|​|
|2|VP Goal|Eywa|[Quip doc LKO9EAz8TYe]Lalitha Raja R [Quip doc LKO9EAz8TYe]|Achieve 80% Automated UAT Adoption for Digital Central Launches|[Kingpin goal 1100563]|Ensure that 80% of standard digital subscription and à la carte (ALC) use case launches processed through Digital Central (Except Prime Video TVOD) utilize automated user acceptance testing via Eywa by end of 2026.|[1] Enable 80% of Digital Central's standard digital subscription and ALC product launches to go through Eywa (excluding TVOD).   
  
[2] Eywa will increase the use case coverage to all standard subscription and ALC digital use cases.   
  
(Seperate goal discussion) [3] Prime Video can self-serve their Channels and PV Addons accounting UATs through Eywa.|​|FBI, ReGen, DA QA, Prime and PV|[1] Total # of launches in DC (excluding TVOD) = 114.   
  
[2] Dependecny : ARK supporting ALC , Regen supporting ALC,   
[3] No dependency on DC: because we can do standalone,  
[4] Work: Standalone UAT, Update our systems to call ARK systems to do validations, AKR migration support,|
|3|VP Goal|DC|[Quip doc RZa9EA8kN9f]Shashank Agarwal [Quip doc RZa9EA8kN9f]|Deliver 5 cohesive user experiences to Digital Central|[Kingpin goal 1106939]|Empower digital businesses to grow faster with Digital Central—delivering 5 seamlessly integrated native applications that eliminate friction and provide a unified experience.|[1] Deliver at least 5 new post-launch business management use cases through DC native applications by EOY 2026.  
 [2] Deliver 4 new DC capabilities (such as Extending Nav Bar and authorization capabilities, core UX components, Federated Knowledge Base Integration, etc ) to accelerate the migrations.|Today, clients navigating through DC consoles have to request access, login multiple times, and experience fragmented user experiences. As 85% (35 of 41) of DA UI consoles discoverable through Digital Central were built before Digital Central, each with separate auth and design systems, forcing users to onboard, authenticate, and have a fragmented UX experience. By bringing at least 5 additional high-impact user journeys to be native DC actions, we will improve the user experience and allow us to have the necessary metrics in place to optimize these user journeys.|DA Pricing Team, DA Subs Team, Digital Catalog  Team, QA, Eywa, R4A and Caspian Team to deliver the UI console workflows as Native applications within Digital Central.|**Applications confirmed to be migrated to DC by EOY 2026 \(Also Includes **Applications Active Migrating in 2025 that would be completed in 2026** \)  
**  
1. Unified Pricing Console - To be merged into Pricing/Audit hub as part of 2026 goal (Confirmed over slack)  
2. Digital Pricing Console - To be merged into Pricing/Audit hub as part of 2026 goal. (Confirmed over slack)  
3. Pricing Strategy Configuration Management - Part of Pricing Console (This one is in prod but not exposed from DC. Pending UI fixes) (Applications Active Migrating in 2025 that would be completed in 2026 ) (Confirmed over slack)  
4. Orbit - Part of DCI Hub. (Applications Active Migrating in 2025 that would be completed in 2026 )  (Confirmed over slack)  
5. SubsHub (Confirmed over slack)  
6. DPMC (Already have a VP Goal)  
7. Mosaic  
8. Shadow Control Plane  
9. Eywa  
10. R4A Console  
11. CaspianContractManagementConsole**  
  
  
Yet to be confirmed**  
1. Promos UI and Everest  
**  
  
List of potential candidate consoles for hybrid nav \(Pending Alignment with SDMs. Scheduled Meetings for week of 1/18\)  
**  
Dframe (1 week Effort )  
Odessy (1 week Effort )  
Bumblebee (1 week Effort )  
Trumpet (1 week Effort)  
DHUI (1 week Effort )  
  
Caspian Reports (2 weeks)  
Caspian Payments (2 weeks)  
Digital MRG Console (2 weeks)  
DigiCon (2 weeks)  
  
  
**Deprecated UI \(2025/2026\)**  
Spark Heimdall  
SPARK website  
Pricing and Selection Gap Dashboard  
Spark Utilities  
  
  
// DC Migration Strategy DA Application Migration on Digital Central [Quip doc J39vAAm05l5d]  
// DC Tech Strategy Digital Central Tech Strategy 2026 [Quip doc nZAUAqBsp6fJ]-Note : If we go woth Y as 5 and do hybrid migration for react apps, effort should be 4 weeks|
|4|VP Goal|LA and Eywa|[Quip doc fGZ9EAMFFkX]Hesham Darwish [Quip doc fGZ9EAMFFkX]|Accelerate Prime IAP Launches|[Kingpin goal 1103503]|Accelerate Prime IAP country launches from 30+ weeks to 15 weeks by DA automating subscription & FRK onboarding and reducing time to complete Accounting UAT, while Prime reduces CX onboarding time to less than 10 weeks.|Reduce average Prime IAP launch time from 30+ weeks to 15 weeks for 1 launch in 2026.|Prime IAP launches currently take 30+ weeks,, delaying revenue opportunities of adding additional channels. By automating onboarding across Prime (CX), DA (subscriptions and ARK), Tax requirements and Accounting UAT (Eywa) workstreams, we'll standardize Prime launches to match DA's standard subscription launches (15 weeks), allowing Prime to scale mobile international presence 2x faster.|1. Prime team needs to reduce Prime specific onboarding tasks (such as CX updates, emails, etc) to less than 10 weeks.  
2. Tax team needs to streamline TRD creation and TRD onboarding for IAP across marketplaces to less than 6 weeks (down from 8-10 weeks)|​|
|5|Director Goals|​|​|​|​|​|​|​|​|​|
|6|Director|​|​|DA Specific Alexa+ Goals|​|​|​|​|​|​|
|7|Director|​|​|ClientX-Payments Related Goal|​|​|​|​|​|This would likely include two work streams   
  
[1] Building parity within LA workflow to support standardized local payment methods for all our launches. (Dice building the payments standardization for ~ local payment types. Need to confirm if they would be integrating the same within LA. But likely possible work that will come to our team).   
  
[2] Work with payments to accelerate enabling payment methods for marketplace expansions (for Credit, debit cards, and already supported local payment methods)|
|8|Director|​|​|Feeder goal to support PV Launches - 2026|​|​|​|​|​|​|
|9|Eywa Team Goal 1|​|​|Enable Full Self-Service UAT Through Digital Central|​|Deliver 90% self-service capability for all Eywa automated UAT workflows (both launch and standalone) through a user interface in Digital Central, eliminating manual intervention requirements.|[1] Enable 90% of the UAT executions (including product launches, defective launches, adhoc testing) to go through Digital Central. SDE efforts will be eliminated to trigger executions via Coral Explorer for Revenue Accounting UAT.|​|​|​|
|10|Eywa Team Goal 2|​|​|Director Goal|​|Automate 100% of Standard Payments and Tax Use Cases|Achieve complete automation of all standard payments and tax accounting use cases through Eywa, expanding platform coverage beyond revenue accounting.|​|[1] 100% of standard use cases for payment UAT can be self-served via Eywa (Except Prime Video)  
  
[2] 100% of standard use cases for tax UAT can be self-served via Eywa (Except Prime Video)|​|
|11|Eywa Team Goal 3|​|​|Director Goal|​|Reduce Revenue Accounting UAT Time to 3 weeks from 7 weeks for Amazon-managed storefronts|Reduce total hours spent on revenue accounting user acceptance testing across digital businesses from current baseline of 7 weeks to 3 weeks of current levels through automation, self-service capabilities, and intelligent testing workflows.|​|[1] Reduce Revenue Accounting UAT calendar time from 7 weeks to 3 weeks.  
  
[2] Enable E2E testing in Beta to catch defects before UAT.|​|

​
​
​
​
​
**PV/DA VP goal**
​
||A|B|C|
|---|---|---|---|
|1|Launch all Subscription Marketplace Expansions on ARK|Reduce financial system proliferation for Digital and subscription businesses by launching all planned Prime Video subscription marketplace expansions on Digital Acceleration (DA)'s new financial record keeping system called ARK.|All PV subscription marketplace expansions will be launched on ARK by end of 2026|

* Just make sure PV uses LA [you have to use LA because of migrating from Swayam]
* And Eywa is supporting PV ARK.
​
## Goal Update Action Items \(1/15\)
|Eywa VP Goal|​|​|​|​|​|​|
|---|---|---|---|---|---|---|
|Update Goal Title/Description/Measurement Criteria based on the feedbacks|1. Pull FBI client launch list and additional launch clients beyond FBI \(Device launches, PV etc.\) included in scope to establish baseline volume.
2. Document quantification methodology for X% Automated UAT Adoption.
3. Measurement Criteria : Add Eywa to support new Subs standardization use cases \(Review Arc’s roadmap and access Eywa capability gaps for pause/resume, opt-ins, and other features\)
4. Measurement Criteria : Keep launches in the title. Define launches in the measurements which could include \(FBI, Devices, PV etc. \)
5. Measurement Criteria : Remove #3 Measurement Criteria. Move PV Channels/Addons self-service UAT to separate goal discussion
6. Track this goal as a feeder goal to DC STeam Goal.|​|​|[Quip doc LKO9EAz8TYe]Lalitha Raja R [Quip doc LKO9EAz8TYe]/ [Quip doc DOO9EANAL4o]Zack Colman [Quip doc DOO9EANAL4o]|​|​|
|VP Goal 2: Prime IAP Launches Support - 2026|​|​|​|​|​|​|
|Add Goal in Kingpin|​|​|​|[Quip doc fGZ9EAMFFkX]Hesham Darwish [Quip doc fGZ9EAMFFkX]|​|​|
|**Prime Specific Workflows Timeline Reduction Analysis**|* Identify current end-to-end timeline for Prime IAP launches.
* Identify reduction breakdown timelines for Prime IAP launches
* Evaluate existing LA orchestration gaps for Prime IAP support|​|​|[Quip doc fGZ9EAMFFkX]Hesham Darwish [Quip doc fGZ9EAMFFkX]|​|​|
|Dependency Check|* Check dependencies with IAP \(Project Glide\) team, QA team, KDD team, FRK Tech team. Document cross-team dependencies and integration points|​|​|[Quip doc TVM9EAR4Myz]Bhubaneswar Bisi [Quip doc TVM9EAR4Myz]/[Quip doc SJE9EAiQxaV]Aditi Karkhanis [Quip doc SJE9EAiQxaV]|​|​|
|**Tech Effort Assessment **|* Confirm if OP1 items have already accounted for the corresponding work involved. If not effort estimate additional work involved.|​|​|[Quip doc TVM9EAR4Myz]Bhubaneswar Bisi [Quip doc TVM9EAR4Myz]/[Quip doc LKO9EAz8TYe]Lalitha Raja R [Quip doc LKO9EAz8TYe]|​|​|
|VP Goal 3 : DC Native App Migrations|​|​|​|​|​|​|
|Add Goal in Kingpin|​|​|​|[Quip doc SJE9EAiQxaV]Aditi Karkhanis [Quip doc SJE9EAiQxaV]/[Quip doc RZa9EA8kN9f]Shashank Agarwal [Quip doc RZa9EA8kN9f]|​|​|
|Align with all the migrating apps|​|​|​|[Quip doc SJE9EAiQxaV]Aditi Karkhanis [Quip doc SJE9EAiQxaV]|​|​|

---
## **Artifacts **
​
2026 OP1 ClientX 2026 OP1 [Quip doc oIMJANXOg9Qj]
Eywa Work back Plan [https://amazon-my.sharepoint.com/:x:/r/personal/lalitr\_amazon\_com/\_layouts/15/doc.aspx?sourcedoc=%7B30424f8b-3e25-4297-a3e6-2b2eb05f883f%7D&action=edit](https://amazon-my.sharepoint.com/:x:/r/personal/lalitr_amazon_com/_layouts/15/doc.aspx?sourcedoc=%7B30424f8b-3e25-4297-a3e6-2b2eb05f883f%7D&action=edit)
OP1 Next Steps ClientX : 2026 OP1 Next steps [Quip doc vyalAZzQ9siR]
​
2026 ClientX Goals Dependencies [Quip doc 1m9bAn3CRHnF]


## Comments


### Other Comments

> Thread 1

Lalitha Raja R: Add bundles (check with Shashank on all product types)

---

> Thread 2

Aditi Karkhanis: "Atleast X"

---

> Thread 3

Rainy Jain: We can consider mentioning core components as well

Aditi Karkhanis: Deliver atleast 5 high traffic UE to DC

Evaluate high traffic even for Hybrid

Delta Hybrid - Strategy on how we bring to DC.

Shashank Agarwal: I thought we didn't want to write the Hybrid part.

Do we have the "Why is this important? (Why this Goal Matters?)" section . We will need to add it in kingping?

Did we run this by the QuickSuite Agent as well?

Aditi Karkhanis: I thought we were still keeping the HYbrid part in the measurement !

We can remove it !

No I dont have why is this important section drafted ! Let me draft that

Yes ran this on quick sight

Shashank Agarwal: For #1 should we say something like "Deliver X new post-launch business management use cases through DC native applications by EOY 2026"

---

> Thread 4

Rainy Jain: AI-assisted migration, thoughts?

Y DA consoles - 5 is a safe number here

Shashank Agarwal: Added an alternate description

Hesham Darwish: added another one

---

> Thread 5

Aditi Karkhanis: [1] Add how did we come up with all the quantifications - Central space for all DC 

[2] X% of UAT Adoption for FBI launches (Update based on FBI launches as baseline)

[3] Keep launches in the title. Define launches in the measurements which could include (FBI, Devices, PV etc. )

Evaluate X% based on FBI list + Additional launches

---

> Thread 6

Aditi Karkhanis: [1] Subs standardization - 5 features. Arc is adding support. Eywa to consider support for the same. What additional use cases we need. (VP Goal - Subs) AI : https://quip.com/LKO9EAz8TYe to review the additional work on Eywa - Pause/resume, Opt-ins etc.

[2] Check to be feeder goal

---

> Thread 7

Aditi Karkhanis: [1] Lets word it based on lessons learnt from 2025 goal .

---

> Thread 8

Aditi Karkhanis: AI : Hesham to word it !

---

> Thread 9

Aditi Karkhanis: [1] Timeline Reduction

[2] Reduce from 32 to 10 weeks. Add a break down - Hesham. 

[3] Work on DC involved : Bishop's flow, Automating Bishop, Arc, Ewya (Also have aligned with Prime for some SDE support).

[4] Eywa determine what Prime needs w.r.t test data inputs optimizations.

[5] Eval with OP1 impact. Eywa to complete the workshop with Prime to identify the work involved.

[6]Dependency on IAP (Project Glide), QA, KDD and FRK Tech team.

[7] We need to identify all the dependencies on Prime for LA and Eywa.

Hesham to draft the goal language !

OP2 HC Exercise ! to get more confidance on supporting this goal.

---

> Thread 10

Aditi Karkhanis: [1] Timeline Reduction

[2] Reduce from 32 to 10 weeks. Add a break down - Hesham. 

[3] Work on DC involved : Bishop's flow, Automating Bishop, Arc, Ewya (Also have aligned with Prime for some SDE support).

[4] Eywa determine what Prime needs w.r.t test data inputs optimizations.

[5] Eval with OP1 impact. Eywa to complete the workshop with Prime to identify the work involved.

[6]Dependency on IAP (Project Glide), QA, KDD and FRK Tech team.

[7] We need to identify all the dependencies on Prime for LA and Eywa.

Hesham to draft the goal language !

OP2 HC Exercise ! to get more confidance on supporting this goal.

---

> Thread 11

Aditi Karkhanis: Deliver X launch/cohesive experiences or usecases to DC

Oh DC in a cohesive manner dont be specific on which full/Hybrid consoles

Dont call migration ! Users can come in to DC and search X usecases.

1. Client is able to complete X number of usecases.

---

> Thread 12

Aditi Karkhanis: [1]At the minimum build SSO enough as a contributing goal.

This will likely be a feeder to DC STeam goal for Eywa. !

---

> Thread 13

Aditi Karkhanis: [3] Any DC support when Dice comes in as a native app.

---

> Thread 14

Aditi Karkhanis: [1] We re-visit this goal once we identify the work involved on us.

Potential D Goal post the deep dives with Rachel and Payments

[3] Seek Rachel Team needs an internal meeting to review milestones with DC/FRK groups + L7's

---

> Thread 15

Aditi Karkhanis: [1] Dice-Payments integrating into DC Is this KTLO for clientX. We need to call out to Dice Tech Team. We need to identify the effort involved to integrate ? A process to be ready for apps to come on DC.

[2] Payments workflow in LA - we need to determine that ? Internal Payments work review with Rachel and Team

---

> Thread 16

Aditi Karkhanis: Feeder into Payments ! Need to re-access OP1 to evaluate Tax.

---

> Thread 17

Aditi Karkhanis: Why VP - Accounting

---

> Thread 18

Shashank Agarwal: Added alternate1: Made some minor changes to simplify the language

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | 1m9bAn3CRHnF |
| Quip doc | TVM9EAR4Myz |
| Quip doc | LKO9EAz8TYe |
| Quip doc | RZa9EA8kN9f |
| Quip doc | J39vAAm05l5d |
| Quip doc | nZAUAqBsp6fJ |
| Quip doc | fGZ9EAMFFkX |
| Quip doc | DOO9EANAL4o |
| Quip doc | SJE9EAiQxaV |
| Quip doc | oIMJANXOg9Qj |
| Quip doc | vyalAZzQ9siR |
| Kingpin goal | 1090661 |
| Kingpin goal | 1100563 |
| Kingpin goal | 1106939 |
| Kingpin goal | 1103503 |
