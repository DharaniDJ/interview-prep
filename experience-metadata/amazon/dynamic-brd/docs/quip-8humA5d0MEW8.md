# [💬](#comment-1)Onboarding Guide for IAP [💬](#comment-2)Bishop flow

| Field | Value |
|---|---|
| Type | Quip document |
| ID | 8humA5d0MEW8 |
| Project | Dynamic BRD (linked) |
| Words | 1203 |
| Depth | 1 |
| Found from | linked from 76YTA2EUSSe4 |

## Outline

- ​
- ​
- Comments
  - Comment Thread 1 {#comment-1}
  - Comment Thread 2 {#comment-2}
  - Other Comments

## Content

Note : Bishop flow is by default on thunderbird flow. Hence all the steps for thunderbird flow will be needed.
​
|​|Feature|Description|Service that needs config change|Config change needed|Reference|External Provider|Owner|Inputs from Tech (DA- DiCE, DOX, EC and Prime MA)|Needed for Marketplace expansion|
|---|---|---|---|---|---|---|---|---|---|
|1|Address validation|For Tax and Invoicing, address is a requirement. Hence during signup and renewals, DA needs to verify if Amazon account for customer has a valid address or not. If address is not found, DA fails the call.  
  
Generic Address for IAP use cases [Quip doc fsGrAKPxjzl0]|KDD (Signup)  
  
SEHS(Renewal)|Signup [Code [package DigitalCommerceISActivities, file configuration/brazil-config/global/DOTPluginConfigrations.cfg L48]]  
  
Renewal [Code [package LAOCommon, file configuration/brazil-config/global/LAOCommon.cfg L175]]|Code Ref [package DigitalOrderingContractsCore, file src/com/amazon/digital/commerce/profiles/plugins/SubscriptionAddressValidationPlugin.java L88]|Apple, Google|Client|Pending product confirmation.   
  
Existing solution : 5days  
  
New solution : TBD based on design linked.|Yes|
|​|Hydration of LifeCycleAuthority entity in product offer|​|​|​|[SIM PVEMPSubs-699]|Apple, Google|Client|​|Yes|
|2|EMP specific SUBEN fields for Grace period|This is not Bishop specific. Whenever EMP susbcription enters gracePeriod, `ExternalBillingCalculation` is added to SUBEN that is used by accounting for book keeping|KDD, SEHS|Depends on the country of residence in subscriptions plan. Address validation config changes work here.|[SIM IAP-3617]|Apple, Google|[DA to pickup]|[Quip doc EeS9EAppUCs]Nilam Bari [Quip doc EeS9EAppUCs] to confirm if ots needed and if its needed per marketplace|Have to check and confirm if change is required for EU5+CA for 2025 mp exp|
|3|Application ID allowlisting|KDD maintains an allowlist fo specific apps to perform signup. Any new app needs to be added here.|KDD|[package DigitalCommerceISActivities, file configuration/brazil-config/global/DOTPluginConfigrations.cfg L11]|​|Apple, Google|Client [DA]|Not needed for FS mp expasion|No|
|4|Payment Setup|For payments to go through a specific routing configuration should be setup per external provider.|Paystation|Routing configuration: [internal link removed: payment-contract-ui-na.integ]  
  
BPAS: [internal link removed: payment-contract-ui-na.integ]|[SIM IAP-3579]  
  
 Wiki : [wiki: DigitalPayments / AppleInAppPurchases / Subscriptions / Subscriptions]|Apple, Google|Client|Prime owns this change. 4days effort in devo.|Yes|
|5|TTL customization|For Bishop flow, since subscription is created before external purchase, TTL feature is provided from DA to allow auto cancelling such subscriptions if external purchase doesn’t go through.|KDD|[package DigitalCommerceISActivities, file configuration/brazil-config/global/DOTPluginConfigrations.cfg L125]|​|Apple, Google|Client|Not needed|No|
|6|Outbound calls allowlisting (Cancel, ChangePlan, SetAutoRenew etc.)|For ApplePartnerBilling some operations are allowed at Amazon and they will be honoured at Apple level. To allow these operations, ES3 manitains an allowlist per client. **This feature is pending dialup for Prime as they have a requirement for locking improvement using reserverequest.**|ES3|[package ExternalSubscriptionsSyncService, file src/com/amazon/external/subscriptions/sync/service/api/helpers/EnabledClientProvidersApiHelper.kt L397]|​|Apple|​|Not needed. This feature is pending dialup.|​|
|7|Signup thunderbird allowlisting|Make sure service provider is **NOT** part of this list. Otherwise signup will not happen via thunderbird flow|SubscriptionIS|[package SubscriptionDocumentToCoralMapper, file src/com/amazon/subscriptionmapper/constant/NonThunderbirdEMPServiceProviders.java L7]|​|Apple, Google|Client|Not needed|No|
|8|EMP.ProviderId refkey addition on order|[SIM DiCEFC-16441] This is short term fix needed for DICE to generate the invoice flow and   
TAR generation.|SEHS|[package LAOCommon, file configuration/brazil-config/global/LAOCommon.cfg L167]  
  
  
[package LAOCommon, file src/com/amazon/lao/common/proxy/DigitalPurchaseProxy.java L750]|​|​|Client [ DA to pickup ]|3days  
  
 Enable for all Prime APB in stead of per marketplace.|Yes. Is it EC or LW ?|
|9|Configuration for enabling reconciliation|Clients needs to add configuration at a GL+MP level to enable reconciliation for each EMP Provider|DiCE (G2S2 config)/ zunwan@|[internal link removed: commerce-console.da]|​|Apple, Google|Client [Suhas confirmed Prime can continue to own it]|2days|Yes|
|10|Relaxing Inbound Return Validations|When the external order has been refunded already, we will relax the validations performed inside DOS during CreateReturn. The implications of this feature are that we'll be more correctly following the leader for inbound returns / subscription cancellations.|DigitalOrderService|[package DigitalOrderService, file src/amazon/DigitalOrder/activity/createReturnActivity.java L226]|​|Apple, Google|​|[Quip doc SWO9EAQgOPo]Yuanming Liu [Quip doc SWO9EAQgOPo] to check if this is needed for DOS|Not required as the weblab is also dialed down|
|11|Prime setup|[Quip doc Ice9EApDJAH]Suhas Shekar [Quip doc Ice9EApDJAH][Quip doc cPF9EAd0p5g]Aniket Shinde [Quip doc cPF9EAd0p5g] to add|Prime|1. Setup subscription plans in Google Play Console/Apple App Store  
  
2. Disable PaymentMethodValidation - [short link removed]|​|​|Client|​|​|
|12|Resusbcribe callback|Not supported for Prime/Bishop yet.|​|TBD|​|​|​|​|​|
|13|EPIC|[Quip doc SAV9EAE3kFJ]Satyam Dhamija [Quip doc SAV9EAE3kFJ] confirmed that no allowlisting is needed on EPIC's end|​|​|​|​|​|[Quip doc Ice9EApDJAH]Suhas Shekar [Quip doc Ice9EApDJAH] to check with EPIC|​|
|14|Digital order email suppression|This is needed to suppress amazon emails based on DOWEN|Everest|[ticket P82522543]|​|​|​|[Quip doc Ice9EApDJAH]Suhas Shekar [Quip doc Ice9EApDJAH] to confirm with everest|​|
|​|YMS|​|​|​|​|​|​|​|​|
|​|MYCD|​|​|​|​|​|​|​|​|

​
## ​
​
## ​
​
​
​


## Comments

### Comment Thread 1 {#comment-1}

> Onboarding

Suhas Shekar: We can add

1. Digital order email suppression: [ticket P82522543]

2. Any changes in YMS

3. Changes in MYCD

Nilam Bari: Added. Will check with those teams on details.

https://quip.com/Ice9EApDJAH anything on Prime plugins?

Suhas Shekar: https://quip.com/cPF9EAd0p5g would be the best person to provide the changes needed in Prime plugins.

### Comment Thread 2 {#comment-2}

> Bishop

Debashis Kayal: Prime's Approval Pending flow


### Other Comments

> Thread 1

Suhas Shekar: We can link this wiki here: [wiki: DigitalPayments / AppleInAppPurchases / Subscriptions / Subscriptions]
👍 1

---

> Thread 2

Suhas Shekar: Not applicable for Prime

---

> Thread 3

Zun Wang: 1. Does the client require TAR and Invoicing?

2. Want to call out that client also needs to have a KDD profile with the EMPOrdersBillingAddressHydrationPlugin to make the linked code config works.

---

> Thread 4

Maneswar Vutukuri: Offline communication with https://quip.com/EeS9EAppUCs

This change will be done by Subs-EC team since config is of IAP. 

Added this in [SIM AskSubsEC-58]

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | fsGrAKPxjzl0 |
| Quip doc | EeS9EAppUCs |
| Quip doc | SWO9EAQgOPo |
| Quip doc | Ice9EApDJAH |
| Quip doc | cPF9EAd0p5g |
| Quip doc | SAV9EAE3kFJ |
| Package | DigitalCommerceISActivities |
| Package | ExternalSubscriptionsSyncService |
| Package | SubscriptionDocumentToCoralMapper |
| Package | LAOCommon |
| Package | DigitalOrderService |
| Package | DigitalOrderingContractsCore |
| Wiki page | DigitalPayments/AppleInAppPurchases/Subscriptions/Subscriptions/ |
| SIM | PVEMPSubs-699 |
| SIM | IAP-3617 |
| SIM | IAP-3579 |
| SIM | DiCEFC-16441 |
| SIM | AskSubsEC-58 |
| Ticket | P82522543 |
