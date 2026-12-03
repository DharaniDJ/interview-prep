# Investigation on Line Of Business Mapping Update for DMA

| Field | Value |
|---|---|
| Type | Quip document |
| ID | vHqMAjBfQlEO |
| Project | Dynamic BRD (linked) |
| Words | 2006 |
| Depth | 1 |
| Found from | linked from 76YTA2EUSSe4 |

## Outline

- 1. Glossary
- 2. Background
- 3. Problem Statements
- 4. Current Status
  - 4.1. Case Study for Banyan launch
  - 4.2. Summary
- 5. Recommendation
- 6. Alternative Solution
- 7. Appendix
  - 7.1. Consumers of the LOB mapping

## Content

## 1. Glossary 
* **Line Of Business \(LOB\)**: A Line of Business (LOB) is a customer-facing business owned by Amazon. Some example LOBs are Stores, Advertising, Alexa, Health, etc. A full list of LOBs can be found [here]([wiki: DigitalMarketsAct / DataSharingGuidelines / LinesOfBusiness](LOB)).
* **Digital Markets Act (DMA):**DMA [wiki: DigitalMarketsAct] is the EU's response to concerns that large digital platforms have excessive economic power and engage in unfair conduct to the detriment of both end users and business users who rely on those digital platforms. The DMA purports to promote competition and fairness, particularly for business users. In order to do so, this act prohibits Amazon from using customer personal, and therefore behavioral data, across LOBs without the consent of the customer.
* **Service Provider ID \(SPID\):** Identifier for the service provider - a 20-character string that contains only capital letters and underscores, usually ends with the country code as the final two characters, if a service is offered in multiple realms.
## 2. Background 
Launch Acceleration (LA) is an initiative by Digital Acceleration (DA) aimed at streamlining the launch process for digital products across various business domains. The LA application integrates multiple systems and services to orchestrate complex launch tasks. In 2025, the team has taken the following S-team goal:
​
> Launch Digital Central, a unified discovery experience for 100% of Digital Acceleration offerings, and automate launches for subscription offerings to reduce time to market to less than 15 calendar weeks.​
As part of this goal, one of the work-streams being tracked is _DA Subscriptions System Automation_. This work-stream aims to streamline the onboarding configurations for standard subscriptions across 14 primary marketplaces, encompassing both In-App Purchases (IAP) and Web platforms. The primary objective is to significantly reduce the calendar time required for launching these subscriptions. A detailed analysis can be found at Subscription Systems Automation Analysis [Quip doc 30BqAQZlPTCF].
## 3. Problem Statements 
Whenever a new service provide Id, Prime plan Id, or line of business (LOB) within a Prime plan is being launched in EU, the Privacy team must update the service provider Id (or Prime plan Id) to LOB mapping. This ensures the product/business remains compliant within DMA.
​
Some common scenarios include:
* Prime plans have different benefits in different marketplaces, so the Prime plan to LOB varies. As an example, when Prime is expanding to include device-related benefits in selected marketplaces, a CR CR-114670348 rev 1 is made to add `**LineOfBusiness.**DEVICE\_SERVICES` to the Prime LOBs in these marketplaces.

```
public static final ImmutableSet<String> IT_MP_PRIME_LOBS = ImmutableSet.of(  
        LineOfBusiness.AUDIBLE,  
        LineOfBusiness.GAMES,  
        ...  
        // added after new benefits is available in IT Prime plan  
**        LineOfBusiness.DEVICE_SERVICES  
**);
```
* When Banyan is launching their product in new marketplaces, a CR CR-173850896 rev 1 is made to map the service provider IDs in these marketplaces to Banyan’s LOB: **`LineOfBusiness.`**`ALEXA`.

```
public static final ImmutableMap<String, String> SERVICE_PROVIDER_ID_TO_LOB_MAPPING =   
        ImmutableMap.<String, String>builder()  
               .put("ADRIVE_STORAGE____ES", LineOfBusiness.PHOTOS)  
               .put("DIGITAL_SOFTWARE__DE", LineOfBusiness.GAMES)  
               ...  
               // added for Banyan launch in DE  
 **               ****.put("BANYAN_SUBS_______DE", LineOfBusiness.ALEXA)**  
               .build();
```
In a recent case, the process from the business client's initial request to the required change being deployed to EU beta and production environment took 6 and 8 weeks respectively (details in Current Status [Quip doc vHqMAjBfQlEO]). This involved coordination between four teams: the business client, the LA team, the Privacy team, and the Storage team. With DMA beta onboarding being a blocker for commerce testing in the development stage, this significant delay results in suboptimal experience for the business client, and threatens the timely completion of the whole launch. To address these issues, reducing the time-to-market for LOB mapping updates appears necessary.
## 4. Current Status 
### 4.1. Case Study for Banyan launch 
After the availability of LA console in 2024, business clients leverage this federated approach to launch new products or expand existing products. DMA onboarding is a required step for launches targeting marketplaces in the EU.
​
After LA gathers service provider Id and LOB values from business clients, and shares these values through a SIM to the Privacy team, the following steps are followed:
|#|Owner|Description|Process or Tech|Duration in business days|Details|
|---|---|---|---|---|---|
|1|Privacy|Prioritize and pick up the task|Process|13|SIMs (IT [SIM V1636665450], DE [SIM V1636665491], NL [SIM V1636665442], ES [SIM V1636665478], FR [SIM V1636665446]) created on 1/7 and picked up on 1/24.|
|2|Privacy|Make the LOB mapping update through CR|Tech|1|The code change itself is minimal and takes no more than 0.5 SDE day to complete.|
|3|Privacy|Merge the LOB mapping update CR|Process|12|CR CR-173850896 created on 1/24 and merged on 2/11.|
|4|Privacy|Deploy the commit to live version-set through pipeline [pipeline SubscriptionLineOfBusiness-development]|Process|0.5|The commit is deployed to live version-set right after getting merged. Marking 0.5 day to accomodate the line for publishing into live.|
|5|Consumer (Storage)|Get the update commit through merge from live|Process|4|The pipeline in concern has weekly merge-from-live scheduled on Mondays. The code is merged in on 2/17.|
|6|Consumer (Storage)|Deploy the update commit to pipeline beta stage|Process|0.5|The commit is deployed to EU Beta right after being merged into the pipeline. tracking [pipeline DigitalDocumentStoreService-subs]|
|​|​|​|Total to reach Beta|31|Only 0.5 business day is on tech effort.|
|7|Consumer (Storage)|Deploy the update commit to pipeline EU prod stage|Tech|11|The commit is deployed to EU Prod through an MCM [internal link removed: mcm] on 3/5.|
|​|​|​|Total to reach Prod|42|​|

Please note that:
* The steps are very granular to reflect the detailed breakdown of total time spent.
* The Duration is calculated from recent Banyan launches in multiple marketplaces.
* For data consumers’ actions, the data comes from Storage team’s DigitalDocumentStoreService-subs pipeline [pipeline DigitalDocumentStoreService-subs] to represent all LOB mapping consumers, because the beta deployment in this pipeline specifically blocks the start of commerce testing in development stage. The complete list of consumers is in the Appendix: Consumers of the LOB mapping [Quip doc vHqMAjBfQlEO].
### 4.2. Summary 
Based on the breakdown table above, cutting off at the beta deployment because that is the blocker for commerce testing in development environment, we notice that out of the 30.5 business days spent, only 0.5 day went into actual technical work to create the CR, and the rest 30 days went into process overhead - task prioritization, merging CR, deploying to target pipeline, etc. There is a huge opportunity to expedite the processes.
## 5. Recommendation
To address these issues and reduce the time-to-market for LOB mapping updates, the following recommendations are proposed:
* Within Privacy team, explore opportunities to streamline the process to prioritize the task, obtain necessary CR approvals, and merge the CR. This is expected to significantly reduce the overall time spent within Privacy team by roughly 4 business weeks - from 5 weeks to 1 week.
* Within Storage team, explore more frequent merge-from-live schedules to reduce the idle time between the update being available in live version-set and being merged into Storage pipelines, from 1 business week to 0.5 business week.
 * If this is not an option, between Privacy and Storage teams, set up efficient communication channels and coordination mechanisms to manually merge from live whenever needed.
* Within LA team, investigate implementing proactive monitoring and alerting systems to quickly identify such delays and notify the task owners to drive punctual prioritization and potential escalation. This monitoring and alerting system applies to all tasks of SIM type within LA.
* Between LA and Privacy team, keep analyzing data with more launches being started in LA console and evaluate the necessity to move the mapping to a remote configuration to fully automate the process - details in 6. Alternative Solution [Quip doc vHqMAjBfQlEO]. Automation is expected to reduce the time between business client's initial request to the required change being deployed to EU beta environment from 6 weeks to minutes.
## 6. Alternative Solution
As an alternative to the recommended process improvements, this document investigated the option of moving the LOB mapping to a remote configuration to fully automate the process. Leveraging a remote configuration is expected to reduce the overall process time from the current 6 business weeks down to just minutes. However, the document recommends gathering and analyzing more data before pursuing this approach, due to the following considerations:
* Significant development effort - TK weeks (to be provided by Privacy team).
 * Migrating the mapping data to a remote configuration and backfilling LineOfBusinessMapping [package SubscriptionLinesOfBusinessProvider, file src/com/amazon/subscriptionlineofbusinessprovider/utils/LinesOfBusinessMapping.java], PrimeData [package SubscriptionLinesOfBusinessProvider, file src/com/amazon/subscriptionlineofbusinessprovider/utils/PrimeData.java L11] would require non-trivial development work.
 * While the code change within the Privacy library (LineOfBusinessEvaluator [package SubscriptionLinesOfBusinessProvider, file src/com/amazon/subscriptionlineofbusinessprovider/evaluator/LinesOfBusinessEvaluator.java L32]) may be straightforward, a caching strategy would be needed to support the latency-sensitive consuming services.
 * There are 7 identified consumer packages - details in Appendix: 7.1. Consumers of the LOB mapping [Quip doc vHqMAjBfQlEO], that may require code changes, depending on the data transition strategy. The full impact would need to be carefully identified, evaluated, and communicated.
* Operation overhead.
 * Privacy team would need to maintain the remote configuration containing critical DMA data.
* Limited gains.
 * While a remote configuration could potentially reduce the total time from 6 business weeks to just minutes, the current process improvements are expected to bring the timeline down to 2 weeks, which is already acceptable from the perspective of LA and business clients. This 2-week timeline is considered sufficient to avoid blocking the commerce testing in the development stage.
Due to these reasons, the document recommends evaluating the remote configuration option with more data in the future. Since LA team has limited understanding of the Privacy library and its consumers, the document suggests that the Privacy team should take the lead on estimating the effort required for migrating the LOB mapping to a remote configuration.
## 7. Appendix 
### 7.1. Consumers of the LOB mapping 
All packages listed below consume the LOB mapping through PrivacyDataAccessControlCoralSupport [package PrivacyDataAccessControlCoralSupport] package.
|#|Service Name|Owner Team|Is Owner in DA|Code Link|
|---|---|---|---|---|
|1|BillingAndRefundService|DiCE|Yes|[package BillingAndRefundService, file src/com/amazon/billingandrefund/util/DMAAccessControlProxy.java L99]|
|2|CSCustomerDataServiceSearch|YourOrderHistory|No|[package CSCustomerDataServiceSearch, file src/com/amazon/csCustomerDataService/clients/digital/DigitalPrivacyLibraryClient.java L97]|
|3|EventingAccessService|Privacy|Yes|[package EventingAccessService, file src/com/amazon/eventingaccessservice/dowen/utils/LOBRetriever.java L203]|
|4|DBDOSService|Storage|Yes|[package DBDOSService, file src/amazon/DBDOS/accessControl/DataAccessValidator.java L277]|
|5|DOEDXObserver|Storage|Yes|[package DOEDXObserver, file src/amazon/dox/edx/observer/MeghdootObserver.java L172]  
  
[package DOEDXUtils, file src/amazon/dox/edx/util/PrivacyLibraryUtil.java L94]|
|6|SubscriptionQueryService|Storage|Yes|[package SubscriptionQueryService, file src/com/amazon/subscriptions/queryservice/multithreading/ConsentCheckCallable.java L108]|
|7|DowenSqsToS3Archiver|Storage|Yes|[package DowenSqsToS3Archiver, file src/amazon/docs/dowen/LOBTagger.java L223]|

​


## Links found

| Kind | ID or name |
|---|---|
| CR | CR-114670348 |
| CR | CR-173850896 |
| Quip doc | 30BqAQZlPTCF |
| Package | BillingAndRefundService |
| Package | CSCustomerDataServiceSearch |
| Package | EventingAccessService |
| Package | DBDOSService |
| Package | DOEDXObserver |
| Package | DOEDXUtils |
| Package | SubscriptionQueryService |
| Package | DowenSqsToS3Archiver |
| Package | SubscriptionLinesOfBusinessProvider |
| Package | PrivacyDataAccessControlCoralSupport |
| Pipeline | SubscriptionLineOfBusiness-development |
| Pipeline | DigitalDocumentStoreService-subs |
| Wiki page | DigitalMarketsAct/DataSharingGuidelines/LinesOfBusiness(LOB |
| Wiki page | DigitalMarketsAct/ |
| SIM | V1636665450 |
| SIM | V1636665491 |
| SIM | V1636665442 |
| SIM | V1636665478 |
| SIM | V1636665446 |
