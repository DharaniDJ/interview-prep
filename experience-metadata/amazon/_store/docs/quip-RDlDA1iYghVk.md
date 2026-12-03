# Digital Central - Feature Registry POC

| Field | Value |
|---|---|
| Type | Quip document |
| ID | RDlDA1iYghVk |
| Project | Federated KB / Dynamic BRD (linked) |
| Words | 2867 |
| Depth | 2 |
| Found from | linked from U271ABIEVclF |

## Outline

  - Introduction
- Requirements
  - P1 Goals
  - Non Goals
- Initial MLP Proposal
  - POC Acceptance Criteria
  - Sample DSL Code
  - Generated User Experience
  - Generated Schema
  - Product Configuration Sample
  - Orchestration
- Entity Modeling Discoveries
- Comments
  - Comment Thread 1 {#comment-1}
  - Comment Thread 2 {#comment-2}
  - Comment Thread 3 {#comment-3}
  - Comment Thread 4 {#comment-4}
  - Comment Thread 5 {#comment-5}
  - Comment Thread 6 {#comment-6}
  - Comment Thread 7 {#comment-7}
  - Comment Thread 8 {#comment-8}
  - Other Comments

## Content

### Introduction
One of the key functionalities of Digital Central is the ability for DA product teams to define new products quickly and provide a user experience for launching new business use cases on those products or modify existing business use cases using those products.
​
In order to make this possible in Digital Central, we need a framework which will make it possible to:dsCompose a new DA **[💬](#comment-1)product definition** from multiple existing DA **features**
* Compose a new DA **[💬](#comment-2)product definition** from multiple existing DA **features**
* Generate a UX form which allows a Digital Central user to create and configure a DA **product instance**
* Store the Digital Central user-generated **product instance** for later edits / reference
* Compile the product configuration into service configuration and deploy it to DA services
In this document, we will discuss high level design goals for a proof of concept which will cover items 1-3. This excludes service configuration deployment which will be covered by HLD for Digital Central Orchestration Service [Quip doc yDRNAfbKFZks]
## Requirements
||Persona|Description|Priority|
|---|---|---|---|
|1|DA PMT|I should be able to create a new product by composing it from existing features|P0|
|2|DA PMT|UX code necessary for a digital central user to configure by product should be automatically generated|P0|
|3|DA PMT|I should be able to reuse a feature definition between product configuration definitions without needing to make service-level changes to understanding an existing feature|P0|
|4|DA PMT|I should be able to compose a feature out of other features|P0|
|5|DA PMT|The schema for my product definition should be automatically created. When a digital central user creates an instance of my product definition, their inputs should be stored in a well structured way with a schema|P0|
|6|DA PMT|I should be able to instantly preview the generated UX and try selecting, providing inputs and validating inputs. Basically the UX for configuring by product should be functional until actually creating a product.|P1|
|7|DA PMT|I should be able to create a new version of a product / feature which is not backward compatible without impacting an existing product / feature|P0|
|8|DA PMT|I should be able to update an existing product / feature which in a way which is backward compatible with existing onboardings of this product / feature which will allow an existing onboarding to upgrade seamlessly|P0|
|9|DA PMT|I should be able to provide in-line documentation and links for feature configuration inputs with formatted text|P0|
|10|DA PMT|I should be able to define basic validations for each feature input|P0|
|11|​|​|​|
|12|DA SDE|I should be able to write custom UX components to get inputs which can be used from a feature definition (i.e. YMS live demo component)|P0|
|13|DA SDE|I should be able to define complex validation rules for a product which can be evaluated from the UX or backend systems|P0|
|14|​|​|​|
|15|Digital Central User (DA Client)|I should be able to configure a product and save my inputs|P0|
|16|Digital Central User (DA Client)|My inputs should be validated before saving|P0|
|17|Digital Central User (DA Client)|All validation errors should be provided as data is entered and in-context|P0|
|18|Digital Central User (DA Client)|I should be able to enable new features on an existing product I have configured|P0|
|19|Digital Central User|I should be able to see whether the options I have chosen are contained in a paved road|P0|

### P1 Goals
### Non Goals
* **Dynamically Deployed** - Initially we do not see a scale necessary to allow [💬](#comment-3)dynamic deployment of products / features to Digital Central. This could change in the future, however, so we should plan for round-trip serializability of the feature model. Thinking about this will be particularly necessary for representing code-like configuration like validation rules
* **[💬](#comment-4)WYSIWYG Editor** - We do not see ROI benefits in making a WYSIWYG editor for dragging and dropping input fields to create a feature. Instead we will prioritize flexibility and the ability to quickly evolve the product / feature model. However, we should allow for quickly re-generating the generated form for preview in a browser without launching Digital Central.
* **Service Configuration Generation** - This feature registry will not be directly responsible for the logic to generate service configuration. That is the responsibility of the Digital Central Orchestration service as there will not be a 1-1 mapping of feature to service.
* **High-Cardinality Configuration** - Digital Central Product / Feature registry is only for setting up cross-cutting configuration of low cardinality.
## Initial MLP Proposal
In order to keep our implementation small and simple and easy to iterate on, we propose creating a Domain Specific Language (DSL) for modeling features and sub features. This DSL will be used to generate UX components dynamically, either through code generation or at runtime from a model. To make integration with UX components simple and to provide immediate code editor support, we will use _TypeScript_ as the implementing language for the DSL.
​
The DSL will model the following entities:
* **Product Definition** - A product is a set of features combined to solve an end to end business use case. An example of a Product is a Device Subscription.
* **Feature Definition** - A feature is a set of inputs and sub-features which model a unit of capability. An example of a feature is a Subscription and an example of a sub-feature within that feature is Subscription Renewal Callback.
* **Input** - An input is a data field which requires some user input. An input maps to some UI component which allows the user to enter or select a value and to a data storage field where that value will be persisted. An input may be as simple as a Text or Select input, or as complex as a component to customize YMS customer-facing widget.
* **[💬](#comment-5)Action** - An action is a fully isolated user experience which does not contribute to Product or Feature configuration stored in the feature configuration data store, but which may be part of the lifecycle of a feature or product (i.e. create a marketing campaign, approve vendor payments, create promotion, manage vendor contracts, view digital order). This will either be an iFrame or use a federated functionality mechanism which can be launched using the context of the current product (i.e. create marketing campaign *for this subscription*)
The DSL will be represented in a single Brazil package _DigitalCentralFeatures_ which will be a direct dependency of the DigitalCentral feature configuration UX code. Similar to CDK, a custom build task will run which will execute the DSL to construct a model and then persist generated static model or code. This static model or code can then be consumed both by the UX code as well as backend systems for schema validation or other validation logic.
### POC Acceptance Criteria
* Ability to iteratively compose a product definition and preview the generated UX form using a CLI daemon or possibly tool such as VSCode
* Ability to share feature definitions between product definitions with certain inputs already provided by default
* Tenets and a clear understanding of what is a product, what is a feature of a product and what is not and should be handled by a dedicated tool.
# [💬](#comment-6)Questions
* What is a Feature / Product?
* What isn’t a Feature / Product but instead a tool or activity.
* Should we differentiate between “Activities” and “Product launch / Features”
# Appendix
### Sample DSL Code
This is the DSL code which describes a device subscription and all its necessary features.

```
const subscriptionFeature = Feature.build(this)  
    .id("subscription@1")  
    // This feature has some free-text inputs  
    .input {  
        Text.build(it)  
            .valueId("service_provider_name")  
            .validation(TextValidation.build()  
                .maxCharacters(20)  
            )  
    }  
    .input {  
        Text.build(it)  
        .valueId("service_provider_id")  
        .validation(TextValidation.build()  
            .maxCharacters(20)  
        )  
    }  
    .subFeature {  
    // This feature has multiple inputs grouped together  
    Feature.asSubFeature(it)  
        .id("subscription.renewal.callback@1")  
        // or could be some ID which is used for i18n  
        .title("Subscription Renewal Callback")   
        // Markdown styled text  
        // Or could be a reference to a Knowledge Base snippet  
        .description('''  
        Renewal callback allows overriding a decision when a subscription is up for renewal  
        ''')  
        .input {  
            Select.build(it)  
            .valueId("type")  
            .title("Configure Custom Renewal Callback Type")  
            .description('''  
Endpoint to call for renewal callback. When subscription renewal timer is fired, endpoint   
is called in order to determine renewal.  
Coral onboarding wiki [wiki: Subscriptions / RenewalCallbackOnboarding]  
KIS onboarding wiki [wiki: Subscriptions / Internal / DCM / SubsDOXRenewalCallback / ClientIntegration]  
Refer either of the two wikis above to create a new Reneal Callback type.  
            ''')  
            // Values could have more descriptive information  
            // Values could also be dynamically fetched from a registry / service  
            .values(  
                "Default",  
                "PrimeSubscriptionRenewalCallback",  
                "AudibleSubscriptionRenewalCallback",  
                "AudibleApiMembershipDataServiceV2",  
                "etc"  
            )  
        }  
        .input {  
            Select.build(it)  
            .valueId("dialup_mode")  
            .values(  
                "ON",  
                "OFF",  
                "WEBLAB"  
            )  
        }  
        .input {  
            Select.build(it)  
            .valueId("renewal_failure")  
            .values(  
                "OptimisticallyRenew",  
                "PessimisticallyCancel",  
                "Retry"  
            )  
        }  
        .input {  
            Select.build(it)  
            .valueId("renewal_contract")  
            .values(dynamicValueSupplier("registeredKISEndpoints"))  
        }  
    }  
    .subFeature {  
        // This feature has different inputs for beta / prod  
        Feature.asSubFeature(it)  
            .id("subscription.notification@1")  
            .input {  
                DomainSpecificInput.build(it)  
                .input {  
                    AwsAccount.build(it)  
                }  
                .betaValueId("aws_account_beta")  
                .prodValueId("aws_account_prod")  
            }  
    }  
    .subFeature {  
        // This feature is just configured by a checkbox  
        Feature.asSubFeature(it)  
            .id("subscription.popularity@1")  
    }  
    .subFeature {  
        // Reference an existing feature  
        Feature.fromExistingFeature("subscription.yms@1")  
    }  
    .action {  
        Tool.embedTool("createMarketingCampaign@1")  
            .url("[internal link removed: digital.marketing]")  
            .queryParamterMapping(  
                "subscription.id" : "subscriptionId",  
                "business.gl" : "glProductGroup"  
            )  
    }   
   
Product.build()  
    .name("Device Subscription")  
    .id("device.subscription")  
    .feature(subscriptionFeature)  

```
### Generated User Experience
This is just a screenshot of [💬](#comment-7)Swayam, but the idea is that we can generate something as detailed as this by configuration rather than by hand. This is taken from [internal link removed: console.harmony]
[image: no caption]​
### Generated Schema
[💬](#comment-8)Modeled in IonSchema:

```
type::{  
    name: "device.subscription@1",  
    type: struct,  
    fields: {  
        subscription:{  
            type: "subscription@1",  
            occurs: required  
        }  
    }  
}  
  
type::{  
    name:"subscription@1",  
    type: struct,  
    fields:{  
        service_provider_name:{type:string, occurs:required, codepoint_length: range::[min, 20]},  
        service_provider_id:{type:string, occurs:required, codepoint_length: range::[min, 20]},  
        // etc  
    }  
}
```
### Product Configuration Sample
Using the product model defined above, a user’s inputs are persisted in the following structure at rest. This structure can then be consumed by the Orchestration system to generate service configuration. Depending on the data storage technology chosen and the query patterns required, this may either be JSON or ION in format.

```
'device.subscription@1'::{  
    "subscription":{  
        "service_provider_name":"TEMPO_AMZN_ADMIN__IT",  
        "service_provider_id":"TEMPO_AMZN_ADMIN__IT",  
        "subscription.renewal.callback":{  
            "enabled":true,  
            "type": "AudibleSubscriptionRenewalCallback"  
            "dialup_mode": "OFF",  
            "renewal_failure":"Retry",  
            "renewal_contract":"ADGOrder/adg-subscriptionrenewal-callback@1.1"  
        },  
        "subscription.notification":{  
            "enabled":true,  
            "aws_account_beta":"999635174935",  
            "aws_account_prod":"596410516205"  
        },  
        "subscription.popularity":{  
            "enabled":false  
        }  
    },  
}
```
### Orchestration
In order to deploy the product configuration, we orchestrate API calls to individual services to make the appropriate changes. This orchestration will have the following properties:
* Sequenced - It is likely that there will be dependencies between services and that changes will need to be deployed in a specific order
* Aysnchronous - Depending on the level of service automation, the process of deploying changes may take anywhere from a few seconds to multiple days.
* Federated - Each service (or a group of services) will implement their own plugin to read product configuration and synchronize to their own control plane
* Validation - Each service deployment orchestration validates that the data provided is both sufficient and valid
[image: no caption]### Orchestration Results
After each orchestrated deployment is complete, side effect data will be persisted back to the Product configuration framework. This will include generated unique identifiers and hashes which can be used by dependent systems for their own deployments, to provide for deduplication on later product configuration changes and to allow for drift detection. This should function in a similar manner to CDK drift detection, where the federated plugins re-calculate their expected state, compare against the persisted orchestration results as well as the current state of the individual system.
​
## Entity Modeling Discoveries
As part of the proof of concept, we have discovered the need for modeling different types of entities which will capture inputs for different parts of the onboarding journey. In order to fully launch a subscription product in DA, it will need entities like:
* Business -
 * glpg
* ​


## Comments

### Comment Thread 1 {#comment-1}

> product

Shrikant Nigam: I am referring to 3 different products within DA: subs, bundles and alc. this may or may not be right. but if its true then creating a product is not the primary use-case, but adding new features to existing products is.

i think this is where we need to get aligned on the terminology

Kim Stewart: Confirming - Within the scope of Digital Central, product refers to the digital fulfillment product, e.g. a subscription, bundle, or ALC.

Reference - https://quip.com/NcutADMDVkFM

We may need a distinction between the definition of a type of product (e.g. a subscription) and a single instance of that product (e.g. Ring Protect Pro subscription)

George Lucchese: Could use something like "Product Configuration Definition" (e.g. subscription) and "Product Configuration Instance" (e.g. Ring Protect Pro)

### Comment Thread 2 {#comment-2}

> product

Shrikant Nigam: I am referring to 3 different products within DA: subs, bundles and alc. this may or may not be right. but if its true then creating a product is not the primary use-case, but adding new features to existing products is.

i think this is where we need to get aligned on the terminology

Kim Stewart: Confirming - Within the scope of Digital Central, product refers to the digital fulfillment product, e.g. a subscription, bundle, or ALC.

Reference - https://quip.com/NcutADMDVkFM

We may need a distinction between the definition of a type of product (e.g. a subscription) and a single instance of that product (e.g. Ring Protect Pro subscription)

George Lucchese: Could use something like "Product Configuration Definition" (e.g. subscription) and "Product Configuration Instance" (e.g. Ring Protect Pro)

### Comment Thread 3 {#comment-3}

> dynamic deployment

Kim Stewart: Ok for a POC, and ok to limit the types of things that can be dynamically deployed, but our MLP should allow for us to update things like the description of a feature or the labels for options without a code deployment.

### Comment Thread 4 {#comment-4}

> WYSIWYG Editor

Hesham Darwish: C16 is building a WYSIWYG editor in 2024 for editing Monera pages - we can utilize that in the future if needed.

### Comment Thread 5 {#comment-5}

> Action

Shrikant Nigam: are mapped 1:1 with journeys outside of feature configuration for a given client product instance.

### Comment Thread 6 {#comment-6}

> Questions

Shrikant Nigam: what is the interface between Feature Config data and orchestration service? what data set and model does the orchestration service get from the DC?

### Comment Thread 7 {#comment-7}

> Swayam,

Kim Stewart: The purpose of features is to abstract this implementation complexity from the end user.

We should have something like "subscription renewal behavior" as the feature, with just the options that define the customer experience like "optimistically renew" and "pessimistically cancel". 

Things like entering in names of endpoints are implementation (orchestration) details, not intrinsic to the feature definition.
👍 1

George Lucchese: absolutely. That will need to be part of the review process of defining new features. I dont know the domain well enough to attempt to refactor it. That being said, a feature / product is just a bunch of inputs so I think this is still a reasonable demo of how to compose a product from features

### Comment Thread 8 {#comment-8}

> Modeled in IonSchema:

Prashant Brahme: Are you suggesting this as an alternate way (compared to DSL) for defining the features?

George Lucchese: No this is generated by the DSL to describe the schema of the persisted product configuration

This schema is used for input to the deployment orchestration


### Other Comments

> Thread 1

Kim Stewart: Can you clarify? Not sure what this means.

---

> Thread 2

Kim Stewart: We may need some further specification here. For example, do we expect that the underlying systems implementation is re-used?

Or is this something like "I should be able to copy a feature from one type of product to another as a starting point"?

George Lucchese: What I am trying to convey is that a feature is defined once and the service code necessary to compile / understand that feature is defined once and then I can compose new product definitions with that feature

---

> Thread 3

Kim Stewart: What does "play with it" mean?

George Lucchese: Choosing drop downs, providing inputs, validating inputs. Anything short of actually persisting data

---

> Thread 4

Kim Stewart: Can you expand a bit on this?

---

> Thread 5

Kim Stewart: By simultaneously, do you mean at the time of entry of the error?

---

> Thread 6

Kim Stewart: After discussion, this was intended to cover a few different use cases:

1. DA PMT creates a new template for a new product type (e.g. a D+D product)

2. Digital client wants to re-use settings across multiple similar product instances. This should be a requirement for Digital Central Client, not DA PMT.

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | yDRNAfbKFZks |
| Wiki page | Subscriptions/RenewalCallbackOnboarding |
| Wiki page | Subscriptions/Internal/DCM/SubsDOXRenewalCallback/ClientIntegration |
