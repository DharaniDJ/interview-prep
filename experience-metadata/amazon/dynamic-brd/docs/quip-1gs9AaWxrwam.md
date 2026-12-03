# \[LLD\] YMS Federated Pause Widget in Cancellation Flow

| Field | Value |
|---|---|
| Type | Quip document |
| ID | 1gs9AaWxrwam |
| Project | Federated KB / Dynamic BRD (linked) |
| Words | 14731 |
| Depth | 1 |
| Found from | linked from INejAhUyinMT |

## Outline

- Sign-off tracker:
- 1. Overview
  - 1.1 Cancel framework and why are we enabling it with Pause and Resume
- 2. Goal, Scope and Requirements
  - 2.1 Goal
  - 2.2 Scope
  - 2.3 Requirements
- 3. Glossary
- 4. Low Level Design
  - 4.1 Overall Architecture Diagram
  - 4.3 End-Points for the cancellation flow
  - [💬](#comment-13)4.4 Failure handling
  - 4.5 Success handling
  - 4.6 Different response code and their meaning in Cancellation flow
  - 4.7 <WORK IN PROGRESS> Low Level Design Diagram for fetching standalone pause widget
  - 4.8 Building Pause Widget
  - 4.9 Registering Pause and/or any other widget in SMWA
- 5. State Management
  - 5.1 Rendering suspended subscriptions in YMS
  - 5.2 Rendering pending-pause subscriptions in YMS
- 6.[💬](#comment-19) Feature Meta-data
  - 6.1 Displaying “Resumes on” related details for Suspended and Pending Pause subscriptions
  - 6.2 Displaying “Will be Paused on” related details.
- 7. Feature Eligibility
  - [💬](#comment-20)7.1 Handling pause widget eligibility
  - 7.2 Handling winning cancel flow
- [💬](#comment-23) 8. JSON Structure
- 9. IMR
  - 9.1 Config Store \(NA\)
  - 9.2 DEQS Scaling \(NA\)
  - 9.2 SMWA Scaling \(NA\)
- [💬](#comment-25)10. Over all Effort Estimation
- 11 References
- 12. Appendix
  - 12.1 Alternate options considered
  - 12.2 Creating a widget using cards
  - 12.3 DEQS WW expansion estimates
- 13. Open Questions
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
  - Comment Thread 24 {#comment-24}
  - Comment Thread 25 {#comment-25}
  - Other Comments

## Content

## Sign-off tracker:
|Contact|Status|Additional Comments|
|---|---|---|
|[Quip doc abe9EAQrtop]Parag Chheda [Quip doc abe9EAQrtop]|Sign-off|​|
|[Quip doc dBC9EAQtu0Y]Utkarsh Chaudhary [Quip doc dBC9EAQtu0Y]|Sign-off|​|
|[Quip doc OVQ9EA2Zsgt]Yagnaprabu M [Quip doc OVQ9EA2Zsgt]|Sign-off|Got the offline sign-off from [Quip doc OVQ9EA2Zsgt]Yagnaprabu M [Quip doc OVQ9EA2Zsgt]|

## 1. Overview
Working backwards, we are solving for customer needs around simplified rejoin experience, enabling more self-serve actions & providing customers the convenience of paying for a digital subscription only when they use it. Until today, Amazon digital subscribers had to cancel their subscription and remember to come back to initiate a new subscription when they wanted to take a break from their recurring payment cycle additionally would lose their subscription benefits & saved content. With Pause & Resume, customer can temporarily pause their digital subscription, as an alternative to canceling either through YMS or client owned subscription settings page.
### 1.1 Cancel framework and why are we enabling it with Pause and Resume
#### 1.1.1 Cancel framework
YMS is providing federated cancellation framework which will enable 1) Capabilities for Amazon subscription businesses to adopt YMS default/customise cancellation with retention capabilities 2) Federation capabilities to surface marketing content, retention offer and/or benefit usage dashboard in cancellation flow based on customer targeting 3) Ability to run A/B test for any widgets or entire page in cancellation flow. Having this feature implemented in YMS will be helpful in below scenarios
* Businesses who can’t afford having this Marketer controlled Cancel flow
* Distinct cancel experience for different businesses can bring Customer confusion which can be avoided with the help of this project.
Please read 1.1 Why YMS needs to solve it: YMS - Federated Cancel design [Quip doc ZpfsA6nNMOTb] section to understand more about cancellation framework use cases.
#### 1.1.2 Why are we enabling it with Pause and Resume ?
[💬](#comment-1)Pause and Resume is one of the retention feature in cancellation flow and since it can be used by business 1) who leverage YMS for subscription management 2) who has their own subscription management page 3) who already have pause and resume on their page but not on YMS hence YMS proposed to build this feature in federated way using cancellation framework so that it can be easily expanded and extended.
## 2. Goal, Scope and Requirements
### 2.1 Goal
Provide re-usable, extendable and customisable widget for Pause within the cancellation flow of YMS on Amazon Retail Website Amazon mShop App, and business-owned settings pages aligning with the YMS - Federated Cancel design [Quip doc ZpfsA6nNMOTb]. We will build Pause and Resume feature to be extensible so it can be integrated with our digital clients who have their own cancellation flows, as well as our clients who use YMS's cancellation feature and on CS tool for our CS agents to be able to pause and/or resume a subscription on customers behalf. Refer KingPing Pause & Resume Goal [Quip doc M3OoAKHcWc6A].
​
PRFAQ : PRFAQ- Introducing Pause & Resume for subscriptions [Quip doc NJhWAHzDVmGZ]
Mocks : Pause in business owned subscription cancellation flow and through YMS page \(AMU subscription example\):: PRFAQ- Introducing Pause & Resume for subscriptions [Quip doc NJhWAHzDVmGZ]
### 2.2 Scope
This document covers the Low Level Design for creating re-usable, extendable and customisable widget for Pause within the cancellation flow of YMS with content scheduling and experimentation capabilities using content symphony and other CMS tools.
​
This document doesn’t cover BRD, QA strategy, HC allocation of this goal. Those details will be covered separately.
### 2.3 Requirements
Tech Strategy : [\[Tech Strategy\] Introducing Pause and Resume for Subscriptions][10]
Cancel federation requirement doc : YMS Cancellation Federation Requirement [Quip doc aKhbAr5pBUct]
#### 2.3.1 Functional Requirement
* Federated framework with the ability to render the single/multi-page cancellation flow to the customers along with pause widget.
* [💬](#comment-2)Framework should be extensible to support marketing content, retention offer and/or benefit usage dashboard in cancellation flow based on customer targeting.
* Ability to run A/B testing both on the slots and entire cancel page.
* Scheduling dynamic content on YMS local widgets using content-symphony.
#### 2.3.2 Non-Functional Requirement
* **Maintainability**: The framework should be easy to maintain and update, with clear documentation and well-organized code. It should also be modular and extensible, allowing developers to add new features or functionality as needed.
* **Reliability**: The cancellation framework should be reliable and fault-tolerant, with built-in mechanisms to handle errors and ensure that the system remains stable and available at all times.
* **Performance**: The cancellation framework should be able to render [💬](#comment-3)each page of cancel flow within** 2** seconds with high throughput, allowing cancellation requests to be processed quickly and efficiently. It should also be able to handle a large number of concurrent cancellation requests without impacting the overall system performance.
* **Security**: The framework should be secure and protect against unauthorized access, data breaches, and other security threats.
* **Extensibility: **Framework should be extended to support multiple CMS tool/client owned services integration to fetch remote widgets based on the client requirement.
## 3. Glossary
* Content-Symphony [wiki: Symphony / UsersGuide] : Also known as ‘Symphony’. It is a tool primarily used by marketers for creating, scheduling, and managing content. Using this tool, Marketers can create/edit content for certain customers (using Page targeting) and schedule them (to keep the content active for hours & days to infinite time)
* Amabot [wiki: Amabot / Documentation]: It is a Tier-1 runtime component to place scheduled curated content on Amazon owned sites. Symphony manages the editorial experience of creating and scheduling content to the site and Amabot is called to retrieve that scheduled content in real-time
* DES [wiki: AmazonCatalog / ProductEligibility / FAQ]: Digital Eligibility Service is a Tier1 service providing customer’s eligibility to purchase/acquire a product.
* CRS [wiki: AmazonCatalog / CRS]: CompositeRelationshipService is a holistic Digital Cataloging solution which enables businesses to model, store, manage, enhance, publish, discover and experiment with their product catalog through self-service capabilities
* Slapshot [wiki: MYX-V2 / Technical_Architecture_Document / Digital_Management_Platform / Data_Store_Updater / SlapshotAggregation]: It is a dedicated Tier-1 service which allows clients to retreive data from different downstreams and aggregate records. It also provides a flexibility to define a workflow for any standard hydration process.
* DEQS [wiki: MYX-V2 / Technical_Architecture_Document / Digital_Management_Platform / Data_Store_Updater]: It is an AREST service that hosts a single API for clients to query any digital entity record(s) from the ElasticSearch store. Optionally as requested by the clients, the API fetches additional metadata (on top of data fetched from ES) from multiple downstream systems at run time via Slapshot Aggregation Framework.
* DPMC [wiki: AmazonCatalog / DigitalProductManagementConsole]**:** DigitalProductManagementConsole is the UI for digital catalog needs like Catalog creation, lifecycle management, eligibility and promotions for all digital products.
* Cards [internal link removed: evergreen.corp] - It is a Native AWS containerized microfrontend Dram [wiki: Dram] painter that uses the Kata templating language and AAPI dataplane. Provides robust build and deployment tooling, leverages server-side Node.js and is hosted in the Solitaire [wiki: ShoppingOS / CardsPlatform / Solitaire] compute environment.
* MS3 [wiki: PrimeTeam / PrimePlatformTeam / MS3 / ArchitectureOverview]: It is a service that helps building Marketer managed pages. It uses mix of [FreeMarker](https://freemarker.apache.org/) (Java template language), HTML and CSS to create content and page layout. Marketers will use a Front-end tool called PrimeCM [internal link removed: prime-cm] to create content and schedule them using Symphony tool.
* **Slot** : It is an imaginary location on a page where content can be scheduled and rendered.
* **Page**: Page is what is shown to an end user when the user makes a request. A Page can be thought of as a collection of slots where contents can be scheduled. Examples of pages include Detail page, Gateway page, Browse page, etc
* **Widget \(Component\)**: It is the "template" of code used to create creatives and add content. The terms Component and Widget can be used interchangeably, and several other terms have been used for these as well. Examples of widgets include ShogunWidget, Shoveler, ImageGrid, etc.
* **Subscription Manager Web Application**(SMWA) : This will be a front-end application built on the Horizonte platform specific to the post-purchase use-cases. This application will be responsible for talking to multiple services to get the required data to build the entire cancellation flow UI.
* **Subscription Manager ARest Service** (SMAS) : This web-service will host REST APIs that can be called from the UX views via HTTP. These APIs will return display ready data that can be consumed by any UX (browser based web views or native experiences). All the UX business logic (if any) will be part of this web service layer. Using this web service, native applications can retrieve display ready data and use it build their UI views. Additionally, this service will also host action APIs that can be invoked by both web views and native experiences. For instance: “pauseSubscription API” and “resumeSubscription API” will be exposed on this service as part of MLP.
* **Pending Pause:** Subscriptions that are scheduled to be suspended during renewal is referred as pending pause subscription here.
* **Suspended: **This state is used when subscriptions are paused on renewal date. Subscriptions will be moved to suspended state and post purchase management pages like YMS will consume it and display the related messaging based on the use-case.
## 4. Low Level Design
### 4.1 Overall Architecture Diagram
[image: cancelFlow for pause and resume.drawio(2)(2)(4)(1)(1)(1)(1).png]### [💬](#comment-5)4.2 Sequence Diagram
Below is the sequence diagram to depict how “[💬](#comment-6)Subscription Manager Web Application” will build the entire cancellation flow along with pause widget.
[image: Screenshot 2023-03-27 at 11.37.00 PM.png]Source: [short link removed]
​
**Execution Sequence:**
In this sequence “Cancel Flow executor” within “Subscription Manager Web Application” will act as an overall controller by interacting with other components.
* SMWA receives a request to render cancel page with details including “SubscriptionId” and “ServiceProviderId” to render the cancel flow page**.**
* Customers will always land on the firstP[💬](#comment-8)age of the cancellation flow. Based on the pageLayout details(if it’s multi-page cancellation flow) we will pass the[💬](#comment-9) currentPageNumber, totalNumberOfPages and isNextPageAvailable to UI which will later be passed to backend for computing the widgets required on the next page of the flow without modifying the URL parameters.
* SMWA Passes on the request to “Cancel Flow Executor” to render the page.
* [💬](#comment-10)“Cancel Flow Executor” will talk to “Page Config retriever” to fetch all the cancel flow present along with the slot details and meta data for the business from AWS App config.
* [💬](#comment-11)Default Cancel flow provided by YMS (which includes pause widget) is extracted out and winning cancel flow is decided. Please refer Handling winning cancel flow [Quip doc 1gs9AaWxrwam] section to understand more on winning cancel flow related logic.
 * In case of multi-page cancellation flow in subsequent pages, “winning cancellation flow” is calculated by maintaining the state. SMWA will pass unique "flowIdentifier" to UI, in subsequent pages this unique key will be passed to back-end where winning cancellation flow is extracted out based on the key.
* For the current page all the slots along with their meta data are parsed and it’s eligibility is determined by talking to “Eligibility Retriever”. Please refer Handling pause widget eligibility [Quip doc 1gs9AaWxrwam] section to understand more on how pause widget eligibility is determined in the cancel flow.
* Eligible slots are filtered out.
* “Cancel flow executor” will further talk to “Campaign retriever” to fetch the scheduled content from amabot or MS3 for the provided slots.
 * For “Content-Symphony” slots required data to build the widget is fetched from “Data retriever” by talking to DEQS based on the facets directly from SMWA.
 * In case of MS3 required data to construct the widget will come from DEQS integration with MS3 back-end (VVP).
 * For cards, DEQS integration needs to happen through Amazon API as cards only support Amazon API as data source, however we can still fetch content from amabot using DRAM Horizonte integration
* Based on the response of Amabot, MS3, Page config, and DEQS identified Widgets are executed by talking to “Widget Factory” to get render-able HTML content by applying retrieved data.
* Once all Widgets are executed, final stitching will happen by attaching other information to the page including Header, Footer and YMS NavBar.
**Note**: Experimentation capabilities is provided to business using weblab or using bullseye segmentation by implementing custom method. For example in experiment#1 business can choose to put Pause widget followed by cancel widget or only cancel widget as experiment#2 and compare the success rate for each experiment and understand how much benefit is pause widget driving.
### 4.3 End-Points for the cancellation flow
#### 4.3.1 End-Point to render the first page
Clients who leverage YMS for subscription management and/or who has their own subscription management page want’s to use federated cancellation flow are expected to form the Cancellation flow URL in below format and make a GET request.
​
> <RESPECTIVE\_AMAZON\_RETAIL\_DOMAIN>/sms/cancelflow?subscriptionId=${subscriptionId}&serviceProviderId={SERVICE\_PROVIDER\_ID}&
> redirectUrl=${CLIENT_REDIRE+Sheet9!A2+Sheet9!A2+Sheet9!B2+Sheet9!C1+Sheet9!D2+CT_URL}​
**Sample values for the placeholder/parameter variables that needs to be generated by client :**
||A|B|C|D|E|F|
|---|---|---|---|---|---|---|
|1|**Placeholder / Request Parameter**|Related Query Param|**Sample Value**|**Url encoded**|**Mandatory**|**Comments**|
|2|RESPECTIVE_AMAZON_RETAIL_DOMAIN|N/A|[https://www.amazon.co.uk](https://www.amazon.co.uk/)|N|Y||
|3|SUBSCRIPTION_ID|subscriptionId|65Y8RAKTFC60CE5BP270|N|Y|SubscriptionId of the subscription which is entering into the cancellation flow|
|4|SERVICE_PROVIDER_ID|serviceProviderId|PRIME\_DEV\_ADMIN\_\_\_PL [internal link removed: subscriptions-eu]|N|Y|ServiceProviderId of the business. This will be used to fetch the cancellation flow for the given business for AWS App config. We will need to make sure SPID is validated before returning the cancellation flow to the customers|
|5|CLIENT_REDIRECT_URL|redirectUrl|http://www.primevideo.com/pvsettings|Y|N|We will support both relatvie and absolute URL. In case client redirect url is not passed default YMS landing page url will be used|

**Sample URL **: **[internal link removed: site] [internal link removed: site]
#### 4.3.2 End-Point to fetch the next page 
In order to fetch the next page in the cancellation flow, POST request needs to be made by forming the URL in below format
​
> [💬](#comment-12)
> <RESPECTIVE\_AMAZON\_RETAIL\_DOMAIN>/sms/cancelflow/ajax/getPage​
**Sample values for the placeholder/parameter variables that needs to be passed:**
||A|B|C|D|E|F|G|
|---|---|---|---|---|---|---|---|
|1|**Placeholder / Request Parameter**|Related From Data Param|**Sample Value**|**Url encoded**|Encrypted|**Mandatory**|**Comments**|
|2|RESPECTIVE_AMAZON_RETAIL_DOMAIN|N/A|[https://www.amazon.co.uk](https://www.amazon.co.uk/)|N|N|Y|​|
|3|SUBSCRIPTION_ID|subscriptionId|65Y8RAKTFC60CE5BP270|N|N|Y|SubscriptionId of the subscription for which widgets in the next page needs to be fetched|
|4|SERVICE_PROVIDER_ID|serviceProviderId|PRIME\_DEV\_ADMIN\_\_\_PL [internal link removed: subscriptions-eu]|N|N|Y|ServiceProviderId of the business. This will be used to fetch the cancellation flow for the given business for AWS App config|
|5|CURRENT_PAGE_NUMBER|currentPageNumber|1|N|N|Y|It will be used to identify which cancellation page is the the user currently at and accordingly help in filtering the next cancellation page|
|6|FLOW_INDENTIFIER|flowIdentifier|defaultCancelFlowVariant|N|Y|N|This will be used for state management, i.e will be used to filter the winnnig cancellation flow without actually querying again in the next page. Refer 7.2 Handling winning cancel flow [Quip doc 1gs9AaWxrwam] to understand more. In case this parameter is not passed SMWA will query the entire winning cancellation flow logic again|

**Sample URL: [internal link removed: site]  
**
​
**Sample Ajax request with formData**

```
ajaxUtils.post({  
    url: "/sms/cancelflow/ajax/getPage,  
    data: {  
        'currentPageNumber': currentPageNumber,  
        'subscriptionId': subscriptionId,  
        'serviceProviderId': serviceProviderId,  
       'flowIdentifier': "m8e296hoZj/nn8kuD3YsSYCetlGw9xAK5apLNjKoW9Q=" // encrypted key for defaultCancelFlowVariant   
    },  
    success: function(data){  
        console.log('ajax success');  
    },  
    error: function(data){  
        console.log('ajax error');  
    }  
});
```
### [💬](#comment-13)4.4 Failure handling
In case any issues/exceptions happen during cancellation flow execution SMWA will digest the exception gracefully and perform the necessary action based on the exception criteria.
​
**[💬](#comment-14)Instance#1: When cancellation flow config is not found after redirecting to “sms/cancelflow/” endPoint  
**
This could happen when subscription business is not onboarded to SMWA and hence cancellation flow page-layout is not present in AWS App config causing issues/exception during parsing. In this scenario SMWA will redirect the customers to redirectURL with **cancellationStatus** parameter set to **“ERROR”** and **detailedCancellationStatus** set to **“MISSING\_CONFIGURATION”** which post purchase management pages like YMS will consume and display related messaging.
​
**Instance#2: When winning cancellation flow is not found after redirecting to “sms/cancelflow/”   
**
This could happen when there’s no custom cancel experience setup by business during onboarding. In this scenario rather than returning 404 SMWA will degrade gracefully and will present the default cancellation page to the customers.
​
**Instance#3: When downstream is unavailable**
In this scenario there can be multiple possibilities 1) Amabot/Content Symphony is unavailable 2) DEQS is unavailable 3) AWS App config is unavailable 4) DCQS is unavailable. For first three SMWA will degrade gracefully and will redirect the customer to redirectURL with **cancellationStatus** parameter set to “**FAILED**” and **detailedCancellationStatus** set to “**DEPENDENCY\_FAILURE**” which post purchase management pages like YMS will consume and display related messaging. For #4, SMWA will rely on DCQS API to fetch the subscription status change related info to determine the pause widget eligibility hence in case pause widget eligibility conditions are present that requires DCQS API’s [Quip doc 1gs9AaWxrwam: LLD YMS Federated Pause Widget in Cancellation Flow] and DCQS is unavailable SMWA will degrade gracefully and filter out the pause widget from the cancellation flow else it will render it.
​
**Instance#4:****When mandatory parameters are missing**
Case#1 When mandatory parameters required in controllers are not passed
There could be multiple scenarios when this could happen
1) subscriptionID is not passed 2) serviceProvider Id is not passed 3) Both subscriptionId and serviceProviderId is not passed 4) currentPageNumber 5) flowIdentifier is not passed in AJAX endPoint in all the mentioned scenarios 400 Bad request status code will be sent back indicating a client side error which will be handled by Horizonte itself.
​
Case#2 Page-Config JSON layout is not in required format
SMWA will onboard a custom validator [AWS docs: API_Validator] in AWS App config and fail the deployment in case validators fails preventing further impact on the application.
​
**Instance#5****When ownership check is failed**
This could happen in multiple scenarios 1) When logged in customer is not the owner of the subscriptionID which is passed in cancellation flow 2) When serviceProviderId doesn’t belong to the subscription in both the cases we will log the necessary fatal and redirect the customer to 404 page to prevent any fraudulent use-cases.
### 4.5 Success handling 
**Instance#1 When customer are redirected back successfully**
​
Case#1 When customer either soft-cancelled, hard-cancelled or paused their subscription.
In all these scenarios **cancellationStatus **parameter is set to **SUCCESS,**** detailedCancellationStatus **parameter is set based on what action is performed****and alertInfo parameters [package SWASubscriptionManagerSharedModel, file src/com/amazon/swa/subscriptionmanager/model/SubscriptionAlertInfo.java L11] will be set and encoded (only when redirect URL is YMS page) to display successful action related notification banner.
​
Case#2 When customer abandoned the cancellation flow
In this scenario **cancellationStatus **parameter is set to **DECLINED **and no **detailedCancellationStatus **is set as customers choose to retain their subscription.
### **4.6 Different response code and their meaning in Cancellation flow**
Below is the list of different status and their meaning which cancellation flow pass back to client in case of success and failure scenarios. Below list is expected to grow over a period of time based on the requirement.
|Response|​|Description|
|---|---|---|
|cancellationStatus|**detailedCancellationStatus**|​|
|ERROR|MISSING_CONFIGURATION|Client is not onboarded and onboarding is required to use the cancel flow|
|FAILED|DEPENDENCY_FAILURE|SMWA downstreams (DEQS, App config, Amabot, DCQS) are unavailable|
|SUCCESS|PAUSE_ON_RENEWAL, SOFT_CANCELLED, HARD_CANCELLED, PAUSE_IMMEDIATELY|Indicates customer completed provided action on cancellation page|
|DECLINED|------|Customer choose to retain their subscription|

### 4.7 <WORK IN PROGRESS> Low Level Design Diagram for fetching standalone pause widget 
<Will be taken as a separate LLD/design>
### 4.8 Building Pause Widget
Pause Widget can be built either using Amabot + Content Symphony (Local widget), Prime CM + MS3 Runtime (Remote widget) and DRAM + Cards + Amabot + Content Symphony (Remote widget) based on the requirement. However remote widget approach using Cards/Prime CM was dropped due to the reasons mentioned under the cons section [Quip doc 1gs9AaWxrwam: LLD YMS Federated Pause Widget in Cancellation Flow].
​
**Pause widget components**
​
[💬](#comment-15)Based on the mocks [Quip doc NJhWAHzDVmGZ: PRFAQ Introducing Pause Resume for subscriptions] entire Pause widget can be broken down into multiple separate components which can then be aggregated by calling different data source to construct the entire widget.
* **Section to display pause period : **Here based on the eligibility criteria as mentioned [Quip doc 1gs9AaWxrwam: LLD YMS Federated Pause Widget in Cancellation Flow] pause period will be filtered out and consumed based on how widget is built.
 * **DRAM/MS3** : Passing the Pause Period as request context from the SMWA which can then be consumed in Cards and PrimeCM template respectively and displayed.
 * **Local Widget **: Adding the Pause Period to ModelAndView object which can be consumed and displayed in UI using JSP files.
* **Section to display renewal date: **This data can be extracted out in different way’s depending on approach (DRAM, Card, Local widgets) used to build the pause widget.
 * **DRAM**: Onboarding DEQS to AAPI in case of cards and calling getDocuments [package DigitalEntityQueryServiceInterface, file src/com/amazon/digitalentityqueryservice/resource/DigitalEntity.java L62-L63] API with “deepPlanSelections” or “deepStackedPlans” facets.
 * **MS3:** Onboarding DEQS as VVP and calling getDocuments [package DigitalEntityQueryServiceInterface, file src/com/amazon/digitalentityqueryservice/resource/DigitalEntity.java L62-L63] API with “deepPlanSelections” or “deepStackedPlans”.
 * **Local Widget: **Invoking DEQS getDocuments [package DigitalEntityQueryServiceInterface, file src/com/amazon/digitalentityqueryservice/resource/DigitalEntity.java L62-L63] API with “deepPlanSelections” or “deepStackedPlans” directly from SMWA.
* **Section to display Resume date: **This data can be calculated based on the renewal date and pause period customer is selecting as during this time subscription will still be in active state without pending pause intent.
* **Pause Button : **This button will be generic however business can choose to provide their own pause specific API endpoints and handle the responses explicitly.
* **Pause Widget Content: **This section will host the body contents of the pause widget which can be extracted out in different way’s depending of approach (DRAM, CARDS, Local widgets).
 * **DRAM**: Entire content can be scheduled using symphony based on the requirements and DRAM will take care of passing the content to cards which can be directly accessed.
 * **MS3**: Shared inner template will be created and outer templates will be scheduled under different eligibility that pass different parameters to the shared inner template. Refer [internal link removed: refresh.sage]
 * **Local Widget: **Amabot will be used to fetch the scheduled content from symphony which will then be added in ModelandView(MAV) object and displayed in UI using JSP files.
#### 4.8.1 Pause Widget as a local widget in YMS
In this approach pause widget UX will be created and hosted within SMWA and the amount of customization or dynamic content rendering through symphony that can be done on “Pause widget” will depend on the mocks and the requirements. Any layout changes to this widget will have to go through regular SMWA release cycle.
​
Follow below steps to understand widget creation and scheduling on amabot
* Amabot widget rendering interface will be overridden to implement a Pause Widget. Refer [wiki: Horizonte / Dive_Deeper / Integrations / Amabot] section to understand how that can be achieved.
* Once widget is registered Horizonte will be able to match our content with widget implementation.
* On the Symphony we'll use the Component Registry  [internal link removed: console.harmony]to register newly created component by providing the name (will be used to find the component) the parameters [Quip doc 1gs9AaWxrwam: LLD YMS Federated Pause Widget in Cancellation Flow] that our component accepts, and what name it uses at display time (a.k.a. the name used to register the widget implementation with Horizonte).
* Post which we will create a new piece of content with that component, fill in the parameters that we want to have scheduled dynamically, and create a placement to schedule the content to the page that our Horizonte app is requesting, and get the content and placement approved.
* Widget then needs to be registered in SMWA. Follow the steps mentioned [Quip doc 1gs9AaWxrwam: LLD YMS Federated Pause Widget in Cancellation Flow] to understand how that can be achieved.
* [💬](#comment-16)Thats all, YMS will then start showing the widget out of the box with dynamically schedule content.
**Overall interaction diagram**
[image: ContentSymphonyWidg.drawio.png]**API Integration**
​

```
// build the request  
final PlatformAmabotRequest request = new PlatformAmabotRequest.Builder()  
     .withContainerType(pageType)  
     .withContainerId(pageId)  
     .withSlotNames(slotNames)  
     .build();
```

```
// get the content  
final Map<String, String> result;  
try {  
    result = AmabotClientProvider.getAmabotClient()  
            .getContentPerSlotBlocking(request, 8000, TimeUnit.MILLISECONDS);  
} catch (final TimeoutException e) {  
    LOG.error("TimeoutException while retrieving result from Amabot ", e);  
    return new HashMap<>();  
}
```
**Creating a widget**

```
 // Here PauseWidgetRenderer is a widget class whose parameter will be scheduled in symphony  
 // render method should not be directly called by application. It should be automatically  
 // called by amabot  
public class PauseWidgetRenderer implements WidgetRegistryBasedRenderer {  
    @Override  
    public void render(final String widgetName,  
        final PlatformAmabotRequest amabotRequest,  
        final AmabotContentOrigin contentOrigin,  
        final Map<String, String> arguments,  
        final OutputStream output)  
        throws NotRenderingException, IOException {  
          
        PauseWidgetRenderer pauseWidgetRenderer = PauseWidgetRenderer._builder_()  
                .title(arguments.get(_TITLE_))  
                .description(arguments.get(_DESCRIPTION_))  
                .logo(arguments.get(LOGO))  
                .build();  
    }  
}
```
**Registering amabot widget**

```
// Here WIDGET_NAME should match the name using which   
// widget is created in component registery  
// [internal link removed: console.harmony]  
AmabotWidgetRegistry._resolveCurrent_()  
.registerWidgetRenderer(WIDGET_NAME, pauseWidgetRenderer);
```
**Parameters Involved**
* **PageType** : It’s the pageType as onboarded to amabot. Refer [wiki: Symphony / UsersGuide / PageTypes]
* **PageId**: Refers to a specific instance of a page within a pageType.
* **SlotName**: A slot is just a place on a page where content can be scheduled. Refer [internal link removed: console.harmony]
**4.8.1.1 Pro’s**
* Less development effort compared to DRAM/Cards and PrimeCM/MS3 approach.
* Helps in productionising and delivering the pause & resume experiment on SMWA sooner.
* Less operational load compared to DRAM and MS3 solution where we needed to maintain additional service just to render pause widget
* Less learning curve to build the widget compared to DRAM and PrimeCM
**4.8.1.2 Con’s**
* Any layout changes to widget will go through regular SMWA release cycle which increases the overall development effort and launch timelines.
### 4.9 Registering Pause and/or any other widget in SMWA
Follow the steps mentioned below to understand widget registration process in SMWA. This process is same for all the widgets
* Allowlist a mapping for “slotName“ to ”widgetClass“ in local config [package SubscriptionManagerService, file configuration/brazil-config/global/SubscriptionManagerService.cfg L15]. Note ”slotName“ here is different to slot registered in amabot here it will be used to identify the widget which is supposed to be rendered in cancellation flow and ”widgetClass“ is the actual widget which is rendered.
 * For ex : SlotName = “pauseSubscription-coded-widget” and “widgetClass” = “pauseWidget”
* [💬](#comment-17)Use the same above registered slotName in page config JSON [Quip doc 1gs9AaWxrwam: LLD YMS Federated Pause Widget in Cancellation Flow] layout as SMWA will read the slotName and extract the related “widgetClass” from App Config at run-time.
* Create “widgetClass“ by implementing the widgetProvider [package SubscriptionManagerService, file src/com/amazon/subscription/manager/service/webapp/widget/WidgetProvider.java L8] interface and providing the required JSP file path and AUI assets required to build the widget.
* Register “widgetClass” in Spring ApplicationContext [package SubscriptionManagerService, file src/com/amazon/subscription/manager/service/webapp/config/WidgetBeanRegistry.java L16] so that SMWA can access it.
* That’s all SMWA will now be aware of the registered widget and will render on the page based on the slots provided in the page layout config.
## 5. State Management
### 5.1 Rendering suspended subscriptions in YMS
Refer below diagram to understand suspended subscription rendering logic in YMS. Please note that same logic is used to render other subscriptions based on their status. YMS will consider “Suspended” subscription to be active and display those on landing page with related messaging based on the status. Refer [package HorizonteSWASubscriptionManagerWebApp, file src/com/amazon/swa/subscriptionmanager/util/SubscriptionSableDatapathSearchHelper.java L272-L273] to understand list of subscription status YMS currently considers active.
​
**Note**: Currently suspended subscriptions are not shown in YMS and hence support needs to be provided at YMS layer to display such subscriptions and the related messaging. Refer References [Quip doc 1gs9AaWxrwam] section to understand the current experience for prime suspended subscription.
[image: Screenshot 2023-02-17 at 2.44.17 PM.png]Source : [short link removed]
#### 5.1.1 Code references where modifications are needed
* List of subscription status supported by SWADatapath : [package SWADatapathUtils, file src/com/amazon/swa/datapath/enums/SubscriptionStatus.java]
* On-boarding Suspended status - not needed : [package SWASubscriptionManagerSharedModel, file src/com/amazon/swa/subscriptionmanager/constants/MappingConstants.java L86-L87] and [package HorizonteSWASubscriptionManagerWebApp, file src/com/amazon/swa/subscriptionmanager/util/SubscriptionSableDatapathSearchHelper.java L272-L274]
* UI changes for displaying paused status: [package SWASubscriptionWidget, file webapp/WEB-INF/tags/swa/subscription_status_v2.tag L27-L28], [package SWASubscriptionWidget, file webapp/WEB-INF/tags/swa/plan_details_status.tag L29-L30] and [package SWASubscriptionWidget, file webapp/WEB-INF/views/swa/basic-widget-v2.jsp L115-L116]
* Back-end controller to pass the field to UI : [short link removed] and [short link removed]
### 5.2 Rendering pending-pause subscriptions in YMS
Since “Pending Pause” subscriptions will be in active state it will be displayed out of box in YMS however related messaging
will depend on the subscription service Pause Intent field design and related API which will expose those details.
Irrespective of how intent is exposed changes in SWADataPath is required to onboard the field to their API response as DEQS responses are modeled into SWADataPath.
​
**Note: **[💬](#comment-18)Business like Prime and Kindle are storing Pending Pause intent tag as a meta data field in subs and hence separate on-boarding are required for such business to display “Pending Pause” related info. Refer References [Quip doc 1gs9AaWxrwam] section to understand the current experience for prime “Pending Pause” subscription.
## 6.[💬](#comment-19) Feature Meta-data
### 6.1 Displaying “Resumes on” related details for Suspended and Pending Pause subscriptions
To understand EndOfSuspend period i.e to display “Resumes on mm/dd/yy” related info, YMS will call getSubscription(subscription) either directly or through DEQS and extract out “expectedStatusEndDate” which is populated only for suspended subscriptions and contains detail regarding EndOfSuspension Period timer. Refer below sequence diagram to understand how this can be achieved.
[image: Screenshot 2023-03-01 at 5.26.32 PM.png]Source: [short link removed]
​
**Callouts**
* Based on initial proposed design for subs LLD [Quip doc eDyOAWjOl0Fb: LLD Pause and Resume in Subscription Service] a new field will be added to access the “Resumes on” related details for pending pause subscription which will be exposed using getSubscription API similar to subscriptions in suspended state whose design will be same as mentioned [Quip doc 1gs9AaWxrwam: LLD YMS Federated Pause Widget in Cancellation Flow] just that new fields (yet to be finalized) will be accessed.
* Raised a TT [ticket D73448846] to SWADataPath team to understand how “expectedStatusEndDate” field can be on-boarded to their API response to access EndOfSuspend period related details as this field is currently not being returned and hence additional call to getSubscription API is required to fetch those details in non-us marketplaces. Refer [package SWADatapathUtils, file src/com/amazon/swa/datapath/model/subscription/Subscription.java] to understand data returned by SWADataPath. Based on the DataPath team response design will be changed.
In above diagram:
* subscriptionService.getSubscription(subscriptionID): [wiki: Subscriptions / SubscriptionService / GettingSubscriptionData]
* expectedStatusEndDate stored in suspended state : [package SubscriptionService, file src/com/amazon/subscriptions/subscriptionservice/model/Subscription.java L1835]
* getSubscription API response for suspended subscription : [internal link removed: drive.corp]
* getSubscription API response for active subscription : [internal link removed: drive.corp]
* Slapshot contract for getSubscriptionAPI: [internal link removed: slapshot.integ]
* Refer FAQ#4 in FAQs: Restart API Design [Quip doc Lsf1AVKOeWV8] to understand how “expectedStatusEndDate” is exposed.
### 6.2 Displaying “Will be Paused on” related details.
For all the subscriptions(Free Trial and Hard Offer) “ContractEndDate” will be used for displaying “Will be Paused on” related details. YMS will rely on it’s existing logic to extract “ContractEndDate” related info which can be found [package SWASubscriptionManagerSharedUtilities, file src/com/amazon/swa/subscriptionmanager/plan/impl/PlanDetailsFromSubs.java L374]. Please refer below diagram to understand how existing flow will be leveraged in this scenario.
[image: Screenshot 2023-03-30 at 5.06.17 PM.png]Source : [short link removed]
​
**Note: **As called out [Quip doc 1gs9AaWxrwam: LLD YMS Federated Pause Widget in Cancellation Flow] “resumes on” related details for pending pause subscription will depend on the subs LLD [Quip doc eDyOAWjOl0Fb: LLD Pause and Resume in Subscription Service and Subs LM] which is still in progress.
​
In above diagram:
* subscriptionService.getDeepPlanSelection(subscriptionId): [wiki: Subscriptions / SubscriptionService / GettingSubscriptionData]
#### 6.2.1 Code references where modifications are needed
* [package SWASubscriptionWidget, file webapp/WEB-INF/tags/swa/plan_details_status.tag L28]
## 7. Feature Eligibility
### [💬](#comment-20)7.1 Handling pause widget eligibility
From DA perspective if customers has an active subscription they are eligible for pause and resume feature. However business team can have different eligibility criteria based on their need. Refer [FAQ-3: What should be the eligibility criteria for customers to have pause and resume feature?: \[Tech Strategy\] Introducing Pause and Resume for Subscriptions][82] section to understand more about the possible eligibility scenario. Hence even though “Pause widget” is present in default/business specific cancellation flow eligibility check needs to be done before actually showing the Pause widget to the customers. Please refer below sequence diagram to understand how this can be achieved. Refer mocks [Quip doc 1gs9AaWxrwam: LLD YMS Federated Pause Widget in Cancellation Flow] to understand the default pause widget offering by YMS.
​
[image: Screenshot 2023-03-08 at 10.44.48 AM.png]Source : [short link removed]
​
The high Level flows of importance are:
* “Cancel flow executor” will talk to AWS App config to fetch pause widget eligibility feature in cancel page.
* “Cancel flow executor” will then pass on the request to “Eligibility retriever” to figure out the “Pause Widget” eligibility.
* “Eligibility retriever” will then extract out the eligibility JSON based on the plan if present or default eligibility condition.
* “Eligibility retriever” will further determine the eligibility by retrieving all the subscription status history by talking DA subscriptonService GetStatusHistoryAPI (subscriptionID).
* It will then parse the response and extract out subscription Pause and Active status count as well as subscription start date.
* Based on the condition specified in JSON eligibility is decided and response along with meta data if any is returned back to “Cancel flow executor”
* “Cancel flow executor” will further filters out the pause widget based on eligibility
* If eligible, Pause Period and related details is extracted out and added to mav to render and construct the UI.
In the above diagram:
**getStatusHistoryForSubscription**: [wiki: Subscriptions / SubscriptionService / GettingSubscriptionData]
​
**What are we delivering in Phase#1 ?**
In Phase#1 of the project Pause widget eligibility logic will be hosted in YMS owned config stored and will be fetched by SMWA to determine the eligibility. Capability will be provided to control the eligibility based on each plan/asin. Refer 6.7.1 JSON Structure [Quip doc 1gs9AaWxrwam] to understand each component/parameters involved.
​
**What are we delivering in Phase#2 ?**
In Phase#2 of the project all these configs will be migrated to DES and CRS and business teams will have capability to update pause feature configuration dynamically through DigitalProductManagementConsole (DPMC) tool per product which will be maintained by CRS. Please refer 7.1.1 Using DES for determining Pause Widget eligibility [Quip doc 1gs9AaWxrwam] to understand more.
#### 7.1.1 JSON Structure

```
{  
  "pauseEligibilityFeature": {  
    "featureName": "pauseEligibilityFeature",  
    "PLAN_ID_CONFIG": {  
      "planId1": {  
        "weblab": "weblab.WeblabName == T2",  
        "pauseEligibilityCondition": {  
          [💬](#comment-21)"totalNumberOfallowedPauses": "4",  
          "totalNumberOfallowedPausesDuration": "Number",  
          "totalNumberOfallowedPausesDurationUnit": "STRING_ENUM",  
          "subscriptionOwnershipPeriod": "3"  
        },  
        "allowedPausePeriod": [  
          "2",  
          "4",  
          "6"  
        ]  
      },  
      "planId2":{  
         "eligibility": "false"  
      },  
      "DEFAULT": {  
        "pauseEligibilityCondition": {  
          "totalNumberOfallowedPauses": "4",  
          "totalNumberOfallowedPausesDuration": "Number",  
          "totalNumberOfallowedPausesDurationUnit": "STRING_ENUM", // months, days, years  
          "subscriptionOwnershipPeriod": "3",  
          "subscriptionOwnershipUnit": "STRING_ENUM" // months, days, years  
        },  
        "allowedPausePeriod": [  
          "2",  
          "4",  
          "6"  
        ]  
      }  
    }  
  }  
}
```
#### 7.1.1 .1 Parameters involved
* **totalNumberOfallowedPauses **: It will help determine total number of Pause allowed for a particular customer. If totalNumberOfallowedPausesDuration and totalNumberOfallowedPausesDurationUnit is not present this computation will be done on entire customer life cycle.
 * **UseCase#1 **: AMU want to have this feature where they want to allow customers to pause the subscription only 4 times (totalNumberOfallowedPauses) in 1 (totalNumberOfallowedPausesDuration) year(totalNumberOfallowedPausesDurationUnit) for a particular subscription plan.
 * **UseCase#2 **: Ring team want to have this feature where they want to allow customers to only pause for 3 times (totalNumberOfallowedPauses) in their whole subscription life time for a particular plan.
* [💬](#comment-22)**totalNumberOfallowedPausesDuration****& totalNumberOfallowedPausesDurationUnit**: It will help determine the time range within which total number of allowed pause needs to be considered. Consider the UseCase#1 from above where totalNumberOfallowedPausesDurationUnit can be “days”, “months”, “years”.
* **subscriptionOwnershipPeriod & subscriptionOwnershipUnit: **Will be used to validate scenarios like “Customer should be eligible for pause only when they have owned the subscription for 2(subscriptionOwnershipPeriod) months (subscriptionOwnershipUnit) for a monthly plan” i.e subscriptions should be renewed twice. In case subscriptionOwnershipUnit is not present it will taken from the customers current plan. Note here 2 months need not be continuous two months.
* **allowedPausePeriod: **It should always be the multiple of billing period or subscription plan . It will be used to provide options to customers in UI to pause for [“1”, “2”, “4”] months for a given monthly plan.
### 7.2 Handling winning cancel flow
Apart from the default cancellation flow provided by YMS, business can configure multiple different cancellation flow each with their own eligibility logic, criteria and priority. For example business can override default cancel flow and choose to put “Pause widget” as a first slot in page followed by “Soft Cancel widget”. Refer 6.5 JSON Structure [Quip doc 1gs9AaWxrwam] to understand more on different possible cancellation page layouts. Hence winning cancellation flow needs to decided before presenting cancel page to the customers. Please refer below sequence diagram to understand how this can be achieved.
​
**Note: **Parallelising the calls as latency will increase if winning eligibility condition is found at last.
[image: Screenshot 2023-03-23 at 6.38.32 PM.png]​
Source: [short link removed]
​
Below are the framework provided eligibility criteria for choosing winning cancellation flow:
* isDefault - Always returns true. If business wants to always make their custom flow as default they can choose this eligibility criteria. However we they can still choose to provide slot based eligibility
* isWeblabApplicable - Return’s true/false based on the weblab check. Business can use this condition to render the cancellation flow based on A/B testing or metrics.
* isCustomerEligibleForPause - Return’s custom response based on the pause widget eligibility. Refer 7.1 Handling pause widget eligibility [Quip doc 1gs9AaWxrwam] section to understand more. Business can use this check to render a custom cancellation flow to customers who are eligible for pause.
## [💬](#comment-23) 8. JSON Structure
Below is the Sample JSON structure to explain what kind of data are expected to create cancel flow per widget per page and per slot. This JSON format provides ability to control both the slots and widget based on the certain conditions who’s eligibility criteria will be registered in YMS “Eligibility Retriever”. Consider a use case to show cancel flow with “pause widget” to only those customers who have 1 year paid prime membership(flow based eligibility) and are eligible for pause (Slot based eligibility).

```
    {  
   "default":{  
   // This will be the default cancel flow provided by the YMS. Please note this is   
   // subjected to change based on product and business requirement  
      "metricKey":"default",  
      "pages":[  
         // Page-1 in the flow  
         [  
            {  
               "slotName":"Soft-cancelSubsSlot-coded-widget",  
                 
               // To fetch the scheduled content from Content-symphony  
                "metadata":{  
                     "symphonySlotName":"center-3"   
                  },  
               "facets":[  
                  "getSubscriptionDetails"  
               ]  
            },  
            {  
               "slotName":"pauseSubscription-coded-widget",  
                 
               // It will determine the eligibility of the slot  
               "condition":"eligibility.[💬](#comment-24)isCustomerEligibleForPause",   
               "facets":[  
                  "getSubscriptionDetails",  
                  "productDetails"  
               ]  
            }  
         ]  
      ]  
   },  
   "experience":[  
      {  
      // Cancel flow variant-1  
        
         "metricKey":"variation1",  
         // will be passed to UI used for state management for extracting page2 of the flow without querying winning cancellation flow again   
         "flowIdentifier": "CancelFlowVariation1"   
           
          
         // It will determine the eligibility of the cancelflow  
         "condition":"function.isVariation1Applicable" or Weblab.webLabName == "T1",  
         "pages":[  
         // Page-1 in the flow  
            [  
               {  
                  "slotName":"freetrialReminderSlot-coded-widget",  
                  "facets":[  
                     "getSubscriptionDetails",  
                     "productDetails"  
                  ]  
               },  
               {  
                  "slotName":"acs-dynamic-widget",  
                  "facets":[  
                     "getSubscriptionDetails"  
                  ],  
                  "metadata":{  
                     "symphonySlotName":"center-2"  
                  }  
               }  
            ],  
          // Page-2 in the flow  
            [  
               {  
                  "slotName":"offerSlot-symphony-widget",  
                  "facets":[  
                     "getSubscriptionDetails",  
                     "productDetails",  
                     "asin"  
                  ],  
                  "metadata":{  
                     "symphonySlotName":"center-1"  
                  }  
               }  
            ],  
          // Page-3 in the flow  
            [  
               {  
                  "slotName":"cancelSubsSlot-coded-widget",  
                  "facets":[  
                     "getSubscriptionDetails"  
                  ]  
               }  
            ]  
         ]  
      },  
      {      
      // Cancel flow variant-2  
         "metricKey":"variation2",  
          // will be passed to UI used for statemanagement for extracting page2 of the flow without querying winning cancellation flow again   
         "flowIdentifier": "CancelFlowVariation2"  
         "condition":"Weblab.webLabName",  
         "pages":[  
         // Page-1 in the flow  
            [  
               {  
                  "slotName":"offerSlot-symphony-widget",  
                  "facets":[  
                     "getSubscriptionDetails",  
                     "productDetails",  
                     "asin"  
                  ],  
                  "metadata":{  
                     "symphonySlotName":"center-1"  
                  }  
               }  
            ],  
            // Page-2 in the flow  
            [  
               {  
                  "slotName":"cancelSubsSlot-coded-widget",  
                  "facets":[  
                     "getSubscriptionDetails"  
                  ]  
               },  
               {  
                  "slotName":"pauseSubscription-coded-widget",  
                  "condition":"eligibility.isCustomerEligibleForPause",  
                  "facets":[  
                     "getSubscriptionDetails",  
                     "productDetails"  
                  ]  
               }  
            ]  
         ]  
      }  
   ]  
}
```
#### 6.5.1 Components involved
* **Default** : It’s the default cancellation flow provided by YMS. It can be a single as well as multi-page flow which can be configured based on business and product requirement.
* **Experience** : This component will host multiple different variations of cancellation flow provided by business team to the end users whose eligibility will be decided by talking to YMS “Eligibility Retriever” which can either be using weblab or custom validation and performance will be tracked using “MetricKey” field. For example, if the cancel flow is being A/B tested with two different variations, each variation will have a unique "metricKey" to track how each variation is performing in terms of user engagement, conversion rates, etc.
* **Pages **: It is used to host the pages which are retrieved as a part of winning cancellation flow and will help determine no of pages and slot position in the rendered cancellation flow. For example, if the cancel flow has three pages, the "pages" key will contain an array with three arrays, each representing a page and slots which needs to be rendered. For instance, one variation may have a page dedicated to offering a special discount to retain the user, while another variation may prioritise displaying benefit summary.
* **Facets **: It will help determine the data required to build the widgets which will be passed to DEQS which internally contacts slapshot and hydrate those data.
* **SlotName **: It will be the name of the slot as registered in SMWA.
* **MetaData **: It will help determine whether data content needs to be fetched from CMS tools like content symphony or MS3 or others.
## 9. IMR
### 9.1 Config Store \(NA\)
**Below is the price computation logic: **
​
High-level cost for AWS AppConfig: [internal link removed: aws]
|Configuration requests via API Calls|$0.2 per 1M GetConfiguration calls|
|---|---|
|Configurations Received|$0.0008 per configuration received|

Internal discount for using AWS Appconfig:98% [wiki: IMR / 2023_IMR_Rate_Card]
​
Polling rate :- Every 3 hours once a day/8 times per day
Poll per month :- 30
Number of compute unit in SMWA NA : 3 (2 prod + 1 one-box)
GetConfig API call pricing per month :- 3 * 8 * 30 * $0.0000002 = $0.000144
Internal amazon cost after applying 98% discount: $0.00000288/month
​
Approx. number of Configuration Profiles :- 4 (assuming 2 clients each with cancellation flow and eligibility criteria)
Configurations Received pricing per month :- 4 * 3 * 8* 30 * $0.0008 = $2.304
Internal amazon cost after applying 98% discount: $0.04608/month
​
Total cost after discount: $0.00000288/month + $0.04608/month =** $0.04608288/month**
### 9.2 DEQS Scaling \(NA\)
In NA DEQS is scaled to handle 3600 TPS and is receiving ~12 TPS from YMS( Only client in NA). Since DEQS is scaled to handle 300X TPS we are not proposing to scale DEQS. However based on increase in traffic in DEQS over the period of time, this decision can be revisited.
​
Reference : DEQS IMR Analysis [Quip doc LBfrAvvOEak9]
### 9.2 SMWA Scaling \(NA\)
For initial launch we will scale SMWA to support maximum 5 TPS required by the client (DST and AMU) yet to be finalized. Following the best practices suggested by hex [wiki: HEX / HEX-AWS / Operations / Scaling] to ensure availability of our service. We will have below number of compute units and EC2 instances in beta, gamma, prod respectively
​
**Beta: **
Compute unit: **1** (Minimum suggested by hex)
EC2 instance: **3**(Minimum suggested by hex) however we will request an override to support **2 **to be more frugal.
​
**Gamma:**
Compute unit: **1** (Minimum suggested by hex)
EC2 instance: **3**(Minimum suggested by hex) however we will request an override to support **2** to be more frugal.
​
**Prod:**
Compute unit: **3** (Minimum suggested by hex)
EC2 instance: **3**(Minimum suggested by hex)
​
We will create the prod compute unit with 5 TPS which can later be scaled up and scaled down based on the requirement. Hex itself is free however we will be paying for AWS resources like EC2, Virtual Private Cloud (VPC), Route 53, CloudWatch, etc
​
**Resources required:**
* **EC2 Flexible Fleet** machine instance (1 for the HEX itself + minimum what we decided). Instance type depends on what we entered as TPS, vCPU and Memory to Compute Unit creation page.
* **EBS General Purpose Storage** (separate for each machine instance)
* **EC2 Network Load Balancer** to redirect traffic to our containers as they scale up and down
* **Route 53 **DNS entries
* **VPC** for network management and endpoints
* **CloudWatch** metrics and alarms
* **S3** since BATS and BARS uses it to deploy the artifacts brazil created to in AWS account.
* **CodeBuild** since the artifacts need to be build and converted to ECS images.
​
**Below computation is done using 2023 AWS IMR  [wiki: IMR / 2023_IMR_Rate_Card]rate card**
​
Based on hex forecast [wiki: HEX / HEX-AWS / Concepts] p90 cost of hosting **1** compute unit which includes all the AWS resources mentioned above is **127$** per month and **1524$** per year however based on the march  [internal link removed: monthly-statement]billing **72$** were spent to host all the AWS resources required to run the application with less than 1 TPS in beta with m5.xlarge large Ec2 instance and 1 compute unit which can support **5TPS**. Hence taking hex recommendation to compute cost, below is total cost estimated.
​
**Beta: **72$ * 1 (compute unit) = **72$ per month **
**Gamma**: 72$ * 1 (compute unit) = **72$ per month**
**Prod: **72$ * 3 (compute unit) = **216$ per month**
​
**Total monthly cost : 360$**
**Total yearly cost : 360$ \* 12 = 4320$ per year**
​
**References**:
* [wiki: HEX / HEX-AWS / Operations / Scaling]
* [wiki: HEX / HEX-AWS / Operations / CreatingComputeUnits]
* [wiki: HEX / HEX-AWS / Concepts]
* [internal link removed: monthly-statement]
## [💬](#comment-25)10. Over all Effort Estimation
**Note: **Below effort estimates includes both web and mobile surface for any UI changes
|S.No|Task|Service/Application|Efforts (weeks)|Comments|
|---|---|---|---|---|
|1|Rendering Suspended Subscription in YMS|YMS|1.5|​|
|2|Framework changes to provide support for "Resume" button|YMS|0.5|​|
|3|Integrating Resume API|YMS|1.5|KDD Integration|
|4|Support for expectedStatusEndDate field in the SWADataPath model|SWADataPath|1|Required as DEQS responses are modelled into dataPath Response|
|5|Supporting expectedStatusEndDate in DEQS response and related changes in YMS|YMS|0.5|​|
|6|DEQS WW expansion|YMS|​|DEQS WW Launch on YMS [Quip doc 6rZVAbFhOJvj]  
This will be taken parallely initial MLP is US where DEQS is already launched|
|7|​|YMS|0.5 - 1|Will depend on pause intent field design and can be done paralley to expectedStatusEndDate onboarding if we have the clarity on the fields which will be exposed  
  
Changes will only be done in framework provided widgets and not custom widgets|
|8|Display alert notification when redirecting to YMS Page based on the parameters for cancellation flow|YMS|0.5|This will be used to display notification banner in YMS in success and failure scenario after redirection from SMWA. Will require mocks on how success and failure scenario would look like|
|9|Handling pause widget eligibility|SMWA|2|Includes Config Store model changes|
|10|Creating local Pause Widget|SMWA|2|YMS will be proposing DST mocks to it's future clients as well just that pause API will be different for YMS and DST|
|11|Handling winning cancel flow|SMWA|1|Using RX Java to parallelize the calls|
|12|Building Soft cancel widget|SMWA|1|Need mocks|
|13|AWS App Config Model and related code changes to accept the new JSON response|SMWA|1|This includes updating the app config integration to use SMWA aws accounts|
|14|Handling Dynamic content rendering through Content Symphony|SMWA|0.5|Verifying the existing integration and onboarding the pageType and pageId if required|
|15|Pre-prod and prod infra creation|SMWA|1.5|​|
|16|Unit tests|SMWA|2|For existing code|
|17|Integration test framework - re-use MYCD framework|SMWA|4|1. Extending MYCD framework to support new use-case  
2. Writting IT for existing code  
3. Writting IT for new code|
|18|RTLA/Timber/Sushi/cloudwatch setup|SMWA|1.5|​|
|19|ClickStream onboarding|SMWA|2|This can be parallelized|
|20|ANVIL certification|SMWA|8-10 weeks|Need to work on parallely as SC is required|
|21|Monitors and alarms|SMWA|0.5|​|
|22|Documentation|SMWA|0.5|​|
|23|SIM folder and CTI for TTs|SMWA|0.5|​|
|24|Integrating KDD API for pause on renewal date|SMWA|1.5|​|
|25|"Continue to Cancel" and "Keep my subscription" widget|SMWA|1|Continue to cancel will host the logic to fetch the next page|
|26|Encrypting flowIdentifier parameter|SMWA|0.5|​|
|27|CSRF Onboarding|SMWA|1|​|
|28|Load / stress testing|SMWA|TBD|​|
|29|Creating help pages and knowledge central page updates of CS agents.|​|​|​|

## 11 References 
* CX experience in YMS for prime “Pending Pause” subscription: [internal link removed: maxis-file-service-prod-pdx.pdx.proxy]
* CX experience in YMS for prime “Suspended subscription”: [internal link removed: maxis-file-service-prod-dub.dub.proxy]
* Horizonte Amabot Integration : [wiki: Horizonte / Dive_Deeper / Integrations / Amabot]
* [\[Tech Strategy\] Introducing Pause and Resume for Subscriptions][10]
* Restart API Design [Quip doc Lsf1AVKOeWV8]
* YMS - Federated Cancel design [Quip doc ZpfsA6nNMOTb]
* Mocks : Pause in business owned subscription cancellation flow and through YMS page \(AMU subscription example\):: PRFAQ- Introducing Pause & Resume for subscriptions [Quip doc NJhWAHzDVmGZ]
* [wiki: Dram]
* [wiki: Dram / PageOnboarding]
* [wiki: Dram / Runbooks / RenderingTechCLI]
* [wiki: Dram / SchemaFacets]
* [internal link removed: evergreen.corp]
* [wiki: Horizonte / Integrations / Dram]
* [wiki: Amabot / Documentation]
## 12. Appendix
### 12.1 Alternate options considered
#### 12.1.1 Using DES for determining Pause Widget eligibility
In the above sections it’s proposed to use YMS Config store to host the Pause Feature eligibility as effort required to design DES and CRS is high as 20 Weeks. However long term SMWA will move all of it’s eligibility configs to DES where configs are updated dynamically using DigitalProductManagementConsole and will be prioritized in Phase#2 of the project. Please refer below sequence diagram to understand DES based policy interaction with SMWA.
​
**Note:** Below sequence diagram is drafted for pause widget but it can be used for one or more widget for similar use-cases by parallelizing the calls.
[image: Screenshot 2023-03-08 at 1.58.38 AM.png]Source : [short link removed]
​
**Note: **Exact API and final set of parameters to be passed to DES will be finalized based on their respective design as storing eligibility criteria and related work on CRS and DES is still pending.
#### 12.1.2 Config store choices considered instead of AWS AppConfig
**12.1.2.1 Brazil config**
​
Page config layout as well as eligibility condition can be stored in local brazil config as well however the approach is dropped due to following reasons.
* Any changes in config to change the layout or eligibility criteria has to go through regular SMS release cycle.
* Changes will not be instant and will reach prod only after scheduled release.
* Development effort would be high as code changes would be required.
#### 12.1.2  Pause Widget using PrimeCM and MS3 
In this approach SMWA will use MS3ContainerService to fetch the entire pause widget build using (HTML, CSS, JS and Free marker template). Since Prime CM/Content Symphony and MS3/Amabot are on path of convergence we will onboard directly to the Symphony UI but with the PrimeCM migration flag on for our locations, which will allow us to schedule Freemarker Content on our Symphony locations and call the MS3ContainerService for rendered Freemarker. The MS3ContainerService is also Converging to the Symphony runtime Amabot, but the client side changes from that are further away.
* Creating slot in symphony for PrimeCM template : [wiki: PrimeTeam / PrimePlatformTeam / CMPortal / UserGuide / CreatingMS3LocationsinSymphony]
**Onboarding DEQS to VVP **
​
DEQS will be onboarded as Predicates and View Value Producers \(VVPs\) [wiki: PrimeTeam / PrimePlatformTeam / MS3 / Notes / VVP_Schema_Definition] directly using symphony providers [wiki: ContentPlatform / SymphonyDataProviders] to fetch the
required data (Renewal Date) to construct the widget. VVPs and Predicates are Data that are consumed in Page layouts and Widget scheduling. Pause Period will be passed as additionalRequestMetadata where as other data like text on pause widget and relevant links will be passed by creating a shared inner template, and schedule outer templates under different eligibility that pass different parameters to the shared inner template
* Sample onboarding request : [SIM P70191833]
* Self Service Onboarding : [Quip doc bHwdAVKKvqoA]
* Passing dynamic content to MS3 : [internal link removed: refresh.sage]
* Using additionalRequestMetadata : [short link removed] and [SIM PrimeCMOps-91]
**Overall interaction diagram**
[image: primeCM-Symphony-MS3.drawio.png]​
**API Integration **

```
// Request Meta Data field  
RequestMetadata.builder()  
                .withSessionID(ms3GetContentRequest.sessionID())  
                .withMarketplaceID(ms3GetContentRequest.encryptedMarketplaceID())  
                .withLocale(ms3GetContentRequest.locale())  
                .withCustomerID(ms3GetContentRequest.customerID())  
                .withWeblabCookieOverride(ms3GetContentRequest.weblabCookieOverride())  
                .withIsAmazonIP(ms3GetContentRequest.isAmazonIP())  
                .build();
```

```
// Configure MS3 request params  
final ContentSelectionRequest contentSelectionRequest = ContentSelectionRequest.builder()  
                .withMarketplaceID(ms3GetContentRequest.encryptedMarketplaceID())  
                .withView(ms3GetContentRequest.view())  
                .withPlatform(ms3GetContentRequest.platform())  
                .withRequestMetadata(requestMetadata)  
                .withExecutionInstructions(executionInstructions)  
                .withSlotContextList(slotContexts)  
                .withGlobalContext(globalContext)  
                .build();  
                  
final ContentSelectionResponse contentSelectionResponse = ms3ServiceClient.getMs3Client().newGetContentCall().call(contentSelectionRequest);                
```
**Parameters Involved**
* **SlotContexts**: List of slot for which content needs to be fetched from primeCM
* **View: **View name as registered in MS3
* **Platform: **Platform name as registered in MS3
#### 12.1.2.1 Pro’s
* Ability to plug in dynamic content from services into widgets using view value providers (VVPs)
* Widgets can be reused on pages, templates can be imported within other templates
* Well defined code review and publish process for templates
* Well defined QA process
#### 12.1.2.2 Con’s 
* Requires using multiple tools, one for editing and another for scheduling
* We will rely on an external team to power all of our content.
* A steep learning curve for marketers for Content Editing as editing will use FreeMarker templates to create content.
* No more a recommended way by the platform team as Prime CM and Symphony is on a path of convergence
* MS3ContainerService runtime for rendering freemarker template built using primeCM will be converged with amabot. Soon after integration we will be involved in the migration process.
* High on-boarding effort.
**References**
* Sage Query raised : [internal link removed: refresh.sage]
* SIM to MS3 team : [SIM MS3Ops-1452]
* Moving to symphony : [wiki: PrimeTeam / PrimePlatformTeam / CMPortal / UserGuide / MovingToSymphony]
* PrimeCM Template in Symphony : [internal link removed: console.harmony]
#### 12.1.3 Pause Widget using DRAM and Cards
In this approach SMWA will use DRAM API to call the painters (cards) and fetch the entire pause widget built on Kata template. DEQS will be on-boarded to Amazon API to fetch the required details(Renewal Date) to construct the widget as that’s the only data source for cards. Refer [Quip doc 1gs9AaWxrwam: LLD YMS Federated Pause Widget in Cancellation Flow] section to understand widget creation using cards and DEQS onboarding to AAPI. Other data like text on pause widget and relevant links will be fetched from amabot and Pause Period and subscriptionId (required to query DEQS) will be added as a pageContextMetadata field. Dram will take the request parameters sent to it to fetch content from Amabot, and then it will take responsibility for rendering that content according to the painters (Cards) configured for that request.
​
**How will painter\(Card\) will be invoked with DRAM ?**
​
In order to use Amabot as a content source in Dram, the request to Dram will include **`contentSource=Amabot`** and we must use AmabotContentSourceParams [package DramInterface, file src/com/amazon/dram/model/parameters/AmabotContentSourceParams.java] as the contentSourceParameters. DRAM will fetch the content from amabot and identify the component which is attached to it and extract out the “facets” field which is stored as implementation name in component meta data. For example, in the implementations section of the plain-text-card-cards-painter-content component [internal link removed: console.harmony] we can see `"cardId": "plain-text-card-cards-painter-content"`. Dram will find a matching painter based on the facet and other meta data which maps to facet’s rule in card [package SymphonyCardsDemoCards, file plain-text-card/card.json L15-L19]
​
Refer 12.2 Creating a widget using cards [Quip doc 1gs9AaWxrwam] section to understand cards widgets creation and scheduling through amabot.
​
**Overall interaction diagram**
[image: SMWA-DRAM-CARD-INTEG.drawio(1).png]​
​
**API Integration **

```
// Configure the Amabot params  
final AmabotContentSourceParams contentSourceParams = new AmabotContentSourceParams();  
        contentSourceParams.setAmabotContainerType(AMABOT_CONTAINER_TYPE);  
        contentSourceParams.setAmabotContainerId(AMABOT_CONTAINER_ID);  
        contentSourceParams.setSlotNames(AMABOT_SLOT_NAMES);
```

```
// Configure the Dram request params  
 final RequestContext dramRequestContext = DramRequestUtils.getDramRequestContext(PAGE_TYPE);  
 final RenderRequest dramRenderRequest = RenderRequest.builder()  
 .pageId(DRAM_PAGE_ID)  
 .requestContext(dramRequestContext)  
 .pageContext(pageContextMetadata) // Pass Pause Period and access in cards  
 .contentSourceParameters(contentSourceParams)  
 .contentSource(DRAM_CONTENT_SOURCE)  
 .build();
```

```
// Load the client used to call Dram and render Cards  
            final PercolateUIClient dramClient = DramClientRetriever.resolveCurrent().get();  
            final PUIResponseAccessor dramResponseAccessor = dramClient.callStreaming(dramRenderRequest, Headers.resolveCurrent()::get,  
                DramRequestUtils.getDramMetricsConsumer());  
            final String slot1Content = dramResponseAccessor.getPartBySlotName(SLOT_1).get().getBody();  
            final String slot2Content = dramResponseAccessor.getPartBySlotName(SLOT_2).get().getBody();  
  
            // Add the card content to the view model  
            mav.addObject(SLOT_1, slot1Content);  
            mav.addObject(SLOT_2, slot2Content);
```
**Parameters Involved**
* **AmabotContainerType**: This is the same as the Page Type value that is used for targeting placements in Symphony. Each page type is served by a single application. Refer [internal link removed: console.harmony] to onboard a new page type to amabot
* **AmabotContainerId: **It is same as pageId in amabot/symphony from which to request the content.The containerID identifies an individual instance of a page within a page type
* **SlotNames: **The slots for which to request content from Amabot.
* **PageId: **PageId used to onboard with Dram. Refer [wiki: Dram / PageOnboarding] to onboard new pageId to DRAM.
* **ContentSource: **It will always be “Amabot”.
**12.1.3.1 Pro’s**
* Working editor tool support - Interactive UI to help building the page
* It enables write once, run anywhere UI development by maintaining a platform independent HTTP interface for rendering content.
* Entire widget can be created remotely and any changes to UI and layout and input parameters will go independent of SMWA release strategy.
* DRAM/Cards is now the recommended way of building the widgets rather than using Prime CM and Free Marker templates.
**12.1.3.1 Con’s**
* High on-boarding effort.
**Estimates**
|S.No|Task|Service/Application|Efforts (weeks)|Comments|
|---|---|---|---|---|
|1|Pause Widget creating using Cards|SMWA|4|​|
|2|Pause Widget creating using MS3|SMWA|4|​|
|3|DRAM Onboarding and creating a widget using cards|SMWA|10|1. Rampup and Onboarding Page to DRAM - 1.5 weeks  
2. Configure campaigns, placements, slots, painters etc. in Symphony : 1 week  
3. Integrate DRAM NAWS APIs with SMS : 1.5 weeks  
4. Create a widget using card : 4 weeks   
5. Onboard DEQS to amazon API: 2 weeks|

​
#### 12.1.4 Pause Widget using percolate as content source
DRAM integration can happen with either “Amabot” or “Percolate” for fetching the content. However the latter option was dropped due to following reasons.
* Percolate uses RSS(Remote Strategy Services) that can be used to generate responses on fly (such as coming up with a list of ASINs tailored to the customer that the content is for) which is not our use-case. we will call DRAM to fetch the pause widget only based on the customers eligibility which will be registered in YMS “Eligibility Retriever”
* Percolate is using ML based recommendation to render the sutible widget which is again not our use-case as we are not looking for recommendations.
### 12.2 Creating a widget using cards
* Install the cards CLI and use that to build a CDK package. Follow the steps mentioned [internal link removed: evergreen.corp] . This will help setting up local development server where we can work and preview . Note although code will be owned by us but infra to run the code will be owned by Cards.
* Integrate with Amazon API to fetch the data required to build the widgets. We can either use existing API or onboard a new API. For our use case we will onboard DEQS to AAPI to fetch the required details to build the pause widget. Follow the steps mentioned [internal link removed: evergreen.corp] for same.
* Schedule the card using DRAM and content symphony. Follow the steps mentioned [internal link removed: evergreen.corp] for same.
* Two creatives are needed, one for scheduling content in Amabot, and one for scheduling the card painter in Dram
* The parameters in the Symphony creative will be populated in the metadataMap parameter of the CardInput.
**References**
* Cards meta data map input : [short link removed] and [internal link removed: refresh.sage]
* See sample creatives in [wiki: Symphony / UsersGuide / Cards]
* Get content from cards : [internal link removed: refresh.sage]
* Cards onboarding pre-req: [internal link removed: console.harmony]
### 12.3 DEQS WW expansion estimates
> Estimates have some level of uncertainty. Proposing with 80% confidence.|Region|MarketPlace|Infrastructure setup|Data backfilling|Comparator scripts e**xecution**|Missing Record Found|Total Records|Effort required|SPID's which requires backfilling|
|---|---|---|---|---|---|---|---|---|
|NA|US|☑|☑|☑|​|​|​|​|
|​|CA|☑|☐|☐|10Lakh|51749893|5 days|​|
|​|MX|☑|☑|☐|​|3CR|3 days|ALEXA_SKILLSTORE__MX and AMAZON_MOM________MX|
|​|BR|☑|☐|☐|​|5CR|5 days|AIVSUB_THIRDPARTY_BR  
  
AMAZONVIDEOSUB_BRAZL  
  
DIGITAL_MUSIC_SUB_BR  
  
KINDLE_UNLIMITED__BR  
  
MAS_IAP_PUBLISHER_BR  
  
MAS_IAP_SDK_______BR  
  
PRIME_DEV_ADMIN___BR|
|​|​|​|​|​|​|​|​|​|
|EU|UK|☑|☑|☐|10k|125627435|12 days|​|
|​|DE|☑|☐|☐|30Lakh|97513976|10days|Amazon MOM and Amazon student|
|​|FR|☑|☐|☐|10Lakhs|52090199|5 days|AMazon MOM|
|​|IT|☑|☑|☐|30k|36861031|3.5 days|​|
|​|ES|☑|☑|☐|2Lakh|35623947|3.5 days|​|
|​|​|​|​|​|​|​|​|​|
|FE|JP|☑|☑|☐|​|​|​|​|
|​|AU|☑|☑|☐|10k|16373762|2 days|​|
|Total|​|​|​|​|​|​|34 days|Taking max of all 3 regions as we can run comparator scripts parallely in all the regions|

|S.No|Task|Estimate|​|​|Comments|
|---|---|---|---|---|---|
|DEVELOPMENT|​|​|​|​|​|
|1|Pre-requisites: Permissions, MCM, Subscribing to live events, AWS CLI setup, etc|2 days|​|​|one time setup for all the business|
|2|Related slapshot changes for each marketplace|5 week|-|-|0.5 weeks for each marketplace|
|3|Debugging, code changes and dev testing on local for DEQS|10 days (1 day for each marketplace)|​|​|will be done post backfill|
|4|CRs|​|​|​|Can be done parallely if required|
|​|Total|**37 days**|​|​|Can be done parallely with comparator script execution|
|POST DEVELOPMENT|​|​|​|​|​|
|1|QA testing|0.5 week per marketplace|​|​|​|
|2|Scaling|In parallel to above|​|​|DEQS IMR Analysis [Quip doc LBfrAvvOEak9]|
|3|Bug fixing|2 weeks|​|​|All the marketplaces considered|
|4|QA Sign-off|​|​|​|​|
|5|Launch pre-requisites: MCM, dial-up plan, sign-off, etc|2 days will be common template for all the marketplaces|​|​|​|
|6|Shadow mode in DEQS (T2)|1 week|​|​|​|
|7|Reverse shadow mode in DEQS (T3)|1 week|​|​|​|
|8|Launch (without shadowing)|3 days|​|​|​|
|​|Total|**63 days**|​|​|​|

## 13. Open Questions
* Can SWAData Path provide support for “expectedStatusEndDate”
 * Raised [ticket D73448846] for same.
* How will “Pending Pause” subscriptions messaging will be show in YMS ?
 * Will depend on the “Pending Pause” intent field design.


## Comments

### Comment Thread 1 {#comment-1}

> Pause and Resume

Ajay Kannuri: What's PAUSE and Resume here ? 

Does this mean auto-renew on/off ?

### Comment Thread 2 {#comment-2}

> Framework should be extensible to support marketing content, retention offer and/or benefit usage dashboard in cancellation flow based on customer targeting.

Yash Raj Banka: Reworded based on offline chat

### Comment Thread 3 {#comment-3}

> each page of cancel flow within2 seconds

Parag Chheda: agree

Yash Raj Banka: archiving as we we will be targetting 2 sec

### Comment Thread 4 {#comment-4}

> 

Yagnaprabu M: I believe DES is owned by DA. Please check

Yash Raj Banka: Thanks for pointing out, I have updated

### Comment Thread 5 {#comment-5}

> 4.2 Sequence Diagram

Junhao Shi: also this is a good sequence diagram: 

though it's in this doc (specific to pause widget), i think it is general to all widgets. what’s gap between the target in this diagram vs what the current POC has? I think it’s important to call out the diff between the two so we know what work is needed. It will for sure benefit SubsCX's work as well

### Comment Thread 6 {#comment-6}

> Subscription Manager Web Application”

Utkarsh Chaudhary: Let's discuss this further.

Yash Raj Banka: Discussed offline. Archiving

### Comment Thread 7 {#comment-7}

> 

Yash Raj Banka: Change extract -> filter

### Comment Thread 8 {#comment-8}

> age

Yagnaprabu M: I don't think there is a need to store page value in the URL at all - as this is going to be 1 always.

Yash Raj Banka: Correct, i have updated the design diagram and re-worded

archiving

### Comment Thread 9 {#comment-9}

> currentPageNumber, totalNumberOfPages and isNextPageAvailable to UI

Yagnaprabu M: I believe this is not applicable anymore. Please confirm and remove

Yash Raj Banka: We will still need to pass this to UI as we will need to show/hide certain components based on whether next page is available or not. However only currentPageNumber parameter will be sent in ajax call to fetch the new page

### Comment Thread 10 {#comment-10}

> “Cancel Flow Executor” will talk to “Page Config retriever” to fetch all the cancel flow present along with the slot details and meta data for the business from AWS App config.

Parag Chheda: thanks

Junhao Shi: Given this is a LLD, more clarity is needed on how to "figure out the winning cancellation flow without querying again". Looks like you are proposing some caching mechanism? What will be the key? Is it internal or external?

Another trade-off we need to make. I think we need to evaluate the priority/urgency of the following problems before adopting the caching (or any other) solution: 1. potential extra cost of recomputing when fetching every page for the same flow; 2. potential inconsistent user experience when JSON is updated while user is jumping to another page. Problem 1 is not confirmed; problem 2 is something we can control as part of the experiment (we can coordinate with our clients to make sure they do not update the JSON during the experiment).

Yash Raj Banka: > Given this is a LLD, more clarity is needed on how to "figure out the winning cancellation flow without querying again". Looks like you are proposing some caching mechanism? What will be the key? Is it internal or external?

You can refer https://quip.com/1gs9AaWxrwam#temp:C:DRD708c9a7e35e847d9807966e61 section to understand the winning cancellation flow logic. Based on my latest comment i'm now not proposing to store the data as a cache rather we will use a unique identifier for each flow that will help maintain the state

> potential extra cost of recomputing when fetching every page for the same flow

App config client maintains caching at it's layer so it should not be a problem, plan is to pass a unique identifier back with everypage and use the identifer and pageNumber to extract the next page in the flow. It's already covered in ExecutionSequence#5

Junhao Shi: Thanks. I confused identifying which cancel workflow with identifying which page. Makes sense. However I put a comment in the cancellation flow section. I think the entire problem can be avoided for 7/30: https://quip.com/1gs9AaWxrwam#temp:C:DRD082af0322c834e818a16f0566

### Comment Thread 11 {#comment-11}

> Default Cancel flow provided by YMS (which includes pause widget) is extracted out and winning cancel flow is decided. Please refer Handling winning cancel flow section to understand more on winning cancel flow related logic.

Utkarsh Chaudhary: No.

I mean UI application.

Yash Raj Banka: Discussed offline. Archiving

### Comment Thread 12 {#comment-12}

> <RESPECTIVE_AMAZON_RETAIL_DOMAIN>/sms/cancelflow/ajax/getPage

Yagnaprabu M: Please make sure you are passing these values as form-data

Yash Raj Banka: Yes, these values will be passed as formData in post request added it in the query parameters for better readability, however i'm changing this

Added a section "Related form data" param for the variables that needs to be passed in post request

### Comment Thread 13 {#comment-13}

> 4.4 Failure handling

Yagnaprabu M: Can you also cover 1. Invalid/missing parameter failure, 2. ownership failure, 3. when related business is not on-boarded and what failure to pass back to them?

Yash Raj Banka: addressed

### Comment Thread 14 {#comment-14}

> Instance#1: When cancellation flow config is not found after redirecting to “sms/cancelflow/” endPoint

Yagnaprabu M: This talks about 2 cases. Not able to find winning cancel flow vs not able to find any cancel flow. For case#1, we need to fall-back to the default cancel flow. For case#2, I am aligned to pass failure message back to the caller.

Yash Raj Banka: ACK, i have updated it accordingly

### Comment Thread 15 {#comment-15}

> Based on the mocks entire

Yagnaprabu M: Looks like we have 2 different mocks 1) from DST team, 2) from YMS product team. https://quip.com/EXF9EAAfU0g can we bring this to YMS product team's visibility? Ultimately we need to have common UX across different businesses (in YMS and in cancel flow) in order for customer to understand easily. Check if DST provided mocks are generic enough to be used for other businesses - based on it, we can get YMS PM alignment into providing the same UX to other businesses as well.

Yash Raj Banka: Tagging https://quip.com/abe9EAQrtop https://quip.com/VOF9EArfMJ2 to provide inputs on same. 

Refer https://quip.com/85CKArlk5YQq#temp:C:cNY2fd83cf918904b3b8b8ff6425 to understand the proposed mocks for DST. I'll also bring this topic up in next follow up call with SubsCX team

Parag Chheda: https://quip.com/VOF9EArfMJ2 - can you please conclude on the mocks?

Shumaila Sarwar: I have meeting with https://quip.com/MUP9EAe233e today to clarify and close this.

Discussewd with https://quip.com/MUP9EAe233e. we will go ahead with the cancel federated mocks as final and udpate the pause & resume mocks based of that.

### Comment Thread 16 {#comment-16}

> Thats all, YMS will then start showing the widget out of the box with dynamically schedule content.

Yagnaprabu M: Can you also talk about registering this widget in SMS?

Yash Raj Banka: ACK, updated https://quip.com/1gs9AaWxrwam#temp:C:DRDb89f90181ec248a3a1ae872bf

### Comment Thread 17 {#comment-17}

> Use the same above registered slotName in p

Yash Raj Banka: Re-word it

done

### Comment Thread 18 {#comment-18}

> Business like Prime and Kindle are storing Pending Pause intent tag as a meta data field in subs and hence separate on-boarding are required for such business to display “Pending Pause” related info

Yash Raj Banka: https://quip.com/abe9EAQrtop could you help confirm the latest on this, do we have alignment from product to include this as fast follow or needs to considered in the current scope ?

Shumaila Sarwar: I agree with parags approach to keep consistent CX. and fast followup on the subs business who already offer the Pause feature through tag. IMO its not just displaying the pending pause but we should be thinking on how to onboard those subs to our solution and offer the consistent CX.

### Comment Thread 19 {#comment-19}

> Feature Meta-data

Yash Raj Banka: "will be paused on mm/dd/yy" can be next renewal or next charging need to get this clarity from https://quip.com/dBC9EAQtu0Y on how this data will be extracted

Utkarsh Chaudhary: https://quip.com/EXF9EAAfU0g As of now, for all the subscriptions, the renewal date would be used for the date mentioned above.

Next charging date will come into picture for only free trial subscriptions.

https://quip.com/VOF9EArfMJ2 Do we see a use case where we would want to pause a free trial subscription. For this subscription, charging wouldn't have happened. 

Will the user be allowed to pause on the starting date?

Is this type of use case mentioned in the PRD?

cc: https://quip.com/OVQ9EA2Zsgt https://quip.com/abe9EAQrtop

https://quip.com/EXF9EAAfU0ghttps://quip.com/OVQ9EA2Zsgt

We have confirmed that endOfContractDate can be used to display the field - "will be paused on mm/dd/yy" for all the subscriptions.
👍 1

### Comment Thread 20 {#comment-20}

> 7.1 Handling pause widget eligibility

Yagnaprabu M: Handling this eligibility under a single experiment will make it hard to determine the success of this feature - please consider this success measuring criteria to have multiple experiments configured.

Yash Raj Banka: Yes, there will be multiple experiments which will be configured one with pause widget and soft-cancel widget and one with soft-cancel widget only which will help in determining the success of the feature

Which is called out under https://quip.com/1gs9AaWxrwam#temp:C:DRD4dc9dbc176164d9cac0883c79 section

### Comment Thread 21 {#comment-21}

> "totalNumberOfallowedPauses": "4",          "totalNumberOfallowedPausesDuration": "Number",          "totalNumberOfallowedPausesDurationUnit": "STRING_ENUM",          "subscriptionOwnershipPeriod": "3"

Junhao Shi: 1. Is it correct that these conditions will be implemented by DA as default conditions which clients can use right away? 2. If not enough, client can change/add/remove config? 3. if 1 is true, how do you plan to implement allowedNumberOfPause? I believe you need another system to "remember" how many times a user has paused this subscription so far. Interested in the details.

Yash Raj Banka: 1. Yes, DA will implement this by default, however we need to understand whether these conditions are sufficient for initial phases

2. Yes based on the initial configs provided logic will be coded, however it's would be better if we can get clarity on the requirements before hand only so that if required we can modify the JSON accordingly

3. It's already covered in design, refer https://quip.com/1gs9AaWxrwam#temp:C:DRDa619bf1200c945688852dffb0 section

Junhao Shi: For SubsCX, the only condition is user is allowed to pause only once every 12 months. Reference: https://quip.com/1O3IAVt7g0NT#temp:s:temp:C:MLD4483e8c414f146eebb30ff85e;temp:C:MLDcd1ebf193e994c128f9c98db4. I will add it in the dev requirement as well, see here: https://quip.com/85CKArlk5YQq#temp:C:cNY58d1325eeeec4124b2255c6a4

Yash Raj Banka: Do you have any restricts on whether customers should be owning the subscription for X months/year to be eligible for pause ?

Junhao Shi: We don't have that requirement.

Yash Raj Banka: https://quip.com/BUX9EA70a65 can you also confirm what's your pause use-case. 

Are we allowing customers to pause on free trial ?

i.e if they have one month of free-trial and next renewal is paid do we want to allow the customer to pause in this use-case ? or we are only allowing the customers to pause when they have a paid plan

or do you only want to allow them to pause on next charging date in scenario when customers are having 3 months of free-trial and they are trying to pause at first month itself ?

Junhao Shi: Confirm customers currently in free-trial can not pause their subscription

### Comment Thread 22 {#comment-22}

> totalNumberOfallowedPausesDuration

Yash Raj Banka: https://quip.com/OVQ9EA2Zsgt let me know if below updated attributes looks self explanatory ?

"pauseEligibilityCondition": {

 "totalNumberOfallowedPauses": "4",

 "totalNumberOfallowedPausesDuration": "Number",

 "totalNumberOfallowedPausesDurationUnit": "STRING_ENUM",

 "subscriptionOwnershipPeriod": "3",

 "subscriptionOwnershipUnit": ENUM // "days", "months", "year"

 }

https://quip.com/abe9EAQrtop I had an offline discussion with prabu on the updated fields he's aligned on the new fields however he wanted to get your alignment as well. Could you please help confirm if the updated field looks good ?

Parag Chheda: https://quip.com/EXF9EAAfU0g - can you explain meaning/usage of the updated fields like subscriptionOwnershipUnit, totalNumberOfallowedPausesDuration?

Yash Raj Banka: It's already covered https://quip.com/1gs9AaWxrwam#temp:C:DRD6fe467e95b764fbe933f419f5 

`subscriptionOwnershipUnit` and `subscriptionOwnershipPeriod` : It will be used to determine scenarios like "Customers should be owning subscription for atleast 6 months" for them to be eligible for pause. Here 6 will be `subscriptionOwnershipPeriod` and months would be `subscriptionOwnershipUnit`

`totalNumberOfallowedPausesDuration` : It will help determine how many times a customer is allowed to pause a subscription in given time frame. i.e allow customers to pause only 2 times in 3 months. Here 3 is `totalNumberOfallowedPausesDuration` and months is `totalNumberOfallowedPausesDurationUnit`

### Comment Thread 23 {#comment-23}

> 8. JSON Structure

Junhao Shi: I assume this structure is per client? Meaning at a high level AppConfig can have many clients' config, each client will have one or multiple cancel flow, each flow has multiple pages, and each page has multiple slots

If it is per client, which I think it should, for subscx's client we can define only one cancel flow: the one we will be launching. Will this help avoiding the entire problem of identifying the winning cancel flow? Having multiple cancel flow is a good feature in the long-term for more dynamic experience, but for the 7/30 experiment, we don't have such requirement.

Yash Raj Banka: > I assume this structure is per client? Meaning at a high level AppConfig can have many clients' config, each client will have one or multiple cancel flow, each flow has multiple pages, and each page has multiple slots

Yes correct

> If it is per client, which I think it should, for subscx's client we can define only one cancel flow: the one we will be launching. Will this help avoiding the entire problem of identifying the winning cancel flow? Having multiple cancel flow is a good feature in the long-term for more dynamic experience, but for the 7/30 experiment, we don't have such requirement.

Got it, but i don't think enabling this feature as a part of current launch would be an issue, as App config is already dynamic we just need to make sure calls are parallelized

Junhao Shi: Your call. Just wanted to point out we will only have one flow, so that you have enough information to prioritize DA side's work, e.g. 1w on allowing multiple cancel flow, vs make it Prod ready 1w sooner (I'd prefer the latter)

### Comment Thread 24 {#comment-24}

> isCustomerEligibleForPause

Yash Raj Banka: Yes correct

### Comment Thread 25 {#comment-25}

> 10.  Over all Effort Estimation

Yagnaprabu M: Consider effort for creation of help pages and knowledge central page updates of CS agents.

Yash Raj Banka: added


### Other Comments

> Thread 1

Yash Raj Banka: Moved it under non-functional requirement based on offline discussion

---

> Thread 2

Yash Raj Banka: Have re-worded based on offline connect

---

> Thread 3

Junhao Shi: DST is not AAPI enabled yet.

Yash Raj Banka: Skipping this comment as we are building local widgets now

---

> Thread 4

Yash Raj Banka: Capture this in the document

Covered under https://quip.com/1gs9AaWxrwam#temp:C:DRD4dc9dbc176164d9cac0883c79

Archiving

---

> Thread 5

Yash Raj Banka: acknowledged. I'm updating the LLD accordingly

---

> Thread 6

Yagnaprabu M: I believe this is introduced to reduce the latency needed for rendering the cancel flow as we are avoiding retrieving subs detail during the initial phase of the cancel flow. However, before returning the successful page, make sure to validate that passed serviceProviderID is valid as per subscriptionId. In this way, we can avoid fraud use-cases where different/wrong serviceProviderId is passed.

Yash Raj Banka: Yes that's the plan, during development we will make sure that validation is successful before returning the page back to the customers

---

> Thread 7

Yagnaprabu M: Make sure we can accept both relative and absolute URL here

Yash Raj Banka: ACK. I have updated the comments already

---

> Thread 8

Yagnaprabu M: Can you add a section that talks about output/response we send back to the client redirect URL?

Yash Raj Banka: done

---

> Thread 9

Yagnaprabu M: I dont think we need to pass this URL everytime we make an AJAX call as this data is persisted in the page.

When AJAX call fails, you can pass failure code to the page and let the page decide what should be the behavior - showing failure message vs redirecting back to client page

Yash Raj Banka: Makes sense

---

> Thread 10

Yagnaprabu M: Can we encrypt this? If this parameter is exposed to outside world, it can lead to fraud use-cases.

Yash Raj Banka: ACK, we will encrypt this field and pass to UI and decrypt it at backend

---

> Thread 11

Yagnaprabu M: Can you please double check this?

Yash Raj Banka: fixed

---

> Thread 12

Yagnaprabu M: Please note that, the efforts for UI changes should include for both desktop and mobile surface.

Yash Raj Banka: Added under a note to provide the clarity

---

> Thread 13

Yagnaprabu M: I believe we will only be making changes in YMS offered standard widget (or specific custom widget) to start with. And not on all custom widgets. Can you confirm?

Yash Raj Banka: Yes we will be making changes in only YMS offered standard widgets and not custom widgets

---

> Thread 14

Yagnaprabu M: Is this dedicated effort or parallel effort?

Yash Raj Banka: 60% would be dedicated and 40% would be parallel considering engineers have never worked on certification before

---

> Thread 15

Yagnaprabu M: This might need more effort. Can you double check on this aspect?

Yash Raj Banka: Confirmed with dhruv and sumit who earlier worked on the framework and accordingly updated the estimates

---

> Thread 16

Yagnaprabu M: This might need datapath language knowledge (learning curve). Pls consider that.

Yash Raj Banka: It would not be much effort only model chnages are required, however i have updated the estimates and added 0.5 weeks

---

> Thread 17

Yash Raj Banka: Adding this as it was missed while re-arranging the estimates

---

> Thread 18

Yash Raj Banka: modifying it to 2 weeks based on offline connect with pramod

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | bHwdAVKKvqoA |
| Quip doc | abe9EAQrtop |
| Quip doc | dBC9EAQtu0Y |
| Quip doc | OVQ9EA2Zsgt |
| Quip doc | ZpfsA6nNMOTb |
| Quip doc | M3OoAKHcWc6A |
| Quip doc | NJhWAHzDVmGZ |
| Quip doc | X648AmLvjZDg |
| Quip doc | aKhbAr5pBUct |
| Quip doc | eDyOAWjOl0Fb |
| Quip doc | Lsf1AVKOeWV8 |
| Quip doc | LBfrAvvOEak9 |
| Quip doc | 6rZVAbFhOJvj |
| Package | SWADatapathUtils |
| Package | SWASubscriptionManagerSharedModel |
| Package | HorizonteSWASubscriptionManagerWebApp |
| Package | SWASubscriptionWidget |
| Package | SubscriptionService |
| Package | SymphonyCardsDemoCards |
| Package | DigitalEntityQueryServiceInterface |
| Package | SubscriptionManagerService |
| Package | SWASubscriptionManagerSharedUtilities |
| Package | DramInterface |
| Wiki page | Horizonte/Dive\_Deeper/Integrations/Amabot |
| Wiki page | Symphony/UsersGuide/PageTypes |
| Wiki page | Subscriptions/SubscriptionService/GettingSubscriptionData |
| Wiki page | HEX/HEX-AWS/Operations/Scaling |
| Wiki page | HEX/HEX-AWS/Operations/CreatingComputeUnits/ |
| Wiki page | HEX/HEX-AWS/Concepts |
| Wiki page | Horizonte/Dive\_Deeper/Integrations/Amabot/ |
| Wiki page | Dram/ |
| Wiki page | Dram/PageOnboarding/ |
| Wiki page | Dram/Runbooks/RenderingTechCLI |
| Wiki page | Dram/SchemaFacets/ |
| Wiki page | Horizonte/Integrations/Dram/ |
| Wiki page | Amabot/Documentation |
| Wiki page | PrimeTeam/PrimePlatformTeam/CMPortal/UserGuide/CreatingMS3LocationsinSymphony/ |
| Wiki page | PrimeTeam/PrimePlatformTeam/CMPortal/UserGuide/MovingToSymphony |
| Wiki page | Symphony/UsersGuide/Cards/ |
| Wiki page | Symphony/UsersGuide |
| Wiki page | AmazonCatalog/ProductEligibility/FAQ/ |
| Wiki page | AmazonCatalog/CRS/ |
| Wiki page | MYX-V2/Technical_Architecture_Document/Digital_Management_Platform/Data_Store_Updater/SlapshotAggregation |
| Wiki page | MYX-V2/Technical_Architecture_Document/Digital_Management_Platform/Data_Store_Updater/ |
| Wiki page | AmazonCatalog/DigitalProductManagementConsole/ |
| Wiki page | ShoppingOS/CardsPlatform/Solitaire/ |
| Wiki page | PrimeTeam/PrimePlatformTeam/MS3/ArchitectureOverview |
| Wiki page | Horizonte/Dive_Deeper/Integrations/Amabot |
| Wiki page | IMR/2023_IMR_Rate_Card/ |
| Wiki page | Horizonte/Dive_Deeper/Integrations/Amabot/ |
| Wiki page | PrimeTeam/PrimePlatformTeam/MS3/Notes/VVP_Schema_Definition |
| Wiki page | ContentPlatform/SymphonyDataProviders |
| Ticket | D73448846 |
