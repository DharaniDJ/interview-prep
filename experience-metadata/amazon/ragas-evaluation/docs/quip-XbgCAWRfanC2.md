# [💬](#comment-1)Digital Subscription Launch Guide

| Field | Value |
|---|---|
| Type | Quip document |
| ID | XbgCAWRfanC2 |
| Project | RAGAS gate |
| Words | 8041 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- 1. Introduction to Launch Acceleration
  - 1.1 Purpose
  - 1.2 Scope
  - 1.3 Benefits
- 2. Pre-requisites for Launch
  - 2.1 General Ledger \(GL\) Creation
  - 2.2 Payment Preference Name Onboarding
  - 2.3 Other Pre-requisites
- 3. Standard vs. Non-Standard Launches
  - 3.1 Defining Standard and Non-Standard Launches
  - 3.2 Standard Seller of Records \(SORs\)
  - 3.3 Business Type Limitations
  - 3.4 Standard Features and Benefits
- 4. Launch Process Overview
- 5. Launch Requirements
  - 5.1 Launch Creation
  - 5.2 Subscription Details
  - 5.3 Tax Information
  - 5.4 Product Configuration
  - 5.5 Additional Requirements
- 6. Tax & Compliance Process
  - 6.1 Seller of Record \(SOR\) Approval
  - 6.2 Tax Planning Process
  - 6.3 Standard vs. Non-Standard TRD
  - 6.4 Tax Onboarding
- 7. Accounting Requirements
  - 7.1 ARD and JEM File Generation
  - 7.2 Accounting Approval Process
  - 7.3 System Dependencies
  - 7.4 Financial Record Keeping \(FRK\) Onboarding
- 8. Commerce Onboarding
  - 8.1 Digital Systems Overview
  - 8.2 Devo and Prod Environment Process
- 9. Customer Experience \(CX\) Onboarding
  - 9.1 YMS \(Your Memberships and Subscriptions\)
  - 9.2 YO \(Your Orders\) Onboarding
  - 9.3 Monera Onboarding
  - 9.4 Email Configuration
  - 9.5 Legal Sign-off
- 10. Payments Onboarding
  - 10.1 ARID \(Accounting Routing Identifier\) Request
  - 10.2 Processing Division Requests
  - 10.3 Business Profile Creation
  - 10.4 Payment Account Configuration
  - 10.5 Routing Configuration
  - 10.6 Additional Steps
- 11. User Acceptance Testing \(UAT\)
  - 11.1 Accounting UAT Process
  - 11.2 Tax, Payments, and CX UAT
  - 11.3 UAT Timelines
- 12. In-App Purchase \(IAP\) Subscriptions
  - 12.1 IAP Overview
  - 12.2 Launch Workflow Scope
  - 12.3 Country vs. Marketplace
  - 12.4 Feature Selection
  - 12.5 Technical Integrations
  - 12.6 IAP Specific Notes
- 13. Additional Considerations
  - 13.1 AC3 \(Customer Service Support\) Onboarding
  - 13.2 Timeline for Standard Launches
  - 13.3 Non-Standard Launch Considerations
- 14. Merchant Creation
- Appendix
  - Appendix 1. References
- Comments
  - Comment Thread 1 {#comment-1}

## Content

## 1. Introduction to Launch Acceleration
The Launch Acceleration (LA) application aims to simplify the complex and time-consuming launch processes for Digital Acceleration (DA) clients.
​
Launch Acceleration team's **North Star vision** is to deliver a world-class experience that enables digital client product managers to launch digital products - such as A la Carte (ALC), Subscriptions, Bundles - to any channel (e.g., Amazon website, in-app purchase) and anywhere in the world (e.g., US, EU6), in under one week, without requiring SDE effort from clients or Digital Acceleration (DA). But currently, the SLA is to launch digital products **within 15 weeks**.
### 1.1 Purpose
This guide provides a comprehensive overview of how to launch digital subscriptions through the Launch Acceleration application within the Digital Central platform. It covers the entire launch process, including prerequisites, system onboarding, and testing procedures.
### 1.2 Scope
This guide encompasses digital subscription launches for:
* Web Subscriptions (1P): Digital subscriptions sold on Amazon.com [internal link removed: site]
* In-App Purchase (IAP) Subscriptions: Digital subscriptions sold through mobile applications on Apple (iOS) and Google (Android) platforms
These items are not in scope but are also offered by Launch Acceleration
* A la carte (ALC) products
* Bundles
### 1.3 Benefits
* **Streamlined Onboarding**: Covers compliance, system onboarding, and testing processes, allowing clients to focus on unique business aspects
* **Automated Launch Metrics**: Measures achievement of the 15 week SLA, reducing manual measurement and reporting costs
* **Task Orchestration**: Orchestrates and measures time for each task, evaluates individual task SLAs, and provides real-time visibility into launch progress
* **Centralized Platform**: Serves as a centralized location for clients to manage their entire business onboarding journey
## 2. Pre-requisites for Launch
Before starting the subscription launch process in Digital Central, ensure the following pre-requisites are in place.
### 2.1 General Ledger \(GL\) Creation
**Important**: GL creation is not handled by Digital Acceleration (DA) or Digital Central. This process must be completed with finance partners. This is not included in the standard onboarding timeline.
* **GLPL** (General Ledger Product Line): An element of the seven-segment accounting string with financial implications for recording financial activity
* **GLPG** (General Ledger Product Group): A grouping that distinguishes products and maps to GLPL; more technical and used for systems
* **GLPG Text**: Usually prefixed with `‘gl\_’`. Example: `gl\_digital\_music`
A General Ledger Product Group (GLPG [wiki: GLProductGroup]) is a distinct product grouping distinguishing products like Echo devices, from watches or video games. A GL product line (or simply product line) is a four character code used to track revenue and cost of sales by product or service type in the 7-segment accounting strings. A product line is a group of products that are managed together. New product lines are created only if they will be reviewed at the SVP level. A GLPG, at time of setup, must also be mapped to a General Ledger Product Line (GLPL). GLPL mapping is required for ASIN activity to be translated into financial activity recorded in our general ledger. GLPG setup may take up to 3 months (requires creation and setup in multiple systems) and so if you believe your business requires a new GLPG, you should begin the process early. Additionally, re-using a GLPG may have complications and teams should ensure that the product or service type is not changing (for example, tax calculation may be different for digital vs physical and so reusing the Fire Phone GLPG for a new subscription service may not be appropriate).
​
**Note**: You can start your launch in Digital Central without having a GLPL by providing the feature configurations and requirements. You can indicate within Digital Central that you need to create a new GLPL/GLPG for your subscription, but many dependencies in the DA onboarding process require these values.
### 2.2 Payment Preference Name Onboarding
A Payment Preference Name identifies a pre-set default payment method configuration for customers to use in future payment operations like charges, refunds, or disbursements. For businesses embarking on their initial launch into the digital marketplace - e.g., if Amazon acquired Wondery and Wondery wants to sell subscriptions on Amazon - it's essential to establish their payment preference name and type. Here are some important points to note:
* Payment Preference Name onboarding is completed through a separate onboarding process via PayStation.
* It takes 2-3 months to complete
* It can be started in parallel with other processes. As this is a lengthy process, clients need not wait for the completion of their business requirement document (BRD) to initiate the creation of their business name, payment preference name, and type.
* Many DA system onboarding steps depend on the payment preference name and type.
### 2.3 Other Pre-requisites
* For businesses launching for the first time, you might need to onboard to Voltron and DPW (outside of DA scope)
* Accounting FBI intake (if not a standard launch)
## 3. Standard vs. Non-Standard Launches
### 3.1 Defining Standard and Non-Standard Launches
Launch Acceleration (LA) provides a guided experience through Digital Central (DC) for **ALL subscription launches, **categorized as either Standard or Non-Standard:
​
**Standard Launches** follow a guided, expedited process through LA where they meet all of these criteria:
* Target a Standard Marketplace: Where all client tasks, tax/legal/compliance requirements are known, and tax has provided a TRD template.  
LA currently supports the following standard marketplaces:
 * US
 * Australia (serves both Australia and New Zealand)
 * EU9 (includes Germany, France, Italy, Spain, Netherlands, UK, Belgium, Poland, and Sweden)
 * Japan
 * Canada
 * Mexico
Any marketplace not listed above is a non-standard marketplace, and a launch targeting it is a non-standard launch. Examples of non-standard marketplaces include India, Brazil, Ireland, etc.
* Use an Approved Seller of Record (SOR): With pre-approved tax forms and bank letters for payment and tax onboarding
* Implement Standard DA Features: Features requiring minimal effort (<2 weeks) with pre-defined accounting, tax requirements, and test plans. **Note**: The current definition of 'Standard' features is from DC's perspective. We are collaborating with other DA teams to establish a unified, organization-wide definition of standard features across domains.
* Utilize Standard Payment Methods: Approved payment methods for each marketplace (credit/debit cards and bank transfer)
The key benefit is that **standard launches guarantee a timeline of 15 weeks** from requirements submission to launch (assuming prerequisites are completed). For these launches, while not all processes may be automated, we have well-defined implementation paths and can guarantee SLAs. Our automation efforts prioritize these standard launch processes.
​
**Non-Standard Launches** deviate from standard elements in one or more ways. While standard elements in these launches follow established processes with known SLAs, non-standard elements require additional handling and may include:
* Using a Non-Standard Marketplace
* Opting for a Non-Standard Seller of Record
* Requiring workflows we currently don't support (Note: Bishop signup flows for IAP are planned for support by end of 2025)
* Adopting known Non-Standard DA Features
* Using Non-Standard Payment Methods
* Requesting net new features or significant modifications to existing systems
Non-standard launches may require extensive evaluation and handling. A mandatory SIM is required for tax, accounting setup as well as UAT, along with manual configurations and approvals for DA systems. For any net new feature requests, an initial assessment is necessary to understand tech feasibility and impact. Depending on complexity, significant client SDE effort may be required. As a result, a** timeline of 15 weeks can not be guaranteed**.
### 3.2 Standard Seller of Records \(SORs\)
SOR is the legal entity that is legally responsible for selling goods and services as well as the associated tax when applicable. For a new digital business launch (i.e. new jurisdiction expansion or a new offering), Seller of Record (SOR) needs to be determined by the business teams with guidance from Tax Planning team [wiki: Device_subscriptions_and_bundles / Subs_Onboarding_Guide / pre_onboarding]. SOR is chosen in context of the business operations, offering and country of launch. There are existing SORs that you may be able to leverage for your launch or create a new one which is determined by the Tax Planning team which also consults with legal.
Product Lines would need to either (1) use a different SOR than other digital businesses or (2) get a new SOR created as the first PL to launch for the marketplace. The reasoning being that for (1) a law change or business offering that does not align with any existing SORs and a different SOR than what has been used historically needs to be used (e.g. AU/NZ for Blink due to Anti-Avoidance laws in AU). For (2) there are instances where digital has not launched and a SOR needs to be chosen (inter-company arrangements) or a new SOR needs to be formed (New Entity Creation) to comply with tax or regulatory laws that another SOR should not be subjected to (e.g. in some jurisdictions there are new laws on digital services and the revenue being subject to income tax and also a local statutory financial statement filing obligation which should not be taken lightly given audit exposures for other businesses. However, if you are required to create a new SOR for your launch follow the steps in the section below. Creating a new SOR is not part of the standard launch.
​
#### 3.2.1 Standard SORs by marketplace
###### **Standard marketplaces, seller of record and payment method types for standalone/1P Subs:**
||A|B|C|D|E|
|---|---|---|---|---|---|
|1|Marketplace|Seller of Record|Company Code|****Payment Method Types****|****Currency****|
|2|US|Amazon.com Services LLC.|2D|Visa, Mastercard, Discover, Amex, Diners|USD|
|3|UK|Amazon Media EU SARL|4Y|Visa, Mastercard, Amex, Int’l Maestro|GBP|
|4|UK|Amazon Digital UK Limited|4Y|Visa, Mastercard, Amex, Int’l Maestro|GBP|
|5|CA|Amazon.com.ca, ULC|75|Visa, Mastercard, Amex, Discover|CAD|
|6|DE|Amazon Media EU SARL (DE)|5D|Visa, Mastercard, Amex, Direct Debit (HSBC)|EUR|
|7|FR|Amazon Media EU SARL (FR)|5F|Visa, Mastercard, Amex, Bancaire, Direct Debit (HSBC)|EUR|
|8|IT|Amazon Media EU SARL (IT)|5W|Visa, Mastercard, Amex, Int’l Maestro, Direct Debit (HSBC)|EUR|
|9|ES|Amazon Media EU SARL (ES)|5S|Visa, Mastercard, Amex, Int’l Maestro, Direct Debit (HSBC)|EUR|
|10|BE|Amazon Media EU Sarl*|3L*|Visa, Mastercard, Amex, Bancontact (DD) (the renewal for DD is via Stripe)|EUR|
|11|NL|Amazon Media EU Sarl (NL)|LF|Visa, Mastercard, Amex, iDEAL (DD) (the renewal for DD is via Stripe)|EUR|
|12|SE|Amazon Media EU Sarl (SE)|B388|Visa, Mastercard, Amex|SEK|
|13|PL|Amazon Media EU Sarl (PL)|B387|Visa, Mastercard, Amex|PLN|
|14|JP|Amazon Services International Japan|6B|Visa, Mastercard, Amex, JCB, Diners, CUP, MCB|JPY|
|15|MX|Servicios Comerciales Amazon Mexico S. de R.L. de C.V|MS|Visa, Mastercard, Amex, Carnet|MXN|
|16|AU/NZ|Amazon Commercial Services Pty Ltd|HA|Visa, Mastercard, Amex|AUD|

###### **Standard marketplaces, seller of record and payment method types for IAP \(In-App Purchase\) Subs:**
||A|B|C|
|---|---|---|---|
|1|Marketplace|Seller of Record|Company Code|
|2|US|Amazon.com Services LLC.|2D|
|3|UK|Amazon Media EU SARL|4Y|
|4|UK|Amazon Digital UK Limited|4Y|
|5|FR|Amazon Media EU SARL (FR)|5F|
|6|IT|Amazon Media EU SARL (IT)|5W|
|7|ES|Amazon Media EU SARL (ES)|5S|

**Note**: You cannot use an SOR based on your preference; it's a tax decision. If you've previously launched a digital product in a marketplace, you can use the same SOR. Otherwise, the tax team determines the appropriate SOR.
​
Digital Central's Launch Acceleration has its own repository of marketplace to standard SOR mappings. It populates these options as part of the business setup in the BRD creation step.
### 3.3 Business Type Limitations
Currently, DC Launch Acceleration only supports:
* Business-to-Customer (B2C) business type
* Does NOT support B2B business launches
* Does NOT support third-party sellers
### 3.4 Standard Features and Benefits
Standard features include specific configurations for:
* Subscription management (e.g., cancel and refund options)
* Billing details
* Pricing and promotions
* Payment methods (primarily credit cards and bank accounts)
Digital Central includes a list of standard versus non-standard features. When selecting non-standard features, the onboarding falls into a non-standard category, and Digital Central will highlight the implications of those changes.
#### **3.4.1. Standard Features for IAP Apple Subs:**
|Sr No.|Feature Name|Feature Description|
|---|---|---|
|1|Amazon CS Cancel|Customers can cancel through Amazon Customer Service with options for prorated refund or full refund, both with immediate cancellation|
|2|App-led Cancel|Customers can cancel from within the app with options for: no refund (ends at billing cycle), prorated refund (immediate cancellation), or full refund (immediate cancellation)|
|3|Signup|The subscription is renewed based on a trigger from 3P Storefront (Apple/Google)|
|4|Auto Renew|Subscription should automatically renew at the end of the billing period.|
|5|Family Plan|Customers can share the subscription benefits with-in their family plan|
|6|Free Trial|The subscription offers free trial periods of 3 days, 7 days, 14 days, 30 days, or custom period|
|7|Grace Period|Business allows customers with payment failure to continue benefits for various durations: 3 days, 16 days, or 28 days|
|8|Pause & Resume|Customers can pause and resume their subscription from within the app or 3P storefront settings|
|9|Plan Length|The subscription offers both monthly and yearly renewal options|
|10|Promotional Pricing|Business will offer promotional offers (discounted price for specified period) through 3P storefront's console|
|11|Resubscribe|Customers can re-subscribe to a cancelled subscription through Apple Settings|
|12|Upgrade & Downgrade|Customers can upgrade (with prorated refund) or downgrade (effective at renewal) their subscription plans|
|13|3P-led Cancel|Customers can cancel through 3P storefront with options for: no refund (ends at billing cycle) or full refund (immediate cancellation)|
|14|Discovery through YMS|Subscription will be discoverable on YMS page by default|
|15|Email Suppression|Google sends emails to customers for signup and other actions through the lifecycle. Do you want to suppress emails sent by Amazon to avoid duplication of notices for your customers? Configuration of which emails that need to be suppressed will be done later as part of system onboarding.|
|16|Cross Sell|Business will offer subscription sale through different apps (such as Amazon mshop)|

#### **3.4.2. Non-Standard Features for IAP Apple Subs:**
|Sr No.|Feature Name|Feature Description|
|---|---|---|
|1|Coupon|Business will offer coupon-based discounts that will reduce the price by specified amount|
|2|Price Change|Business will be able to change price of an existing subscription at any time. This price change will take effect at time of renewal|
|3|Promotional Credit|As a business, I want to enable amazon credit-based sale where purchase is completely or partially made using amazon credits|

#### **3.4.3. Standard Features for IAP Google Subs:**
|Sr No.|Feature Name|Feature Description|
|---|---|---|
|1|Alternative Billing|Business will allow customers to purchase the subscription using Amazon Wallet on the app|
|2|Amazon CS Cancel (Full Refund)|Customers can cancel the subscription at anytime by contacting Amazon Customer Service. If cancelled, the subscription will be revoked immediately and a full refund will be issued to the customer|
|3|Amazon CS Cancel (Prorated Refund)|Customers can cancel the subscription at anytime by contacting Amazon Customer Service. If cancelled, the subscription will be revoked immediately and a prorated refund will be issued to the customer|
|4|App-led Cancel|Customers can cancel the subscription from within the app with options for: no refund (ends at billing cycle), prorated refund (immediate cancellation), or full refund (immediate cancellation)|
|5|Signup|The subscription is renewed based on a trigger from 3P Storefront (Apple/Google)|
|6|Auto Renew|Subscription should automatically renew at the end of the billing period.|
|7|Free Trial|The subscription offers free trial periods of 3 days, 7 days, 14 days, 30 days, or custom period|
|8|Grace Period|Business allows customers with payment failure to continue benefits for various durations: 1 day, 7 days, 14 days, or 21 days|
|9|Large Catalog Sync|Business will setup a catalog sync between 3P storefront (Google) and Amazon retail catalog|
|10|Multi-Platform Exception|As a business, I want to implement MPE eligibility check, so that I do not owe any commission to 3P storefront for an eligible sale made on the app through Amazon wallet|
|11|Pause & Resume|Customers can pause and resume their subscription from within the app or 3P storefront settings|
|12|Plan Length|The subscription offers both monthly and yearly renewal options|
|13|Promotional Pricing|Business will offer promotional offers (discounted price for specified period) through 3P storefront's console|
|14|Resubscribe|Customers can re-subscribe to a cancelled subscription through Google Settings|
|15|Upgrade & Downgrade|Customers can upgrade (with full refund) or downgrade (effective at renewal) their subscription plans|
|16|3P-led Cancel|Customers can cancel through 3P storefront with options for: no refund (ends at billing cycle) or full refund (immediate cancellation)|
|17|Discovery through YMS|Subscription will be discoverable on YMS page by default|
|18|Email Suppression|Google sends emails to customers for signup and other actions through the lifecycle. Do you want to suppress emails sent by Amazon to avoid duplication of notices for your customers? Configuration of which emails that need to be suppressed will be done later as part of system onboarding.|

#### **3.4.4. Non-Standard Features for IAP Google Subs:**
|Sr No.|Feature Name|Feature Description|
|---|---|---|
|1|Coupon|Business will offer coupon-based discounts that will reduce the price by specified amount|
|2|Price Change|Business will be able to change price of an existing subscription at any time. This price change will take effect at time of renewal|
|3|Promotional Credit|As a business, I want to enable amazon credit-based sale where purchase is completely or partially made using amazon credits|

#### **3.4.5. Standard Features for 1P Amazon Subs:**
|Sr No.|Feature Name|Feature Description|
|---|---|---|
|1|Signup|Subscription can be configured to either auto-renew or not auto-renew at the end of billing period|
|2|Cancel and Refund options|Multiple cancellation options available: End of billing period cancellation, Immediate cancellation with full refund, Immediate cancellation with prorated refund (monthly/yearly), Automatic cancellation upon chargeback. All refunds go back to original payment instrument|
|3|Cancel subscription on chargeback|Cancel customer's subscription immediately if they requested a chargeback on a card transaction.|
|4|Cancel & Refund option|Ability to offer customers a prorated or full refund even if customer did not cancel the subscription.|
|5|Resubscribe|Offer customers the ability to re-subscribe to a cancelled subscription with 1-click through YMS page.|
|6|Auto Renew|Subscription should automatically renew at the end of the billing period.|
|7|Free Trial|Offer customers a free trial period for this subscription. During the trial period, customers can cancel the subscription at anytime without penaltyMultiple free trial durations available: 7 days, 14 days, 30 days, Custom period|
|8|Grace Period|Offer subscription benefits for X days in case of payment failures to give customers time to fix payment issues without interruption. After this grace period, subscription is automatically revoked if payment is not fixed.Multiple grace period durations for payment failures: 7 days, 14 days, 29 days, Custom period|
|9|Fulfillment|Optimistic fulfillment options: Immediate access before charge success, Activation after customer activity with initial paused state|
|10|Soft Decline Retries|In case customer payment gets declined, how many times do you want to retry charging the customer? How many days you would like to wait between each retry?|
|11|Wallet Cycling|Offer wallet cycling in case of a decline on default payment method. The system will automatically use the next available payment method in customer's a.xxx account and try charging that card. This process will continue until a card in the customer's wallet is able to be charged.|
|12|Checkout and Thank You Page|Complete checkout experience including: Recurring price display, Terms & Conditions, Payment selector, Post-purchase thank you page with activation instructions|
|13|Detail Page|Comprehensive detail page functionality including: Template with product information, Desktop, Mobile Web, and mShop access, Questions & Answers section, Ratings and reviews, Secondary navigation, Mobile purchase capability|
|14|Subscription in Amazon Sales Rank|Product discoverable through Amazon lists including best sellers, hot new releases, etc.|
|15|Geo Gating|Restrict purchase of this subscription to customers of the selected country/countries of launch.Multiple geographic restriction options: By billing address, By country of residence, By device location, Access restriction based on location|
|16|Multiple Purchase|Flexibility in purchase quantity: Multiple subscriptions per plan, Multiple subscriptions per provider|
|17|Price Promotion|Strike-through pricing with price override capability|
|18|Your Membership and Subscription|Complete management through YMS page including: Subscription state viewing, Payment method changes, Cancellation options, Resubscribe capability|
|19|Term of Use|B2C digital subscriptions with content limited to subscription period|

#### **3.4.6. Non-Standard Features for 1P Amazon Subs:**
|Sr No.|Feature Name|Feature Description|
|---|---|---|
|1|Upgrade & Downgrade|Offer customers the ability to upgrade their subscription plan. The current plan is cancelled immediately and a new plan is started. A full or partial refund (prorated refund) is provided for the current plan.|
|2|Cancel with a full refund|cancel subscription with a full refund, revoke subs benefits immediately|
|3|Pause & Resume|Offer customers the ability to pause and resume their subscription.|
|4|Family Plan|Offer ability to share benefits of this subscription between a family plan (specified number of users).|
|5|Multi-currency Support|Customers can pay in a different currency other than the functional currency of the Seller of Record in this marketplace? e.g. a foreign currency|
|6|Use Amazon Credit or Gift Card|Do you want to offer the ability for customers to purchase the subscription using an amazon gift card/credit?|
|7|Promo Code|Offer the ability for customers to redeem/apply a promo code to get a discount on subscription.|
|8|Prime Pricing|Offer special discounted price to Amazon Prime members.|
|9|Additional PromotionsPromotional Credit|Offer the ability to pay for the subscription partially or completely using Amazon credits.|
|10|Pessimistic Fulfillment|Pessimistic fulfillment with access granted only after successful charge|

## 4. Launch Process Overview
The launch process follows these general steps:
​
* **Launch Initiation**: Create a new launch in Digital Central with basic business information
* **Requirements Collection**: Complete the launch requirements form with subscription details
* **BRD Review and Approval**: Share the Business Requirements Document (BRD) with stakeholders for review
* **Tax and Accounting Requirements**: Generate Tax Requirement Documents (TRD), Accounting Requirement Documents (ARD), and related files
* **System Onboarding**: Complete onboarding to various DA systems, tax systems, accounting systems, etc.
* **User Acceptance Testing \(UAT\)**: Validate all functionality through testing
* **Launch**: Deploy to production and go live
## 5. Launch Requirements
### 5.1 Launch Creation
When starting a launch in Digital Central, you'll need to provide:
​
* Business information
* Country of launch
* Target marketplace(s)
* Launch date (must be in the future)
* Team email for notifications
### 5.2 Subscription Details
* **Subscription Benefits**: Describe the subscription benefits provided to customers. This information is shared with tax and accounting teams to determine SOR and GL usage.
* **General Ledger Information**: Provide GLPL and GLPG details
* **Business Type**: Configure as B2C
* **Seller Record**: Indicate whether you've previously launched in the Amazon marketplace. If yes, you can select which SOR you want to use, and Digital Central will mark whether this is standard or non-standard.
### 5.3 Tax Information
* **Business Agreements**: Provide information about any business agreements with other entities that might impact tax requirements and how tax calculation works
* **Product Tax Classification**: Answer questions about product type, consumption model, and customer rights to help determine the correct tax classification
* Digital Central automatically generates a recommendation for the tax planning team based on your answers
### 5.4 Product Configuration
* **Product Plans**: Enter information about different plans you intend to create (monthly plans, tiers, terms, etc.)
* **Detail Page Template**: For web subscriptions, decide whether to use DA's detail page template
* **Feature Selection**: Select standard and/or non-standard features from the available options
### 5.5 Additional Requirements
If you need features that aren't available through the Digital Central UI, you can add them in the "Additional Features" section of the launch requirements. This is where clients should add any requirements they couldn't find elsewhere in the form.
​
## 6. Tax & Compliance Process
### 6.1 Seller of Record \(SOR\) Approval
After submitting requirements, Digital Central automatically sends an approval request to the tax planning team for the SOR selection. Many subsequent actions across tax and accounting depend on this approval.
### 6.2 Tax Planning Process
* Tax planning team needs an intake request to allocate resources for TRD creation
* Digital Central sends an automated request for approving the product tax classification
* Once SOR and product classification are approved, tax planning creates the Tax Requirements Document (TRD)
### 6.3 Standard vs. Non-Standard TRD
* For standard features, the TRD creation process takes less than 2 weeks because the standard requirement TRD has been templatized
* For non-standard features or additional requirements, the tax team reviews these for tax implications and updates the TRD accordingly
* Non-standard features may require additional onboarding not tracked in Digital Central
### 6.4 Tax Onboarding
After TRD creation:
* A request is sent to the tax engine team, which may create a Tax Engine Business Specification (TEBS) document
* The tax team completes deployment to Tacoma (tax calculation engine) through AIM intake
* For specific marketplaces like Mexico, India, and Brazil, additional tax invoicing system onboarding is required via a separate SIM intake
**Note**: For IAP (In-App Purchase) subscriptions, in many marketplaces, Apple and Google handle tax calculations. In these marketplaces, a full TRD and tax onboarding to Amazon systems may not be required, but tax approval is still obtained for every launch. In some cases, the tax team provides testing scenarios for pre-launch validation.
## 7. Accounting Requirements
### 7.1 ARD and JEM File Generation
Once the SOR is approved:
* Digital Central automates the Accounting Requirement Document (ARD) generation using ReGen (a tool within DA)
* Business requirements (features and configurations, also called business use cases) are converted to accounting requirements and a JEM (Journal Entry Mappings) file
* A JEM file is an Excel file from accounting and/or finance teams that:
* Ensures entries in the General Ledger (GL) are written correctly
* Serves as the foundation for Amazon's accounting automation
* Contains accounting use cases and business requirements
* A draft ARD is automatically created and sent to the accounting FBI point of contact
### 7.2 Accounting Approval Process
* The accounting FBI POC reviews and approves the ARD and JEM files
* For standard launches, this process takes less than 2 weeks
* For non-standard features or additional requirements, accounting FBI may need more time and cannot guarantee the two-week SLA
* If it's not a standard launch, accounting will require an intake to their own accounting process
### 7.3 System Dependencies
* DA commerce systems depend on the approved TRD to begin implementation
* DA FRK systems depend on the approved ARD and JEM files to proceed
* You'll see an indication in the task list that shows if the accounting/TRD is uploaded and approved
### 7.4 Financial Record Keeping \(FRK\) Onboarding
Two paths exist for FRK onboarding:
​
#### 7.4.1 ARK \(Accelerated Record Keeping\)
* ARK is a next-generation multi-tenant system built by Digital Acceleration for automating Financial Record Keeping for Amazon Digital businesses
* New businesses and businesses already migrated from Axon to ARK are onboarded automatically through Digital Central without manual SDE effort
* Consumes data from Amazon Digital's business systems of record (DOWEN, SUBEN, Caspian)
* Transforms this data into accounting entries in Amazon's Financial Systems
* Abstracts onboarding to downstream systems like Flash and PSAA for payment accounting
* Provides reconciliation dashboards (R4A) for tracking stock transactions
* Scales independently for each Business System of Record (BSOR)
* Offers robust failure tracking and redriving capabilities
* Supports data volumes comparable to current FRK systems (hundreds of millions of transactions per day)
#### 7.4.2 Axon
* Legacy orchestrator of digital accounting that combines business events and self-service tenant rules
* Businesses not yet migrated from Axon must complete onboarding manually
* A SIM intake is created, but clients own the configuration process
* Uses FLASH platform for mapping business events to financial journal entry mappings (JEMs)
* Requires more technical expertise and management from the client side
**Note**: All clients will be migrated to ARK by the end of 2026 or early 2027 as part of Amazon's financial systems modernization efforts. The migration will significantly reduce the technical overhead for client teams by shifting implementation ownership from business tech teams to Digital Acceleration.
​
## 8. Commerce Onboarding
### 8.1 Digital Systems Overview
#### 8.1.1 DSAR \(Digital Subject Access Request\)
* Used for privacy regulation compliance
* Enables Amazon to respond to customer requests for their personal data as required by global privacy laws
* When a customer requests personal information, the system processes the request and finds customer data in databases
* For each service provider onboarding, the Privacy team needs to be aware of the Service provider ID for DSAR purposes
* Stores service provider ID in DA data store
#### 8.1.2 GeoCheck
* Applies geographic restrictions to marketplaces
* Based on billing address or customer preference or preferred marketplace
* Allows purchase of products in specific countries or marketplaces
* Configurations stored against business GL per marketplace
#### 8.1.3 DOX \(Digital Ordering eXperience\)
* The Digital Ordering eXperience (DOX) team empowers digital product lines like Kindle Bookstore, Appstore, Prime, Alexa, Audible, Amazon Video, and Amazon Music to enable customers to purchase Digital Content and Subscription services
* Owns the tier-1 Digital Order Service (DOS), which is where digital product lines place orders for digital content
* Manages Chargeback and GeoCheck features:
* Chargeback: Handles refunds when a customer requests a chargeback with their bank
* GeoCheck: Works with digital order geo service to enforce geographic restrictions
* Represents the interface and persistence layer of digital ordering
* Primary storage of digital orders is in Sable, with data feeds to Redshift and DW
#### 8.1.4 Subscriptions System
* Applies configurations from subscription tech inputs
* Creates service provider ID (20-character string) with associated configurations
* Service provider ID typically represents different features set up for the subscription
#### 8.1.5 DICE \(Digital Contract Execution\)
* Core system processing all digital orders and subscriptions at Amazon
* Similar to customer order workflows but for digital purchases
* Handles transaction processing and workflow management
* Key responsibilities include transaction processing and workflow management
* Integrates with DOE and subscription systems
* Ensures digital purchases and subscriptions are properly handled from order placement to fulfillment
#### 8.1.6 Subscription Update Messages
* Optional system for subscription lifecycle event notifications
* Notifies businesses of events like renewals, cancellations, resumptions, or pauses
* Enables businesses to take actions like sending emails based on these events
* Businesses need to provide their AWS accounts to get permissions to listen to SMS notifications
#### 8.1.7 DPP \(Digital Publishing Platform\)
* Prerequisite onboarding for setting up ASINs and products
* Creates namespace for use in DPMC console
* Part of the catalog domain
* Each onboarding requires namespace setup with SOR, merchant, and marketplace information
#### 8.1.8 ASIN creation
ASIN [wiki: ASIN] stands for Amazon Standard Identification Number. ASIN has a hierarchical structure where a product ASIN refers to tier ASINs which in turn refers to term ASINs. Click [wiki: SWA / development / Prototype / Asinization] to understand the digital ASIN model. ASIN creation is via the self service DPMC [internal link removed: digital-products.corp] tool.
* One-stop Self-service UI for all CMS features and its related e-commerce aspects
* Used to create ASINs, products, plans, and offers for subscriptions
* Manages subscriptions and creates new bundles
* Builds on the namespace created in DPP
* After DPP onboarding, businesses are guided to the DPMC console
### 8.2 Devo and Prod Environment Process
Commerce onboarding is broken into Devo (development) and Prod onboarding phases:
​
* Devo systems are configured first
* Businesses test in Devo by creating test transactions using DA QA self-service tooling
* Test scenarios include subscription creation, cancellation, happy path cases, and chargeback cases if selected
* Once test transactions are verified as completely fulfilled within DigiCon, a step called "commerce validation" is marked as completed
* After validation in Devo, Prod onboarding is triggered
* Configurations are applied to Prod data stores for each system
## 9. Customer Experience \(CX\) Onboarding
### 9.1 YMS \(Your Memberships and Subscriptions\)
* Required onboarding for all subscriptions
* Customer-facing page on Amazon retail website and Amazon shop
* Displays subscription widgets for customer-owned subscriptions
* Configurable elements include:
* Title and logo
* ASIN retrieval (which service to retrieve ASINs from)
* Redirect URLs to other CX experiences (like detailed page or cancellation)
* Various strings displayed on the widget (top of mind, title)
* For IAP subscriptions, YMS will show the subscription but link to iOS/Android settings for management
* Technical inputs form is used to capture configurations that are deployed to the YMS system
### 9.2 YO \(Your Orders\) Onboarding
* Required onboarding for all subscriptions
* YO is a post-purchase order management experience that allows customers to view, track, edit, and manage their orders
* Enables customers to view digital orders on their orders page
* Displays both a la carte and subscription orders
### 9.3 Monera Onboarding
* Optional onboarding for detail page and checkout experiences if clients choose Monera as the CX platform
* Monera offers out of the box standard subscription pages and checkout experience that allows clients to just schedule their marketing content on the page
* You could select to use DA’s subscription page template and configure it through the DC launch workflow.
* Monera is a react web framework that is fully integrated with Amazon retail website (OPF, Anvil Certified, AAA) that allows businesses to create web pages on Amazon.com [internal link removed: site] (Web, mWeb, mShop). Monera enables clients to use its core components and pre-defined templates to get a detail page up and running in less than 1 week, and customize the page freely to the business needs by either building native components in Monera or utilizing any of the Amazon retail solutions such as Content Symphony, Cards, Dram, etc.
### 9.4 Email Configuration
* Configure email templates for service providers and plans through the Subs tool
* For each service provider ID, configure which email types to support
* For IAP subscriptions, email separation can be configured to suppress Amazon emails and rely only on Apple/Google emails
* This prevents customers from receiving duplicate emails from both Amazon and Apple/Google
### 9.5 Legal Sign-off
Once CX elements (YMS, detail page, emails) are configured:
* Legal team must review all customer-facing content
* Ensures compliance with subscription terms and conditions
## 10. Payments Onboarding
### 10.1 ARID \(Accounting Routing Identifier\) Request
* First step in payments onboarding
* Request sent to payments business team
* Team manually creates ID and returns it to clients
* Clients enter this ID in Digital Central to continue onboarding
### 10.2 Processing Division Requests
* Based on payment methods and processors selected during requirements phase
* Standard payment methods include credit cards, debit cards, and bank accounts
* Processors differ by marketplace
* Required information includes:
* Expected UAT start date
* Average transaction amount
* Transaction quantity
* Projected refund
* Credit card holder description (how payment appears on customer statements, e.g., "Amazon Music Subscription")
* Bank letter and tax letter (templates provided through the launch workflow)
* Digital Central provides recommended values for some fields
### 10.3 Business Profile Creation
* Uses PD values from processing division
* Created through specific UI based on region
* Digital Central provides recommended values and instructions
* Also called BPASS
* Detailed SOP guides navigation to the right payment contract UI based on region
### 10.4 Payment Account Configuration
* Created in the same UI as business profile
* Based on region and stage
* Configured for each processor using recommended values
* Copy and paste respective values from Launch Acceleration workflow recommendations
### 10.5 Routing Configuration
* Created in same UI based on region and stage
* Digital Central provides recommended values with descriptions
### 10.6 Additional Steps
* Add permissions to edit DAS resources to your bindle (allows team members to edit PayStation routing configuration and business profile permissions)
* Create XTC onboarding request through XTC Central (using PD value and business profile information)
* Complete FROST intake (details provided in workflow)
* UPX onboarding may be required for new businesses
**Note**: Payment onboarding is currently manual but will be simplified in 2026 to reduce client effort.
​
## 11. User Acceptance Testing \(UAT\)
UAT begins after all system onboardings (DA, payments, tax) and Financial Record Keeping (FRK) onboarding are completed. UAT is a critical phase where clients verify that all technical configurations work as expected before moving to production.
​
### 11.1 Accounting UAT Process
#### 11.1.1 Test Plan Creation
* Automatically generated after ARD and JEM (Journal Entry Mappings) files are approved by accounting FBI
* Based on selected business requirements and use cases specified during launch setup
* Includes automated tests for standard use cases through the Eywa framework
* Includes manual test cases for custom or non-standard use cases
* Accounting FBI reviews and approves the test plan before execution can begin
* The test plan is designed to validate that financial transactions flow correctly through all systems
#### 11.1.2 Test Data Input
* Clients provide test data such as:
* Customer accounts for placing test orders
* Order IDs for various scenarios (new subscriptions, renewals, cancellations, refunds)
* ASIN information for the subscription products
* Plan details including pricing and terms
* Payment method details for testing payment flows
* For standard launches, Digital Central provides templates indicating what test data is needed
* For non-standard launches, additional test data may be required based on the specific features
#### 11.1.3 Test Execution
* Digital Central automatically executes test cases through Eywa (automated test execution framework)
* Tests validate the complete transaction flow across systems:
* From DA commerce systems through to financial systems
* Across the accounting seven-segment structure
* Through ARK/Axon to downstream financial systems
* Real-time status (pass/fail) provided to clients and accounting FBI through Digital Central dashboard
* Test reports include details of each test case, expected values, actual values, and transaction trace IDs
* For failed tests, detailed error information is provided to help diagnose issues
#### 11.1.4 Test Resolution
* Clients work with DA team to address any issues found during testing
* Common resolution paths include:
* Correcting configuration values in commerce or financial systems
* Updating accounting rules or mappings
* Fixing data inconsistencies in test transactions
* Clients can retry failed test cases with new test data if needed
* Testing iterations continue until all test cases pass successfully
* Once all test cases pass, accounting FBI provides formal approval of the test suite
* This approval signals readiness for FRK deployment to production (migrating from UAT stage to production stage)
### 11.2 Tax, Payments, and CX UAT
#### 11.2.1 Tax UAT
* Test plans are developed by the tax team based on the approved TRD (Tax Requirements Document)
* Tests verify correct tax calculation, exemption handling, and tax reporting
* For certain marketplaces (e.g., Brazil, Mexico), additional tax invoice testing is required
* Clients download test plans from Digital Central and execute manually
* Results are uploaded back to Digital Central for tax team review
#### 11.2.2 Payments UAT
* Tests validate payment processing, refunds, and reconciliation
* Verify correct processing division settings and routing configurations
* Test successful and failed payment scenarios
* For subscription renewals, test automatic payment processing
#### 11.2.3 Customer Experience \(CX\) UAT
* Validate YMS (Your Memberships and Subscriptions) widget display and functionality
* Test subscription management flows (cancel, pause, resume)
* Verify email delivery for subscription events
* Ensure correct subscription display in YO (Your Orders)
#### 11.2.4 Final Approval
* Each team (tax, payments, CX) reviews test results independently
* Final approval from all teams indicates launch readiness from each perspective
* Digital Central tracks these approvals in the launch workflow
### 11.3 UAT Timelines
#### 11.3.1 Standard Web \(1P\) Subscriptions
* Total UAT duration: 4 weeks
* Accounting testing: 2 weeks
* Tax testing: 1 week
* Payments testing: 1 week
* CX testing: 1 week (can be parallel with other testing)
#### 11.3.2 IAP Subscriptions
* Total UAT duration: 7 weeks
* Accounting testing: 2 weeks
* Tax testing: 1 week
* Payments testing: 1 week
* CX testing: 1 week
* External validation with Apple/Google: 3-4 weeks (longer due to external dependencies)
* Additional Epic team testing: 1 week
#### 11.3.3 Non-Standard Launches
* UAT timelines for non-standard launches vary based on complexity
* No guaranteed timeline for completion
* Additional rounds of testing may be required
## 12. In-App Purchase \(IAP\) Subscriptions
### 12.1 IAP Overview
IAP subscriptions allow selling Amazon subscriptions through mobile applications where:
​
* Apple/Google handles payments, tax calculation (in some marketplaces), and subscription management
* Customers manage subscriptions through the iOS/Android settings
* DA handles internal Amazon setup for the subscription
Example: Amazon Music application on iPhone/iOS selling Amazon Music subscription through iOS, where Apple handles payments, tax calculation, and subscription management.
​
### 12.2 Launch Workflow Scope
Digital Central IAP launch workflow scope includes:
​
* Setting up systems within Amazon (DA, tax, accounting, payments)
* Does NOT include:
 * Configuration in App Store Connect or Google Play Store
 * UI development in mobile applications
 * Apple/Google-specific requirements outside Amazon systems
### 12.3 Country vs. Marketplace
* IAP launches are country-based rather than marketplace-based (Google and Apple are country-based)
* Multiple countries can be selected for a single launch
* Settings should match those configured in App Store Connect or Google Play Store
### 12.4 Feature Selection
* Digital Central displays features offered by Apple/Google that are also supported by Amazon
* Some features are Apple-only or Google-only
* Some features require specific billing relationships (e.g., Apple Partner Billing)
* Prime, Prime Video, and Audible use Apple Partner Billing today
* Apple Partner Billing enables additional features like Apple Let Cancel (subscription management through the application)
* DA will continue adding support for new features annually based on what Epic and DA systems support
### 12.5 Technical Integrations
#### 12.5.1 KDD \(KIS-DOX-DCM\) Service
* KDD is a Tier-1 multi-tenant service for all digital ordering validation and creation at Amazon
* Handles digital order operations including hydration, validation, and creation
* Processes digital orders for all major digital products and services
* For IAP subscriptions, KDD manages the integration between Amazon systems and Apple/Google platforms
#### 12.5.2 ES3 Service \(External Subscription Sync Service\)
* For IAP Apple, enables resubscribe functionality via iOS settings
* Requires callback flow setup
* Listens to Apple events and mimics original order creation
* For IAP Google, no changes required as Android client app knows if a customer signed up from Google settings
#### 12.5.3 Outbound Workflows
* Updates from Amazon to external providers (Apple/Google)
* Enables subscription management from Amazon CX
* Actions include cancellation or toggling auto-renew
* Configurations stored in ES3 service
* Digital Central captures inputs through guided experience
#### 12.5.3 EMP \(Externally Managed Payment\) Features
* Key features include reconciliation, invoicing, and purchase acknowledgment
* Requires configuration in DICE's G2S2 config
* Digital Central captures configurations through guided experience
#### 12.5.4 Email Suppression
* Optional step for IAP subscriptions
* OneP and IAP subscriptions typically reuse service provider ID
* Without email suppression, customers receive duplicate emails from Amazon and Apple/Google
* Suppression rules can be configured to allow only Apple/Google emails to reach customers
* This prevents customers from receiving duplicate communications for the same events
* Configured in subscription email service based on subscription ID, plans, and email types
* Email suppression is particularly important for maintaining a clean customer experience when the same subscription is available through multiple channels
#### 12.5.5 Bishop Flow vs. Default Flow
* Default Flow: Creates cache document during initial signup in temporary database; subscription created after payment confirmation
* Bishop Flow: Creates subscription record directly in primary database in "approval pending" state
* If payment succeeds, record moves to active state; if payment fails, it moves to cancel state
* Bishop Flow provides better reliability as primary system is aware of transactions from beginning
* Currently used by Prime and Prime Video (Fruit Stand)
* Default Flow configurations are automated; Bishop Flow requires manual changes
### 12.6 IAP Specific Notes
* YMS will show subscriptions but link to iOS/Android settings for management
* In many marketplaces, Apple/Google handle tax calculations (no TRD needed)
* Tax approval still required for all launches
* FRK onboarding is similar to web subscriptions
* UAT takes 7 weeks due to external dependencies
* Epic team integration required for outbound communication
* Standard launches guarantee 15-week timeline in standard marketplaces
## 13. Additional Considerations
### 13.1 AC3 \(Customer Service Support\) Onboarding
* Required step for subscription onboarding
* Not within DA; owned by Customer Support team
* Digital Central creates intake for new marketplace launches
* For new businesses, a more comprehensive onboarding is required
* Includes SOPs and potential costs for customer support
* Should be initiated early in the process
### 13.2 Timeline for Standard Launches
For standard web (1P) subscriptions with standard features in standard marketplaces:
​
* SOR and TRD process: 2 weeks
* ARD process: 2 weeks
* DA system onboarding: 2 weeks (after TRD)
* FRK onboarding (with ARC): 2 weeks (after ARD)
* Payments onboarding: 7 weeks (after SOR)
* UAT: 4 weeks
* Total: 15 weeks
For standard IAP subscriptions with standard features in standard marketplaces:
​
* Similar timeline to web subscriptions but with:
* Epic onboarding: 4 weeks for new IAP, simpler for expansions (just one configuration change)
* UAT: 7 weeks (longer due to external dependencies)
* Total: 15 weeks
### 13.3 Non-Standard Launch Considerations
For non-standard features or additional requirements:
​
* Separate SIM intakes required for each team (tax, accounting, DA)
* Manual SDE effort expected from clients
* Additional payment methods require work with payments team
* No guaranteed timeline
* Teams may ask for additional information to verify implications of non-standard requirements
## 14. Merchant Creation
During the launch process, you may be asked to create or provide merchant information. This is a key component required for setting up the payment infrastructure for your subscription.
​
**Guidance for Creating a new MerchantID for your launch:** We recommend creating a new merchant per GL/Business per Marketplace. The rationale behind this is that, each marketplace might have different tax implications associated with the GL/downstream guardrails around submissions and it's advisable to create new ones. This also ensures the offers created by one business doesn't impact other business offers.
​
Merchant or merchant customer is essentially a reference to the seller account on Seller Central. For retail pages, the “sold by” line item uses the merchant name. Here are high level instructions on how to create a merchant [wiki: MetadataPicx / Merchants_in_Digital_World]. The Merchant ID is created per tenant and per marketplace using the Create Your Merchant (CYM) tool as a pre-requisite to the Swayam console. The CYM tool [internal link removed: merchant-portal-v3-na.aka] requires access permissions per region that can be obtained per region from your manager as described in this [wiki: MOB / CYM_Tool_-_Access_Policy]. Here are instructions [wiki: MOB / CYM_Tool_How_To_Use] on how to use the CYM tool ([internal link removed: merchant-portal-v3-na.aka]) Use the feature set Kindleinium for subscription products. Once you’ve gotten the proper permissions it takes approximately a half an hour to create the merchant per marketplace and per dev environment (dev , prod) and the merchant ID is created instantly. Merchant creation will happen under standard feature set, you will need to update it to `fs\_unlimited` to remove gating issues in IMS. Please follow the user guide [wiki: ASCS / CSP / CCS / CCS_Central / User_Guide] to do so. A merchant ID can be verified using the check merchant health feature in the CYM tool.
## Appendix
### Appendix 1. References
* Glossary [wiki: DCCS / LaunchAcceleration / DigitalSubscriptionLaunchGuide / Glossary]
---
---
_--wiki-sync: "__DCCS/LaunchAcceleration/DigitalSubscriptionLaunchGuide_ [wiki: DCCS / LaunchAcceleration / DigitalSubscriptionLaunchGuide]_"--_
​


## Comments

### Comment Thread 1 {#comment-1}

> Digital Subscription Launch Guide

Nitish Sekar: This is the version of the doc I'm exporting and ingesting into the Beta KB

## Links found

| Kind | ID or name |
|---|---|
| Wiki page | GLProductGroup/ |
| Wiki page | Device_subscriptions_and_bundles/Subs_Onboarding_Guide/pre_onboarding/ |
| Wiki page | ASIN/ |
| Wiki page | SWA/development/Prototype/Asinization |
| Wiki page | MetadataPicx/Merchants_in_Digital_World/ |
| Wiki page | MOB/CYM_Tool_-_Access_Policy |
| Wiki page | MOB/CYM_Tool_How_To_Use |
| Wiki page | ASCS/CSP/CCS/CCS_Central/User_Guide |
| Wiki page | DCCS/LaunchAcceleration/DigitalSubscriptionLaunchGuide/Glossary/ |
| Wiki page | DCCS/LaunchAcceleration/DigitalSubscriptionLaunchGuide |
