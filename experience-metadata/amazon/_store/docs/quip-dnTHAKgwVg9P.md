# Launch Acceleration Tech Strategy

| Field | Value |
|---|---|
| Type | Quip document |
| ID | dnTHAKgwVg9P |
| Project | RAGAS gate (linked) |
| Words | 6221 |
| Depth | 1 |
| Found from | VYrkAOBc8Lg3 |

## Outline

- [💬](#comment-2)Vision
- Current state\(H1 2024\):
- [💬](#comment-9)3. Limitations of current architecture
- 4 Launch Acceleration Tech Vision
- [💬](#comment-17)3.1 Adopting common schema
  - [💬](#comment-19)How do we Identify new Business use-case?
  - With a common config store, how does the launch orchestration work?
  - How would updates to launched product would work?
  - How would marketplace expansion look like?
  - How can teams add a new business use-case?
  - How to add new attributes to a new existing use-case?
- FAQs:
  - Proposed tenets:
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
  - Comment Thread 10 {#comment-10}
  - Comment Thread 11 {#comment-11}
  - Comment Thread 12 {#comment-12}
  - Comment Thread 13 {#comment-13}
  - Comment Thread 14 {#comment-14}
  - Comment Thread 15 {#comment-15}
  - Comment Thread 16 {#comment-16}
  - Comment Thread 17 {#comment-17}
  - Comment Thread 18 {#comment-18}
  - Comment Thread 19 {#comment-19}
  - Comment Thread 20 {#comment-20}
  - Comment Thread 21 {#comment-21}
  - Comment Thread 22 {#comment-22}
  - Comment Thread 23 {#comment-23}
  - Other Comments

## Content

Moved document to workdocs:
​
[💬](#comment-1)This document describes current state of Launch Acceleration system, limitations around scaling and recommends 1. DA Business ProfileStore 2. Business Configuration Store 3. LA orchestration improvements.
## **[💬](#comment-2)Vision**
Launch Acceleration‘s vision is to make it trivial to launch digital businesses and products to any acquisition channel, anywhere in the world, with just few clicks and expand existing businesses to new marketplaces with 1-click.
​
[💬](#comment-3)Clients like Prime Video (PV) are able to leverage LA to launch their new subscription on platforms like Apple and Google in hours instead of months. A PV product manager visited LA, selected the e-commerce features for their launch, such as free trial, cancel, upgrade, and downgrade, and shared the selected features with the team to ensure everyone was aligned. After confirming the requirements, LA got to work, autoamatically onboarding the subscription to all the necessary Amazon systems - from tax and payments to commerce and financial reporting. Within just 20 minutes, the Prime Video team received an email notification that their new subscription was fully configured, validated, financially and legally compliant, and ready to launch. No more lengthy coordination between siloed teams or manual testing across development and production environments. LA had handled it all behind the scenes, empowering the Prime Video innovators to focus on delivering a world-class customer experience. After the huge success in the US, the product manager returned to LA, clicked on "Expand to New Marketplaces," selected the EU marketplaces (UK, FR, IT, ES, DE), filled in 4 fields for marketplace-specific information (such as seller of record, price, etc.), and clicked "Launch". They received an email after 7 minutes that the subscription was now live in the EU.
​
By leveraging LA, Prime Video and other digital teams across Amazon are unlocking unprecedented velocity, reliability, and consistency in their product launches. Rather than getting mired in understanding the technical complexities of amazon digital e-commerce systems, they can now focus their time and engineering efforts on delivering transformative customer experiences.
## ** Current state\(H1 2024\):**
Launch acceleration will support Google and IAP Subs by 09/30 and web subcsriptions by 10/30. By EOY 2024, 85% (27 out of 32 onboarding tasks) for [💬](#comment-4)IAP subscription launches and 35% (20 out of 57 onboarding tasks) for web subscription [💬](#comment-5)launches require manual efforts. As we automate these manual steps in 2025, domain system owners will end up building new API based plugins to handle configuration requests, which is a costly in terms of development and maintenance (6-8 weeks to build and ~0.1 HC for ongoing maintenance). For 2025, team believes marketplace expansion and IAP rollouts as biggest opportunity based on conversations with Project Banyan(44 marketplace launches), Audible and Books. Based on these inputs, team is looking to deliver[💬](#comment-6) IAP a la carte by TK 2025 and support for additional marketplace launches for clients like Project [💬](#comment-7)Banyan.
​
Here is a simplified view of Launch Acceleration with focus on how current Plugin model works. Launch acceleration has two major components: 1. UI hosted on Digital Central and 2. backend orchestration service and data store. Digital clients use LA UI to enter launch inputs which are persisted in backend data store. LA orchestrator executes the launch workflow using the persisted inputs.
[image: Plugin_Invocation.png]​
[image: Plugin_Invocation.png]​
Launch Acceleration currently using tasks based model to orchestrate a product launch. Each task is a step to be executed by LA orchestrator to accomplish actions needed for launch. DA system owners can build a lambda based task plugin to configure their systems (synchronously or asynchronously) or rely on manual SIM based tasks to surface their features/functionality through LA. As of now, LA supports onboarding to TK systems through TK task plugins and Most of these task plugins were built by LA team (then called Swayam) and ownership of the plugins was transferred to respective DA teams.
​
[💬](#comment-8)LA UI collects close to 100 key-value inputs from the client teams as part of onboarding. These collected inputs are filtered to individual plugin’s input schema and LA orchestrator calls each plugin to execute configuration stage.
​
## **[💬](#comment-9)3. Limitations of current architecture **
The goal of the current _launch acceleration_ architecture was to streamline all DA systems required for launching a program or feature into a single, unified workflow. This architecture also consolidates the data from multiple systems, presenting it mostly as-is to clients for input. While the first version made a significant impact, the increasing number of use cases and anticipated scaling to more clients calls for the next iteration. This new version should provide a singular DA experience, simplifying the complexities of the underlying systems and offering a more intuitive experience.
* **[💬](#comment-10)Missing business profile schema:** Currently, there is no singular definition or schema that describes a digital business within DA. There are scattered configurations across DA systems and catalog that govern how a digital business operates, built over the years as these businesses and DA systems grew organically. DA systems also have different configuration schemas, for example, DICE configuration is keyed off GL while SubscriptionService relies on subscription provider.
Since there is [💬](#comment-11)no a singular definition that describes a digital business, it is difficult to discover use-cases and features supported by DA systems. This also increases complexity in supporting marketplace launches and product replication, which is largely a manual effort at this time. While LA console simplifies the process of configuring these systems based on given client inputs, client teams still have to figure out relevant inputs for each marketplace. Another downside of not having singular view of a client onboarding efforts is different DA teams end up with different understanding of the scope of same launch.
​
* **[💬](#comment-12)High cost for DA system owners to support onboarding through LA:** Most DA teams that support onboarding through LA are using lambda based plugins to configure their systems based on collected client inputs. This requires teams to [💬](#comment-13)build and operate standalone lambda environment (6-8 weeks of efforts) while there are very low executions requests on these plugins ( < 200 a year). Teams have to also keep the plugins up to date with how their systems are evolving (~0.1 HC) and as these plugins are not their primary adoption path, parity gap would keep increasing. As we automate more manual onboarding tasks to close the gap, more DA teams will have to own the cost of building/maintaining plugins. We need a stronger mechanism to make sure onboarding capabilities such as LA are keeping up to date with how DA features/systems are evolving.
​
* **No support for incremental launch**: LA can only support net new product launches as of now. As adopting most DA features would end up needing modification/reconfiguring in multiple DA systems by client teams, leveraging LA would bring benefits as initial launch. However, we do not have a single source of truth of how an existing Digital business’s configured, it is significantly challenging to automate/simplify incremental feature adoptions through LA. Even if initial launch was orchestrated through LA, launch input dataset would become stale if incremental feature adoption is done outside of LA. Pulling data through various systems back to LA becomes challenging with different schemas and very fragile two way sync process. Incremental launches for existing businesses would require improvements to test/validation processes. DA systems configuration would have to be release/changed in a controlled manner as well.
​
* [💬](#comment-14)**Rigid orchestration**: Current LA orchestration can only support single sequence of the launch tasks as tasks and their inter-dependency are defined in LA code base. This model would become a blocker for supporting new workflows such as bundles or a la carte IAP, marketplace expansions and Incremental feature adoption. Adding a new workflow entails defining new launch tasks and order in which they should be executed e.g. launching subscription in IAP have different tasks than web subscription launch. [💬](#comment-15)Supporting new marketplaces brings in both marketplace specific tasks and carrying over/copying existing launches to new marketplaces. While new workflows and/or marketplace launches can be accommodated by adding multiple static execution flow, [💬](#comment-16)supporting incremental feature launch would require LA to compute execution flow based on client inputs provided.
​
* **Inconsistent release management & best practices: **Since DA systems have different methods of are some systems that support dynamic configuration while quite a few systems are using local config solutions such as AppConfig.
 * Various systems have different release management for config changes.
 * Most of the times hard to validate before gets pushed
 * Repeat of hard lessons across different teams such as not enabling right caching for AWS app config
 * No integrated test framework to validate the changes before they get pushed out.
​
## **4 Launch Acceleration Tech Vision**
## [💬](#comment-17)3.1 Adopting common schema
We need to adopt a common schema/protocol that describes the functionalities provided by DA systems. This will allow us to isolate customer facing functionality from how our tech is organized/changing. To achieve this vision, we propose 1. Business UseCase schema 2. BusinessProfile store and 3. BusinessConfiguration store.
#### 3.1.1 [💬](#comment-18)Business Usecase 
A Business UseCase identifies a unique customer facing functionality offered by DA systems. It is defined by an unique identifier and configuration needed to adopt that use-case. Business usecase will govern the behavior of DA systems, for example, accounting treatments in ARK being driven by length of subscription free trial period. Team explored couple of options on how to define Business Usecase:
a. **Based on tech capabilities:** We can define a new Business Usecase for each unique DA system behavior and each feature can have multiple Business Usecases defined. For example, different free trial lengths for a subscription would be treated as different Business use-case as accounting treatments would be different. Downside of this approach is that business Usecase registry will grow pretty large and would become unusable soon.
​
​
b. **Based on Customer features \[Recommended\]**: We can define business use-cases at feature level for example “Free trial” would be the business use-case while length of free trial would be configuration for this use-case. In this scenario, ReGen would need to map Business use-case identifier and accompanying configuration to identify right accounting treatment. This approach aligns better with customer facing functionality while the earlier approach works back from DA systems.
​
Continuing the example, assume that SubscriptionService offers Free Trial as a standard functionality so client’s don’t need to build custom functionality. We would allow clients to support trial period, if subscription auto-renews, if it requires upfront payment setup, supports multiple trials and a cool down period between multiple free trials.

```
// FreeTrial usecase definition  
{  
    trial_period: period,  
    auto_renew: boolean,  
    requires_payment: boolean,  
    supports_multiple_trials: boolean,  
    cool_down_period: period  
}
```
​
**Business Use-case Registry**: LA team will own a registry of business usecase definitions and mapping of which digital product and commerce pipeline is supported by given business use-case. DA system owners will contribute to this registry as their systems are evolving. Registry would also be able to filter BusinessUsecase based on marketplace.
​
​
#### 3.1.2 Business Profile
Business Profile will be the single source of truth for how a digital business is configured on DA systems in a given marketplace and commerce pipeline. Business Profile store will be a collection of business-use cases and it’s configuration for a Digital business in a marketplace. For example, Kindle Unlimited will have a profile for US Web subscription and another one for IAP Google. If KU expands on IAP Apple, a new profile will be created as part of their Launch in LA.
Adopting a single schema to describe functionality supported by DA system would accelerate digital product launches. It will also enable incremental launches/updates and marketplace launches without having to manually pulling information from multiple systems. New automation plugins being added would start adopting BusinessProfiles and existing configuration plugins in LA would be gradually moved to Business Profiles by working with DA system owners.
​
#### 3.1.3 Business Configuration store:
To unify currently spread out business attributes, we propose to build an authority to store this data: Business Configuration store. This store will be used to manage attributes that are not specific to a particular DA system e.g. SOR, LegalEntityId, merchantId, GL etc. Domain specific data would continue to be stored and vended by domain specific system e.g. accounting treatments stored in ARK control plane. Business Config store will be populated manually for all digital businesses even if they are not leveraging LA. We will need to run a DA wide campaign to backfill and adopt business configuration store for DA systems. UI interface to view or manage the Business Profile store will be hosted on DigitalCentral. Any changes/edits will be executed LA workflows.
To roll out Business Configuration changes safely, we need to put robust release management and validation mechanisms. LA will partner with DigitalCentral team to build release management functionality with client isolation. Existing commerce validation test suites, will also be integrated for validating Business configuration changes. We will also support manual approvals/code review based verification for Business Configuration changes as required.
### [💬](#comment-19)How do we Identify new Business use-case?
>>Ramya: I recommend adding something like this here. While the idea of a business profile and a registry of business use case feels very powerful, it isn’t clear that creating a registry of business use cases will be easy. However, our experience with IAP launches gives us confidence that we can define a business use cases along with the attributes that would be required to configure it across DA.
We work backwards from our end customers when defining business use-cases. A business usecase is a unique detailed description of a [💬](#comment-20)customer is using our Amazon front-end experiences ([A.com](http://A.com) website, mshop, alexa, firetv, 1P/2P app) to achieve a specific goal. As DA adds any new capabilities to its systems that unlock new business use cases, DA teams should add that business use-case to LA so that clients can adopt it for their launches. A business usecase can be presented in LA even if its partially delivered by DA and still requires SDE effort from a client to bring this feature to customers. For example, if DA adds a new capability in DA catalog that allows customers to preview a subscription for 2 days before purchasing it, but we don’t have a CX to show that preview in YMS or Monera yet, the usecase should still be added to LA and marked as a non-standard feature.
​
[💬](#comment-21)Taking Cancellation business use case for IAP as an example:
​
Cancellations are by default offered through Google/Apple app subscription settings. This is an inbound workflow where updates initiated at the external provider are then synchronized with Amazon. However, businesses can also enable cancellation of a subscription through their app. This is an outbound workflow where updates initiated at Amazon are then synchronized with the external provider. For setting up inbound workflows, clients need to integrate with DOX/KDD APIs, while for outbound workflows, changes need to be made to DiCE, ES3 (ExternalSubscriptionSyncService) systems as well as YMS (Your membership and subscriptions). FRK would be impacted either way. This flow would require below inputs:

```
{  
    "gl": 551,  
    "marketplace": "US",  
    "serviceProviderId": "BLINK_SUBS________US",  
    "clientAAAId": "BlinkSubscriptionService", // Relationship with DA's SubscriptionService  
    "cancellationType": ["autoRenewOff", "hard"],  
    "refundType": "prorated",  
}
```
* GL, Marketplace, CancellationType, RefundType are required for setting up use cases in ARD and JEM and thus impact FRK onboarding.
* GL, Marketplace are required for DiCE system configurations.
* Service Provider ID, Client’s AAA ID are required for ES3 system configurations.
* Service Provider ID, Cancellation Type are required for YMS setup.
Out of these 6 inputs, first 4 values would be stored in Business Configuration store as they are not specific to the cancellation functionality. Since last 2 values are specific to the Cancellation functionality, they will be added to the definition to the new **_“IAP\_Cancellation\_Through\_App“ _**Business Usecase. Since this functionality affects ARK, DiCE, ES3 and YMS, we will update their task schemas to include this new BUC and any of the Business Config entries if not present already.
### With a common config store, how does the launch orchestration work?
Digital clients will choose appropriate product type and marketplace for the launch in LA console. Based on these inputs, LA console will identify eligible Business UseCases and show appropriate inputs for the use-cases. If this is the first launch in a marketplace, LA console will collect Business configuration data as well. Clients will select BusinessUsecase applicable to them and provide corresponding configuration. LA console will persists BusinessUsecases in BusinessProfile store and trigger Launch orchestration workflow. LA workflow will choose appropriate workflow definition based on product type and customize the execution steps based client selected Business Usecases.
​
**Fan out:** During configuration stage, LA orchestrator will execute configuration plugins with Business Usecases applicable to that domain e.g. Any business usecase that changes the accounting behavior will be part of the inputs to the Regen Plugin. Each plugin takes the filtered list of BUCs and maps it to domain specific inputs. This mapping logic will be owned by Domain teams and will be hosted in LA. Teams can also choose to have a remote plugin. Common config values will be sent to Business Configuration store through LA owned plugin. These configuration will be promoted to appropriate stage as client pushes their changes to Devo or Prod stage.
​
Here is an example: Wondery opts to enable Partial refunds on cancellation and Free Trial for wondery subscription during launch along with other Business Usecases. Here is a high-level data flow diagram of LA and other relevant DA systems.
​
[TODO convert this to a diagram]
​
[image: IMG_20240913_174321.jpg]​
​
​
### How would updates to launched product would work?
As mentioned above, LA console currently does not have ability to facilitate post-launch support. Building Business Profile store will unblock this functionality. LA orchestrator will identify list of task plugins to be executed based on BUCs changed by clients. To support partial execution of the launch workflow, LA orchestrator . However, for post-launch edit functionality to work, Business Profile store must be the single source of truth. Here are two options that team has explored:
​
* All data through LA:
LA will store both Business Usecases and current pass through flat map of inputs as well. Changes to either has to be via LA if the initial product is launched via LA. Or else there is a potential that LA’s profile store will become stale and and edits/changes might revert changes done by other tools. Other domain specific tools will have to block edit/change functionality for product launched via LA. The other option to make sure LA stays up to date is that we will need to build reverse mapping functionality for all DA systems. This reverse mapper would monitor for changes in DA system and update the business profile store. However, this significantly increases the complexity as each task would have to support reverse mapping from configuration to BUC along with BUC to configuration mapping.
* Only cross system impact changes through LA:
Another approach would be to split Launch Inputs as 1. Business Usecases that impacts multiple DA systems and 2. DA system specific inputs that are not modeled as BUCs and are pass through data for LA. LA would still be the only place to edit/change Business Usecases adopted by a business while PassThrough inputs won’t be persisted in LA and Clients can use domain specific Tools to edit them. For example, Free Trial would be modeled as Business Usecase while Pricing, Title and Description would be a pass through input for initial launch that is sent to Catalog and any subsequent changes could be done through DPMC.
​
### How would marketplace expansion look like?
LA will use BUC Registry to manage which BUCs are applicable to a marketplace and/or requires marketplace specific inputs. If a Digital client wants to expand their offerings to new marketplaces, they would be able to clone a launch from a launched marketplace. LA console will highlight new BUCs specific to the marketplace and will ask for marketplace specific inputs. Rest of the flow would be similar to Launch Orchestration flow described above.
### How can teams add a new business use-case?
DA teams should identify and add various Business usecase based on new functionality being built. If business usecases/functionality requires generation of additional artifact/ onboarding beyond Business Config store, they should create an automation plugin.
### How to add new attributes to a new existing use-case?
​
​
#### 3.2 API Plugins: 
For Launch tasks that generate/update an artifact for a launch, LA would still support API based plugins. We will also leverage this approach for configuring/onboarding services outside of DA. Plugins can be synchronous with 10-15 minutes of execution time or they can be asynchronous with SNS-SQS based mechanism for providing execution updates. LA will map launch inputs from business use-cases to domain specific attributes if needed. For example, business usecase would be mapped to account usecase ids for calling ReGen plugin in LA. Plugin owner teams will own this mapping logic. Similarly, EYWA plugin will map business use-case identifies to test suites for UAT execution.
​
​
​
​
## FAQs:
**Why now? **
* Upcoming marketplace launches: There are multiple digital businesses that looking for expand their offerings (web and IAP subscriptions) to more marketplaces
* Region flex: For preparation for region flex, most DA systems have to rework their business configurations from being keyed off from a realm to keying it based on marketplaceId and make it available globally. This refactoring work would requires team to test and validate their configurations. Combining the refactoring work with business profile store adoption would reduce refactoring efforts for duplicated efforts while having same amount of validation efforts.
**What is the boundary of what goes in Business Configuration store vs catalog or x system?**
BusinessConfiguration store’s primary role is to describe how a business operates through DA systems and most such configuration will be keyed off [💬](#comment-22)GL/service_provider_id. Any attribute that requires [💬](#comment-23)higher granularity/cardinality would most likely be more suited for a data store service such as Catalog. Attributes/Values that have high cardinality should not be stored in BusinessConfiguration store or similar configuration system. Business Profile working group will partner with Digital catalog teams to migrate/add such attributes to appropriate systems.
​
**Would this create a tight coupling on Business Configuration store for region flex?**
As part of region flex, most DA teams will have to refactor their configuration to make it available globally in some form. Region Flex team is recommending teams to evaluate moving to ACS to make business configuration available globally. (teams can choose any other dynamic config store as well). However, if DA teams have to refactor their business configuration that would require a migration and validation of the refactor. We suggest that DA teams should leverage these efforts to adopt Business Configuration Store along with region flex readiness efforts.
​
​
​
**Appendix A: Sample Launch Inputs**
​

```
{  
    "businessName": "Blink",  
    "projectName": "Blink_ANZ_onboarding",  
    "documentLink": "[Quip doc 9amrAr1bwyjp: Privileged and Confidential Digital Subscription Paved Road BRD V30 Blink ANZ]",  
    "isDevicesOnboarding": true,  
    "clientTeamBindle": "DeviceSubscriptionsAndBundles",  
    "developmentTeamContact": "yngme@amazon.com",  
    "clientEscalationContact": "arinmukh@amazon.com",  
    "currentStep": "Form Inputs",  
    "onboardingStatus": "ONBOARDING_COMPLETED",  
    "createdAt": 1694717324469,  
    "lastUpdatedAt": 1705537408507,  
    "createdBy": "reneherm",  
    "subscriptionProviderId": "BLINK_SUBS________AU",  
    "businessModel": "Subscription",  
    "productType": "SOFTWARE_SUBSCRIPTION",  
    "glOnboardedCheckbox": true,  
    "glCode": 655,  
    "glpg": "gl_vicc_subscriptions",  
    "glpl": 3021,  
    "membershipAndSubscriptionRule": "BLINK_AU_ruleId",  
    "devoParentAsin": "BT6SZSZ6BM",  
    "devoChildAsins": "BT6SZSQXJ5,BT6SZSY9BR,BT6SZSYK9R,BT6SZT33G6",  
    "prodParentAsin": "B0D6BNDWXK",  
    "prodChildAsins": "B0D3Q283M4,B0D3Q6R5PR,B0D3V7W9KK,B0D4YVKN4R",  
    "sellerOfRecordIdDevo": "12484342",  
    "devoMerchantId": "62290510327",  
    "marketplaceName": "AUAmazon",  
    "countryCodeOptions": ["AU", "NZ"],  
    "checkoutConfig": {  
        "eligibleCorAndPfmConfig": [],  
        "shouldBypassiOSDeviceCheck": false,  
        "shouldBypassAndroidDeviceCheck": true,  
        "allowedPaymentInstrumentCountries": [],  
        "launchWebLab": {  
            "weblabName": "DSPM_CHECKOUT_BLINK_ANZ_LAUNCH_867150",  
            "bullseyeTreatments": []  
        }  
    },  
    "requiresDMA": false,  
    "namespace": "Subscription.BlinkSubscription",  
    "legalEntityId": 135,  
    "devoMarketplaceId": "12542",  
    "prodMarketplaceId": "111172",  
    "devoObfuscatedMarketplaceId": "A1RNPCQ4K8U27I",  
    "prodObfuscatedMarketplaceId": "A39IBJ37TRP1C6",  
    "realm": "FEAmazon",  
    "businessProfile": "DSB_Blink",  
    "subscriptionRenewalCallbackCheckbox": true,  
    "allowMultipleSubscriptionsPerPlanCheckbox": true,  
    "allowMultipleSubscriptionsPerProviderCheckbox": true,  
    "purchaseConfig": {  
        "useWalletCycling": true,  
        "resubscribeRefundStrategiesConfig": [{  
            "asin": "default",  
            "config": "NoRefund"  
        }]  
    },  
    "customerPaymentPortalReadyCheckbox": true,  
    "subscriptionProviderName": "Blink",  
    "subscriptionsGroupId": "Blink",  
    "subscriptionProviderIdDescription": "Subscriptions for Blink home security devices.",  
    "subscriptionCurrencyCode": "AUD",  
    "tenantId": "BLINK",  
    "validAAAClientIds": [],  
    "emailConfig": {  
        "renewalNotificationPeriods": [{  
            "minimumContractLength": {  
                "length": 0,  
                "unit": "Days"  
            },  
            "renewalNotificationPeriods": [{  
                "length": 1,  
                "unit": "Days"  
            }]  
        }, {  
            "renewalNotificationPeriods": [{  
                "length": 30,  
                "unit": "Days"  
            }, {  
                "unit": "Days",  
                "length": 14  
            }, {  
                "unit": "Days",  
                "length": 130  
            }],  
            "minimumContractLength": {  
                "length": 360,  
                "unit": "Days"  
            }  
        }]  
    },  
    "marketplaceUpdateAction": [{  
        "asin": "default",  
        "config": {  
            "action": "NONE"  
        }  
    }],  
    "refundConfig": [{  
        "asin": "default",  
        "config": {  
            "abandonment": {  
                "refundStrategy": "NoRefund"  
            }  
        }  
    }],  
    "renewalCallbackType": "SubscriptionRenewalCallback",  
    "renewalCallbackDialupMode": "ON",  
    "renewalCallbackFailure": "Retry",  
    "renewalContract": "ADGOrder/adg-subscriptionrenewal-callback@1.1",  
    "ardDocumentLink": "N/A",  
    "jemDocumentLink": "N/A",  
    "preferenceName": "BlinkSubscriptions",  
    "preferenceType": "BLINK_SUBSCRIPTIONS",  
    "paymentService": "Voltron",  
    "voltronClientId": "blink",  
    "widgetProvider": "RingSubscription",  
    "websiteDisplayGroup": "vicc_subscriptions_display_on_website",  
    "widgetClass": "swa.subsmgr.widget.provider.RingSubscription",  
    "ymsConfig": [{  
        "asin": "default",  
        "config": {  
            "endSubscriptionCancelType": "SOFT_CANCEL",  
            "userDefinedAutoRenewOffReasons": [],  
            "userDefinedCancelReasons": []  
        }  
    }],  
    "sendLifecycleMessagesCheckbox": true,  
    "fixupCheckbox": true,  
    "devoRetryInterval": 900,  
    "devoBackoffFactor": 2,  
    "devoMaxWaitTime": 3600,  
    "chargebackCheckbox": true,  
    "configureSoftDeclineRulesCheckbox": false,  
    "chargeRedriveCheckbox": false,  
    "optimisticFulfillmentCheckbox": true,  
    "maximumAmountForOptimisticOrder": "UNLIMITED",  
    "alwaysUseOptimisticFulfillmentCheckbox": true,  
    "fulfillBeforeManualFraudCheckbox": false,  
    "pcesilEnabled": true,  
    "pcesilTimeout": "3600",  
    "defaultStartState": "Active",  
    "billingStatus": "NoRestrictions",  
    "g2s2Tables": "get_subscriptions_default_service_providers, email_service_providers, swa_personalized_actions_wdgs, cscentral_service_providers, cscentral_gls",  
    "differentProdMerchantIdCheckbox": true,  
    "prodMerchantId": "106453731322",  
    "subscriptionDetailPageTemplateCheckbox": true,  
    "detailPageNavStoreName": "aps",  
    "detailPageBrowseNodeNavigationCheckbox": false,  
    "detailPageMShopPurchaseCheckbox": false,  
    "detailPageReviewsAndStarRatingsCheckbox": false,  
    "detailPageQuestionsAndAnswersCheckbox": false,  
    "detailPageBrowseNodeId": "",  
    "sorIsInCountry": true,  
    "sorL7InCountry": true,  
    "differentProdSellerOfRecordIdCheckbox": false,  
    "geocheckCheckbox": false,  
    "subscribeAWSAccountCheckbox": false,  
    "determinePopularityCheckbox": false,  
    "clientUsesRpsCheckbox": false,  
    "detailPageMShopPurchaseLegalApprovalCheckbox": false,  
    "differentProdAWSAccountCheckbox": false,  
    "sellerOfRecordIdProd": "12484342",  
    "clientCTICategory": "Digital Media Technology",  
    "clientCTIType": "Device Subscriptions & Bundles",  
    "clientCTIItem": "Infrastructure",  
    "asin": "B0CVN7K5V3"  
}
```
​
**Appendix B: LA plugin model architecture**
​
​
[image: image.png]​
​
Appendix C:
### Proposed tenets:
* Business UseCase as cornerstone: All DA standard functionalities that touches multiple DA systems must be modeled as business usecase and must be configurable through LA.
* LA as single entry point: All intakes and launches will be managed by LA even for custom functionalities or launches.
* ​


## Comments

### Comment Thread 1 {#comment-1}

> This document describes

Shashank Agarwal: Should we explicitly add the new objectives you had called out offline : 1. Adopting business use-case modeling in LA and DA systems

2. Business Profile store and vending

3. API plugins moving to business use case based mapping rather than launch input

4. LA hosting multiple workflows with composable steps with dynamic orchestration
👍 1

### Comment Thread 2 {#comment-2}

> Vision

Hesham Darwish: Added vision - lmk if thats what you had in mind https://quip.com/VdN9EAY1iUA

Ramya Reguramalingam: Ditch the prior paragraph and just start at this vision.
👍 1

### Comment Thread 3 {#comment-3}

> Clients like

Shashank Agarwal: +1 to painting this PR/FAQ style story extending from the vision.

### Comment Thread 4 {#comment-4}

> IAP

Shashank Agarwal: typo

### Comment Thread 5 {#comment-5}

> launches require manual efforts

Ramya Reguramalingam: This seems like its been left hanging...let's discuss

Mitul Patel: Agreed. Automating these manual step would require feature owners to build new API plugins, which is a costly to build and maintain.

### Comment Thread 6 {#comment-6}

> IAP a la carte by TK 2025

Shashank Agarwal: not sure about this.

Hesham Darwish: Not sure we will be be able to do that

I think we can add instead integrate with DA and non-DA systems to further reduce calendar time to launch IAP and Web subscriptions

Mitul Patel: I wanted to explore a la carte IAP as books is planning to roll it out internationally next year. Since we don't have any a la carte offerings. We can remove it if it is not going to be ATL.

### Comment Thread 7 {#comment-7}

> Banyan

Ramya Reguramalingam: Add a lot more color. For 2025, the team believes the biggest opportunity is with marketplace expansions due to what we are hearing from TK, TK. We will invest in that. We will continue to add more use cases adding ALC next year

### Comment Thread 8 {#comment-8}

> LA UI collects close to 100 key-value inputs from the client teams as part of onboarding. These collected inputs are filtered to individual plugin’s input schema and LA orchestrator calls each plugin to execute configuration stage.

Mitul Patel: Can you add details about the current number of inputs?

Prashant Brahme: Captured this from Swayam for Web Subs which will be ported over to LA - [internal link removed: paste]
👍 1

### Comment Thread 9 {#comment-9}

> 3. Limitations of current architecture

Shashank Agarwal: I wonder if coupling of systems is also a problem worth mentioning explicitly

Ramya Reguramalingam: This section is very strong. Likley a bit more can be done in terms of threading these together to make it more consumable (examples may help) but the data itself is very good.

### Comment Thread 10 {#comment-10}

> Missing business profile schema

Prashant Brahme: Do we also want to include marketplace schema? To simplify expansion

Ramya Reguramalingam: I think the impact of hte limitation feels like it might be broader...let's discuss

Mitul Patel: Include overall onboarding status and inconsistencies across team statuses.

Ramya Reguramalingam: could we use the word definition vs. schema?

Mitul Patel: Sure.. will update the doc language

### Comment Thread 11 {#comment-11}

> no a singular definition

Shashank Agarwal: Not sure if I am thinking about this correctly, but it seems like there are 2 issues today [1] Missing DA systems feature list/language [2] Missing Business profile which could be built on top of #1 [I feel #1 is a prereq to #2, but solving each one brings in some differentiated benefits to DA]

Mitul Patel: Yes, that is right we don't have a registry of features as well

### Comment Thread 12 {#comment-12}

> High

Hesham Darwish: is there a way we can quantify that cost

### Comment Thread 13 {#comment-13}

> build and operate

Shashank Agarwal: May be we can add some data on this. I think the one time cost of building(may be 4 weeks for lambda). For operating, may be 0.2 HC.

assuming[1 day /week]

### Comment Thread 14 {#comment-14}

> Rigid orchestration:

Rainy Jain: Leaning towards a configuration based approach for orchestration could potentially solve this issue. However, this would require an orchestration strategy which can also be reused/extended for DC use cases. Example. defining capabilities as compute blocks say, Lambda and then plugging these blocks in an orchestrator say step function could help achieve flexibility to some extent.

### Comment Thread 15 {#comment-15}

> Supporting new marketplaces brings in both marketplace specific tasks and carrying over/copying existing launches to new marketplaces

Prashant Brahme: Some optimization for marketplace aware workflows is made via this: https://quip.com/PxHKANpYdhVG

### Comment Thread 16 {#comment-16}

> supporting incremental feature launch

Prashant Brahme: Apart from this support for Big 5 businesses which have their own set of systems and do not completely leverage DA's capabilities

Mitul Patel: Yes, we had talked about adding client specific plugins. Completely forgot to include here.

Let's chat about this about what form would it take if it is specific to a client. Should we just support custom configuration and call it a day or support client plugins as well?

### Comment Thread 17 {#comment-17}

> 3.1 Adopting common schema

Phyllis Jin: curious: is this related to the unified data model we are going to apply to all DA services?

Shashank Agarwal: Thinking a bit more, is there any common grounds with how we think about authZ and businessProfile?

Ramya Reguramalingam: You cannot go straight to 'adopt a common schema' :) This section intro needs some more narrative

How about something like "We analyzed the data required to launch something across DA and believe it can be bucketed into two main categories -- data that defines a DA client (for e.g. Prime), data that defines the business use case being launch (for e.g. IAP). We call these business profile and business use cases respectively and define below"

### Comment Thread 18 {#comment-18}

> Business Usecase

Ramya Reguramalingam: Shouldn't this be from a CX perspective vs. accounting as an example?

This feels like it will get out of hand quickly. How do we build a base? How do we manage?

### Comment Thread 19 {#comment-19}

> How do we Identify new Business use-case?

Mitul Patel: https://quip.com/fGZ9EAMFFkX https://quip.com/FII9EAApHAh Here is where we want to take an example of IAP flat inputs and how would we define a use-case,

Hesham Darwish: I added a section on how we define a business usecase
👍 1

### Comment Thread 20 {#comment-20}

> customer is using our Amazon front-end experiences

Shashank Agarwal: Could a business use-case be non-customer facing ?[Sorry, I recall us discussing this - but wasn't sure ]

Mitul Patel: I think we might have some that are business facing use-cases.

### Comment Thread 21 {#comment-21}

> Taking Cancellation business use case for IAP as an example:

Prashant Brahme: Added cancellation BUC, let me know if this isn't what you expected https://quip.com/VdN9EAY1iUA

Mitul Patel: Thanks for adding these details. Would we split this in common info that should be already available(first 3 attributes) and last 3 should be specific to this business use case?

Prashant Brahme: I'd say first four could be common info as the clientAAAId is required for multiple subscription lifecycle management BUCs and not just Cancel.
👍 1

Mitul Patel: Cool. Update the write up.. Let me know if lands or not.

Prashant Brahme: Yeah, this seems to tie things up.

### Comment Thread 22 {#comment-22}

> GL/service_provider_id

Prashant Brahme: A little unsure about using this interchangeably. SPIDs are marketplace specific while GL are not.

Mitul Patel: Yes, I am realizing we might have to split subscription_provide based info in a separate table

similar split might be needed for other systems e.g FRK

### Comment Thread 23 {#comment-23}

> higher

Shashank Agarwal: Would this go both ways i.e. this might be higher or lower ?


### Other Comments

> Thread 1

Shashank Agarwal: I think for IAP subs we will start supporting by 9/30/2024 (even though it might still have a number of manual intervention/steps)

---

> Thread 2

Mitul Patel: Have we documented our thoughts on orchestration somewhere?

Phyllis Jin: We only have a doc of analyzing the DAG options. We haven't considered the dynamic orchestration because none of these options (SF/ ORCA) can support. (It might be feasible if we are using Magnum or we build our own DAG framework, but I need to double click on that)

Mitul Patel: Let's discuss more. Essentially we don't want to create multiple workflow definitions for each permutations.. What are the base set of flows that we can create and mutate (pick/choose) them on run time based on client inputs.

That's the level of dynamicity we are looking for.. may be extending it to client owned plugins if we want

---

> Thread 3

Prashant Brahme: Thoughts on including non-DA data in this configuration? Let's say payments etc or even data required for Business specific systems

---

> Thread 4

Rainy Jain: Is this specific to onboarding or launch configurations/data or when we say it will be a part of DigitalCentral we intend to collect information/configurations for non launch related DA capabilities as well. This decision will be useful to avoid updates to business profile as capabilities onboard to DC and provide DC tenants a mechanism to retrieve set of information from this store.

Mitul Patel: Hmm.. rather than it being specific to launch, I would describe it as what behaviors/patterns are being used by a particular business and how

---

> Thread 5

Shashank Agarwal: I guess may be showing both the flows : Data Injection [from LA, or may be some other systems] + Data Fetching [may be DC and others]
👍 1

---

> Thread 6

Hesham Darwish: we will support IAP google and apple by 9/30 now :)

---

> Thread 7

Hesham Darwish: lets add the LA vision to the doc - to clearly state that we are trying to achieve a vision of extending a launch to a new marketplace with few clicks
👍 1

---

> Thread 8

Ramya Reguramalingam: elaborate mental model here. Clients look at DA as the single point of all their downstream systems. LA will aim to include as many downstream systems that need to be configued into the console as possible.

---

> Thread 9

Ramya Reguramalingam: start with the main one? Enables client to launch their programs in a 1-click style including helping them make informed decisions...

---

> Thread 10

Ramya Reguramalingam: starting with requirements, including all non-technical steps like compliance approval ..
👍 1

---

> Thread 11

Ramya Reguramalingam: need number

---

> Thread 12

Mitul Patel: https://quip.com/fGZ9EAMFFkX Need your help for this section.

---

> Thread 13

Ramya Reguramalingam: Launch Acceleration Tech Strategy

---

> Thread 14

Hesham Darwish: LA will support web by 10/30 - lets rephrase this to "LA will support Google and Apple IAP Subs by 9/30 and web by 10/30"

---

> Thread 15

Shashank Agarwal: I think inlining may be one example end-to-end across BUC, BusinessProfile store and Businessconfig store might make it easier to grasp this. Example: What would the new datastores hold/lookLike for KU or Wondery.

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | 9amrAr1bwyjp |
