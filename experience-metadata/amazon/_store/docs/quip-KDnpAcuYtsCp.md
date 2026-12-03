# FRK Business Synthesis - Onboarding processes - 2025

| Field | Value |
|---|---|
| Type | Quip document |
| ID | KDnpAcuYtsCp |
| Project | Dynamic BRD (linked) |
| Words | 1461 |
| Depth | 1 |
| Found from | linked from 76YTA2EUSSe4 |

## Outline

- Overview
- Assumptions
- Processes - 2025
- AMA Migration - 2026
- Appendix
  - ARK Architecture
  - FRK Business Synthesis - 2025 State
- Comments
  - Comment Thread 1 {#comment-1}
  - Other Comments

## Content

## Overview
The goal of the document is to outline various FRK onboarding scenarios, focusing exclusively on standard use cases. It details the current levels of automation, identifies tasks requiring manual intervention, and documents processes that need human oversight. Additionally, it explores potential opportunities for future automation.
## Assumptions
* As of 2025, [💬](#comment-1)integration with the Grace system for bad debt accounting is not considered standard. In 2026, bad debt accounting will be migrated to ARK's standards suite.
* As of 2025, integration with the Carve system for benefit split accounting is not considered standard. In 2026, benefit split accounting will be incorporated into ARK's standards suite.
* This document doesn't cover cases where we need to migrate existing traffic from Axon to ARK for existing businesses. This is because traffic migration cases involve discussions with accounting to determine whether we can reuse ReGen defaults or if journal line mappings should remain the same as Axon traffic. In 2026, we should be able to create custom overrides for these one-off cases within a two-week time period, automatically.
* This document doesn’t cover cases where the use cases have not been solved in ARK yet [ie: not standard].
* This document only covers subscription use cases and doesn’t include alacarte, royalty, and bundles use cases.
## Processes - 2025
|Task|Sub task|Product (Subs)|System|Orchestrated via (LA Task Node)|Purpose|Process to onboard?|Notes|Timelines to Automation|Effort (Manual)|
|---|---|---|---|---|---|---|---|---|---|
|Configuring ARK|Treatment Execution - Business Launch Configurations|1P, IAP|FRK Control Plane|FRK Onboarding - Sync plugin|Journal line derivation|Automated|Accounting profile mapping (Revenue and Payments) by integrating with ReGen|Available|-|
|​|Transaction Authority - ARK Routing|1P, IAP|FRK Control Plane|FRK Onboarding - Sync plugin|Transaction routing to Gamma, Prod|Automated|Transaction routing to Gamma and Prod of Treatment Executor|Q4, 2025|~2 days|
|​|Transaction Authority - Allowlist Configurations (Dowen, Suben) BSORs|1P, IAP|FRK Control Plane|FRK Onboarding - Sync plugin|Allowlisting Businesses to read revenue BSORs - Dowen, Suben.|Automated|1. Migrating brazil configurations to Control Plane, keyed with service provider id, glCode  
2. TA reads the configurations from Control Plane|1. Q3, 2025  
2. Q4, 2025|~2 days|
|​|Transaction Authority - Allowlist Configurations (Gift Card, Paystation) BSORs|1P, IAP|Code - Brazil config owned by TA|FRK Onboarding - SIM|Allowlisting Businesses to read payment BSORs - Gift card , Paystation|Manual|Inputs needed from LA:  
1. ARID for GC onboarding with OTC  
2. PayStationClientId from PSAA onboarding  
  
Once, we have these inputs, we can move these configs to control plane and let TA consume them automatically.|TBD|~2 days|
|Configuring Flare|Flare - Named mapping inputs|1P, IAP|Flare|Flare Onboarding - Sync plugin|Journal line mapping|Automated|Journal line mapping inputs derived from ReGen specific to business.   
1. Includes seven segment attributes   
2. Includes gl line description|Available|-|
|​|Flare - Create ace deferral product|1P, IAP|Flare|Flare Onboarding - Sync plugin|Ace Deferrals|Automated|1. Creates deferral product  
2. Uses default deferral reporting attributes|Q3, 2025|​|
|​|Flare - Tests|1P, IAP|Flare|Flare Onboarding - Sync plugin|Journal line mapping - tests|Automated|Journal line mapping tests based on the inputs from ReGen.|Available (Increasing coverage)|-|
|​|Flare - Release process|1P, IAP|Flare|Flare Onboarding - SIM|1. Work request release  
2. Fixes in the flare configurations, if required.|Manual|Need to work with FPMs to get the flash work requests move from devo to gamma and then from gamma to prod.   
  
We will work on the alignment with FPMs to streamline this process.|TBD|~2 weeks|
|Configuring R4A|R4A - Allowlist Configurations (BSORs) & Create tenant specific infra business identifier|1P, IAP|FRK Control Plane|FRK Onboarding - Sync plugin|1. Allowlisting Businesses for extraction from BSORs - Dowen, Suben.  
2. Create tenant specific identifier|Automated|1. Migrating brazil configurations to Control Plane, keyed with service provider id, glCode|Q3, 2025|-|
|​|R4A - Read configurations from the Control Plane for allowlisting BSORs|1P, IAP|Code - R4A|FRK Onboarding - Sync plugin|R4A - Read configurations from the Control Plane for allowlisting BSORs|Manual|2. R4A reads the configurations from Control Plane|​|~2 days|
|​|R4A - Tenant specific infra|1P, IAP|Code - R4A CDK|Flare Onboarding - SIM|Create tenant specific infra - Redshift tables|Manual|1. R4A will create a control plane api to configure custom resources at a tenant level.  
2. This is needed at the tenant level and not applicable for marketplace expansion.|TBD|~2 days|
|​|​|​|​|​|​|​|​|​|​|
|​|​|​|​|​|​|​|​|​|​|
|​|​|​|​|​|​|​|​|​|​|

## AMA Migration - 2026
[image: image.png]> we should aim for as soon as it is validated via Migration, we could launch it for marketplace expansion#### High level work details
* Creating ARK Spec as an artifact from ReGen for every business launch migration unit, and syncing it to ARK Spec template. We need a proper way for the FRK product SMEs to come and update the ARK Spec template through some established processes.
* Driving standardization across product offerings. eg - gl line description
* Ongoing work for flare implementation
 * New mappings for seven segments for different products.
 * More use case tests for different products specific to traits.
 * more deferral race template, race output creation specific to JEM use cases.
* AMA integration to FRK BS.
 * API abstraction
 * Details - 9. Business Synthesis/ARK Connectors: ARK Migration Assistant\(AMA\) [Quip doc kUxCATgnzTDx]
* FRK BS setup for GOBS and ARK TA
 * Supporting New BSORs allowlisting and routing configs. We have already defined schemas. Need to confirm the extensibility.
 * Providing API endpoints.
 * Details: GOBS - ARK Config Modeling [Quip doc fB4CAM6L1aKp] ; R4A/TA Control Plane Integration [Quip doc PyY0AfmKQAlK]
* R4A deployment support
 * Supporting new bsor allowlisting.
 * Providing api contracts - R4A/TA Control Plane Integration [Quip doc PyY0AfmKQAlK]
 * Tenant infra setup. Need to integrate with R4A provided APIs to setup custom infra.
* Streamlining flare releases.
## Appendix
### ARK Architecture
[image: no caption]​
### FRK Business Synthesis - 2025 State
[image: image.png]### Other References
* [internal video] - Recording of the demo with the FRK stakeholders


## Comments

### Comment Thread 1 {#comment-1}

> integration with the Grace system

Muralikrishnan M S: kelvin to investigate this further.


### Other Comments

> Thread 1

William Zheng: Should the task name be changed to `other` here?
👍 1

Vijay Chekravarthy Dharmavarapu: https://quip.com/OMB9EATGb78 - Can you please take a look at this one. I believe, this is being automated in Q4. Please let me know if this is not POR

---

> Thread 2

William Zheng: What do you mean by increasing coverage? When will this be complete?
👍 1

Muralikrishnan M S: this should be available for Q3, 2025.

---

> Thread 3

William Zheng: What configuration is this? Is this the routing rules AppConfig? Is there a way to have events not go to Axon?

Muralikrishnan M S: yeah this config determines if axon or ark routing. there is a also capability to target gamma ark or prod ark with target flag.

William Zheng: Is there a config that determines Axon routing? I thought it just always goes to Axon prod. I don't think a config exists yet that blocks this.

Muralikrishnan M S: [package AxonGenericObserverConfiguration, file configuration/brazil-config/global/DOWENObserver.cfg L5620]

---

> Thread 4

Prashant Brahme: nit: You can merge these cells. Easier to read.
👍 1

---

> Thread 5

Prashant Brahme: Can you also add a column to document the input each subtask requires?

Maybe add a clarification that each "Task" here represents a given node in the LA workflow and the subtasks are just internal working details which LA would be unaware of.

---

> Thread 6

Prashant Brahme: Are all these subtasks invoked as part of a single plugin call?

I mean all subtasks under a given task = 1 plugin invocation?

Muralikrishnan M S: yes thats right.

---

> Thread 7

Prashant Brahme: Would this not be available as part of S-team deliverables? Would every launch require this?

Muralikrishnan M S: 1. we are targeting 1) by Q3, 2025. 

2. will work with TA team on their timelines with 2).

> Would every launch require this?

yes. 

if manual it should be handled in the subsequent subtask - read payment BSORs - Gift card, Paystation.

---

> Thread 8

Prashant Brahme: Another column that would help here is Required or Optional. or something along those lines to signify if each launch will require it or there are some nuances to a sub-task based on selections client make

---

> Thread 9

Nishitha Shukkoor: https://quip.com/eWF9EAhAC22 As per my conversation with Murali, #2 is yet to be automated in R4A. Tagging you to check if this is planned for 2026.

https://quip.com/SJE9EAiQxaV During the onboarding process, similar to ARK, R4A also gets notified and is expected to begin the task to configure R4A. Were you asking about automating the two R4A tasks listed here?

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | kUxCATgnzTDx |
| Quip doc | fB4CAM6L1aKp |
| Quip doc | PyY0AfmKQAlK |
| Package | AxonGenericObserverConfiguration |
