# \[PE Review OH\] Business Profile Config Store with Business Identifier

| Field | Value |
|---|---|
| Type | Quip document |
| ID | CyuuAFTNzB0z |
| Project | Federated KB (linked) |
| Words | 4764 |
| Depth | 1 |
| Found from | linked from BPe4Ay4coRg1 |

## Outline

- 1. Background
- 2. Problem Statement
- 3. [💬](#comment-1)Tenets
- 4. Solutions
  - 4.1 Business Identifier
  - 4.2 Business Profile Configuration System
  - 4.3 Data Access Pattern
  - [💬](#comment-11)4.4 User Journey and Query Cases:
  - 4.5 Release [💬](#comment-15)Management
- Appendix A: Config Store options
- Appendix B: Business Profile Proposed Structure
- Appendix C: Business Profile Attributes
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
  - Other Comments

## Content

## 1. Background
Digital Acceleration (DA) org has multiple groups that supports and automate tools and services throughout the full digital commerce lifecycle.
​
In Q4 2022, ClientX team launched the SwayamV2 application, which integrates with 8 DA services to automate the configuration deployment for new digital product launches. Each plugin creates new product configurations in their local service-specific config store, and they are being fetched during the run-time. As a result, it replaced manual SIM cuts for new product launch, reducing the new digital product onboarding timeline from 10 months to 4 months. SwayamV2 collects all required information via input forms, and once the service onboarding step is ready to be executed, a Lambda (plugin) will transmit all necessary data to make configuration change, based on the registered allowlist of data attributes. Before SwayamV2, all DA services onboarding are manual. Most of the DA services store the product configuration in local brazil-config, and rest of them already had remote config store. To automate the process, we analyzed [Quip doc L4BYAn12v3J0: AWS AppConfig] multiple dynamic config store options, and proposed to use AWS AppConfig as the unified solution. However, DiCE and DPP team did not migrate to AWS AppConfig because their config stores were already built on G2S2, and they can archive automation without data migration.
​
In Q3 2024, ClientX team launched a new application named Launch Acceleration on Digital Central platform, which expanded the scope to cover non-DA onboarding steps and supported InAppPurchase (IAP) subscriptions. Additionally, it includes the automated UAT testing which introduced a new service integration with Eywa service. LA becomes the one-stop onboarding solution for both 1P standalone and IAP subscriptions. Due to the expanded scope but with tight timeline, LA continues using the plugin mechanism to push product configurations into DA services’ local config store. Meanwhile, since both SwayamV2 and LA have not supported editing yet, client need to reach out to all service team for every single configuration edit.
[image: no caption]**Fig 1.** Current LA Plugin & DA Config System
## 2. Problem Statement
* **Various lookup keys exist in service local config store** - DA services use different keys to identify digital business. E.g Ordering system uses GL Code, while the Subscription services use Subscription Provider ID (SPID). This limits scalability because we are seeing that different products may have the same GL Code or SPID but require different configurations.
* **Data discrepancy between DA services and the LA Database -** Client onboarding requests that do not come from LA require manual updates on the DA service side. For example, DiCE team owns a code repository [package DigitalG2S2Configuration] and uses CR process to deploy updates into their local config store.
* **Duplicated data shared across DA services - **Common business profile attributes are stored in multiple local config stores. Since all local config stores are isolated and data manipulation can be triggered manually, it is very likely that shared data will become mismatched, leading to high-severity events.
* **Reduced DA service feature launch velocity - **Since all service configuration profiles are isolated, adding a new attribute becomes a slow process. The LA console cannot quickly adapt to changes. For instance, DiCE enabled launch control in their configuration so clients could provide weblab configurations. However, since the LA console UI is not updated, if a client needs weblab support, the DiCE team has to copy the existing configuration, paste it into the code repository mentioned above, apply the changes, and deploy.
* **Limited scalability of DA service onboarding automation - **Setting up infrastructure and maintaining it requires repetitive efforts and costs for each DA service that wants to make its service configurable and automate onboarding.
## 3. [💬](#comment-1)Tenets
* **Granularity** - Only allowed caller can update the business profile attributes, only updated attributes will get impacted[💬](#comment-2) after full validation. Unimpacted attributes remain the same and will not impact their consumers.
* **Right level of data** - Business profile, product feature configuration in different marketplaces, and other data[💬](#comment-3) required for DA services onboarding **will** be stored in the Business Profile Config Store. Product Catalog (offer) data is out of scope.
* **Dynamic configuration schema** - Business profile schema is dynamic. We could add new attribute on demand, and they should be backward compatible with backfilling enabled.
* **Authoritative** - All published business profiles must be tested, validated, and ready for used by Tier-1 services. If data error identified during test, there should have a feedback loop to correct the data.
* **Low-level Data Classification** - The business profile **will not** contain any RED data; it only includes business and[💬](#comment-4) feature data.
* **Safety Deployment** - Any data change released to prod will cause external customer impact immediately. The safety deployment is one of the most critical things in configuration management cycle.
## 4. Solutions
To solve the problems mentioned above, we propose building a centralized config store to manage all business profiles and [💬](#comment-5)product feature configurations. The [💬](#comment-6)end goal is to eliminate business specific configuration in DA services. If service has its own configuration, they still need to keep that in their scope.
Additionally, the ClientX team will create [💬](#comment-7)a Coral Service named **DigitalAccelerationConfigurationService** (DACS) with read and write APIs to meet the needs of DA services. Due to limited resources and bandwidth, DCPS will initially be classified as **Tier-2**, but business profiles will be considered **Tier-1 data** and can be consumed by any **Tier-1 services**. To support Tier-1 consumers, [💬](#comment-8)direct read access will be provided, along with a Java library containing accessors. If clients own DataPath APIs, BSF projections for the DACS API can be provided.
During the data migration, DA services will need to provide their current configuration schema with lookup key patterns. The DCPS API will convert the lookup key to the new Business Identifier and return the configuration profile in the same schema to the caller.
For digital businesses that are not onboarded through **Swayam/LA**, ClientX will build a data pipeline and UI to upload them to the config store, using the reusable validation workflow from LA. This will allow onboarded services to remain unaffected by client interruptions.
[image: no caption]**Fig2.** Simplified DA Config System
### 4.1 Business Identifier
[💬](#comment-10)The Digital Business Identifier serves as a unique identifier for business entities across DA tools and services. When a business is onboarded through Digital Central, a unique businessId is generated and associated with a business profile. The system is designed to be backward compatible with existing DA tools that rely on GL and marketplace identifiers as resolution of GL based queries would be owned by DC. However with varied edge cases and exceptions we plan to have phased migrations as all of the current identifiers (like SpId) that might not directly map with the proposed modeling. The business profile is hydrated during onboarding with GL information, marketplace SpIds, and other relevant identifiers by LA workflows creating a consistent view of the business entity across all DA services.
​
**BusinessId Proposed Structure **
`amzn.dc.business.{{uuid}}`  
  
`amzn.dc`: This indicates that this is an Amazon business profile for the Digital Central domain.  
  
`business`: This identifies as a business profile resource.  
  
`{{uuid}}`: This is the unique id assigned to identify this specific business. This must be unique.
​
**Example**
If a business has multiple GLs, e.g., EBooks, PrimeVideo, then we should create a root businessId, such as `amzn.dc.business.uuid1`, then create children businessIds (`amzn.dc.business.uuid2`) and attach their GLs accordingly. For PrimeVideo, we could have:
* amzn.dc.business.primevideo - Root
* amzn.dc.business.primevideosubscriptions - Child
* amzn.dc.business.primevideochannels - Child
|​|Keys|​|Fields|​|​|
|---|---|---|---|---|---|
|Name|DigitalAccelerationBusinessId|StageVersion|Parent|Description|AuditingInfo|
|Type|String/Exact|String|String|String|Struct|
|Parent Record Example|amzn.dc.businessprofile.video.primevideo|BusinessConfig-1|NULL|Root business for all Prime Video products|{  
 "createdAt": "timestamp",  
 "createdBy": "clientId"  
}|
|Child Record Example|amzn.dc.businessprofile.video.primevideosubscriptions|BusinessConfig-1|prime_video|Subs product under Prime Video|{  
 "createdAt": "timestamp",  
 "createdBy": "clientId"  
}|
|​|amzn.dc.businessprofile.video.primevideochannels|BusinessConfig-1|prime_video|Subs product under Prime Video|{  
 "createdAt": "timestamp",  
 "createdBy": "clientId"  
}|

The above table is being used by G2S2 to define the hierarchy fallback key.
### 4.2 Business Profile Configuration System
There will be 4 tables in the system and 8 APIs to serve all query cases:
||Table Name|Usage|
|---|---|---|
|1|DigitalCentralBusinessProfileTable|Main table to store key-value pairs which describe the business and its features|
|2|DigitalCentralBusinessRegistrationTable|Table to store the hierarchical relation between businesses|
|3|DigitalCentralBusinessProfileSchemaRegistrationTable|Table to store the schema owned by each DA services|
|4|DigitalCentralBusinessProfileAttributeRegistrationTable|Table to store the registered attribute which needed in dynamic UI rendering|

||Category|API Name|Related Table|Clients|Description|
|---|---|---|---|---|---|
|1|Business  
Management|PutBusiness|DigitalCentralBusinessRegistrationTable|DC UI|Used to register new business or update existing relationship|
|2|​|GetBusiness|​|DC UI|Used by DC to render busines profile on UI|
|3|Schema Management|PutBusinessProfileSchema|DigitalCentralBusinessProfileSchemaRegistrationTable|Schema Owner|Used by schema owner to manage attributes in schema|
|4|​|GetBusinessProfileSchema|​|LA UI|Used by LA to render dynamic UI form|
|5|Config Management|PutBusinessProfile|DigitalCentralBusinessRegistrationTable  
DigitalCentralBusinessProfileTable|LA/DC|Used by DC UI to register new business|
|6|​|GetBusinessProfile|​|DA services|Used by LA ConfigPlugin to wirte configuration records for existing business|
|7|Attribute  
Management|PutBusinessProfileAttribute|DigitalCentralBusinessProfileAttributeRegistrationTable|Restricted|Used to manage all configuration attributes|
|8|​|GetBusinessProfileAttributes|​|LA UI|Used by LA to render dynamic UI form|

**Sample configuration:**
|​|Keys|​|​|​|Fields|​|​|
|---|---|---|---|---|---|---|---|
|Name|DigitalAccelerationBusinessId|MarketplaceId|AttributeName|StageVersion|AttributeType|AttributeValue|AuditingInfo|
|Type|String/Hierarchy Fallback|String/Exact|String|String|Enum|String|Struct|
|Global Record Example|amzn.dc.businessprofile.video.primevideosubscription|ANY|glpg_number|BusinessConfig-1|String|618|{  
 "createdAt": "timestamp",  
 "createdBy": "clientId"  
}|
|​|amzn.dc.businessprofile.video.primevideosubscription|ANY|business_name|BusinessConfig-1|String|Prime Video Subscription|{  
 "createdAt": "timestamp",  
 "createdBy": "clientId"  
}|
|​|amzn.dc.businessprofile.video.primevideosubscription|ANY|team_email|BusinessConfig-1|String|prime-video@amazon.com|{  
 "createdAt": "timestamp",  
 "createdBy": "clientId"  
}|
|RegionalRecordExample|amzn.dc.businessprofile.video.primevideosubscription|US|service_provider_id|BusinessConfig-1|String|PRIME_VIDEO_SUBS__US|{  
 "createdAt": "timestamp",  
 "createdBy": "clientId"  
}|
|​|amzn.dc.businessprofile.video.primevideosubscription|US|optimistic_fulfillment_subscription|BusinessConfig-1|OptimisticFulfillmentSubscription|{  
 has_optimistic : true,  
 threshold : "UNLIMITED",  
 bypass_credit_rating_check : true,  
 fulfill_before_manual_fraud : true  
}|{  
 "createdAt": "timestamp",  
 "createdBy": "clientId"  
}|
|​|amzn.dc.businessprofile.video.primevideosubscription|US|charge_redrive|BusinessConfig-1|ChargeRedrive|{  
 charge_redrive_enabled : false,  
 redriveTime:[432000, 2160000]  
}|{  
 "createdAt": "timestamp",  
 "createdBy": "clientId"  
}|

### 4.3 Data Access Pattern
**Business Identifier**
The Business Identifier should be accessible by DA services when they need to get configurations. These includes KDD, DCQS, DOS, etc. All these services are invoked when there is an order or payment, so it’s can be attached with the ASIN offer. The long term plan is having Business Identifier in Product Catalog, but the Product Catalog is still in design phase, and to unblock Business Profile client onboarding, we will accept existing lookup keys in short term, and maintain mappings in another config table to covert them into Business Identifier.
​
**Service Configuration Parity**
Service configurations have various type and format. They could be IonStruct or JSON, and same attributes may have different key names. To ensure the returned profile is consistent with existing service configuration, services need to maintain their template with placeholders for required attributes. When generating the profile, we can extract all placeholders and replace with fetched values. The returned type is String, but based on the need, service can serialize it into expected object. North star: use standard format
### **[💬](#comment-11)4.4 User Journey and Query Cases:**
**1. Register new business with hierarchical relationship**
Every digital business must register with **Digital Central** before gaining access to any applications. A business identifier will be generated, and the hierarchical relationship must be defined by the business owner. The record will be inserted into the **DigitalCentralBusinessRegistrationTable** using the **PutBusiness** API.
​
**2. DA services onboarding with Business Profile Configuration System**
DA service owners must create a configuration schema with all required business profile attributes. The **schemaId** is required to retrieve the configuration profile. [💬](#comment-12)Schema management is owned by the service owner, and changes will be deployed through a pipeline. We recommend creating a deployment pipeline for each service to avoid unpredictable blockers caused by changes to other schemas. A **CloudFormation** stack will invoke the **PutBusinessProfileSchema** API to update the schema metadata in the **DigitalCentralBusinessProfileSchemaRegistrationTable**.
​
**3. Business owner uses DC applications to manage their business profile**
DC will provide a centralized view of the business profile for each digital business. To onboard or update a business profile, the business owner will use the UI to trigger a workflow, which will orchestrate validation steps and configuration updates in the **DigitalCentralBusinessProfileTable** using the **PutBusinessProfile** API.
​
**4. [💬](#comment-13)DA services to fetch configuration profile in real-time**
With the known business identifier and registered **schemaId**, DA services can retrieve the service configuration using the **GetBusinessProfile** API. The first query will be sent to the **DigitalCentralBusinessProfileSchemaRegistrationTable** to get a list of attributes requested by the service. Then, a batch of queries will be sent to the **DigitalCentralBusinessProfileTable** with the business identifier, marketplace ID, and attribute names. The generated configuration profile will be returned in the API response.
​
**5. DC Applications to generate dynamic UI**
Each attribute in the business profile is mapped to an input field on DC applications. [💬](#comment-14)When a customer lands on a page, the front-end application will invoke the **GetBusinessProfileAttributes** API with a **PageID**, which sends a query to the **DigitalCentralBusinessProfileAttributeRegistrationTable** to retrieve a list of attributes required to generate the input form. All UI component metadata will be stored in this table and returned in the API response.
​
**6. DA services to launch new feature and automatically reflect on DC Applications**
We will use a code repository to manage all feature attributes. DA service needs to cut a CR to add or edit feature attributes. The data will be deployed through a pipeline using a **CloudFormation** stack, which will invoke the **PutBusinessProfileAttribute** API.
### 4.5 Release [💬](#comment-15)Management
There will be 2 streams in the config table: Pre-Prod and Prod. Pre-Prod is used for data validation in Prod environment, and Prod is serving prod traffic. [💬](#comment-16)After the Devo onboarding verification is completed, business profile will be push Prod table in Pre-Prod stream. Only after the validation is done. The data will be synced to Prod stream and serving prod traffic.
​
Additionally, the weblab launch control can be enabled on attribute level to gate the data release.
​
[image: no caption]_**Fig3.** Data Release Management_
_Ideal state - when all DA service plugin are deprecated._
## Appendix A: Config Store options
We’ve explored multiple solutions to build the data store with hierarchical structure and narrowed down to 2 options - G2S2 and AWS AppConfig. We propose to use G2S2 because it supports hierarchical structure by default. AWS AppConfig works better for static configuration profile with code deploy, but LA ConfigPlugin is triggered by events, and transactional write is needed. Additionally, it lacks fine-grained access control, where they override the entire configuration profile for each write access. This would introduce more risk if the configuration is shared by multiple DA services.
||Feature|G2S2|AppConfig|DynamoDB|ACS|
|---|---|---|---|---|---|
|1|Transactional Write|G2S2 client support transaction write with version control|With proposed schema, we will have one configuration profile per attributes. However, LA ConfigPlugin is triggered by event, and need to update multiple configuration profile at the same time. AppConfig works better with static profile instead of the event-based write transactions.|DDB client support transaction write|ACS does not support programmatic write. Only CLI command can write configuration data.|
|2|Hierarchy Fallback Query|Support by default, as long as we define the hierarchy fallback key in table schema|Need to build our own query|Need to build our own query|Support by default|
|3|Secure Access (If direct access granted)|Authoring with CloudAuth (read) and Bindles (write)|Access to the configuration profile is authorized via IAM|Access to the table is authorized via IAM|Authoring with CloudAuth (read) and Bindles (write)|
|4|Pipeline Integration|Work with CDK + CloudFormation + AWS SDK|Work with CDK + CloudFormation + AWS SDK|Work with CDK + CloudFormation + AWS SDK|Work with CDK + CloudFormation + AWS SDK|
|5|Schema Release Management (Validation + Rollback)|Client owned schema will be deployed through Pipeline, and integration tests are added in Approval Workflow. The auto rollback could happen when Approval Workflow steps failed|Client owned schema will be deployed through Pipeline, and integration tests are added in Approval Workflow. The auto rollback could happen when Approval Workflow steps failed|DDB data can't be easily rolled back to previous stage|Client owned schema will be deployed through Pipeline, and integration tests are added in Approval Workflow. The auto rollback could happen when Approval Workflow steps failed|
|6|Secondary Index|Keys are immutable once table created. Wildcard query performance is bad|Keys are static, and wildcard query is not supported|Can create multiple secondary index and support many query cases|Keys are static, and wildcard query is not supported|
|7|Configuration Data Validation|Configuration Data validation is handled by LA workflow with UAT, but rollback might be needed in config store|​|​|​|
|8|Version Control|✅|✅|❌|✅|
|9|Feature Gating|✅|✅|❌|✅|
|10|Cache|✅|✅|❌|✅|
|11|Tier-1 Support|✅|✅|✅|✅|

## Appendix B: Business Profile Proposed Structure 

```
BusinessProfile {  
  id: amzn.dc.businessprofile.{{productline}}.{{businessname}}  
  businessName: string  
  productline: string  
  businessInformation: {  
    teamEmail: string  
    ldapGroup: string  
    useCase: string  
    businessUsage: string  
    bindleResource: string  
  }  
  businessConfiguration: {  
    gl: string[]  
    buiId: string[]  //backward compatibility  
    spId: string  //backward compatibility  
  }  
  
  overrides: {  
      
  }  
    
  maketplaceConfigurations: {  
      marketplaceId: number  
      currency: string //example   
  }  
    
  legacyConfigurations: {  
      
  }  
    
  diceConfig: {   
    attributes: {  
        } //seperate table with businessId as foreign key  
  }  
    
  launchAccelerationConfig: {  
    attributes: {  
        }  //seperate table with businessId as foreign key  
  }  
    
  caspianConfig: {  
    attributes: {  
        }  //seperate table with businessId as foreign key  
  }  
    
  auditInformation: { //audits   
    lastUpdatedBy: string  
    lastUpdatedTime: Date  
    descriptionOfChanges: string  
  }  
  activationInformation: { //versioning  
    lastActivatedBy: string  
    activationApprovedBy: string  
    lastActivationDateTime: Date  
    currentActivatedVersion: number  
    previousActivatedVersion: number  
  }  
}
```
## Appendix C: Business Profile Attributes
||Catagory|Attribute Name|C|D|
|---|---|---|---|---|
|1|Business|businessName|​|​|
|2|​|businessModel|​|​|
|3|​|glCode|​|​|
|4|​|glpg|​|​|
|5|​|legalEntityId|​|​|
|6|​|clientTeamBindle|​|​|
|7|​|developmentTeamContact|​|​|
|8|​|clientCTICategory|​|​|
|9|​|clientCTIItem|​|​|
|10|​|clientCTIType|​|​|
|11|Marketplace|MarketplaceID|​|​|
|12|​|countryCodeOptions|​|​|
|13|​|subscriptionProviderId|​|​|
|14|​|subscriptionProviderName|​|​|
|15|​|subscriptionProviderIdDescription|​|​|
|16|​|subscriptionsGroupId|​|​|
|17|​|devoParentAsin|​|​|
|18|​|devoChildAsins|​|​|
|19|​|prodParentAsin|​|​|
|20|​|prodChildAsins|​|​|
|21|​|sellerOfRecordIdDevo|​|​|
|22|​|sellerOfRecordIdProd|​|​|
|23|​|devoMerchantId|​|​|
|24|​|prodMerchantId|​|​|
|25|Product Feature|fixupCheckbox|​|​|
|26|​|devoRetryInterval|​|​|
|27|​|devoBackoffFactor|​|​|
|28|​|devoMaxWaitTime|​|​|
|29|​|optimisticFulfillmentCheckbox|​|​|
|30|​|maximumAmountForOptimisticOrder|​|​|
|31|​|alwaysUseOptimisticFulfillmentCheckbox|​|​|
|32|​|fulfillBeforeManualFraudCheckbox|​|​|
|33|​|pcesilEnabled|​|​|
|34|​|pcesilTimeout|​|​|
|35|​|geocheckSelectedCountries|​|​|
|36|​|geocheckCheckbox|​|​|
|37|​|namespace|​|​|
|38|​|websiteDisplayGroup|​|​|
|39|​|subscriptionDetailPageTemplateCheckbox|​|​|
|40|​|allowMultipleSubscriptionsPerProviderCheckbox|​|​|
|41|​|allowMultipleSubscriptionsPerPlanCheckbox|​|​|
|42|​|detailPageBrowseNodeId|​|​|
|43|​|detailPageNavStoreName|​|​|
|44|​|detailPageMShopPurchaseCheckbox|​|​|
|45|​|detailPageMShopPurchaseLegalApprovalCheckbox|​|​|
|46|​|detailPageReviewsAndStarRatingsCheckbox|​|​|
|47|​|detailPageQuestionsAndAnswersCheckbox|​|​|
|48|​|subscriptionRenewalCallbackCheckbox|​|​|
|49|​|renewalCallbackType|​|​|
|50|​|renewalCallbackFailure|​|​|
|51|​|renewalContract|​|​|
|52|​|subscribeAWSAccountCheckbox|​|​|
|53|​|awsAccountId|​|​|
|54|​|differentProdAWSAccountCheckbox|​|​|
|55|​|awsAccountIdProd|​|​|
|56|​|determinePopularityCheckbox|​|​|
|57|​|callerId|​|​|
|58|​|exclusionPlan|​|​|
|59|​|allowMultipleSubscriptionsPerPlanCheckbox|​|​|
|60|​|allowMultipleSubscriptionsPerProviderCheckbox|​|​|
|61|​|sendLifecycleMessagesCheckbox|​|​|
|62|​|numberofTriesOther|​|​|
|63|​|numberofTries|​|​|
|64|​|daysBetweenTries|​|​|
|65|​|daysBetweenTriesOther|​|​|
|66|​|defaultStartState|​|​|
|67|​|billingStatus|​|​|
|68|​|businessProfile|​|​|
|69|​|subscriptionCurrencyCode|​|​|
|70|​|sendSubscriptionUpdateMessagesCheckbox|​|​|
|71|​|customerPaymentPortalReadyCheckbox|​|​|
|72|​|clientUsesRpsCheckbox|​|​|
|73|​|renewalCallbackDialupMode|​|​|
|74|​|reloadWalletSoftDecline|​|​|
|75|​|websiteDisplayGroup|​|​|
|76|​|membershipAndSubscriptionRule|​|​|
|77|​|g2s2Tables|​|​|
|78|​|businessProfile|​|​|
|79|​|voltronClientId|​|​|
|80|​|preferenceType|​|​|
|81|​|preferenceName|​|​|
|82|​|paymentService|​|​|


## Comments

### Comment Thread 1 {#comment-1}

> Tenets

Nader Shirazie: Need something about rollout/deployment safety. This is super important for edits when services are already taking customer traffic.

Phyllis Jin: Good callout, I've added the release management section in 4.3, but I'll make it explicitly in the tenets

### Comment Thread 2 {#comment-2}

> after full validation. Unimpacted attributes remain the same and will not impact their consumers.

Nader Shirazie: maybe think about the publish and rollout process.

suppose there is a revision that is being published. how long does it take to get rolled out?

are edits blocked until it is done? are publishes of other revisions blocked?

The way this is written, it seems to approach as every write gets broadcasted everywhere at once, which sounds like a big blast radius in case of a mistake or misunderstanding.

### Comment Thread 3 {#comment-3}

> 

Nader Shirazie: This is about who provides the data, but maybe focus on _what_ should be stored in business profile vs not?

### Comment Thread 4 {#comment-4}

> feature data

Ganesh Subramaniam: why isn't product data coming from the catalog?

Phyllis Jin: Sorry for the confusion, I meant to say product related data such as business requirements and feature configuration.

### Comment Thread 5 {#comment-5}

> product feature configurations

Nader Shirazie: What makes something product configuration vs product data that is managed in the product catalog?

Phyllis Jin: catalog is out of scope. We could discuss more details later in the discussion.

### Comment Thread 6 {#comment-6}

> end goal is to eliminate business specific configuration in DA services. If service has its own configuration, they still need to keep that in their scope.

Ganesh Subramaniam: is the end goal to eliminate any business specific configuration in the services or to eliminate all service specific configuration?

Phyllis Jin: eliminate business specific configuration in the service. If service has its own configuration, they still need to keep that in their scope
👍 1

### Comment Thread 7 {#comment-7}

> a Coral Service

Ganesh Subramaniam: it might be useful to separate out the control plane and data plane. I am assuming this single coral service is going to provide APIs to create/update/delete? business profile and also APIs for create/update configuration/attributes at business/marketplace/region levels.

Phyllis Jin: Business profile and other regional marketplace configuration are going to be store in the same table, so single API could work for both. I'll keep a single service for now, but we could leave it open for future scaling.

### Comment Thread 8 {#comment-8}

> direct read access will be provided, along with a Java library containing accessors

Nader Shirazie: Do we have a list of environments that need access and whether this is sufficient?

for eg, some tier-1 services are in datapath. Java library may not help.

Prashant Brahme: Good callout. Depending on the callers we would have to provide complementary endpoints. For datapath, BSF projections for the coral service can be provided.

### Comment Thread 9 {#comment-9}

> 

Mitul Patel: Would we still have a path where DA systems can access data from G2S@ directly?
👍 1

### Comment Thread 10 {#comment-10}

> The Digital Business Identifier serves as a unique identifier for business entities across DA tools and services. When a business is onboarded through Digital Central, a unique businessId is generated and associated with a business profile. The system is designed to be backward compatible with existing DA tools that rely on GL and marketplace identifiers as resolution of GL based queries would be owned by DC. However with varied edge cases and exceptions we plan to have phased migrations as all of the current identifiers (like SpId) that might not directly map with the proposed modeling. The business profile is hydrated during onboarding with GL information, marketplace SpIds, and other relevant identifiers by LA workflows creating a consistent view of the business entity across all DA services.

Mitul Patel: Hmm.. Curious about moving to UUID based identifier from current numeric/readable (GL/service_provider_id) format. What are the trade offs here? Would it require need to tooling for managing the configuration?

Phil Segel: im not sure if this is right or not. not sure why this is so strict.

Rainy Jain: Considering the starting point as LA, the decision to not use GL was taken to mitigate the issue of 1\ not having GL (new business onboarding scenario) 2\ having multiple businesses mapped to a single GL, example : Audible. We will need tooling for mappings and migrations.

Ganesh Subramaniam: not sure I understand this "resolution of GL based queries would be owned by DC"

Rainy Jain: currently systems like Axon use GL as key identifier, DC will support the queries to vend business identifier(s) for such systems. Same for other identifiers.

### Comment Thread 11 {#comment-11}

> 4.4 User Journey and Query Cases:

Phyllis Jin: Use actual use cases and see how it fit in with the proposal

Caspian

### Comment Thread 12 {#comment-12}

> Schema management is owned by the service owner

Nader Shirazie: do we have an initial model of the schema?

curious how we identify which parts are service owned vs centrally governed.

and on the governance model/guardrails.

Would be helpful to test against a few known use cases:

1. Subs (SRS)

2. Catalog (lots of marketplace configurations)

3. Existing external config store (ACS) that has marketplace configurations. How would that get factored in.

### Comment Thread 13 {#comment-13}

> DA services to fetch configuration profile in real-time

Nader Shirazie: Little hard to understand the total work required to lookup a specific configuration value for a specific customer in a specific context.

Phyllis Jin: Added more context in the Data Access Pattern section.

### Comment Thread 14 {#comment-14}

> When a customer lands on a page, the front-end application will invoke the GetBusinessProfileAttributes API with a PageID, which sends a query to the DigitalCentralBusinessProfileAttributeRegistrationTable to retrieve a list of attributes required to generate the input form.

Nader Shirazie: How useable is this style of CX?

I've used BPAS in teh past, and usability has gotten better over time, but it has relid on careful UX design.

Phyllis Jin: With all existing UI components, we don't see many challenges, but after we make them dynamic, the UX design might have some restrictions. Overall, the input format is simple, they are either boolean or text field.

### Comment Thread 15 {#comment-15}

> Management

Nader Shirazie: Generally think we need to go through use cases more carefully.

### Comment Thread 16 {#comment-16}

> After the Devo onboarding verification is completed, business profile will be push Prod table in Pre-Prod stream. Only after the validation is done. The data will be synced to Prod stream and serving prod traffic.

Nader Shirazie: Many teams can only run in prod. How will those teams validate configuration before release?

So, no way to do weblab dialup, apply configuration to 1 user in prod or to test customers?

Phyllis Jin: the weblab dialup could happen at attribute level. This feature is majorly used by editing. For new product onboarding, it shouldn't cause large impact immediately. We will make the weblab control enabled in each individual attribute.


### Other Comments

> Thread 1

Phil Segel: curious about this - so you think changes to a service config, if needed, need always originate in your service and never from ops tools/configs in the service?

---

> Thread 2

Mitul Patel: Can we flatten this out though? Add marketplace as a separate config dimension?

and attributes as a stand alone attributes as well

We should have composite config entries only if they are atomic in nature.

---

> Thread 3

Nader Shirazie: Is this too late? What if something starts unshared and then becomes shared later?

how will we know whether something should be in profile, when it only has 1 user?

Phyllis Jin: Add new attribute in the configuration schema should be easy. I should make it more explicitly that "All data required for onboarding and need to be collected on LA console will be stored in Business profile to avoid duplication"

---

> Thread 4

Nader Shirazie: what's the intent here. how would DA services find a discrepancy if their job is to just follow the instructions?

Phyllis Jin: This could happen during the release phase. If data validation failed or UAT failed, we should have a feedback loop to ask client correct the data. Also, some use cases, e.g., DiCE use 'kill_swtich' boolean to mitigate Payment outage, and they will manually change the value. We need some mechanism to revert it once the issue resolved.

---

> Thread 5

Ganesh Subramaniam: client inputs can be at multiple levels, at the business, product, offer, marketplace etc. It would be helpful to clarify the types of the input that this business profile config store is an authority.

Phyllis Jin: Sure, we are planning to store all data already existing in LA which covers all business, product, offer and marketplace. I'll provide the list in the Appendix for reference.

---

> Thread 6

Nader Shirazie: I keep thinking DC is the console. So find it odd that a service and identity has the name of the UI in it.
👍 1

Phyllis Jin: Starting with DigitalAcceleration should be better 😁

---

> Thread 7

Nader Shirazie: why product line? i originally thought this was about a namespace hierarchy. is it imporatnt that it is a product line? (instead, of for eg, an organization)

(though produc tlines are more durable than org structure, so, ok)

if this is just a grouping construct so each onboarding business has a way to have parent/child, then that makes more sense to me.

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | L4BYAn12v3J0 |
| Package | DigitalG2S2Configuration |
