# {Privileged and Confidential} Digital Subscription Paved Road BRD V3.0, Blink ANZ

| Field | Value |
|---|---|
| Type | Quip document |
| ID | 9amrAr1bwyjp |
| Project | RAGAS gate (linked) |
| Words | 14198 |
| Depth | 2 |
| Found from | linked from dnTHAKgwVg9P |

## Outline

- Formal Sign Off Log
- 1. Introduction
- [💬](#comment-3)2. About the business
  - 2.01 New Requirements for ANZ
  - 2.02 Customer & Segment Overview
  - 2.1 Launch plans
  - 2.2 Devices
  - 2.3 Subscription plans and tiers
  - 2.4 Subscription Pricing
  - 2.5 Subscription Benefits
  - 2.6 Customer Service
  - [💬](#comment-15)2.8 Terms and Conditions \(Required for compliance assessment\)
  - 2.9 Third Party Direct Costs \(Required for compliance assessment\)
- 3. Digital Subscription Requirements
  - 3.1 Paved Road Requirements
  - 3.2 Custom Requirements
- [💬](#comment-17)5. Project Milestones__
- 6. High-level end to end architecture diagram
- Appendixes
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
  - Other Comments

## Content

## Formal Sign Off Log
|Team|Contact|Status|Date of Approval|Comments|
|---|---|---|---|---|
|Marketing|[Quip doc aUd9EAeFUbO]Julie Saldarriaga [Quip doc aUd9EAeFUbO][Quip doc BCG9EAb7Khj]Angelina Murray [Quip doc BCG9EAb7Khj]|Approval|12/12/2023|​|
|Sales|[Quip doc cFH9EAUc2VY]Will Harris [Quip doc cFH9EAUc2VY]|Approval|12/12/2023|​|
|CS|[Quip doc PeR9EArrLam]Val Duda [Quip doc PeR9EArrLam][Quip doc aYV9EAV0j03]Bob Blackburn [Quip doc aYV9EAV0j03]|Approval|12/15/2023|​|
|ANZ Compliance/Legal|[Quip doc HWd9EAiqIBi]Shirley-Anne Hu [Quip doc HWd9EAiqIBi]|Approval|1/2/2024|​|
|DST/DSPM|[Quip doc JAX9EA6rG1T]Cindy Zhang [Quip doc JAX9EA6rG1T][Quip doc MFS9EA56RUj]Arindam Mukherjee [Quip doc MFS9EA56RUj]|Approval|1/2/2024|​|
|Tax|[Quip doc ADN9EALGbMU]Molly Lamb [Quip doc ADN9EALGbMU][Quip doc DMB9EAd3oHh]Dani Cifelli [Quip doc DMB9EAd3oHh]|Approval|12/18/2023|​|
|Accounting|[Quip doc VNT9EA1UcUW][Jason \[C\] Yankow][11][Quip doc fVa9EAqzUPk][Lori \[C\] Stone][12]|Approval|12/18/2023|(FBI does not generally approve BRDs-will provide questions on acctg impacting items as they arise during preparation of the ARD)|

## **1. Introduction **
This document captures requirements of launching Blink Digital Subscription to the Amazon AU/NZ marketplace (offline or bundle subscription sales are not included in this launch). The target date for this launch is: ****Q3 2024****. Compliance requirements are: PRD link [Quip doc YCBqAZX921KB: Subscription Onboarding PRD Template for AUNZ], [💬](#comment-1)TRD link, ARD link
​
__Note: Post the initial launch, new feature requests for this Subscription offering for __Blink AU/NZ __will require separate BRDs.__
​
**What’s new in this BRD: **
* Background of “Paved Road”
* ANZ customer & segment overview
* ANZ launch plans
* Removal of [💬](#comment-2)Device section (see separate ANZ Device launch BRD)
* Removal of Refunds, Dunning, Chargebacks, and Finance and Tax sections (See separate ANZ Subs ARD and TRD)
* List of items that are out of scope
* Project milestones
## [💬](#comment-3)2. About the business 
### 2.01 New Requirements for ANZ  
This section defines net new requirements for ANZ relative to previous Blink subscription launches in other MPs (e.g. US). See Paved Road sections for full subscription features and business requirements that apply to Blink’s overall business.
​
****What is the “Paved Road”?****  
 With DST support, Blink is piloting the Paved Road BRD template to standardize subscription requirements and business inputs, thereby reducing onboarding time for Product Line (PL) subscription requests. The goal of Paved Road is to compile pre-approved finance and legal requirements, reducing churn for PLs and finance/legal stakeholders.
​
****What benefits does “Paved Road” provide?****
1) PLs will define business requirements with a clearer understanding of the coverage of subscription use cases needed for Tax and Accounting teams to more effectively assess and define compliance requirements. This will help reduce typical back and forth churn that PLs, Tax, and Accounting go through. 2) PLs will be better informed of the Paved Road use cases, and understand that the more of these use cases they include in BRD, the faster their subsequent compliance assessment process will go. We believe this will help motivate PLs to adopt more Paved Road use cases. 3) Tax and Accounting FBI will be able to create ARD and TRD templates, also preloaded with compliance requirements corresponding to the preloaded use cases from the BRD template. This will help jumpstart the ARD and TRD creation process.
​
****Which local teams were consulted in the process of writing this BRD?****  
 We worked with the following teams to inform inputs in the BRD: ANZ Payments, ANZ Legal, Blink Customer Service, Tax, and Accounting.
​
[💬](#comment-4)****What's new with ANZ subscriptions versus US?****
|Category|Requirement|US Benchmark|Priority|Section|
|---|---|---|---|---|
|Checkout|DST can only support AUD pricing.|USD ($)|P0|2.4 Subscription Pricing|
|Checkout|The standard CX on [amazon.au](http://amazon.au) is to enable customers to see pricing in AUD and check out with AUD|N/A|P0|2.4 Subscription Pricing|
|Terms|The subscription terms of service will have to be reviewed and localized for  AU/NZ.|https://blinkforhome.com/terms-of-service-subs-us|P0|2.8 Terms and Conditions|
|Marketing Activities|****Sonar Migration Prerequisite for  Marketing Activities: ****  
__Prior to the commencement of any  transactional and marketing activities, it is imperative that the Sonar  migration process is completed \(sonar migration is slated to be completed by  4/31/2024, pending resources\) and verified by the designated technical team.__  
  
**AN-specific legal requirements:**We  can’t explain features offered with the Blink subscription plan located  in trial and transactional emails.  
All _hyperlinks  must be to a support/help page such as [_https://support.blinkforhome.com/en\_US/plan-management/purchasing-a-blink-subscription-plan-through-amazon_](https://support.blinkforhome.com/en_US/plan-management/purchasing-a-blink-subscription-plan-through-amazon).  The hyperlink **cannot **be to the Amazon or Blink homepage  or a page where customers can buy a subscription, as this is technically  marketing content._  
Modify verbiage and only send 2  trial emails (Welcome + 2 day remaining of trial) due to content. Include  Content Card + In-App Banners.   
Content Card, in app, Braze  timelines  
  Banner Live, active in app  
  Welcome Intro Email  
  2 days remaining-click here to learn more email|We currently have transactional as well as trial emails in  the US.|P0|2.11 Marketing|
|Pricing|Currency: AUD  
Basic: $4.95 Monthly vs $49.95 Yearly  
Plus: $15 Monthly vs $150 Yearly|Currency: USD  
Basic: $3 Monthly vs $30 Yearly  
Plus: $10 Monthly vs $100 Yearly|P0|2.4 Subscription Pricing|

### 2.02 Customer & Segment Overview
The purpose of this section is to define who we believe the Blink ANZ customer is, benchmarked against key segment, demographic and competitor data, in order to help us understand differences/similarities to Blink’s existing marketplaces.  
  
****Segment & Demographic Overview.**** Using Statista Smart Security data, we have obtained the following segment and demographic insights: In 2023, the ANZ Smart Security Segment is projected to reach $570MM USD in revenue (95% AU, 5% NZ), growing to $790MM by 2027. By number of customers, ANZ is projected to grow from 5.25M users in 2023, to 10.1M in 2027. The segment is projected to be primarily customers aged of 25-44 (52%), with a 50/50 split male to female. Based on a 2017 survey (latest available), the average home size in ANZ was 2,032 sq/ft versus 1,901 sq/ft in the US, and 1,590 sq/ft in the UK. We believe that average home size provides a useful benchmark into cameras per household, indicating that we expect a camera per HH mix more similar to US, than UK and EU.  
  
[💬](#comment-5)****Offline Assortment ********& Competitor Overview. ****Blink is targeting assortment in three Tier 1 Offline partners at launch: JB Hi Fi (CE; BBY equivalent), Bunnings (DYI), and Noel (Top CE partner in NZ) . We are continuing to work with the [💬](#comment-6)ANZ sales team to evaluate potential Tier 2/3 partners for launch. Within these retailer, we have analyzed the available brands and devices in each of our core segments: Outdoor Camera, Indoor Camera, and Video Doorbell, to better understand the competitor landscape.
### 2.1 Launch plans  
Blink is targeting an ANZ subscription and device launch on **Q3 2024**. ****Y1 Forecast: ****147k********units********(****Online****: 37k, [💬](#comment-7)****Offline****: 110k); ****3Y Forecast: ****716k units, $47.1M LTV.
​
**2.11 Marketing**
​
**Clause: S[💬](#comment-8)onar Migration Prerequisite for Marketing Activities**
​
Objective: This clause outlines the mandatory requirement for completing the Sonar migration process before initiating any marketing activities related to the project.
Rationale: The successful migration to Soar is a critical foundation for our project's performance and stability. It ensures that our system are optimized for efficient data management and analysis, which directly impacts the quality of marketing activities.
Requirement: Prior to the commencement of any marketing activities, it is imperative that the Sonar migration process is completed (sonar migration completed by 4/31/2024, pending resources) and verified by the designated technical team.
Verification: The completion of the Sonar migration will be verified by the Technical Team, and a formal sign-off must be obtained before proceeding with marketing activities.
Impact: Failure to complete the Sonar migration as specified may lead to delays in marketing activities, potential data discrepancies, and hinder the overall project success.
​
**Summarizing the ANZ requirements regarding marketing and transactional emails here: **
​
**[💬](#comment-9)Transactional emails**
 * Can be sent to all customers
 * Legal policy on transactional  emails: [internal link removed: legal]
 * Email cannot contain any  marketing content, which includes content that promotes / offers goods  and services. We cannot include hyperlinks to websites where customers  can buy goods/services. We can only include hyperlinks to customer  service, help or support pages.
 * Does not need an unsubscribe  button but information on the sender must be included (ie. Blink company  name, address, contact details)
 * [Quip doc eltGAEO6Kpe3: Blink Subscription emails ANZ legal review privileged and confidential]
**Marketing emails**
 * Every marketing email must have  the following:
  * Information on sender ie. Blink  company name, address, contact details
  * each email will be required for both Australia and New Zealand as two distinct marketplaces for email
 * Marketing email content can  include images, videos, and hyperlinks to any page on [A.com.au](http://a.com.au/)
 * Marketing emails cannot be sent  to customers who have opted out of marketing communications  *specific to Blink
 * We can’t explain features offered  with the Blink subscription plan located in trial and transactional  emails.
 * All _hyperlinks must be to  a support/help page such as _[_https://support.blinkforhome.com/en\_US/plan-management/purchasing-a-blink-subscription-plan-through-amazon_](https://support.blinkforhome.com/en_US/plan-management/purchasing-a-blink-subscription-plan-through-amazon)_. The  hyperlink _**_cannot _**_be to the Amazon or Blink homepage or a  page where customers can buy a subscription, as this is technically  marketing content_
 * **Blink Transactional Email Templates  in Sonar:**
||A|B|C|D|E|F|
|---|---|---|---|---|---|---|
|1|****Template Name****|****DCCS Trigger****|****Explanation****|****Cadence****|****PDF Example****|****Sonar Template****|
|2|AutoRenewalReminder|PreRenewalNotification|For annual subscribers, 11 months after initial billing date.|Once, instant|AutoRenewalReminder.pdf [Quip doc -: blob dGV9AANtnGM L6MG79NKLgHIJBxAIgXhaQ]|[internal link removed: sonar-na]|
|3|CancelWithRefund|CancellationWithFullRefund|When customer hard-cancels their subscription plan, and they receive  a full refund. This will only occur when the subscription is cancelled by a  CS agent who chooses to cancel with full refund.|Once, instant|CancelWithRefund.pdf [Quip doc -: blob dGV9AANtnGM AFYSlM43gX3CEFkfYfDYlw]|[internal link removed: sonar-na]|
|4|​|CancellationWithPartialRefund|When customer hard-cancels their subscription plan, and they receive  a partial refund for the unused portion of the plan (days/months).|Once, instant|​|​|
|5|​|CancellationDueToDuplicateBenefitsWithNoRefund|When customer upgrades their subscription plan from Basic to Plus,  and there is no refund amount to issue.|Once, instant|​|​|
|6|ImmediateCancel|CancellationWithNoRefund|When customer hard-cancels their subscription plan, and there is no  refund amount to issue. E.g., the final day or month of the subscription  plan.|Once, instant|ImmediateCancel.pdf [Quip doc -: blob dGV9AANtnGM zwzhkmMwKEnhOj4vHZtQZw]|[internal link removed: sonar-na]|
|7|AutoRenewOff|AutoRenewOffNotification|When customer turns off auto-renew for their subscription plan. In  YMS 2.0, this means the customer has opted to soft-cancel their subscription,  and it will terminated **at the end of the current term**.  
  
  For annual users whose subscription is expiring because they  turned off auto-renew, 11 months after initial billing date. Sent at T-30,  T-14, and T-1 days before cancellation date.  
  
  For monthly users whose subscription is expiring because  they turned off auto-renew, 1 day before cancellation date.|See explanation.|AutoRenewOff.pdf [Quip doc -: blob dGV9AANtnGM KnUH68L6cCDVlyaaiXrPqg]|[internal link removed: sonar-na]|
|8|PaymentFailed|BillingProblem|Instant after each hard decline (hard decline messages can arrive up  to 24 hours after initial charge attempt. The system automatically retries on  soft declines). Hard declines that occur during the 25-day grace period will  also trigger this email.|See explanation.|PaymentFailed.pdf [Quip doc -: blob dGV9AANtnGM yJyE hJZTP2ev_4HNZ861A]|[internal link removed: sonar-na]|
|9|SubscriptionPurchaseOrderDetails|SignupOrderConfirmation|This email is sent when there is a successful charge done after the  creation of subcription. Can order once the customer's trial expires and/or  when the subscription is attached (and the prior state was Paused).|Once, instant|SubscriptionPurchaseOrderDetails.pdf [Quip doc -: blob dGV9AANtnGM z7znFQEtn9bFySiPrXw3WQ]|[internal link removed: sonar-na]|
|10|StartAsPaused|StartAsPaused|When a customer subscribes, and the plan starts out as Paused. This  could be because the account is unlinked and/or the plan is not attached, or  the account is in trial. Email content is dynamic based on the account state.|Once, instant|StartAsPaused.pdf [Quip doc -: blob dGV9AANtnGM kvqrFE780cpS05uXKy225g]|[internal link removed: sonar-na]|
|11|ExpiryReminder|PreExpirationNotification|Subscription is about to expire & auto-renew is false.|Once, instant|ExpiryReminder.pdf [Quip doc -: blob dGV9AANtnGM xSBGiTcVWs8aM8kKHWpKdg]|[internal link removed: sonar-na]|
|12|AttachReminder|Custom DSPM Managed Template: Subscription Activation Reminder|When a customer hasn't "attached" (i.e., activated) the  subscription plan they acquired on Amazon. Customer is not charged and does  not receive any benefits until the plan is attached.|+2 days, +5, +10, +30 (repeat monthly until attached or cancelled)|AttachReminder.pdf [Quip doc -: blob dGV9AANtnGM q9ufX7VUEnmH7YTyf56QoA]|[internal link removed: sonar-na]|
|13|CancelPaymentFailed|CancellationAfterGracePeriodWithNoRefund|After the 4th charge attempt on a user's payment method fails.|See explanation.|CancelPaymentFailed.pdf [Quip doc -: blob dGV9AANtnGM ZyZUgGpWmCHwV94Xwyn5Qg]|[internal link removed: sonar-na]|

**2.12 Subscription Awareness & Acquisition**
​
**Trial Reminder Emails CTA: **A customer can click the CTA in a trial reminder email and they will land directly on the Amazon marketplace. Blink Sub landing page with the option to compare plans to purchase directly. (**ANZ DIFFERS to US, ANZ will only send two trial emails: **Welcome Intro Email, 2 days remaining-click here to learn more email)  
**In-App Trial Reminder CTA: **A customer currently in trial can select the in-app banner indicating how many days are left for trial (or post-trial when videos aren't being saved). For iOS users, this will take them to a Blink CS doc indicating the steps to acquires a trial. For Android users, this will take them directly to the Blink Subs landing page.
**In-App Content Cards CTA: **A customer currently in trial will be shown information about subscription features and free trial information. (**ANZ DIFFERS to US\)**  
**Amazon Search: **A customer can search "Blink Subscription Plan" or similar and find the Blink plans (individual ASINs). Selecting a sub plan directs them to the Blink Landing page. The search term "Blink Subscription Plan" or a similar query should display relevant Blink subscription plans on the first page of the search results. Otherwise, signpost or sparkle directing to the Blink Landing page should be added.  
**Amazon****Blink Detail Page: **device detail pages discuss the Subscription plan. There will be a link to the landing page to compare plans.  
**Amazon Blink Sub Plan Landing Page: **Customers can find the landing page directly through a search engine (Google, etc.)  
**Blink For Home Support Articles: **Customers can find and get help on subscription FAQs.  
**Blink For Home Legal Articles: **Customers can****find legal subscription plan terms of service.
​
**2.13 Trial User Journey**
User journey if a **new customer** purchases a single camera (e.g. Catalina) from Amazon that should receive a 30-day Blink Plus Trial.
[image: image.png]​
**2.14 Purchase Plan User Journey**
User journey if a customer currently in trial purchases a plan from Amazon after clicking a CTA in a trial email reminder.
[image: image.png]​
**2.15 Go to Market & Trial**
**Trials \(Post Launch\)**  
 Customers will receive a default 30-day trial when you set up your new Blink device. Blink teams will manage trial entitlements and trial communication for these customers and Ring Billing API will calculate the trial end date that is used by other services, such as [💬](#comment-10)DCCS.  
  
**Trials \(Backfill\)**  
 Customers who setup a trial eligible device prior to subscriptions launching in their country are placed on an extended trial managed by Blink. Prior to launch, Blink will backfill these trial customers with the correct [💬](#comment-11)trial entitlements and trial end date.
### 2.2 Devices 
Not Applicable to this launch. See separate ANZ Device launch BRD.
### 2.3 Subscription plans and tiers 
The Blink subscription plans will only be available for purchase in Online (specifically [Amazon.com.au](http://Amazon.com.au)), in line with our customer experience in all other MPs. Subscription purchases will be tied to the user’s account, so subscriptions can not be gifted at launch.  
  
 The subscription will be available for purchase in the following formats:
* Basic  Monthly
* Basic  Annual
* Plus  Monthly
* Plus  Annual
This will require the creation of 4 new ASINs.
### **2.4 Subscription Pricing**
The Blink subscription offering includes two tiers: Basic and Plus.
* Basic  covers a single device.
* Plus  covers all devices on a location (see Locations section).
The following pricing is defined below with US, CA, MX, and EU countries [💬](#comment-12)included for reference.
||A|B|C|D|E|F|G|
|---|---|---|---|---|---|---|---|
|1|Country|Site|Currency|Basic|​|Plus|​|
|2|​|​|​|Monthly|Yearly|Monthly|Yearly|
|3|United States|amazon.com [internal link removed: site]|USD|$3|$30|$10|$100|
|4|Canada|[amazon.ca](http://amazon.ca)|CAD|$5|$50|$15|$150|
|5|Germany|[amazon.de](http://amazon.de)|EUR|€3|€30|€10|€100|
|6|France|[amazon.fr](http://amazon.fr)|EUR|€3|€30|€10|€100|
|7|Spain|[amazon.es](http://amazon.es)|EUR|€3|€30|€10|€100|
|8|Italy|[amazon.it](http://amazon.it)|EUR|€3|€30|€10|€100|
|9|Netherlands|[amazon.nl](http://amazon.nl)|EUR|€3|€30|€10|€100|
|10|United Kingdom|[amazon.co.uk](http://amazon.co.uk)|GBP|£2.50|£24.99|£8|£80|
|11|Mexico|[amazon.com.mx](http://amazon.com.mx/)|MXN|60.00 MXN|600 MXN|200 MXN|2,000 MXN|
|12|Australia|[amazon.com.au](https://www.amazon.com.au/)|AUD|$4.95|$49.95|$15|$150|

**Blink Payment Methods.**
The following table details the payment methods Blink seeks to offer at Street for ANZ subscription customers. This list was created in partnership with DST and PBO teams, and captures the key payment methods utilized by other Amazon Services. To learn more about Payment Methods for Blink in ANZ, see Subscription Onboarding: PRD Template for AU/NZ [Quip doc YCBqAZX921KB].
​
||A|B|C|D|
|---|---|---|---|---|
|1|Payment Method|Priority|Support By|Paved Road|
|2|China Union Pay|N/A|Prime, Amazon Retail, Digital Music|N|
|3|Visa|P0|All Amazon Services|Y|
|4|MasterCard|P0|All Amazon Services|Y|
|5|American Express|P0|All Amazon Services|Y|

Note: China Union Pay is out of scope for ANZ launch due to:
 * Substantial time investment: It requires the DST team 12-18 month to to enable this feature, which will go beyond ANZ’s target launch date (Q3’2024).
 * Small audience: Based on Paved Road analysis Visa, Master card and AMEX should cover **99%** of transactions. reference [wiki: Device_subscriptions_and_bundles / PRPaymentMethods]
See below table for a list of payment methods that are supported by other Amazon Services (e.g. Prime) on https://www.amazon.com.au/
||A|B|C|D|E|F|G|H|I|J|
|---|---|---|---|---|---|---|---|---|---|---|
|1|**Tenent**|****\[CC\] Visa****|****\[CC\] MasterCard****|****\[CC\] American Express****|****\[CC\]ChinaUnionPay****|****\[CC\]Bancomat****|****\[CC\] PTech****|****Zip  
****|****\[GC\] Amazon Gift Certificate****|****\[Rewards\] Rewards Account****|
|2|Amazon Retail|X|X|X|X|​|​|​|X|X|
|3|Ring|X|X|X|​|​|​|​|​|​|
|4|Audible|X|X|X|​|X|X|​|​|​|
|5|Prime|X|X|X|X|​|​|X|X|​|
|6|Kindle Unlimited|X|X|X|​|​|​|​|​|​|
|7|Digital Music|X|X|X|X|​|​|​|X|​|
|8|Amazon Music|X|X|X|​|​|​|​|​|​|

[💬](#comment-13)****% of Total Transactions From Prime AU from 1/1/2023 - 12/31/2023 \(BRS P&C\)****
​
Prime Signup
|Payment Method|Issuer Name|Total transactions|% of Total transactions|
|---|---|---|---|
|DebitCard|MasterCard|332,936|44.77%|
|​|Visa|297,681|40.03%|
|​|UNKNOWN|113,073|15.20%|
|​|ChinaUnionPay|38|0.01%|
|​|AmericanExpress|2|0%|
|CreditCard|MasterCard|136,020|45.04%|
|​|Visa|101,984|33.77%|
|​|UNKNOWN|34,322|11.37%|
|​|AmericanExpress|29,572|9.79%|
|​|ChinaUnionPay|67|0.02%|

Prime Renewal
|Payment Method|Issuer Name|Total transactions|% of Total transactions|
|---|---|---|---|
|DebitCard|Visa|10,777,839|51.42%|
|​|MasterCard|10,087,070|48.13%|
|​|UNKNOWN|94,653|0.45%|
|​|ChinaUnionPay|370|0%|
|​|AmericanExpress|26|0%|
|CreditCard|MasterCard|4,301,692|44.69%|
|​|Visa|4,274,680|44.41%|
|​|AmericanExpress|1,018,734|10.58%|
|​|UNKNOWN|30,509|0.32%|
|​|ChinaUnionPay|413|0%|
|​|NotSpecified|4|0%|

​
****% of Total Transactions From Digital Music \(BRS P&C\)****
[image: image.png]​
As for ‘Unknown’ payment methods in digital dashboard, we don't get payment details for the free signups and are not able to map those transactions to any payment method. We are trying to get this VET data and below is the ticket [SIM PDPS-445] to track the same.
You can see more in Digital Dashboard Wiki Page [wiki: DEP-BI / Dashboards / Digital_ALC_&_SUBs_Payment_Performance_Dashboard], the ‘Q&A’ section.
​
****% of Total Transactions From Ring Rest Of World \(BRS P&C\)****
[image: image.png]​
### 2.5 Subscription Benefits
Similar to Blink’s existing MPs, the following features/benefits will apply to ANZ subscribers:
* ****Trial  Period****: Customers will receive a  default 30-day trial when setting up their Blink Wired Floodlight Camera,  Video Doorbell, Blink Mini, Outdoor, or Indoor camera. Blink teams will  manage trial entitlements and communication, while Ring Billing API will  calculate the trial end date that is used by other services (e.g. DCCS).  Customers who setup a trial eligible device prior to subscriptions  launching in their country are placed on an extended trial managed by  Blink. Prior to launch, Blink will backfill these trial customers with the  correct trial entitlements and end date.
* ****Storage  Options****: Customers can i) Purchase a  Blink subscription plan, and store their clips in the cloud for 60 days,  ii) Purchase a Blink Sync Module 2 and store their videos locally (local  storage does not require a subscription), or iii) Only use live view and  receive no video storage.
* ****Legacy  Customers****: In order to avoid frustrating  existing customers, minimize bad press and reduce negative word of mouth,  we will provide free cloud storage on any device added to the user's  system to customers who have created their account before 4/16/20. We will  support legacy customers in ANZ. There are 9 eligible legacy AU legacy  accounts (out of 2,892 total AU accounts). 1 eligible legacy NZ account  (1,013 total NZ accounts).
* ****Hardware  Discount****: Plus Plan subscribers will  receive a 10% discount on future device purchases via Vendisto [wiki: DigiPabu / DxGy / Vendisto], and will be applied according to  Amazon rules about promotion stacking. At launch, this will only be  available for customers who are active Blink Plus subscribers. Trial  customers who have opted-in to a Plus subscription or customers who opt  into a paid plan, but have not yet been charged nor have activated the  plan will not receive the this.
* **Extended Warranty**: We do not offer extended warranty benefit to ANZ Plus Plan subscribers.
### **2.6 Customer Service **
Customer service agents can create or extend free trials for up to 30 days at a time. A maximum of three creations/extensions can be granted for a maximum trial concession of 90 days. [💬](#comment-14)Blink CS Managers will be able to offer any of the concessions listed above, and can also extend a trial an unlimited number of times in 30 day increments.  
  
 Image 1 details the user journey if the subscriber encounters an issue/question with their Subscription Plan. Subscribers can call either Blink or Amazon CS, however each party has a specific set of support capabilities. For example, Blink CS can process trial and warranty questions but Amazon agents cannot. Amazon agents can cancel a plan, while Blink CS agents cannot.  
  
****Image ********1: Blink CS User Journey****
[image: image.png]### **2.7 GLPG/GLPL info \(Required for compliance assessment\) **
General Ledger Product Group (GLPG) is 655 gl_vicc_subsscriptions.  
 General Ledger Product Line (GLPL) is 3021 Cloud CAM Subscriptions.
### [💬](#comment-15)2.8 Terms and Conditions \(**Required for compliance assessment\) **
This is an agreement between you and Immedia Semiconductor LLC (with its affiliates, “Blink”, “we”, or “us”) regarding Blink websites, devices, products, services, and applications (collectively, “Blink Services”).
These Terms of Service, together with the rules, policies, terms, and guidance we provide regarding the Blink Services, and the following terms (collectively, as they may be changed over time, the “Terms”) form a part of this agreement and govern your use of the Blink Services:
* Amazon.com Conditions of Use; [internal link removed: www]
* [Blink Privacy Notice;](https://blinkforhome.com/privacy-policy)
* [Blink Subscription Plan Terms](https://blinkforhome.com/terms-of-service-subs-us); and
* [Blink Cookie Policy](https://blinkforhome.com/cookie-policy).
Blink is an affiliate of Amazon.com [internal link removed: site] Services LLC and each Blink Service is an Amazon Service for the purposes of the Amazon.com Conditions of Use [internal link removed: www]. These Terms of Service will take precedence over any conflicting provisions of the Amazon.com Conditions of Use [internal link removed: www].
​
By purchasing or using Blink Services, you agree to the Terms, on behalf of yourself and all members of your household and others who use any Blink Services under your account. Please read them carefully. If you do not agree to the Terms, then you may not use any Blink Service and you may return a Blink Device in accordance with the applicable return policy.
​
For the purpose of these Terms of Service:
“Blink Device” means the Blink hardware products, including without limitation Blink devices and related accessories.
“Blink Recordings” means all audio, video, images, or other types of recordings made by Blink Devices or provided to us in connection with Blink Services.
“Software” means all software or firmware that we make available to you for use of Blink Services, including Blink apps and websites that provide access to video clips, Blink Services, Blink Device firmware and settings, and other information.
### 2.9 Third Party Direct Costs **\(Required for compliance assessment\) **
Not applicable as there is no 3rd party involved.
​
## 3. Digital Subscription Requirements 
### 3.1 Paved Road Requirements 
Paved road use cases that are systemically compliant and meet FRK automation obligations. These use cases are preloaded with detailed requirements that are vetting with Tax and Accounting FBI, and corresponding detail compliance requirements will be preloaded in the ARD and TRD templates.
#### **3.1.1__SOR model and marketplaces**
As a product line, I must operate using the below paved road SORs and the customer collecting currencies depending on the marketplace I want to launch my subscription in. As a product line, I must follow the restrictions on strategic decisions (mind/management/strategy) in below table or I cannot use paved road model.
​
||A|B|C|D|E|F|G|
|---|---|---|---|---|---|---|---|
|1|Table 1: Paved Road SOR|​|​|​|​|​|​|
|2|****Paved road Marketplaces****|****Paved road SOR****|Oracle Co Code (SOR)|****Location of employees who make  strategic decisions****|****Customer Location****|****Functional Currency****|Necessary and acceptable for my subscription launch?|
|3|US|Amazon.com Services LLC (ASLLC)|2D|Strategic decisions and leadership functions relating to Digital Subscriptions for the US market are restricted to an L7+ employee located in the US. These functions include:  
  
- Responsibility for overall business decision making for Digital Subscriptions in the US – including strategy related to revenue-generation  
- Approval of pricing decisions (including promotions)  
- P&L accountability / ownership  
- Authority to approve new business/service launches  
- Responsibility for reviewing and approving business budgets or revenue targets  
- Be quoted in all PR relating to Digital Subscriptions launch in US.  
  
The strategic and leadership functions must only be performed by employees in the US and cannot take place outside of the US; no one else outside of the US will provide these functions. Employees located outside of the US may provide support services functions only (such as technical support, at the direction of the US team).|US|USD|☐|
|4|AU|Amazon Commercial Services Pty Ltd ("ACSPL") (AU & NZ)|HA|Strategic decisions and leadership functions relating to Digital Subscriptions for the Australia and New Zealand markets are restricted to an L7+ employee located in AU. These functions include:  
  
- Responsibility for overall business decision making for Digital Subscriptions in Australia and New Zealand – including strategy related to revenue-generation  
- Approval of pricing decisions (including promotions)  
- P&L accountability / ownership  
- Authority to approve new business/service launches  
- Responsibility for reviewing and approving business budgets or revenue targets  
- Be quoted in all PR relating to Digital Subscriptions launch in Australia and New Zealand.  
  
The strategic and leadership functions must only be performed by employees in AU and cannot take place outside of the AU; no one else outisde of the local region will provide these functions. Employees located outside of AU may provide support services functions only (such as local marketing, at the direction of AU team).|Australia & New Zealand|AUD|☑|
|5|EU7|Amazon Media EU Sarl (“AMEU”) (Lux)|BE - TBD  
FR - 5F  
DE - 5D  
IT - 5W  
NL - LF  
UK - 4Y   
ES - 5S|Strategic decisions and leadership functions relating to Digital Subscriptions for the EU7 (**Belgium, France, Germany, Italy, Netherlands, UK & Spain**) market are restricted to an L7+ employee located in Luxembourg. These functions include:  
  
- Responsibility for overall business decision making for Digital Subscriptions in EU7 (France, Germany, Italy, Netherlands, UK & Spain) – including strategy related to revenue-generation  
- Approval of pricing decisions (including promotions)  
- P&L accountability / ownership  
- Authority to approve new business/service launches  
- Responsibility for reviewing and approving business budgets or revenue targets  
- Be quoted in all PR relating to Digital Subscriptions launch in EU7  
  
The strategic and leadership functions must only be performed by employees in Luxembourg and cannot take place outside of Luxembourg; no one else in local region will provide these functions. Employees located outside of Luxembourg may provide support services functions only (such as local marketing, at the direction of Luxembourg team).|EU27|EUR (GBP for UK)|☐|
|6|JP|ASIL (US)|6B|Strategic decisions and leadership functions relating to Digital Subscriptions for the Japan market are restricted to an L7+ employee located in the US. These functions include:  
  
- Responsibility for overall business decision making for Digital Subscriptions in Japan – including strategy related to revenue-generation  
- Approval of pricing decisions (including promotions)  
- P&L accountability / ownership  
- Authority to approve new business/service launches  
- Responsibility for reviewing and approving business budgets or revenue targets  
- Be quoted in all PR relating to Digital Subscriptions launch in Japan.  
  
The strategic and leadership functions must only be performed by employees in the US and cannot take place outside of the US; no one else in local region will provide these functions. Employees located outside of the US may provide support services functions only (such as local marketing, at the direction of the US team).|Japan|JPY|☐|
|7|CA|Amazon.com.ca, Inc. (“ACCI”) (US) - Sales will be through AMAZON.COM.CA, INC. CA Branch (ALE:“75”)|75|Strategic decisions and leadership functions relating to Digital Subscriptions for the Canada market are restricted to an L7+ employee located in the US or Canada. These functions include:  
  
- Responsibility for overall business decision making for Digital Subscriptions in Canada – including strategy related to revenue-generation  
- Approval of pricing decisions (including promotions)  
- P&L accountability / ownership  
- Authority to approve new business/service launches  
- Responsibility for reviewing and approving business budgets or revenue targets  
- Be quoted in all PR relating to Digital Subscriptions launch in Canada.  
  
The strategic and leadership functions must only be performed by employees in the US or Canada and cannot take place outside of the US or Canada; no one else in local region will provide these functions. Employees located outside of the US or Canada may provide support services functions only (such as local marketing, at the direction of the US or Canada teams).|Canada|CAD|☐|
|8|MX|SCAM (MX)  
Servicios Comerciales Amazon Mexico S. de R.L. de C.V ("SCAM")|MS|Strategic decisions and leadership functions relating to Digital Subscriptions for the Mexico market are restricted to an L7+ employee located in Mexico. These functions include:  
  
- Responsibility for overall business decision making for Digital Subscriptions in Mexico – including strategy related to revenue-generation  
- Approval of pricing decisions (including promotions)  
- P&L accountability / ownership  
- Authority to approve new business/service launches  
- Responsibility for reviewing and approving business budgets or revenue targets  
- Be quoted in all PR relating to Digital Subscriptions launch in Mexico.  
  
The strategic and leadership functions must only be performed by employees in Mexico and cannot take place outside of Mexico; no one else outside of India will provide these functions. Employees located outside of Mexico may provide support services functions only (such as technical support, at the direction of the Mexico team).|Mexico|MXN|☐|

#### 3.1.2 Paved road features
||
||
||
||
||
||
||
||
||
||
||
||
||A|B|C|D|E|F|G|H|I|J|
|1|Table 2: Paved Road Features|​|​|​|​|​|​|​|​|​|
|2|Category|Sub-Catogory|Use Case|**PL selection**|**Supplemental Information  
**|​|​|​|​|​|
|3|Legal Terms and Conditions Guardrails|Business to Consumer|Terms of Use: As a Product Line, I must only offer digital subscriptions for personal use that limit content availability to the period of subscription or trial period. Once a subscription or trial period ends without subscription or subscription renewal, the customer will immediately lose access to any digital content, whether streamed by customer via the cloud and/or downloadable onto a customer’s device. The subscriptions provide unlimited access/content for customers to use, when and if they want to use it.  
  
Geogating Terms:  
As a Product Line, I will include in the Subscription Agreement the Geogating Terms that restricts the geographic marketplace for the transaction and use of the subscription to the SOR and marketplace above in 2.1 (as based on indirect tax sourcing requirements for customer/service/device address).  
  
As a Product Line, my Subscription Agreement’s Geogating Terms will reserve the right of Product Line to terminate the subscription and revoke access to subscription product content, without customer legal recourse, in the event that the (customer/service/device) address changes to a country outside of the marketplace for which the transaction was sourced at the time of initial purchase.   
  
As a Product Line, under my Subscription Agreement, Customer shall immediately lose access to the subscription Product content upon Product Line’s determination that violation of the Geogating Terms occurred.  
  
The Subscription Agreement will reserve the right to refuse to transact/provide service to customers who attempt to complete the (initial or renewal) subscription transaction in violation of the terms of the Geogating Terms.  
  
As a customer, I expect my initial subscription or subsequent renewal to terminate, under the Geogating Terms of the Subscription Agreement if my sourcing address changes to a country outside of the marketplace of initial purchase.   
  
As a customer, I expect to lose access to the subscription Product content immediately upon determination that I violated the Geogating Terms of the Subscription Agreement.  
  
The Product Lines must follow the Global Tax Business and Operational Guidelines for what local employees can and cannot do in an offshore model. (To be provided by Tax team in Appendix.)|☑|​|​|​|​|​|​|
|4|​|Business to Business|Terms of Use: As a Product Line, I must only offer digital subscriptions for Business use that limit content availability to the period of subscription or trial period. Once a subscription or trial period ends without subscription or subscription renewal, the customer will immediately lose access to any digital content, whether streamed by customer via the cloud and/or downloadable onto a customer’s device. The subscriptions provide unlimited access/content for customers to use, when and if they want to use it.  
  
Geogating Terms:  
As a Product Line, I will include in the Subscription Agreement the Geogating Terms that restricts the geographic marketplace for the transaction and use of the subscription to the SOR and marketplace above in 2.1 (as based on indirect tax sourcing requirements for customer/service/device address).  
  
As a Product Line, my Subscription Agreement’s Geogating Terms will reserve the right of Product Line to terminate the subscription and revoke access to subscription product content, without customer legal recourse, in the event that the (customer/service/device) address changes to a country outside of the marketplace for which the transaction was sourced at the time of initial purchase.   
  
As a Product Line, under my Subscription Agreement, Customer shall immediately lose access to the subscription Product content upon Product Line’s determination that violation of the Geogating Terms occurred.  
  
The Subscription Agreement will reserve the right to refuse to transact/provide service to customers who attempt to complete the (initial or renewal) subscription transaction in violation of the terms of the Geogating Terms.  
  
As a customer, I expect my initial subscription or subsequent renewal to terminate, under the Geogating Terms of the Subscription Agreement if my sourcing address changes to a country outside of the marketplace of initial purchase.   
  
As a customer, I expect to lose access to the subscription Product content immediately upon determination that I violated the Geogating Terms of the Subscription Agreement.  
  
The Product Lines must follow the Global Tax Business and Operational Guidelines for what local employees can and cannot do in an offshore model. (To be provided by Tax team in Appendix.)|☐|​|​|​|​|​|​|
|5|Default currency of customer payments|Default currency of customer payments|As a customer, I must pay for my subscription in the same currencies as the functional currency of the Seller of Record’s Ledger.|☑|​|​|​|​|​|​|
|6|Discovery|Digital Sub Landing page|Customers will be able to find the Subscription Plan information and purchase options on a subs product page (landing page) on Amazon.xx for the selected marketplace.|☑|​|​|​|​|​|​|
|7|Product offering|Plan length options|As a product line, for each of my product offerings that require a unique ASIN, I will choose from these options to offer a paid (hard) subscription plan to customers that   
  
1) renew monthly, or|☑|​|​|​|​|​|​|
|8|​|​|2) renew annually (every year)|☑|​|​|​|​|​|​|
|9|​|Fullfillment|As a customer, when I signup for a subscription my subscription will be fulfilled via only one of the following three fulfillment method options, offered by the product line.   
  
As a product line, I will select exactly one of the below three fulfillment method options to offer and enable for customers signing up for a subscription:  
1. Optimistic - customer gets access to the subscription content before charge success (generally at order completion)|☐|​|​|​|​|​|​|
|10|​|​|2. Optimistic but start on paused - Optimistic after customer completes activities such as linking device or entering emergency address. At order completion, subscription is created in paused state. If the sub is always paused (i.e. never activated), it will cancel after 12 months.|☑|Events that activate the subscription vary for product lines and are described in the custom requirement section.|​|​|​|​|​|
|11|​|Free trial period length|As a customer, I can signup to a 30-day free subscription that I purchase. During the trial window, I can cancel the subscription at any point in time without penalty.   
As a customer, I will need to provide a payment method to enroll in the free trial, but the first billing occurs immediately after the free trial ends and auto-renew is automatically turned on for this subscription.   
  
As a product line, I can only offer a 30-day free trial and I cannot extend the free-trial period.|☑|​|​|​|​|​|​|
|12|​|Free trial hardware entitlement|As a customer, I can signup to a 30-day free subscription _for each device_ that I purchase. During the trial window, I can cancel the subscription at any point in time without penalty.   
As a customer, I do not need to provide a payment method to enroll in the free trial, and the free-trial end after 30 days unless I take the action to sign for for a paid plan.  
  
As a product line, I can only offer a 30-day free trial and I cannot extend the free-trial period.|☑|If this box is checked, details about the entitlement should be provided in section 2 where you can find guardrails to follow for Paved Road compliance.|​|​|​|​|​|
|13|​|​|As a customer, I can signup to a 30-day free subscription _for each device_ that I purchase. During the trial window, I can cancel the subscription at any point in time without penalty.   
As a customer, I will need to provide a payment method to enroll in the free trial, and the free-trial end after 30 days unless I take the action to sign for for a paid plan.  
  
  
As a product line, I can only offer a 30-day free trial and I cannot extend the free-trial period.|☐|If this box is checked, details about the entitlement should be provided in section 2 where you can find guardrails to follow for Paved Road compliance.|​|​|​|​|​|
|14|Promotions and Pricing Updates|Amazon funded promotions options|As a product line, I can only run promotions for my subscription via the following options:  
  
Price promos – Customers sees strike thru pricing and system treats as price override (no discount line item shown at checkout).  
  
Exclusions – Sales promos (where customer redeems/applies a promo code), including sales of promo codes or digital voucher codes by the SORs, are not a paved road use case and not in scope of this BRD.|☑|​|​|​|​|​|​|
|15|​|Change name or price|As a product line, post-launch I am able to change the name or price of the subscription, and the new name or price will go-into-effect on the date of their next subscription renewal.|☑|​|​|​|​|​|​|
|16|Payment related|Grace Period|As a customer, when my payment method gets declined, I expect my subscription will "soft cancel" for either 3- or 25- days period while Amazon retries the credit card. During the soft cancel period, I am not paying but I can still access the benefits. Afterwards, the subscription is "hard cancel" and I no longer have access to my benefits.  
  
As a product line, I choose to set 3 as the "soft cancel" or Grace period duration length.|☐|​|​|​|​|​|​|
|17|​|​|As a product line, I choose to set 25 days as the "soft cancel" or Grace period duration length.|☑|​|​|​|​|​|​|
|18|​|Payment methods|As a product line, I can choose one for more payment methods supported for the targeted marketplace for this launch.  The paved road payment methods are covered in the Payment Requirements Doc for each SOR listed above and added to the Appendix.|☑|Paved Road Program Supported Payment Methods [wiki: Device_subscriptions_and_bundles / PRPaymentMethods]|​|​|​|​|​|
|19|​|Cancel and related refund options|As a product line, I must offer one or both of these cancelation options to my customers  
1. Customer can turn off auto-renew, in which case the subscription gets cancelled at the end of the current billing period.|☑|​|​|​|​|​|​|
|20|​|​|2a. (For monthly plans) From YMS screen customer can cancel now, in which case the subscription gets cancelled immediately and the customer receives a prorated refund for the remainder of the unused time of the current billing period. The customer will receive the prorated refund within 5 business days of the cancelation. All refunds go back on the original payment instrument in the currencies covered by the selected SOR.|☑|​|​|​|​|​|​|
|21|​|​|2b. (For annual plan) From YMS screen customer can cancel now, in which case the subscription gets cancelled immediately. If a customer uses any amount of a month (e.g. their billing cycle is on the 15th and they cancel on the 16th, totaling 1 day used), then we consider this month used and it is not refunded. Annual plans offer prorated refunds of the total amount of the subscription divided by 12 based on months used. All refunds go back on the original payment instrument.|☑|​|​|​|​|​|​|
|22|​|Chargeback|As a customer, I will always be able to request chargeback on a credit card transaction of my subscription, which means the charge is returned to my payment card after I successfully dispute the transaction. Chargebacks must be initiated by the card issuer on behalf the cardholder. Any time I request a chargeback, the subscription gets cancelled (if it's not already cancelled).|☑|​|​|​|​|​|​|
|23|Subscription Management|Refund without cancellation|As a product line, I have the option to provide customers a prorated or full refund even if customer did not cancel subscription. All refunds go back on the original payment instrument. If refund to the original payment instruments fails, then issue Amazon gift card to the customer. The gift card can be redeemed for Amazon retail purchases.|☑|​|​|​|​|​|​|
|24|​|Auto-renewal|As a customer, I expect my subscription plan will automatically renew at end of subscription period, unless I turned off auto-renew. My payment method on file will be charged immediately at auto-renewal and I will have access to the subscription content while payment attempt takes place. I can turn off auto renew (cancel at the end of billing cycle) in Your Memberships & Subscriptions page.   
Exception: marketplaces that do not allow auto-renewal are listed in 3.1.3.|☑|​|​|​|​|​|​|
|25|​|Upgrade and Downgrade|As a customer, I can upgrade or downgrade between monthly vs annual subscription, or between available tiers (e.g. Basic vs Pro) by taking two actions - 1) cancel my original subscription, 2) subscribe to the new subscription. A refund will be issued from the first action if I cancel before the billing cycle ends, and future billings will be based on the price of the new plan which I select for the second action.|☑|​|​|​|​|​|​|
|26|​|Transactional lifecycle Emails|As a customer, I will receive email notification after order is placed_ \(as order confirmation_, whenever there is any change to subscription (payment failure, cancellation, plan changes), when there is payment failure due to hard decline, before the renewal of the subscription, and when I cancel the subscription.|☑|​|​|​|​|​|​|
|27|​|YMS|As a customer, on the Your Memberships and Subscriptions (YMS) page on Amazon.XX, I see a my subscription widget with basic functionalities such as view subscription state, change payment method, cancel subscription, I see my tax invoice (in countries where required), and for device subscription, I can attach my device.|☑|​|​|​|​|​|​|
|28|Acquisition channels|Acquisition channels|As a product line, my acquisition channel for subscriptions is limited to amazon.xx on mobile web as well as desktop.  
The following acquisitions are excluded from the paved road use case:  
i. In-App Purchases  
ii. Fuse purchases|☑|​|​|​|​|​|​|
|29|Checkout|Device Sub Checkout and Thank you CX|As a customer, I expect to be able to view a_ vanilla \(not including custom features\)_ checkout CX on amazon.xx retail site that includes the recurring price, T&Cs, and payment selector. After signing up for the subscription, I will see a thank you page with instructions to activate and/or use subscription benefits. Checkout and Thank CX is only available on amazon.xx desktop web and mobile web.  
  
If my purchase is successful, I will get a thank you email and my payment method will be billed immediately.  
If my purchase is unsuccesful, I will not be charged and the sub is not activated.|☑|​|​|​|​|​|​|
|30|​|Tax Calculation|1. As a customer, I expect my digital subscription tax to be calculated based on the applicable tax laws of the country in which I am a resident, which will be based upon the billing address that I provide at the time of initial purchase, unless otherwise required by law.   
2. Upon subscription renewal billing (monthly or annual as applicable), any address changes made by customer will be reprocessed for the new tax calculation.  
3. As a Product Line, I am required to consult with Tax Planning (as applicable) before launch to ensure that the product launch and customer tax calculation follow applicable tax sourcing guidelines (e.g., whether the product sourcing must be tied to the customer’s billing address, the location of the device used, or the service address, etc.).  
4. As a customer, depending on my marketplace, I expect to receive different indirect tax treatment for my subscription (e.g., US and CA markets will show US/CA price + applicable sales tax, whereas other above listed markets will show the VAT inclusive price). The details are in the TRD for the marketplaces covered by this BRD.|☑|​|​|​|​|​|​|
|31|​|Geo-gating options|1. As a Product Line, I am required to: (i) request that the customer confirm their address at the time of subscription renewal for transactions sourced to a set customer address (e.g., billing or shipping); and (ii) use a product feature that pings the device location or service address as applicable) for transactions sourced to the device location or service address.|☑|​|​|​|​|​|​|
|32|​|​|2. As a Product Line, my default geo-gating feature will immediately revoke customer access to the digital subscription product if my customer deviates from the location for which the transaction is initially approved in violation of the Geogating Terms (as determined when the customer updates their address on renewal or the Product Line software pings the device or location address as applicable).|☑|​|​|​|​|​|​|
|33|​|​|3. As a Product Line, I will restrict customer sales through the SOR for the marketplace geography in alignment with Section 4.1 of the BRD and according to the Tax Planning sourcing requirements set forth in my pre-launch consultation with those teams. As a product line, I must choose exactly one of the following geo-gating options:   
1) Country of Residence,|☐|​|​|​|​|​|​|
|34|​|​|2) Device Location, or|☐|​|​|​|​|​|​|
|35|​|​|3) Billing Address|☑|​|​|​|​|​|​|
|36|Sub Activation and Billing|Activation and billing|As a customer, I will not be charged for a subscription until I activate my subscription. I will get an individual transcation for each subscription plan that I have on separate billing cycles that correspond to the purchase dates of each plan.  
  
Activation requirements differ by the Sub. Examples are in column E.|☑|Activation examples: Blink requires attaching subscription to a device or location and linking of the Amazon and Blink accounts.|​|​|​|​|​|
|37|​|Activation steps on YMS|As a customer, I will be able to perform the necessary steps to activate subs in YMS. The specific activation events are tenant specific and out of scope for the Paved Road.|☑|​|​|​|​|​|​|
|38|Customer service|A.com customer service|As a Amazon CS agent, I can   
1. view these Subscription related details: Status, Start Date, Auto-renewal setting, duration of the Sub, ASIN, Seller, Payment Method, Payment Type, Charge, OrderID, SubscriptionID, Payment History and Status History.   
2. change the Auto-renew setting upon customers' requests, in which case the subscription gets cancelled at the end of the current billing period.  
3. cancel and refund the subscription upon customers' requests. The requirements under the sub-category of "Cancel and related refund options" and "Refund without cancel" apply to this agent-initiated refund. If refund to the original payment method fails, agent can issue Amazon gift card to customers to be used on Amazon retail purchases.  
4. change to another supported payment method for the Subscription (see PRD), upon customers' requests.|☑|​|​|​|​|​|​|

#### 3.1.3 Marketplaces Specific Paved Road Features 
||A|B|C|D|E|F|
|---|---|---|---|---|---|---|
|1|Table 3: Marketplace Specific Features|​|​|​|​|​|
|2|Marketplaces|Category|Use Case|Description|​|**Supplemental Information  
**|
|3|MX|Payment related|CVV|As a customer when I add a new card as payment type during digital sub purchase and management, I will be required to enter the CCV code to verify in real-time new card. Upon a successful verification, the card will be visible in my wallet, and if verification fails I will have the opportunity to try entering another card.|☐|​|
|4|​|Legal|Local phone number for Warranty Support|As a customer, I would need a Mexican based phone number to call for warranty support**. **TBD on where this is displayed.|☐|​|
|5|EU|Payment related|MFA|As a product line, I need to surface the MFA payment challenge during the Sub checkout (Order placement & Thank You Page) and Sub management (Your Membrship and Subscription) when a customer selects, changes to or adds a EU payment method.   
  
As a product line, I need to surface the MFA payment challenge when the customer upgrades the subscription, or if the price of subscription changes for a renewing customer (base price or for tax reasons).  
  
As a customer, if I fail the MFA challenge, it is considered a Payment failure and my sub is cancelled accordingly to the Grace Period offered by the Sub provider. I will see notification that I have failed the MFA challenge during checkout. In addition, during the grace period, I will seee the notification on the YMS and Your Payments Page on Amazon.   
  
  
I will receive an email notification 1) when I fail the MFA challenge during subscription checkout, and 2) that Subscription is canceled when I fail to address the MFA challenge within the grace period.   
  
MFA authentication is not initiated when customers use non-EU payment methods.   
  
The Multi-Factor Authentication (MFA) regulation rules are documented in [wiki: DigitalPayments / EUMFA].|☐|​|
|6|​|​|Direct Debit Fraud Provention|As a product line, I request that all refund requsts on Direct Debit transactions delayed by 7-13 days. During this extended window, if the bank processors issues a "failure after success" event, place the subscription in "Grace Period" as a result of Payment failure; otherwise proceed with the refund.   
  
Direct Debit is a non-guaranteed electronic funds transfer payment method used in EU region.|☐|​|
|7|​|​|[BE ] Bancontact for BE|As a customer with billing address in BE, I will be able to purchase my digital subscription with Bancontact payment method.|☐|Target delivery: Oct 2023   
  
This is included in the PRD for BE.|
|8|​|​|[Netherlands] iDEAL|As a customer with billing address in the Netherlands, I will be able to purchase my digital subscription with iDEAL payment method.|☐|Target delivery: Aug 2023   
  
This is included in the PRD for EU.|
|9|​|​|[DE][BE] CVV|As a customer when I purchase a digital sub, I will be required to enter the CVV code to verify in real-time. Upon a successful verification, the card will be visible in my wallet, and if verification fails I will have the opportunity to try entering another card.|☐|​|
|10|​|Language support|BE language support|[BE] We need to support primary language for marketplace Amazon.com.be (Dutch,nl_NL ). Order confirmation emails and quick-start/onboarding emails must be provided in local language French,fr_FR, German, de_DE, and English,en_GB).|☐|Target delivery: Oct 2023|
|11|​|​|The rest of EU language support|[the rest of the EU] We need to support primary language for marketplace (https://www.amazon.de/ for Deutsch , [amazon.fr](http://amazon.fr/) for French, [amazon.es](http://amazon.es/) for español - ES,https://www.amazon.it/ for Italian, [amazon.nl](http://amazon.nl/) for Dutch, [amazon.co.uk](http://amazon.co.uk/) for english UK)|☐|​|
|12|​|Subscription management|[DE] Cancel subscription via 2-click|As a product line, I must allow DE customers to cancel the subscription via Amazon.de '2-click cancel' portal.|☐|​|
|13|AU/NZ|Checkout|Price display|As customer whose billing address in NZ, I want to see prices displayed in NZD at Landing page and in Order Summary before checkout**.  **|☑|​|
|14|​|T&C|​|AU legal team is to review the guardrail in Paved Road. If there is any marketplace specific guardrails, they will be added here. The exact T&C will be produced by the Blink Legal team.|☑|​|
|15|JP|Payment related|Payment method|As a customer with billing address in JP, I will be able to purchase and renewal my digital subscription with Mobile Carrier Billing, a payment system in JP.|☐|​|
|16|CA|Sub management|Auto-renewal|Customers who have the billing address in 'Quebec' & 'Newfoundland and Labrador' have Auto-Renew turned off for all plans, and will not receive the standard "Auto-Renewal" email.    
  
To renew the subscription, these customers are required to manually renew in the Your Memebership and Subscription before the subscription expires.   
  
If the Subscription expries before renewal, these customers need to re-purchase the subscription and perform the required steps to activate the new sub.|☐|​|
|17|​|​|Customer notification requirements|Customers located in 'Quebec' & 'Newfoundland and Labrador' provinces must receive a customized 'expiration email' 60 days in advance of their annual subscription expiring.   
  
 Email must contain:  
 1. An alert their subscription will expire  
 2. The date the subscription will expire  
 3. An ingress to YMS for them to extend their subscription|☐|The complete content of the email varies by each product line, and will be added in the Custom Requirement section.|
|18|​|​|​|Customers who have the billing address in 'Ontario' province must receive an email alert 30 days in advance of their annual plan's renewal event|☐|​|

#### **3.1.3 Subscription cost model \(s\)   
**
||A|B|C|
|---|---|---|---|
|1|Table 4: Subscription Cost Model|​|​|
|2|Paved Road Cost models|Description|Necessary and acceptable for my subscription launch?|
|3|Cost model - 3P Direct variable costs (non-royalty) i.e. the  
services payment model|As a Product Line, I may incur costs from third parties for the following approved transactions:   
i. Support Services (e.g., call centers) As a Product Line, any third-party transactions I incur must be through the SOR for which I will do business in accordance with Section 2.1 of the BRD.|☐|
|4|Cost model - Transactional royalties (Fixed or Rev Share)|Transactional royalties based on rev share (% of List Price or Our Price), or fixed amount per unit. The % for rev share is configurable, and the fixed amount per unit is also configurable. For rev share, we only offer a two way split in which X% is allocated to Amazon and 100-X% is allocated to the Vendor. We always clawback in circumstances when there's full or partial refund, and charge reversal (aka chargeback). Based on the contract with the 3rd party, Amazon is contractually liable for the full royalty when the content/subscription is sold (on successful charge).  
  
Out of scope for paved road: Fixed license fees, produced content, Minimum Revenue Guarantee, Tiered Royalties, and Recoupable Advances.  
  
3P content acquisition will only use rev-sharing Multiparty SOR payors (i.e. all payors exploiting/benefiting from the content will directly pay the 3P for that content) in 2.1, with *royalties* and *services* as payments models both in scope. Any other payment model is outside of this scope and will require custom feature evaluation pre-launch with Tax Planning for approval.|☐|

#### 3.1.4:Out of scope for Pave Road 
|Table 5: Out of Scope for Paved Road|​|
|---|---|
|Category|**Out of scope features**|
|Business Model|Bundles with subs are out of scope.|
|​|Selling subscripition on Amazon Retail (i.e Unified ordering pipeline) is out of scope.|
|​|Fixed license fees, produced content and Minimum Revenue Guarantee are out of scope.|
|​|Multi-tier of revenue spliting (ex: "70/30 split for first $500 sales. then it’s 80/20 split afterwards") is out of scope.|
|​|Recoupable advances (ex: advancing the payment to developer) in Revenue Share model is out of scope.|
|Payment Related|Multi-tender payment types are not available at checkout.|
|​|Retro charge is out of scope.|
|​|Giftcards/FoodVoucherCard, and any payment types not covered in the corresponding PRD are out of scope.|
|Customer Service|Paved road assumption is that existing CS teams and intercompany charges already exist for the launch and No new teams are to be setup to support CS.|
|Promotions|Promotions other than a sales price reduction is out of scope|
|Third party channel|In-app purchase|
|​|Selling on third party through Fuse|

### 3.2 Custom Requirements 
[💬](#comment-16)Custom use cases are unique to this launch and need to go through the compliance evaluation process.
#### 3.2.1 Business requirements that are specific to X \(_PL input_\)
These business requirements are unique to the business but not specific to digital Subscription.
|Priority|Use case|Amazon|Blink|Blink App|
|---|---|---|---|---|
|P0|Set up a Blink device|​|​|X|
|P0|Customer service Agents can provide a trial in 30 day  increments 3 times per account. Customer Service Managers can extend trial  for unlimited days in 30 day increments.|​|​|​|
|P0|Customer service Agents can provide a trial in 30 day increments 3 times per account. Customer Service Managers can extend trial for unlimited days in 30 day increments.|X|X|​|
|P0|Blink has specific business rules on Upgrade / Downgrade, Auto-attach.|X|​|​|
|P0|Relying only on a 1:1 COR to Marketplace mapping instead. For example, any customer with a CA COR can shop on [Amazon.ca](http://amazon.ca/), DE COR can shop on [Amazon.de](http://amazon.de/), and so on. Mapping definition for supported COR↔MP is below. - Blink/Ring Subscriptions: COR/PFM Simplification [Quip doc X9ZdAIyfXabj]|X|​|​|

#### 3.2.2 Digital subscription use cases & business rules that are specific to X****\(_PL input\) _
These digital subscription requirements are unique to the business.
||
||
||
||
||
||
||
||A|B|C|D|E|
|1|​|Priority|Category|​|Use Cases and Custom Rules|
|2|​|P0|COR|Subscriptions can only be purchased in the user’s  marketplace based on the Country of Record (COR) set in their Amazon account.  If a customer navigates to a Blink subscription PDP outside of their Amazon  COR, they will see a banner directing them to their country specific PDP, if  one exists. Otherwise they will be informed subscriptions are not available  in their country yet. See Blink/Ring Subscriptions: COR/PFM Simplification [Quip doc X9ZdAIyfXabj] for full requirements on marketplace rules.|Subscriptions can only be purchased in the user’s marketplace based on the Country of Record (COR) set in their Amazon account. If a customer navigates to a Blink subscription PDP outside of their Amazon COR, they will see a banner directing them to their country specific PDP, if one exists. Otherwise they will be informed subscriptions are not available in their country yet. See Blink/Ring Subscriptions: COR/PFM Simplification [Quip doc X9ZdAIyfXabj] for full requirements on marketplace rules.|
|3|​|P0|Email Triggers|****ANZ-specific legal requirements:****|****ANZ-specific legal requirements:****  
We can’t explain features  offered with the Blink subscription plan located in trial and  transactional emails.  
All _hyperlinks must be  to a support/help page such as _[__https://support.blinkforhome.com/en\_US/plan-management/purchasing-a-blink-subscription-plan-through-amazon__](https://support.blinkforhome.com/en_US/plan-management/purchasing-a-blink-subscription-plan-through-amazon)__. The hyperlink **cannot **be to the  Amazon or Blink homepage or a page where customers can buy a subscription,  as this is technically marketing content.__  
  
Modify verbiage and only send 2 trial emails (Welcome + 2 day remaining of trial) due to content. Include Content Card + In-App Banners.   
Content Card, in app, Braze timelines (legal to check, timelines for braze)  
 Banner Live, active in app (legal to check)  
 Welcome Intro Email  
 2 days remaining-click here to learn more email|
|4|​|P0|Upgrade and downgrade rules|​|Blink subscribers must be able to cancel and upgrade within Your Memberships & Subscriptions interface on launch of the subscription offering. This is at parity with the planned Ring and Blink US subscription purchase on Amazon.com [internal link removed: site]. Customers can upgrade by attaching a Plus subscription to where there was previously a Basic subscription, or by moving a device with a Basic subscription to a location which already has Plus.|
|5|​|P0|Upgrade and downgrade rules|​|1. Customer can upgrade subscription tier from Blink Basic to Blink Plus. In this case, any existing Blink Basic plans are automatically cancelled during the upgrade. Refund will be issued for any unused periods prorately on cancelled basic plans.  
 2. A customer can only have one plus plan but can have multiple basic plans.|
|6|​|P0|Price promo rules|​|Customer with active Plus Plan will receive 10% automatic discount on Blink products sold on Amazon.|
|7|​|P0|Eligibility (Amazon site)|​|Customers with eligible location (Plus) or eligible location + device (Basic) can attach a plan during checkout on Amazon.|
|8|​|P0|Device auto-attach|​|As a customer I can attach the subscription purchased from Amazon to a device if a Device-specific account (ex: Blink, Ring accounts) is linked to the Amazon account and the devices are set up. This step will be skipped on Amazon under the following conditions: Device-specific account and Amazon accounts are not linked, there are no devices set up on the Device account or the customer wants to skip.|
|9|​|P0|Account Linking to Amazon|​|As a customer, to activate a device subscription that I purchased on Amazon.xx, I need to link my device-specific account (ex: Ring /Blink account) to my Amazon account on Amazon.xx.  
 When I unlink these accounts, the subscription is paused. If it is not reactivated within 12 months, my subscription is canceled with any remaining balance sent as a refund to the original payment method.|
|10|​|P0|Payment Methods|​|As a customer, I expect to use Visa,  MasterCard, and American Express as a payment method to purchase a Blink  Subscription.|

#### 3.2.3: Out of Scope \(_PL input\) _
Not Applicable.
## [💬](#comment-17)5. Project Milestones__
[Placeholder for relevant content from Project TPM. This is not required for compliance assessment to start..]
​
TPM: [Quip doc MCK9EAjafS1]Tetiana Petrenko [Quip doc MCK9EAjafS1]
|Milestone|Owner|ETA|
|---|---|---|
|BRD/TRD/ARD ready|Blink PM/Tax/FBI|Q1 '24|
|PBO onboarding complete|PBO|Q1 '24|
|Accounting dev configs created|FRK|Q2 '24|
|Digital subs platform dev-complete|DST|Q2 '24|
|VAT invoicing onboarding complete|DST|Q2 '24|
|E-mail templates created|Blink Marketing Dev|Q2 '24|
|Beta functional testing complete|Blink QA|Q2 '24|
|Gamma functional testing complete|Blink QA|Q2 '24|
|UAT complete|Blink/DST/FRK|Q2 '24|
|Go/NoGo|Blink|Q3 '24|
|Launch|Blink|Q3 '24|

## 6. High-level end to end architecture diagram 
[Placeholder for relevant content from DST tech team. This is not required for compliance assessment to start.]
​
DST will perform technical deep dive and assessment (including risks and dependencies) upon the completion of this BRD and sign-off by business and compliance teams.
## Appendixes 
****Blink Subscription Tenets \(unless you know better ones…\):****
* Blink  Subscription Plans provide customers with a greater sense of security,  peace of mind, and convenience compared to the free offering.
* Blink  Subscription Plans don’t impede innovation or improvements for  non-subscribers. We obsess over delivering the best customer experience  and work vigorously to earn trust amongst all customers, subscribed or  not.
* Subscribing  to a Blink Subscription Plan should be as easy as purchasing a Blink  device on Amazon Marketplace.
* We  will build subscription services to scale that are fast, stable, and  reliable.
* We  re-use services and technology when available to execute quickly, but are  not afraid to innovate when necessary to deliver the best experience for  our customers.
* We  will experiment. We will not be afraid to change aspects of the service within  geographies or across geographies.
****Learning: ****Based off of our previous subscription development and launches, we have gathered the following learnings which will be applied to ANZ and future subscription launches:
* Missed  Payment Method requirements led to deferral of DE/NL and scope change in  FR: Direct Debit fraud prevention requirement was communicated too late  making it impossible to accommodate the necessary work for 1/30. We  realized we were missing support for a popular payment method iDEAL in NL  2 weeks before launch on 1/30. We found out late that AmEx in France had  accounting automation gap and had to be dropped from the list of supported  payment methods.
* Launching  Devices with Subscriptions: when expanding to a new geography, both  hardware and subscriptions have to launch at the same time. During MX  launch, regulatory compliance requirement delayed hardware launch and  forced subscription program target date to also slip causing planning  churn. To increase schedule predictability, we recommend to define  subscription program scope as “ready for launch” to include tech stack set  up, UAT, content preparation, and leave the minimal subs launch steps for  later when hardware is ready for launch.
* Documentation  and Version Control of emails: email requirements which multiple version  of requirements documents made it challenging to track changes. We will  use a version control system in Figma moving forward to maintain a single  source of truth for email requirements.
****Blink Minimum Lovable Product \(MLP\) \(unless you know better…\): ****At minimum, our MLP must deliver a 4+ star rated product experience with customer experience and engagement on-par with our global averages for the equivalent hardware/software products.
* ****Device  Launch Strategy****. We will prioritize launching  WW top-selling Blink programs in our core segments (Wireless Outdoor,  Wired Indoor, Video Doorbell). Due to (i) Differing opportunity sizes for  product types in each country (e.g. doorbell versus indoor camera) and  (ii) The varying levels of localization lift based on local requirements  (e.g. LFR tuning, plug adapters), we will curate our launch portfolio on a  per country basis. To maintain Blink’s core differentiation, we will focus  on (1) Blink’s two-year battery life programs (e.g. Sedona), followed by  (2) Our price-leading programs (e.g. Hawk) however, we will utilize our  understanding of the local customer to ensure that our assortment plan  meets the local needs (e.g. doorbells may not make sense in a country  where the majority of the population rent/apartments). We will seek to  expand Blink’s range over time, ensuring that our hero products are  represented where possible. We will prioritize ‘next generation’ programs  when launching a net new locale, minimizing churn/duplication of effort  with internal Blink teams, and ensuring customers have access to the  latest generation hardware.
* ****Clear  Subscription Communication. ****We  will ensure subscriptions are available from day 1 of product launch, to  provide customers a positive experience and minimize customer confusion.  We will utilize learnings from our CA and EU6 subscription development, to  ensure that customer communication and experience for Blink’s storage options  minimize confusion and maximizes functionality.
****Localized Customer Experience. ****The MLP for new country launches is centered on a localized Blink customer experience which includes compliance with local laws/regulations, local cloud infrastructure, language support (Packaging, App, CS resources, FAQs), ease of purchasing Blink products (Tier-1 Offline retail assortment, 2-day Prime shipping), operations/reverse logistics processes, and competitive everyday/promotion pricing.********We maintain Blink’s core brand tenets of (i) Best in-class battery life, (ii) High quality, affordable products, ‘Buy More, Save More’, (iii) Products that are easy to set up and use, (iv) Works with Alexa (where feasible) and (v) Channel parity. We will ensure that Blinks business is prepared to support a new country from all angles, ranging from seamless reverse logistics support to localized Blink customer service.
​
​
​
> Migrated to Pippin by @jakohler on 2026-08-21 —
> view in Pippin [internal link removed: pippin]
> . This Quip doc may be out of date.


## Comments

### Comment Thread 1 {#comment-1}

> TRD link, ARD link

Aria Chen: TRD link- https://quip.com/ADN9EALGbMU

ARD link - https://quip.com/VNT9EA1UcUW

### Comment Thread 2 {#comment-2}

> Device section (see separate ANZ Device launch BRD)

Molly Lamb: I am confused as to how devices is no longer in scope?

Aria Chen: device lunch plan was originally included in the device section. Since it's a sub BRD, we took out the device section. there will be a separate ANZ device launch BRD.

Lori [C] Stone: As subs will always have refunds, dunning, chargebacks and other 'standard' lifecycle events, those events will be included in the ARD and JEMs, regardless of their specific mention or not in a BRD document

Aria Chen: we took out these these sections due to the new template required and thought it will be covered by the ARD. Thanks for confirming they will be included

### Comment Thread 3 {#comment-3}

> 2. Abou

Dani Cifelli: Should there be a description in this section about the Blink business and the product offering?

Aria Chen: as discussed during the call, this BRD is only for ANZ subs launch. adding Blink business and general product offering is not necessary.

### Comment Thread 4 {#comment-4}

> What's new with ANZ subscriptions versus US?

Aria Chen: https://quip.com/ADN9EALGbMU to confirm with AUS tax team to see if there will be any issues checking out only with AUD.

### Comment Thread 5 {#comment-5}

> Offline Assortment

Lori [C] Stone: Is this launch expected to include offline sales of subscriptions? Or hard bundles with subscriptions included? Those items are not within the scope of what accounting was expecting.

Molly Lamb: + 1 for Tax re: offlinge sales

Aria Chen: no. this launch will not include offline sales of subs. there won't be any bundles sub sales with devices either. So this paragraph here only refers to devices. made it clear in the introduction section that this launch is only targeting sales on A.com

### Comment Thread 6 {#comment-6}

> ANZ sale

James Eaton: Who are the ANZ sales team and where are they located?

### Comment Thread 7 {#comment-7}

> Offline: 110k)

Lori [C] Stone: Same question as above - offline subscription sales in scope? Or just devices being sold offline?

Aria Chen: confirmed with https://quip.com/cFH9EAUc2VY that no offline subs sales as we don't want revenue share at point of sales. So the numbers here are only for devices (hardware).

### Comment Thread 8 {#comment-8}

> onar Migration

James Eaton: What is the Sonar Migration?

Aria Chen: The Sonar migration is part of the S-Team goal to revamp the look and feel of emails sent from the Amazon.com domain and push notifications sent through the Amazon mobile shopping app. This is their Wiki. [wiki: Sonar]

### Comment Thread 9 {#comment-9}

> Transactional emails

Dani Cifelli: I would move this to a separate line so that it is clear that these points are for transactional emails only

Aria Chen: moved

### Comment Thread 10 {#comment-10}

> DCCS

Aria Chen: Who is responsible for the record keeping - Ring or DST?

Meng Yang: Ring Billing team is managing the trial periods for Blink customers.

### Comment Thread 11 {#comment-11}

> trial entitlements

Rebecca Sheppard: we should partner with him to define it technically logic is product owned, but for this launch we'd want to mirror previous (my guess) but worth debate with Ben on improvements/lessons learned

### Comment Thread 12 {#comment-12}

> included for reference

Jason Yankow: this seems superfluous info and is not necessary

Aria Chen: this table gives context of pricing for other regions. therefore, we decided to keep it here.

### Comment Thread 13 {#comment-13}

> % of Total Transactions From Prime AU from 1/1/2023 - 12/31/2023 (BRS P&C)

Gowtham Sundararajan: PSR is Payment Success Rate so in the below image 91.67% of the transactions were successful and this is not the volume.

Aria Chen: https://quip.com/PJP9EALLlkx as discussed in the call on 1/2/2024. Updated below tables to show % of total volume

Gowtham Sundararajan: Looks good https://quip.com/VZG9EAJOC49, can we remove or hide the PSR, Successful and Failed trans columns? Does it bring value to the BRD and the decision we are trying to make?

Also consider removing GL, ServiceProviderID columns and add the dashboard link that we went through this morning, for leadership reference

Aria Chen: https://quip.com/PJP9EALLlkx removed the unnecessary columns. can you please provide the link to the dashboard?

Gowtham Sundararajan: sent in private chat

Aria Chen: Thanks for providing the link. but we won't site the data source for the BRD. it's more for us internally knowing where and how to get the data that we needed.
👍 1

### Comment Thread 14 {#comment-14}

> Blink CS Managers

Molly Lamb: Where do Blink CS managers sit?

Aria Chen: they all sit in US (New England areas.)

### Comment Thread 15 {#comment-15}

> 2.8 Term

Aria Chen: The final set of T&Cs won’t be ready until closer to launch. Used US T&Cs as placeholder for now

### Comment Thread 16 {#comment-16}

> Custom use cases

Jason Yankow: what about 12 month pause expiries? will you be refunding customers after 12 months of a customer paused sub? If so, it should be included here

Lori [C] Stone: Agreed, unless explicitly told otherwise in this BRD, the ARD will have accounting requirements over 12 month pause refunds, which is a blink standard in other geos. If the business decides to not provide 12 month pause refunds in AU/NZ, the BRD must address what is to be done to close out deferred revenue on paused subscriptions.

Aria Chen: https://quip.com/VNT9EA1UcUWhttps://quip.com/fVa9EAqzUPk confirmed that after 12 months, we will cancel the plan and refund them. see table in 3.2.2 table below, row #9

### Comment Thread 17 {#comment-17}

> 5. Project Milestones

Tetiana Petrenko: https://quip.com/JAX9EA6rG1T Cindy, I think this should be part of the paved road

vast majority of onboardings is going to include exact same steps to complete


### Other Comments

> Thread 1

Aria Chen: To delete

---

> Thread 2

Aria Chen: https://quip.com/VZG9EAJOC49 to add SquareTrade detail

---

> Thread 3

Aria Chen: https://quip.com/VZG9EAJOC49 to confirm the pricing

---

> Thread 4

Aria Chen: https://quip.com/VZG9EAJOC49 to confirm the acct flow.

---

> Thread 5

Aria Chen: https://quip.com/VZG9EAJOC49 to meet with Blink CS team to add

---

> Thread 6

Molly Lamb: As previously communicated, Tax will need to see the updated T&C's when available.

---

> Thread 7

Meng Yang: Related to the line above, DST and underlining offer and pricing systems does not have the capability of supporting multiple currencies for subscription offer yet. The effort to properly support it would be XXL multi-org effort. This was marked as P1 in previous confluence version of BRD
👍 1

Gowtham Sundararajan: ACCB (Amazon Currency Converter Buyer) is out of scope for PR

Aria Chen: https://quip.com/ADN9EALGbMU to confirm with AUS tax POC to see if there are tax related issues

---

> Thread 8

Hesham Darwish: Is this accurate? It seems to me that this is only B2C

Aria Chen: box unchecked

---

> Thread 9

Arindam Mukherjee: Do we have a mock on how the subscription price needs to be displayed in SPP page with both currencues ?

---

> Thread 10

Hesham Darwish: Interested to understand when will the subscription will start as paused vs not?

Lori [C] Stone: I think this should be one choice or the other? Blink standard is the 2nd option, I believe.

Aria Chen: updated to 2nd option

---

> Thread 11

Jason Yankow: Is the warranty cost only applicable to the device or is the sub also covered?

Tetiana Petrenko: How do you break a sub? :D

Extended warranty is an added perk for subscribers on the devices linked to the sub.

---

> Thread 12

Jason Yankow: can all 3 options be checked?

Molly Lamb: Geogating should be one of the three. Tax Engine will require this information.

Aria Chen: it will be based on "Billing Address", unchecked the other 2 boxes.

---

> Thread 13

Molly Lamb: This is a 3P offering through Square Trade, correct? Per the information you provided, it sounded like Square Trade will be the SOR for this and be responsible for handling the warranty if the customer claims any benefit. The information provided was specific to the US offering, have you been able to confirm that it will function in the same way for AU/NZ customers? Specifically, we want to understand if Square Trade is the SOR and how that is messaged to the customer (on the website and via the invoicing)

Aria Chen: https://quip.com/VZG9EAJOC49 to confirm if ANZ will have extended warranty

We do not offer extended warranty

---

> Thread 14

Arindam Mukherjee: From Accounting Prospective, How does extended warranty impacts digital subscription revenue? I believe this is already supported in US marketplace today.

---

> Thread 15

Hesham Darwish: China Union Pay was mentioned as a P1 above and P0 here.

Aria Chen: took out CUP as it's changed to NP above

---

> Thread 16

Lori [C] Stone: Given the length of time until launch, it may save time overall (ie UAT effort) to include China Union Pay as P0.

Tetiana Petrenko: CUP support is a very long pole on the DST side (12-18 months if I remember right). Supporting it does not fit in ANZ launch timeline.
👍 1

Aria Chen: changed CUP to N/A. revised the CUP section below

---

> Thread 17

Lori [C] Stone: Ring is not particularly comparable, sales are done thru Stripe, not Amazon systems.

Aria Chen: Ring moved the subs sales to stripe recently but still keeps the device sales on a.com. therefore, i think we should keep it here.

---

> Thread 18

Arindam Mukherjee: What is the expected behavior in the SPP page? Are we planning to display both AUD and NZD currencies ? or just AUD?

https://quip.com/VZG9EAJOC49 Just to clarify, In SPP page we expect to display subscription price in both AUD and NZD currencies irrespective of the customer's billing address? However we will only allow checkout using AUD currency but Tax% will be calculated based on the customers' billing address.

For 1 , we should create add a custom requirement for SPP page to display price in both currencies.

Aria Chen: https://quip.com/MFS9EA56RUj as discussed in the call on 1/2/2024. We all agreed the checkout CX page to be AUD pricing and checkout only without any rate conversion.

---

> Thread 19

Gowtham Sundararajan: https://quip.com/ADN9EALGbMU can you confirm Blink team is advised to use this SOR and we are good to launch using this?

---

> Thread 20

Gowtham Sundararajan: why is both of this selected?

Aria Chen: unchecked the second box

---

> Thread 21

Lori [C] Stone: Shouldn't this be one choice or the other? I believe 25 day is the blink standard in other geos.

Aria Chen: unchecked the top box

---

> Thread 22

Lori [C] Stone: Not sure this is exactly true as written. If a customer has a blink basic, purchases a plus, then moves the device that was on the basic to the plus, the system will automatically close the basic plan and refund the customer. Other than that, I am unaware of any other type of automatically cancelled plans.

Aria Chen: https://quip.com/fVa9EAqzUPk your understanding is correct. updated the paragraph.

---

> Thread 23

Lori [C] Stone: To the best of my knowledge, when a customer with a basic plan purchases a plus plan, then moves their device that is on the basic plan to the plus plan subscription, a refund for the prorated amount of the basic plan IS being issued to the customer.

---

> Thread 24

Aria Chen: to confirm by https://quip.com/YWT9EAWaLn6

Mark Fletcher: https://quip.com/VZG9EAJOC49 confirmed correct, prices are the same as Ring. Please ensure NZ are charged in NZ dollars , pricing should be same Basic $4.95 NZD / $49.95 NZD Plus : $15 NZD $150 NZD

Aria Chen: https://quip.com/YWT9EAWaLn6 as discussed through slack, we are targeting to show and allow checkout to be only in AUD, which is not foreign to NZ customers today. So we will not show NZD pricing.

---

> Thread 25

Aria Chen: https://quip.com/fVa9EAqzUPk i moved this scenario up and delete the line so your original comment was gone. you are right. We refund the customers partially when they upgrade from basic to plus. So it should be in "CancelWithRefund" instead of " ImmediateCancel"

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | eltGAEO6Kpe3 |
| Quip doc | aUd9EAeFUbO |
| Quip doc | BCG9EAb7Khj |
| Quip doc | cFH9EAUc2VY |
| Quip doc | PeR9EArrLam |
| Quip doc | aYV9EAV0j03 |
| Quip doc | HWd9EAiqIBi |
| Quip doc | JAX9EA6rG1T |
| Quip doc | MFS9EA56RUj |
| Quip doc | ADN9EALGbMU |
| Quip doc | DMB9EAd3oHh |
| Quip doc | VNT9EA1UcUW |
| Quip doc | fVa9EAqzUPk |
| Quip doc | YCBqAZX921KB |
| Quip doc | X9ZdAIyfXabj |
| Quip doc | MCK9EAjafS1 |
| Wiki page | DigitalPayments/EUMFA |
| Wiki page | Device_subscriptions_and_bundles/PRPaymentMethods/ |
| Wiki page | DEP-BI/Dashboards/Digital_ALC_&_SUBs_Payment_Performance_Dashboard/ |
| Wiki page | DigiPabu/DxGy/Vendisto |
| Wiki page | Sonar/ |
| SIM | PDPS-445 |
