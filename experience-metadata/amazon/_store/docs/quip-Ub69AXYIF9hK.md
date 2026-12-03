# Digital Central: Service Registry Backend

| Field | Value |
|---|---|
| Type | Quip document |
| ID | Ub69AXYIF9hK |
| Project | Federated KB (linked) |
| Words | 9750 |
| Depth | 1 |
| Found from | lUZ4AWbZuZ1P / MvvxAf7PooY4 |

## Outline

- 1. Overview
- 2. Requirements and Assumptions
  - 2.1. Functional Requirements
  - 2.2. Non-functional Requirements
  - 2.3. Schema Requirements
  - 2.4. Assumptions
- 3. Proposed Solution
  - 3.1. Data Store
  - 3.2. Data Schema
  - 3.3. Data Access
  - [💬](#comment-29)3.4. Data Parity
- 4. Potential Enhancements
  - Support Document Uploads along with Application Registration
- 5. Open Questions/Hotly Debated Topics
- Appendix
  - Appendix 1: References
  - Appendix 2: Alternatives Explored for Data Store
  - Appendix 3: Sample Service Registry Record
  - Appendix 4: Meeting Notes
  - Appendix 5: Task Breakdown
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
  - Comment Thread 26 {#comment-26}
  - Comment Thread 27 {#comment-27}
  - Comment Thread 28 {#comment-28}
  - Comment Thread 29 {#comment-29}
  - Comment Thread 30 {#comment-30}
  - Comment Thread 31 {#comment-31}
  - Comment Thread 32 {#comment-32}
  - Comment Thread 33 {#comment-33}
  - Comment Thread 34 {#comment-34}
  - Comment Thread 35 {#comment-35}
  - Comment Thread 36 {#comment-36}
  - Comment Thread 37 {#comment-37}
  - Other Comments

## Content

## 1. Overview
As a part of the ClientX S-team goal to launch a unified discovery experience for 100% of DA offerings on Digital Central this year, one of the critical components we need to deliver is the Digital Central Admin Console. This new self-service console will let DA teams register their UI consoles and services within Digital Central, and manage them as required. This information [💬](#comment-1)will be used to render documentation and a new discovery experience on the Digital Central home page.
​
The objective of this document is to propose a high-level solution for the backend Service Registry that the Admin Console will integrate with.
## 2. Requirements and Assumptions
The Digital Central Service Registry (DCSR) will store information pertaining to various backend services and UI tools within DA. Information from the registry would be consumed for the following use cases:
* [💬](#comment-2)Render preliminary documentation for services and tools on Digital Central, while we work on the Digital Central Documentation Website [Quip doc 8inRAaI20WiA].
* [💬](#comment-3)Ingest and parse documents whose links have been provided in the registry. This would be relevant for the DC chatbot and Documentation Website.
* Dynamically render the Digital Central home page by fetching information pertaining to UI tools - both external and federated DC tools. _\(Pending mocks and requirements\)_
* [💬](#comment-4)Render the Digital Central navigation CX. _\(Refer to the [Navigation mocks here](https://www.figma.com/design/N9Jqfl0vcks2DRfxzvLVXe/DC-Platform?node-id=73-10569&p=f&t=ZWFwWVeuw8MJXeNC-0)\)_
* Scan the registry to render the whole registry on the Admin Console, [💬](#comment-5)letting users review and edit information.
### 2.1. Functional Requirements
* As a DA member, I am able to register a new [💬](#comment-6)UI console or service in Digital Central, so that clients can discover and use our offering.
 * I am able to specify use cases for my service/console so that clients can understand when to use it.
 * I am able to[💬](#comment-7) provide comprehensive documentation about my service/console so that clients understand how to use it effectively.
 * I am able to manage my team's contact information so that clients know how to reach us.
* [💬](#comment-8)As a DA member onboarding a new federated application with Digital Central, I am able to register the application and gate it effectively in a self-service manner.
 * I am able to specify the bindle associated with my application, which will be used to manage permissions to use the application.
 * I am able to specify the weblab that would be used to gate and launch the application on Digital Central.
* As a DA member, I am able to submit the information for [💬](#comment-9)approval so that it can be used in DC’s navigation, home page, documentation etc.
* As a DA member, I am able to view information pertaining to all the services and UI consoles already registered with Digital Central.
* As a DA member, I am able to update existing documentation about any service/console, [💬](#comment-10)subject to approval.
* [💬](#comment-11)As a DA member, I am able to discover the UI tools already registered with Digital Central on the home page.
### 2.2. Non-functional Requirements
* Users should only be able to [💬](#comment-12)register services and UI tools in Digital Central Prod, not Beta.
* The service registry should be able to store [💬](#comment-13)different information for different application types.
* The service registry should be able to serve additional use cases in the future.
 * The registry should be able to support newer querying patterns.
 * The registry should be able to store newer information and metadata.
* The service registry should support auditing.
### 2.3. Schema Requirements
The service registry should store the information documented here: Sample \(Not complete/final list\) of inputs:: DC Admin Requirements [Quip doc mcCpAzgnHmXf]
The list will be updated further to include additional fields, as required.
### 2.4. Assumptions
* [💬](#comment-14)[💬](#comment-15)The service registry should have parity between Digital Central Beta and Prod, once submissions have been made in Prod.
* [💬](#comment-16)The service registry doesn’t require release management.
* [💬](#comment-17)[💬](#comment-18)The Admin Console won’t let users submit images and other assets to the service registry.
## 3. Proposed Solution
### 3.1. Data Store
To create the Digital Central Service Registry (DCSR), we need a data store that satisfies the following properties:
* Supports a flexible schema
* Supports programmatic reads and writes
* Provides flexibility in accessing data, by supporting new querying patterns
* Works within an event-driven architecture, by supporting change data capture (CDC)
* Doesn’t require release management for data changes
Based on this, the recommendation is to use **DynamoDB, **as it has the following benefits:
* Being a NoSQL database which is suited to storing unstructured data, it gives us flexibility with our schema. This is required as the requirements for the service registry schema might change over time.
* We can enable different queries as query patterns evolve over time, using secondary indices. [AWS docs: SecondaryIndexes]
* DynamoDB streams of item-level change data capture (CDC) records can be used to trigger data ingestion for the external documentation provided.
There are a few callouts for using DynamoDB, as documented below, but these can be mitigated**:**
* Considering that we'd use the service registry for rendering the Digital Central user experience - whether that's for the home page or access control - a high volume of queries could be focused on a few partitions specific to UI applications. So, the [💬](#comment-19)table schema needs to be designed well, to distribute traffic across partitions.
* It has the lowest item size limit across options - 400KB. But that isn’t necessarily a problem for our use case, as textual metadata stored in the registry shouldn’t exceed 400KB. If we need to store images, assets and other files, we should utilize S3 in congruence with DynamoDB [AWS docs: bp-use-s3-too]. Refer to 4. Potential Enhancements [Quip doc Ub69AXYIF9hK] for more information.
The table below provides a side-by-side comparison of the various options considered. For more information, refer to Appendix 2: Alternatives Explored for Data Store [Quip doc Ub69AXYIF9hK].
|Feature|DynamoDB|G2S2|AWS AppConfig|Amazon Config Store (ACS)|Amazon RDS|
|---|---|---|---|---|---|
|Flexible Schema|Yes. NoSQL|Yes|Yes, through Freeform configurations|Yes|No, as it's a relational DB|
|Supports Programmatic Writes|Yes|Yes|Yes. But AppConfig works better with static profile instead of the event-based write transactions.|No. Supports CLI-based writes.|Yes|
|Flexibility in Querying|Yes, through secondary indices.|Not exactly. Supports only hierarchical fallback queries.|Not exactly. Fetches configs based on a hierarchy of Applications, Configuration Profiles, and Environment|No|Yes|
|Supports event-driven architecture|Yes, through CDC|No|No|No|Yes, through RDS Event Service|
|Release Management|No|Yes|Yes|Yes|No|
|Data Size Limit|400KB per item|512KB|1MB per config  
1GB overall|512KB per config  
10K records per feature|_\(refer to file size limits in RDS\) [AWS docs: CHAP_Limits]_|

### 3.2. Data Schema
Based on the schema requirements  [Quip doc mcCpAzgnHmXf: DC Admin Requirements]for the Service Registry, here’s the proposed data schema:

```
Partition:          String          // Partition Key, Format: {ApplicationType}#{ApplicationSubType}  
ApplicationId:      String          // Sort Key, could be {UUID}#{Version}  
                                    // We want to store the version in the sort key because we would had multiple versions to support edits + approvals.  
ApplicationType:    Enum            // Values: Service, UI Application  
ApplicationSubType: Enum            // Values: DC_Tenant or DA_External for UI, REST, GraphQL, EVENT_DRIVEN etc for Service  
ApplicationName:    String  
ShortDescription:   String          // 250 characters max.  
LongDescription:    String          // Rich text, converted to JSON by front-end framework we use for a rich text editor  
[💬](#comment-20)ConsoleType         Enum.           // Enum with values: Management Console, Analytics Dashboard, Configuration Tool, etc  
                                    // This field will only exist for UI items, and can be used to create a sparse GSI for querying specific kinds of UI tools  
PrimaryDomain:      Enum            // Values: Subscription, Marketing, Data, Catalog, etc  
SecondaryDomain:    Enum            // Values: Subscription, Marketing, Data, Catalog, etc  
UseCases:           List  
Ownership:          [💬](#comment-21)Map             // Contains ownership details such as Email, CTI, Slack channel  
[💬](#comment-22)TenantApplicationMetadata: Map      // Only for UI and DC_Tenant  
[💬](#comment-23)ExternalDocumentation: List         // List of links to external documentation  
ExternalResources:  Map             // Additional external links.   
                                    // Relevant for services to store links (eg. to coral divers), but UI tools could use it too  
ApprovalStatus:     Enum            // Values: Pending Approval, Rejected, Approved  
IsTestData:         Boolean         // An optional flag we might use to identify records created via the Admin console in Beta.  
AuditInfo:          Map             // Contains info such as created by, created at (timestamp), last edited by, last edited at (timestamp)
```
Using a partition key with the format `{ApplicationType}#{ApplicationSubType}` would ensure that a high volume of queries isn’t focused on a few partitions specific to UI applications. The partitions would be more granular within the UI scope. With that said, based on the current requirements and querying patterns, we’d still see “UI” partitions receive more queries than “Service” partitions, as most of the traffic would be from the Digital Central home page and navigation.
​
[💬](#comment-24)`UseCases` would have the following structure:

```
{  
  description: String,  
  [💬](#comment-25)isPrimary: Boolean,  
  URL: String    
}
```
These use cases can be used for documentation or, more pertinently, to render various ingresses from Digital Central’s home page to routes within a given application, whether that’s an external tool or a DC tenant.
​
The `TenantApplicationMetadata` Map would contain information required to render the user experience for tenant applications hosted on Digital Central - i.e. application gating [Quip doc GUzbAzfruj42: Feature Gating in Digital Central Work in Progress], authorization [Quip doc 4YEPAbRF4tJS: Access Management For Digital Central Tenants] etc. The Map would include the following fields to start with, but it won’t be restricted to them.

```
{  
  "tenantAccessBindle": ..., // Bindle used by tenant to control access to the application  
  "tenantLaunchWeblab": ..., // Weblab used by DC to gate ingress to a tenant application  
  "userPersonas": ...  
} 
```
The `AuditInfo` would contain the following fields:

```
{  
  "createdBy": ...,   
  "createdAt": ...,  
  "lastUpdatedBy": ...,   
  "lastUpdatedAt": ...,  
  "approvalId": ...  
} 
```
#### [💬](#comment-26)3.2.1. Querying Patterns
Based on the current requirements, we anticipate the querying patterns documented below. For some of the use cases, we need a corresponding Global Secondary Index (GSI) created to efficiently query the table.
* **Query all applications registered.** This would be required to display all registered applications on the admin console, to let users select specific applications and review/edit content.  
We do not need a GSI for this use case.
* **Query applications based on DA domain. **We might have use cases to fetch information on all registered applications belonging to a particular DA domain, with the ability to further filter it based on application type or sub-type. This query could be made from the DC home page or the admin console.  
To do this, we would need the following GSI:
 * **Partition Key:**`PrimaryDomain`
 * **Sort Key:**`Partition`. This would let us use the partition’s prefix to filter based on application type and sub-type.
* **Query all UI applications.** We would need to make this query from the DC home page to fetch information on the UI applications, resulting in the home page being rendered dynamically.  
To do this, we would need the following GSI:
 * **Partition Key:**`ApplicationType`
 * **Sort Key:**`ApplicationId`.
* **\(Optional\) Query external or DC tenant UI applications specifically.** This is an assumption, but we might need to query based on application sub types to render specifically external or DC tenant UI applications on the home page.  
To do this, we would need the following GSI:
 * **Partition Key:**`ApplicationSubType`
 * **Sort Key:**`ApplicationId`.
* **\(Optional\) Query UI applications based on category.** This is an assumption, but we might need to query UI tools based on their categories, to render specific tools on the home page.  
To do this, we would need the following GSI:
 * **Partition Key:**`ConsoleType`
 * **Sort Key:**`ApplicationId`.
### 3.3. Data Access
Based on the requirements, we’d need the following APIs to integrate Digital Central with the Service Registry:
* `GET`methods to fetch the details for the registered services and consoles. We might want multiple`GET`methods:
 * One API to return a batch of registered applications. This might be required to list the entire registry, so that users can select the appropriate application to review and/or edit.  
_Refer to the [Capabilities view](https://www.figma.com/design/N9Jqfl0vcks2DRfxzvLVXe/DC-Platform?node-id=106-3961&t=F6u0HE5HhDrkEduZ-4) in the AdminHub mocks._
 * One for detailed summary of a given application. This would be required for the aforementioned view to review/edit.   
_Refer to the [Capability Details view](https://www.figma.com/design/N9Jqfl0vcks2DRfxzvLVXe/DC-Platform?node-id=106-3963&t=F6u0HE5HhDrkEduZ-4) in the AdminHub mocks._
* A`POST`method to submit requests to register new applications, and generate requests for [💬](#comment-27)approval .   
_Refer to the [Create/Edit view ](https://www.figma.com/design/N9Jqfl0vcks2DRfxzvLVXe/DC-Platform?node-id=106-3962&t=F6u0HE5HhDrkEduZ-4)in the AdminHub mocks._
 * A`PATCH`method to submit edits, but this could potentially merged with the`POST`method if the underlying backend logic remains the same. (**Update:** We could use the same API to create and edit registrations).
* A`DELETE`method to remove records from the registry. Realistically for operational purposes, to be used by the ClientX team.
Since we nee
​
There are two options to host these APIs, as described below.
#### Leverage `DigitalCentralService`(Recommended)
We already have Digital Central’s backend APIs vended via a Coral Service hosted on AWS Fargate: `DigitalCentralService` [package DigitalCentralService]. Refer to the analysis done in Digital Central Service Options [Quip doc ITqRAJGCApcb].
​
By adding these new APIs in `DigitalCentralService`, we would reuse our existing infrastructure and reduce the operational overhead of creating and maintaining a new service. Also, some of the existing access control APIs in `DigitalCentralService` - such as `GetUserPermissions` - would leverage the service registry as well. We can reuse components across the new APIs and the existing ones.
#### [💬](#comment-28)Create New Lambda CLE Stack
Similar to Launch Acceleration’s data management APIs, we could set up a Lambda CLE stack and expose it to Digital Central via API Gateway.
**Pros:**
* It follows a similar pattern as LA, and it’s quick to set up.
**Cons: **
* It would be another service for us to own and maintain, on top of `DigitalCentralService` [package DigitalCentralService]. And the responsibilities for the new APIs aren’t different enough to warrant hosting them in a separate API.
* Additional IMR cost, as we’d need to enable provisioned concurrency for the Lambdas. Refer to the comparison with ECS Fargate [Quip doc ITqRAJGCApcb: Digital Central Service Options].
### [💬](#comment-29)3.4. Data Parity
As mentioned above, one of our non-functional requirements is that users should only be able to register services and UI applications in Digital Central Prod, not Beta. As per our discussion with product, the view for Digital Central Beta is to be a sandbox for developers. Digital Central users/clients will always use the Prod admin console. This would lead to a situation where the user experience is not consistent between Beta and Prod, as the content within the service registry would not be in sync. For Digital Central Beta to be an effective sandbox for developers, the user experience should be as close to Prod as possible, which requires data parity between Prod and Beta service registries.
​
Disparity would result in the following issues:
* The dynamically rendered DC home page would not look identical for users with the same permissions and weblab treatments across Beta and Prod.
* DC features such as application gating and access control cannot be enforced if the corresponding metadata for a tenant application doesn’t exist in the service registry.
* As data grows in the Prod service registry, disparity would prevent us from catching issues with how we query data, or latency regressions, in Beta that might be encountered in Prod.
Since we don’t want users to register the same application multiple times via the admin console, we must ensure that we have a mechanism to maintain data parity between Beta and Prod for applications registered. We have the following options to do so.
#### Kinesis Data Stream in Prod → Lambda in Beta \(Recommended\)
To build a multi-account streaming architecture, we can use Amazon Kinesis Data Streams [internal link removed: aws] as the stream storage and AWS Lambda [internal link removed: aws] as the event consumer. Kinesis Data Streams’ support forresource-based policies [AWS docs: access_policies_identity-vs-resource]enables invoking a Lambda from another account. For our solution, we would create:
* In Prod, the Kinesis data stream and associated resource policies, as well as enable Kinesis Data Streams for DynamoDB to capture item-level changes in the service registry.
* In Beta, the Lambda listener that processes the stream, along with its execution IAM role.
This option is preferred for the following reasons:
* [💬](#comment-30)[💬](#comment-31)This would be an event-based data sync between Prod and Beta. We can process the stream and simply persist the data in Beta’s service registry. The sync would be near-real-time.
* The data stream could be consumed by our data ingestion pipeline for the chatbot. (_There will be a separate document diving into this\)_.
* We do not need to copy streaming data using Lambda functions in both accounts, as would be the case if we simply used DynamoDB Streams and lambda triggers [AWS docs: Streams.Lambda]. This limitation with DDB Streams is because we cannot use the same Lambda trigger across different AWS accounts. Both the DynamoDB table and the Lambda function must belong to the same AWS account.
* Lambdas are a good fit for our use cases as we will not be dealing with large scale data.
[image: KDS_DataParity.png][source]([internal link removed: design-inspector](Macintosh%3B%20Intel%20Mac%20OS%20X%2010_15_7)%20AppleWebKit%2F537.36%20(KHTML%2C%20like%20Gecko)%20Chrome%2F123.0.0.0%20Safari%2F537.36%22%20etag%3D%22iLmMa2WBTTnXgF8Eojat%22%3E%3Cdiagram%20id%3D%225jF3rPvPKpXbcERfnW7_N%22%20name%3D%22Page-1%22%3E7X1bd9vIzuWv6bVmHtyLV9t6VEzFYY5JRTYVR345S6JkWhdfxjeR%2FPWDDaBKlOw46ZykW077fNMTk2KRVSgUsIFCAX%2F4B5fl4e3w5iK5Hk8Wf3jOuPzDj%2F7wPM%2Fd3aV%2FcKeSO%2Ft%2BS24Ut9Ox3HJXN06m9URvOnr3YTqe3K09eH99vbif3qzfzK%2Bvrib5%2Fdq94e3t9XL9sfPrxfpXb4bF5MmNk3y4eHr3dDq%2Bv9BRhM7q%2FofJtLgwX3Yd%2FeVyaB7WG3cXw%2FH1snHL7%2FzhH9xeX9%2FLX5flwWQB4hm6aLurSXmPX%2BLx5%2BHiwXSrFdpXHE%2Furh9u80k0uctvpzf317fU6lZvyuP%2F%2FcNvm25MbqfDxbQe3k%2Bvr3YeJ7d39K889aiPDJVmt8%2B8WL95MrkcXt1P82h4Pzy4vrofTq8mt9%2Fzdml9fzu9Ko6m95Pb4UIm735ydb827Jvb65vJ7b2yzcX9PSa8%2FYf3nv4fPX69uC6qP%2B8m%2BcPt9L76c3g5rK%2Bv%2FhxPHunn8%2BuHqzH3gC7G02FxO7zceZzePdie0f2h54VhK9zdyf3x%2BU6Qe%2FnOKNhv0aWzd767PxzlrT3uyXvpc3wcPyHrX%2BoVsfG0uNqZXt3dEKOClu%2Fz68ub6ysa%2BR1d7AfDfWcUnu%2BEu4G3EwzdvZ1WuB%2FuTEbn49FueB6MJvnPJc1ddXc%2Fudy5xKKl%2BaA7ThD6rbC1txPQQt0JznfDnX2n5ewMJ7t7562xP2kFrSZR6I%2FnOcH8%2Bgxvmp%2BU35%2Fnfbvsbtf54q8wvPtKGN59Y%2Fh%2FHcNfj2bQVp6zGI5IY%2FK4%2FvB2F8QS78ZT6vhugT%2FNLZ7Wxl3ma%2BKgfLrIqhudnGJCHZnmO5bI8pxZUsGneDfIFr39m%2FHd8aPz7rodjq923D3fcqldhXf3ldF%2Ft6DfBK9w6MvLC2Lhk5sh88OSND7du7i%2FxABc2zFaBPeT8qvrWG%2Fdjs%2F7N8So8vKG0r67m9xjUJ%2Bba6nZycPJ9eXk%2Fraih%2FUrNGfSWDnE39Xr5Upl%2B3t676KhrgN%2FQwIU9t2rOf8OcfNwS%2F1slztPWN5vPxJh2jQ10%2FGO4378mO357snZlw97AycbvB8kX74MWqfE%2FS9NznbIsF8uD4Lz0G213POdcz%2FfJXkQkDwYOQ6RzQ93neGo5Z0HX5MHtg%2FL5fLPpf%2Fn9S1WN72uhUWOuSQuIZbbuato3OXOFX3Qv8fS%2BZkSb03YFADEO3f3tw%2F5%2FcPtBP0YBZPJMN%2FfcYJJuBNMSNbt77ZIDI%2FD3fNRK9gb7Y22e4C%2Fo0h%2FUTf3r%2BZX18urT7AS%2FhYt7YR5HvpuvjP2AncnaOU%2B9X4MHvH39vbyMPB2z7%2B799%2BQKtuGOH6WckX3Rb9%2BU9eOjE4lWoz%2FHE%2BL6f1wsZMTBYmcf46Ha6O2uni0qZ9%2FVGXf5Os6upwnQTF3lh%2Bc%2F3fzOe7cL4KD5enOrvuiij4nOh3QZN3ypd%2Fi%2F9E3oYenZMm2F7Rm6bf765vG3SMQ49P13fRehP3o%2Bv7%2B%2BpIeWGz8AGJgDt4N9T32RkPzXz%2Fc0%2FKbHFgrHGjhfLpYNDp2wP%2Bj%2ByQTr%2BeTxi%2B7%2B%2FvuO59%2BAR6YTlbDuSLJ0rgdTW%2Fp7dKtq%2BtbqHZ9mbHNPdy5GDJ9L0sWwX9eTe6X17fzuz%2BJ2jq8d8N8XjC02fjSP4Zgwt11CGPt4AaEsb6FJoTZ%2BzkIBgbTS9y3HRjkRWn3cve3Tdi96eJndPEbxnz1GPPFJfo9Wvav9M1zIBLfO7TG33PH8guSL9QrUfXf261w9t6%2F%2FfT46T83X0Z55%2Fj86nTvv%2Bl24r2%2FFSO97Ga4GJKyX3yfk2HvRQQzGReTE72EWr8urq%2BGi87q7rt1N0QDeEzK6f2Xxt8DPPJnqFdRqS34ojIXxHfVl%2BZFoxUuV834yrSbTe7vK92iGD7cXwP32N4eXQNecT%2Be4Jt9B%2F9n4QWG%2By1w0ZQPrvuQ1%2B7Z%2F8ucz9PR7vHh4nqyLHZcT3dS7oe3xeQbiD%2F4iZDldrIg7n2cbLxhOx0oe68EvHyj%2F9uGXghGX81TUvRx9Lzv%2FWWW%2FVnDear%2Fxu557uzuTnb8%2FV2gnomzs%2B87wc5uPjkPSLk7Q926e0Ef%2FzJm%2FCq0%2BFmj33X3RhOSLzv5OcG9YOi4O8O9cLyz707GPoEdL%2FS9vxON7IZuuLfrOTt7wYj6s%2BdMSLG1xjuj1ug83B3t5qPgzeP15vHaBgT0dAvyZRH2uNqMP5ncPk6JuzzneFJM70RLWg%2FTrfEBEdknw0v6ibp893A5uTUAy%2BIg47mYXnJUwrd9Nc%2B7eIbMq3R5Pi2h6N%2Fx%2B9rmrmPu0N80O0OaTbkk3nokfnpXErryDj59SL2z6l0wOi2JEM50%2BOHYyaPrxyN%2F7I%2Br0E%2Bq8DG%2FzB%2BTWXuZHLTq8WU%2BjT9c3I8Ow7p7dXE3PA1vP518vB5%2FOF52p%2FuP1Mo%2Fusrro8tWdVbtl91sHh758lw8fecPT4%2BdYeRMu9G75eQgLoaHn2%2FOvAvn00kcJB%2FeBfSMNzz97PcuWwHdW8ZRu%2BjKf%2FTds0V%2Bld6MvKAVzzoPyQkt%2B3cfp2kwyO6K%2BKBdfPpwfDM%2BLBef5osZPXXf%2B%2FJxNjxcOGenqTP%2B8nFxVA%2BcI%2Bd9NfAuznufx9lRv7wYnX6cDz7ve2m0fBzTs6PD%2FuZbD%2FNieNprxT%2FyVhpj7h9XI%2B9%2BQXR6GHnhgsZYjz98fBx6%2Ffuxt5iPDwuMZxofnt2MDpet%2BDJ8HF32zfV9fvX57ixzpmdfzhajy9b87GBz3PxfVF7Fh4s5feXjwGs9HPW5R0SPz7Pxh8%2FV2Yl7cFyhR61o5LnL8Zdj9ORyeFreEaVnx%2F2en2TtZTwLLmP%2F4qJbtVfvlvdXGLF%2B4wR%2FD07DK6IXzQxGgBma67%2Fjm7MPx9c8q5uzfBA%2FfpoOZpPDzl7j%2FftHXv78qJaDL8fX8SHo71Tdg2CZRLmb1P3qKBp4cWdZpieB283afjLLHb1XdU%2BCOpklbjcq3KMo8Y9mcZhO3yXU7iHNel4SxU73ZOkmB0GZRIMii%2BLgiHg8rft1msV36WxQnE7fpUndfkhmnZCu%2FfRgWacHgZtmSdGrkyU97yZZ7Kez4i6pe%2FRcO4ijODya5dRH%2BsZsTveTh25WhHI%2FKen9fhr1V%2FdNX7Oem85yj%2FpaH83mQffkXZTMCnomDuh%2BlVTLOqmCsHvSBg3ctM6DNCtqet6hsZWJ3HeoP05a9zy533e7BzTmLHlIornfzXpMH7rv8fuzmN7fC1Nao0QLL50GQVrPC7mfL9NZL0grul8FVRolBb8n67tEf3qW79M89IgWHepzUtN3QxoT0S5%2F6BJ94wj3By7%2BTuo53S%2FoHUSnqF0RfUq8g%2FtH46Rv0T2aQ7lHY5%2FTc3HI83qCe22mUzfq0DwnGAfNae6nFd9306igeZzr%2FV7F761zmusB9atN9OjTfPUrfjfuz%2BY1fU%2Fvx2560K5pPB7Rm%2BaO%2BCXq0XzN6R7fpzkvPKEf7g%2B89ATvf543wDc0HqLhHPQJE6btu4T4ir7bJxrHeN4TfiRa05yQfAuPiE7URz%2FuEHdMAz%2BJOk4y69dyP66SaRv3axor8S%2BNk2mclNRPL6H56madu2TWAy8T3YuAvh8ks7h5D%2FRcJjU9l%2BFeAl4tMddEV73XD494Lmh%2BIpqzjNYLzQP1yQWdu1Gf%2BKgA3VylP%2B6HSV2gD7Qm%2B14cDYimSUVt6R3EDxnWF8nI2Zx4LXHQz2fv6ZojGoF2tK5yJ6U1mtJcprM23euDv4gX9F5EOmDWDxOsP9A2y0vqp5OcBESLhMY%2FINp1KqZd1XZordPa69Aaz33cj6Me%2Bklz1PHTmt8BOlWgU1oPAn6mk1RC835N39Z2ccnPUNsUaxzfjnq%2BvZ%2FRfaxxXkdzXuPUp6AbkdTA88IbIb977X6fxjNw5T0kA4jWCdEP99OsAxlCfev4xCvE64ncr9u%2B7eOs79B3aQ5il%2FtBMoHue6y76z6NJ%2FbkHQXJlAH1sUfvwDyAh5KKeJ%2FkR673%2BnSvUxF%2FU%2Fs%2Br2nIgF6N%2BzH65tB%2Fcp9kUczPD4hGCT3f47UOfqc1TNcDvqb5dnm%2B6wHLQNzr1SyPSI4SD%2Bs9eqe8N%2BsTrcHnAxoj5A3NO8kt%2Fp3kCPWfvrvRnnj4ef55cm9I2u%2FmjLDIus5usfb8Qjr9i5uW49PFfE1Lzs8O8V883d9ECQetK6PXPglSoifW%2FVjj4d0FO2X%2B0Tgaf30TKgyebkLtP7MHtf%2Fz9qC%2Bgbq3wY%2FzK2xK9bLe%2FST39%2FQumpzToMbv1ubgl1vDw92x08pbk5180jone393tDNyRv7Oruf7e2OXIPLkJ4f3%2FmJr%2BBXtDPy7d5b%2BJofjz%2FKfvjiWZ%2F0JX%2FEe%2FPydsp%2FlX9meENfd1VmJ1xviuut9O8bVhrO%2BphhXmZ3tUO0%2FskVj%2Br9tIubN9f0WYPKvgwH%2F1t2LXx2%2F4b2oQd%2FiN16M3%2Fia4tCjsd8Rv7Hb%2BomI4lXFbxgufqXgwPT%2FNYCDXwbwdn8uDV5X0MfuLw95eQv6eAv6eAv6%2BDlBH98QYY2gjxdcGfZ40HOOnK8fIlpFivyfqLoaXl5H9JOTDUeLyf992UvyFkCyZQEkp%2B7F5BKBFsfh6PL9%2Fcg5PsC20aeDljP8cnx3lq0FUuwTlXi76eQ0fRxN3Xf5ZXpNzy0G%2FrGbX%2FYf01nvkb%2F3vvVudPp%2BF98%2F%2FrB4GJy6j8edj%2Bf0O40gdfLL1i3CQUb07bOTVXjJ0RcbdFGutqxsyAlfH3356I4O%2B6348rN3dho%2Bnh32ps8FY3yjr%2Fe9ec79PT587wxOP17kXn8VvjJNo24Wu8dR57l3K50%2F0rt6ElazwN%2FHF6PL8R3GM6HvImhkksm%2FqxCZYknjuD47XVwNP%2FT0enMbToJGlo9n9dMwlk8f3l3QmwqMLMv61dGsHaTYpJ%2FxxuFDN%2Bov6e9lOn0XpVHxkNY9v5shWGLpchBANF8mdRLEUa88wkZiNPfSGTazEaiR03vmFQcMnATLNEpCBEQcRf3gaDb30ywOk1le9GoEmiROgs35uthsiw3hOqkHYTdL6DdsgvaCJOpVcdTxsXmK9UDv1f726J39QII8ct5U5k3Og6WXHAQV%2Fe4mWb%2FIog4HtySRtp0hcKFw0qzjxp2klKCaNrXlAJpKNuURCBEXZrPavDed0rPZABvWYRwlLr0XwR0%2BBwvMBg9J1PGSOg4RYJJGfbrOqe2g5ECStbZMf7QT%2Bs9ks5x%2B99Np203oWZoP9MM94oACol%2FUs4EUSVS4NDeVbOYGNI%2Ftiv7z4vfXhZ3bmb476hEd44roX8Udfp7ePQjp2zQ%2FPQRdlAk2rjNsUvcdbetQfzbaJpttEQRRJ1FSpXWnSLPkAYEo1K8ljdfhgJqsAC94Mt6E%2BAd9ium9CJKZL2kea6YV2tYJt02obfckKOkZyL8i5aAZDkAJNWipJnm2RB%2Fizf5mHBThcwDOk%2F7y5j3NT%2B6nJ239rb%2F2WzfK65TmXb%2Fp2m%2BeBBUCi%2Bj5Bg1NW56fgOa7RGDMRn%2FXeLFXb%2FSXgx5Ak4HbPWg79F58JyR%2BCOi9wVMeQ9AABzhQP%2BcB0V0Di8B7PV4fHMyEdUT0S2cITuh4zP8V96WmtVdhvYH3mSejRNZEjYCbHO%2FS63ZI95bdkzYHK3HbqFcTjX0OPJsqXWiN0ry78j5zD4FbvdW3zf0IgR3z%2Bun9AfE%2ByRbbJ8gk9IHvh0Qb3K%2BpXxijK4FIHQ34QtAWAjFAc6LTlHivQmBJ7hJtHH0ntZ2bth6CNYg3feIVpR3RMUKwT4fmJa5pDWo%2FOroGeg7JjyplWTPgIC5dOyQHiU4zDgQzY3I4GAqBKvJ%2BfUfiJwg4E3ryMwl4PoorpSdkp9Ol9YIx8ft4%2FiEDcwSxFKtv830%2FrfNKaQN5dccBfhHJ5hqyAUFu%2FLyrAXHEV3NaGz15Tz1gfEEyBMF1oA%2FWiieyNkcwHIJV7hCkldCcEw8uOYBM2oa2LeQP9YX4qNR5LY844G8AfvKSWWL6jfsBAqfAf%2FQfZLOhGQL4aDzQExxwtRoTAuTqQUCywZV50WdnxO9RUfE35b0kwxBcp%2B%2BNOhzgBZ3W5bVn7%2BG6Tpt0y%2BYIJvLSrB%2FI%2FKzdB6%2FUtk8Zgp56CKIj%2BpDuOiHZexIECdYerTkJklpftwiu6tU9CbYjvSkBZyRnIg56WrKOOFmWJPcDGi94gtZIj2lF86CBVgiyzEE3J4GcIR1N%2FFnRWHxa8%2BhbSeuGxt8Hz4O%2FQGfIEuKXDs0%2FrYeaZDDRgniT%2BYi%2BG5BeKzm4kvmuXT7tOwdrEn8QD3JgptGJRUDzttF2XddiXdJ3sEZ5Da%2FrWpkfkavABhttZzEH3yE4FAGQNB6RbzTnEuRFMjWKfQQ9ge8hm%2FBeogXmw2GdWDMt6lSCTEMJDtW2JEfBKxIUm3OfwIdrbZkWBfoP%2Fpegs6iHtegnJxJQS1gFQYR194DaVgHxfAyd5%2Bp3Sd%2F08V30GcGZhG%2FmDgIAuc91wt9NT7QtXaccRLgxBxKARuPrucBnWBNJ3SsxL%2Fa7ti0C6BKWdyTzK%2BHlAesjnh8OhkyWNCbS%2B7ngI1k%2FJOM6IdbrJmaSNdhbsu6oIAPBe%2B2l4iJdjwkH%2FlpMlZl5hiwoiGaYH8gwBLfmPmRxV%2BQHyUUEkrbdmHmCaA3ZguC%2FGvq8CBFczPIMPDFjuUVrheUWvongT1ovTF%2Bsw4BphqBkwpYIlKM1jeBRwiMDrNlA5CHRj2Q4rUUEAVaQHynGg3muB0RvGn9G64jpTXxcx%2FSdgtY7yWlaayTPoV99CSrsA8OCV%2B%2BEF0mHRAPgjLIrMp1oQbqfA5zB07SO677yfF6xrJ31JDCaAx8HrCfW1wv6PKiorS8ByWtzoLqjIH4rqqe4NqHvcHAv%2Bl1srGEEjSLYkXRZ7ymu5UDTmPAY0QpzUEOWxwF4Pn3a1udAcszhLJG29I0U2EKCiUMEc9I1ycmeBFliHdYIPkUfSZdG1Ja%2Fi4BrokFGemQqgcsI0e%2BCdvhuRXNQUz8jBJ4nnuJpWqcDacsB6oTxn4yn8VsnAe%2FSXHUgw4gvepgfwqWdkgNIm%2FYIjQXBs6QjnZRl2ZKwa4B1hADiEjqc7oleJ34k2yiQe815WMfbKvNKa5tELIsc4BxZC22feYOxOHiyqICTEuEr0JHe20O%2FQXcPwdsSQI6gd9hvc8bi6CfdqxAoGvNap%2FfUsME6grMgD7PBkgPB1%2B036CzYSvRuDpoWPMK07G201QMGUcFymHgSdgzxBvFYTWu7s9x8NwcnE88SruyrbZgzRiR%2BuGM7h4NtSVZJMC%2FNEcbbDgSvE4ansXchS6GnI8YkhM1lvIQlAsyDrgWSKWyLmSD2mmgHfb%2B5jsS%2BoGeTp2tMsW0eKN5btytZT9K6JZ5lTLCmr%2FreEcsHWr%2FAhOv6imQ6nkWwceyy7ha%2BIplAWGyjrdh%2F1E7tP%2Bhf%2Bj54plK7smHXY%2B0Sv9YDPmywaTuu4%2Fflht3JNhGtzcJFcHqvlneLDWfw%2BRw2WyUB0MTTNQf9E6%2FSfMySkuUC2VpEU4%2FpZA8RENaaIZCfg6qXLAcwdwiEp7bQFYS5OHCdA%2B8zBJYjiJvnDgHgGGPBz0Zt6BUcysCzdL8P3QdM7dC8E5%2Fn1BaHS4CniI9mwBPi40CQvGlLsgkyi%2BgMHYrv9EOMJ8Whjgj6l3AhzW8ybcvBGdJvCPK3aw%2FjzwYaJA7sD1qYdUu6ddYG5lQaD5TGsKEJ10bAxInOLewYnh%2BRJbRGUpaPL9j1bPfDDh24jA8z2AJt9kfABmK8mDHPBZAXsDUS1tE4fNEr1VbmNSK6s9mWbWUnETva6HPYN0TbjtjKpB%2F4ME3FB3pw6KUifqyNDY6DIGIry0Eg2KqErwpZM3OM904O%2FJCsr8mWkG8SjQu0U3wycFn%2F1sAsfR8HWlLGUjgMQP2FXIzawuegDclfHO4ApuP5qgvgIMhkwkyBx%2B%2Bu2ZaqWD9EwHwI%2Fsec8LrGM2L%2FAPMBa07Vr8NylzA76QDMJ2MFwg8xt2V84gEn0G%2F0Nx%2BwcOS3guYewfry3hQ%2BHbbpe3I4QAP5%2BbcaPh3SsSdt%2BFJIJ7WBkRRDEJ6JCuhJtiFgz3QhgwUTkc5K4CPBYTAc%2FMB7qG1RqtwkusSEn%2BRgSYqDQVlP8FSTJ4SnashkWpskL2GLwR7itUp6BfIeuJBkOOgMOXYCm5bWTI11AH3Oc%2BSzjwGHaRjvxh78hFibKWzSuu3LgZoCtjRwaoH3ityFPbX%2BG73Xh%2F5iXZ%2FJe4HjmD%2F1IBOtJ%2BhGVw%2FqQEfW7CfB4acIB4HyUg5U4KAR2UxZLHZChbUJeQ6bCW3JNiGcQPQrgHtI93jAH%2Bp3w1jo%2BYTfK%2FqWD6u5chiqgwMsNc9BBTsgwaEZPZyGtQMsCp%2BbYCbGPYwBe4IfYasfCN4iOkFXVF05aAVdjn4o7kngU%2FShMwU%2F9ohvSXYBbwGn8ngSV%2Fimj8OD6l%2BALp97Ytvk3FZsURxwYxwQMs%2BB3rxGIINJNwM%2FAgMKLepU%2BJwPGwodBZvxfJC9c8S2BPEHMAfPH2MsH7yesh0MW2ZAurgI%2BaASaMUHy0ArtCX6R7BnBgXWtfDFoCZ%2Bg14v4UNEe%2BgvxjmEtVLQeKMtyeWQaZWRfKw22vLBL%2Fgr5jh0pn3q%2BKx3DviQF%2Bl8yMZYx9OHf4kxUa%2BG3G2DztRWxkPyvWT%2FMvsG2yKTyVbuAiuTLUY01W%2FiIB7aqa8hw9oSnzbpGsh3yFWP5SrLUdjvCQ5VeYyH4DOuC%2FWrkEwgGzzhucW6xVrDuh2wbKU1SN%2FqEGYlXVXBXiM7pM61bYzjr7CVCqI78TnkWwLff8WyksaI9UZrxAP%2FpfDL1XwIL2TehW7jw0sszwNue8C6APSktdAm%2BfeyLEFbuk%2FjTXz2B2Ft8vjbvsgi4OGey%2Fyc9e9EdpFerWk8bKO1H7riM67ZXwk7vqZx1YkjNtrATdnHHrO%2FPYFPDxiyYqzmQ7fLgVnsAWCOoHuga%2BAviB3xtxbyXeCT2tiGCfCKC6ytPtYKviQaXy22%2BCDg7zJmAi5iP4RgWtKrKR%2F0hH%2BA90oc9p%2FDt8CYtu8wphU%2FsofvEv%2Bovo%2FFpyOH5QRnEKYnfVhze%2FYtk82WFb7aJQEf8CVZwofmKj7YBzxdi10C%2Bx4%2B8A7Zh2TrzIAT54xDwC%2BkT2roWxoT8TRoBxs9FnsqIt0KX%2F7Bk37zd1nfC8antgXb92KnkU5gvoVNJwf2UvjNaR2In5bkRATZP2CblfrvwWbl904DX%2FAAfC3LjTlEW5L7Ub%2BGnc2Hmdf7Bb6mPvRd2OZ8SHFtLuBLIB0ZAevzvhXPI60tnkf4A6iP9Hsn4H4zLXtKS6ynPtY1ZECxMQ%2BVyKgB%2FBbl037jYPW8AmYAHuzVwrfiWxBMl8KfhndPmX8C8WtDVvLha5YBXcjol8fLfgmhNek57jOtG5I9kB%2Bn01gP%2Fb%2B%2FH3y5wS5oZ3IaXoxOW53e4lceEvzHDh%2BE4T96MPBXR6ZtQ3Th26nCr4Zbhbtjf3cS7O24reB8JxgH3s7Qz1s75%2BdB4Pgtf%2Bic%2F%2BQzGL843OpvCpTcmpMkr%2FpIwdMgrufCs37NWby3oL2%2F43DDy%2Bm1f8LhBufPvbBxvsH9ztMN2soecHhlxxv2vv94w%2B6%2F9XjDa8mt%2FY3%2BvwaN9ctA5E9O0fnKjjf88sMdb8cb3o43vB1v%2BLXHG%2Fa%2BerzBnlKIJGv7gSRtt6D4J9RE%2BerphQaS2oaDDPaAAQItPp6sHTAok6i9eO6AAYLuEBCBrIL4%2FezLx3p42npAmyNkdtQDDy8cdED2u%2BWRjz7ExeTQvRtdJbuTw%2FJmdHnXii8vnPGH9u5R1aJW%2BcO4Th5G%2FserI96Emz%2Fqc%2FKd6KbOD9%2FPcEQg%2F%2FBxkXufqzGySdpDF%2Bkiv1xcPu2L3D%2B6TB9HJ%2Ft81GByWiJrZfPowK7NQhndz0aHi%2BUz9212S%2Fr94ez05nF4Guzmly13dNnbs8cVTl3kpqzomfvhl95uMrtbPy6AfJYfjqvBaVifEY1GOPJw%2Bt6hPgb%2FkcxvNW%2FaHCyXR43rIzjuTxBw3Ke%2FY4c3OWaDm%2BfyWq4fCJDAWZpDetfnqMsb5nGAzdxk1im6UQEHMQcadrOiSLFxMMtdBPF1EdgBJzhvnMwDBCgnvHHd4es46ri8kYCggCwu9dp8K8Fm1REyGMIR2keA0vwOQbjyPQ5s53b0LQ5eTHhzA5vnuP6cNPqC66jZ1yTCJgyPDYFt2IgP9TpI8N76cyJj7S0RrJJ%2Bvn4y992rj1eDaVGz0xkO%2Ful872tHL9bydXL4LLbJ0dtezV9tUKEIsK3O4WZMpdxPTogCTOGLpDFKonDSpIKEQyMMdVYgTKFCOJCECMm3MqGwGWEkFEboXiDh0jPJB5lYCiXYEqpSvc4afcF1r272tY3QKB5bY5bkmmYAM5FFa9w0zLAlg%2FAKbAPbPq7umXZEo9W9DM8lTjJFyANvsVRH%2FF7%2BvcGB5l7aoJm9h9C9kkMHDpboI4fzIrQKeT1p5pvfQRgnwvH9FTcuG%2FeUQ%2FpJ415S8rYMrYjGdyreHqXfG3S19xq0tfd6yB%2FJWwjYFsOWbkz9Q%2Fh9zv1tfgfbY7ydWq3oKzl1F5In93JxR1KwOvPia2y9Eb%2B49OzyP9nd9Gj9WNAzWWeR7Zfk18XoKr0kGXtPa%2BCeOLoafimuwU0JAjROIHPad43rexo9gg%2FuOZskejqdf%2B1oFcmw9w%2B5d%2FaYXzok290L%2Bt7N5KAgHaLvxSb4LJdgzopkCwJG6379nycH1ppvJqnvDA%2FeITtvmnCO2JgkIIexhD1sm2QIc5WwZ9JaCBe7k3CHuNCQL73%2BGMmRjaL5O8KqzfsCtEc48dGBg%2B1dv9vnfLhhAgpwqMkcbZBDVtrMYp%2FbIOcnt0mctMNtPBr1PW89ZdIGoYZHvNZ7%2Bp1%2BJW0GZU9yrsrvCPvB77N5Lb%2BDJ9pL3saTfgj%2Fy7ulDfM%2B08K8E9vbkAWetvHS%2Bixh%2Bs1i7ce8Fvq1S22zTOU7rmmDbf2E8%2B%2F2tG8dh%2FtaJ%2FZa%2BjpQmvX1u7H2ve%2FSCkQYWMjcJCGUeGdp5hGhMkKPXPueuKmzRBtf%2B0EakMdr2yDUS9rMte86d7S%2B9LqWuYu9VN6BEF%2FmB%2BTtlPnOfeGXdmDmO%2BW%2B9lx7zfTAtq2%2BI%2BoXazxIMiZjupu%2Bk6x5VtOM%2BaBh12vmvr7BIUZCGB8fu9VfzB79AoaIHV5rCB7HpiQHniGYjTPd0ppLnsUMz2g5PpwmKwuagjnUMdfKwYZSOEwEqpc6Y8s0O4tkpcwNpWpZKT2ldseTNm3CMtyGNOGxtKEVym34UCKvLp3V3lK4y36HVsB74Yysr9w0V07o6IrsYwNaxmKu55jlxHAGAvGEy2fr7yBJon2lFcHc1C%2BVix0EiHBbwwnaV6KvckLsiiQg%2FKbSg2hR6ApYo8nqO2035b71KsNxfJABgcwzI9WYA6suZDWCUz7fpHotdCeMJwfpVEJFA1e%2BkZiVgoNFSz6wcLJGdwdBwzIWYCn8WygNe846Del6Lqs6NfMQxbKqo%2Fn6O6w0NfToONrXMpnxikQg%2BFpfE8MzdI0Na8LWoRzv5dWzO%2Bb87%2F091ogHbjWmldZFdvmrG8L6%2B1%2FFcF85PvuSZoTGYu2FVYVwZQ7NxlGAkHMsV89qw2dQOMsbpmYWrf5m2SKyziUEKtwYjRPhlkK5Mal49SFPs%2BFGmY2l1TFCycquinrBug6hGMrRhcx0vLFKrNxeipyOA7sqIpWXykkInReusLK9lFWR1LaNyPbacEFqrmfmHe2Ax18bfdkru8wVCUK3ZGXNOiqnzWqMRR8qd%2BJapFHf0MOs8MbqHKiOSQw3OpnomHpzDraKw0oEH%2BKAxQ9xWC1aaJ3CbVflnbmmdQ9q4VsqY4xMsUio7SiFPUVWvmpXX%2BV%2Frdo3MNfCodAzzd87TG2R4YXRFZXMOMk6qyv6gqoig%2BzmpeqKymhzkYttx8hS1cRLg4Cob4JEEMis8kaRh5GNND6VUbWOczYX5GFpQ%2BicvxP7yo0VH0Lgw7W2jXD0VGVnvUga18T5In%2FNNQdd4dquvLZ8syZrwHCvrKKya7i3Hsh8ZIbje0LPmUGMJH8VVamecPjgECPU3EgN1be5%2BU6ZzJeCalRKdCNGxKoX%2BABrk15uIjQuV6u3o5JobqRGKTo8rpWXjC6tjN5HILsixmpdHyf%2B6jtz0b9GakSFIFNk8leJl04FmRqJl8i8INBJV%2FhAkBgOjts1IOvhVLBMZbHJTCwBZFxXPWMkTG2Rv6wRpR3hDZbS5jouU5kzo6dx%2BMDoZb0uVOJaSyEQ2uVGH6oe7jgqtfhQvOhQgw96YhnQv6YfQoeOwUxL5c%2FSoPpEaZdkZt7birOsrqbxq%2BVj2wyqrZKCFael%2BFE9O1uhUsHzcQ07mcNZhVuXip6WyvGB%2BV1mlanb%2FL1KLBqTFZFYSRV7TG2iun7TkRlq%2B0a64jiE%2FKucQFJxHQOs66an151SbJmOkUqlos8yrQ1ymqvEtf0IRJJ1AosMxXYFlxn7x11Hym1fxh9XikVM3yvLkVGuEtPS2O92loLuLI3Gz%2FktfE44k92veV2R7GVy%2Bbka1U98GE8CC%2F9Xb0MX4ax%2F1dtQJVa%2BxKHquNBYqUJxg%2F%2BVmtHctbaK6DmDUmqx4ttu16C29WsXPk7RaYr8%2BAAWr099Rz9Q7jIozdM2pfFikKwWPWjtkIGnMsPTWfW64j2oDBdLP2KDwHxFfkaW0fWF6LSTtd8dM%2FZU9WhKHKXf9EXX9Hxt43bFTnMSte3SWUdlrrEHB9ZOM%2F1MjJy23gdFgsaDMbM4xNBH9bddKS4OYoh87BiaaptBafSRzOvA6kGZJ9inBk0LbjD4iHSML%2FjIeE56jkqW2iLQma4cXfVIJqG4TGmU6GrrGb1fKw5yzPwjiYTQtTCeEUXp1iOB96tNqbpsZuzQjtKkE2qbMjXSQzCM0zW8HeVq71rPlyP6t22kyVJ1tvgIYXcKz3jpgV4LHkFlpcbvLDmlvfC6ZzHn7DhJmp60TDFnZnFqoDQ1OipUi6Wyek108HJl%2Byo2i4xeN3askbSGB41%2BjZW%2BRgLCNmWcYbAxzbnaxlaPt0P1GnlWjwtWCK09HZ3JerE4c7DB67F6lhJjsRDW%2B5hsyptt0skxjQ6rCJZJUf9lnYzjoTLyWj0HjnJwqTqmTK2P1ay23HDGyvtkdI74GK3OSQV91VYaRwP1U5rVBs6Tme1avSy%2BTWsjkuQWBGn0brsSCc7emOYqgOdIuPzESiy5Fv1ZpifN39lPr7pRpJH1AEV9QWvWw9UOZWzWK0Y0N9aRSoVZX8ZmPWlJrZ40K7EsTrEWhJFy%2FdpIOUXuxpNmkbuh%2Bwq59%2B21cLFF%2F%2BqNg2YzfoiF%2BKVn61YIjnpoXwOhYS%2FQFUZzNo7EGjErrFBtUpTWcyR%2BaWO5VEn9UXwktk1SKcoPrA8kGov2MNo2ytXfb%2FumGtx6ucp1TZAEOn%2BOSs5a39H47lz9GcZXH4fqzwjt%2BMQyq620rY3mM5Zqony2aqNzXluLvJ5LX1FXSvuaqlWfGr9JnesaMFZUT632wlqNqbtFvmlQBkkxQiSx4F2yv%2BSbVoTdWTbR9sp7lhkubvuCpq0v10igwFAutTtBRlcPgjWcQXpEJJC12cMNe1xXbeytbNpUd5sG1vMlM9g2nr9S%2FTCVwSqJYKTaeu2sx61n7e14zbfTXwr6TryVXaxYLUqMt8x47QwuNfZ3aa%2FF5%2BFaTjL2oZUebbNDU1vs0lmucFZzDt5vFYch%2FdyMdz9%2BgMPiZboa3bK7wWF2T8xwmPVHCtLb4EjXom3zvHKCtBUrYZs0fsLJr7j64o9ofMKUDU9rsOHt9p94u9lv9U4wYQ1N924oyCE2bUPFmAbvkU2R686qsQ%2FMHpOxggelscHsjqYghWWqu4CEaEK1sXRtD1z5TtvsD3krC97aO%2FJds8bqtmgO63vMS1ljtq9IwCAa2Xj1646vvh3ftFHM7Fk7LDP%2Byt76dzLjS1VMbCT%2BLHfXr9VOsdc61lX7SvfTjPwke%2FJY9tNmyTpNbT%2F7ocH2ZkV0sy2y%2BGtO%2BgBc%2FWMWv90FNPEFqAGqXnAjjSv1cpe6W2W83mYff%2F13u8%2FfNlxhUD9Z%2BuPNXVLj%2Bba7pOolaOySftzcJdUYBINrJA7CeN%2Bh99V%2F5FrPr3r8k8xqGtV4xnvRt%2Fsy9po5JQksXjReW2NZR%2BwJb1xb%2BtVW84rGc0w%2FLGaxnt9ELWuLU2u1NMvV%2FlCi9kFhsZHiNqOdjMfDVTrXuqeEY7sGQ4s1jh0LwW2Oeg5c643d8H7DC6urx8QYlLpnZndSuuKXq9LM2BRmfMYiHa9pZ%2FN71%2FoTTUyC0daqS1bX2xVfgMimB0nI8SMatuMo5YDoRe4YxJsZWaYezixRrja7oJ2ltbasRWd87mYFDxz161ufgSJtb8NydBLjc4lyJ163AsO0L74sa8XN1CeAuEi26uLn9%2Bht5NFn8bdl%2Febv5YpLFBsS3rN7dqqDjG9Do1dWqz7TvXIrKcz%2BupUU9Spayayutrv%2BnZ7uDVoL1dE9iMr69ozVNzN0t%2FETrr0WPBmusK%2FS1EQJkXUr%2FqTBhi90ZQXq3tzKClT9uLIcY%2FV99oJV3EKuFvzAWoGyqhvehoXGR0Q22kglTM9exw0ExhJHdwUsphbp6RlpYiWDWdW1vmP13VBxebjaRxRcvrICVa%2BurMDS0NFajsJnjTY657XR34nu2dlYFuJj9T2trFxf14CN3VCJ2rSUf53%2BbuLQevmY%2B2dXn4ptygfgt36PfAB723Mc7y0fwFfPJ7me746D3fHOOMhHO0EYBjvDwBnuTPJ9f3cyHo8c%2FyeXXfqH8gH85JOFb%2FkAfkY%2BgK8chHpLAPB6EwDs%2FuoEAH%2BluuG2HeNvPT3G%2F41i2%2F%2B%2BY%2FxblEfoh47xv6LEM6%2B3Tt9fPcb%2FbjG8mqcEOeLoCRX%2BS336m0rev53IfzuR%2F3Yi%2F%2B8%2Bkd%2F66on8v1pw0KGJmAwv6Y8d%2Bu%2FT7fX4O4sQtpnI1OY%2FNPC7KfGhA1LYN74VJXylRQnvb0aXn%2BvhlxSFA%2FePfH3H5gn7wwX2czid5VGf34FT%2BbPxh8%2FV2cm%2Blx60uPjfF8emwTyiUS9yb1Ej%2FaV4w%2Fi0fyvGXitnGtAihSfuKpvCSVyIt2xVuLC5T0t9WIwvPz%2BMvOP5syf1D3NNx%2FkVGvQ%2FflA6PAxOy3B8uMDpUPvNuL6I0s7Z4fH0xR2uSxr5gZQ%2B7OPvw%2FcPZ16JnA8yb9N3of7bmHOaw8OLxfB0fD3W67%2ByX7e2q8YF0ZDoHqfcBxUnqZUCBy4nBZ8hkf6Ak%2BbH8BHj384S8apOUklhIjkt3eMT3lJggotalFyIDUlgudgekm7jjAqSwSOKnJPrIvE8TnGjAEGR6r%2BZfAeJj5FLwUu5qIkkA0eBCSlIgDOT7Zp92pIYvJKCT1xEIeAYjimKRC09LpaEWHzTjwx7IjGSV5dSrAcFthJJxl1zsQ5O9o5COUgAjSJxKGQjBUna%2BIb5HYVYUJwA70FyXE5OLQnSUbiDk6FLMbQTU2CvL4l%2Ba5zfwa4Vj7VUmnJhvtXv2BPuaILawuUiWSfc31STXuMbIZJjc8ENKWhUy1jNvMDHjG8kvvmGFPUx84pIK8x97HFcNBLccpLvdynmA8UGZD6SujkfRKvGfKB%2FOJNu5wPxCX430sJ5nJC5F3BBKSmatWQ6ce6KWPmiUylfIEkuF79I9Pvaj6lKDluq9MRbPJx9SW9y97dMjuvv%2Fp7JcVvbY9S%2BOcO%2FahpMxqPJ%2Fih0CNOej3aCYNzaGZ3DDHIne63zSWtvb%2F%2F8VZkGf5N9%2FuYM%2FxnO8O8zOL7HlHjzn79e%2F3nrV%2FvPVz5zmwj3tfjP94Kn%2FvOvPbr%2Fb%2FWfbxHU%2BCH%2F%2BSvSTb9sDoNt85%2F%2FraPff3O6vzndtxxZ%2F2vwzg863Y0I%2BwlO9%2B9ysD9TRuLNof4aHerH4ejy%2Ff3IOT6Aa%2BvTQcsZfjm%2BO8vWE0oSldh9fHKawlnOznMEnA%2F8Yze%2F7D%2Bms94jf%2B99y7rOjj8sHgan7uNx5yOc9SsHerZyltu0uV%2FGN2cfjq%2BRWnjlVvuIAPaFudYQ1FZ8%2Bdk7Ow0fzw57X0tF%2BVJf73vznPt7fPjeGZx%2BvMi9%2FjQ%2B5MD5VjxNo24Wu8dR54WjTh%2FpXT1x3C%2Fw9%2FHF6HJ8h%2FFMsClAMzvJ5N%2Bxt5iPDwuasQLu9euz08XV8ENPr%2F%2FSwa21A1ab1YB7OEi5RPpXqWTKVd19VMDlKsRIpxLNl5KkDtW5c1Qa85AUIUVVwyxHJbIK1Ts3KjmjepifZnGo1dICTgKAapGomLfedr2qdpZzqkskcYqjjn%2FE1cxMRWX0t4eKa4FUlsu1ajlXY%2FYkYBvVp%2FtPKtajSl%2BCqqFS5XujCjcq%2FKGKYCxB%2BbYauryXncKoMEnPPKkePhtwZVwcvIeDnKvBRrlUg6022zL90U7oP4v5O%2FS7n07bG9WWBxwQnqAi7PRppWau3pdxMmRPqv%2B9UA24w89LlWGuurtedTxD8iNpi0D%2BjbbJZluXq8rhoB9X%2B034yDVXKZSNBupXAV7wZLzJUipEx1w1uUv8hCqbTCu0rRNum1RmE4IrNkoVYa58jCPnWoU7aqPqJOi43l%2Buat33uxFXbd3oL1etpvnJ%2FVSqCAuNG791oxwHUsw3XfvNE06UQb%2F3GzQ0bQdyuIDekXI15bX%2BrvFir97oL1cABE2QHriNioj4Tkj8EPAm1BMe082KWVFL1ckO3yO%2BwUEOqSpO30xP%2BMhQmc6QmKPjSQIN7guOd1cJV8FOdJMjkTVRdxysURyYkWukGcYBxHbJVTMllV%2BNxCDYlKJ7G1XCk8Y9osest%2Fq2uR%2BhIiVSDW3eH4So0rzqk6kizvclrfUUB2TaXMldNtc6SCAjaashK2rQXNJLk7xCFVYXVar1nbVUQ5xrBcgBqoj7nGSFadeRipNRx0HqalqD2o%2BOrgFUESYZxbJmwKmCde2g%2BnCoVd%2FNmLg6N6qC6%2Fv1HYmPZJap0FMqeIPnkZ5Q6AnZ6XRpvUgV3g4211w%2BsBLlS1SrXH2b7%2Ftpjcq%2Fpq%2BoAtnniuJpDdmADUN%2B3pXKwsSvqBzMm38D0JbxBVfprZg%2BWCueyNo84CrzqBCLKteoOlnT7wf6TpbR2pYrTfaQervUeS2l4iSq5uYeH7eTfmhFWVQ0Zx6EbDY0QxVKGg%2F0RByu%2BCDmCrXUjwDVKGVe9Fkcmo%2BKir8p7%2FWQTjeJ9L3YdMRBWhxy57Vn7%2BEaFddX30BFzLrtocqlzM%2FaffBKbfuE9OoZqoiDPqS7kIgeVYCx9iJUzUV6hvV1K5u%2BPTlkRXqzy9WNY67QLZWVByWnVJ%2BimnABnqA10mNapaiaPZNvQg5zxWDImQiVezsVjYUT2qOiM1esls1ch6u2o48zVKzuSEVYrhLcp%2B%2FyoTEkJ8QhpZI3n5nvcHx0s%2B%2Bo3EvyBmmkT2QzXXRigQNAG23XdS3WJZJBgpfAp%2Bu6VuZH5CqwwUbbGaqgEz9kPZc3ZQ%2BkqjHm%2FIgr7%2FZcrrzOVcG5gj1SdTtd2dh1WCfWfaneDXmYcXVdz7ZFMQIcQcWayXLuE%2FhwrS3TonCkEjbS6mN99bAWfcwB2hJWQdr3GundSe4g%2BcGSU4PIdz2koEtrUzkWVaVRmX4gfeaq57mTnmhbVAKP%2Bt6TOZjlnAqFdIorlYVRhbqHggur79q22MhOWN5J4ABXlWV9xPPDgQMJ0rmVOFSeyT3wGhIbIXnoE8wkaxBVgFEqADLQVGFnXKTrMcGGuWcxVWbmGbKgIJphfvpcfRbHVCGLuyI%2FSC6iqjcOF4In5lwFGAcVSf8Aq1GfSGcy7xFPzFhuSVX6ijfpqR9I5BVLqjbClkwzVEsnbEnzhTWNSuQBqunSmg1EHhL9SIYjwWbGVcxzWv9zn0sZIGiAxodkUkLvHAkwllxVmPrM1dNp3mlN%2BFJBuq%2BVeHt3woukQ6IBcAZX00VlXRq7I5XWwdO0juu%2B8nxesayVw%2BfA4T5XSD%2FZXC%2Fo86Citj4n61yfA9UdBfFbUT3FtQkqeUPXo9%2FFxhpGgEiF9EhI4PUEc3ARkRgpaxwO%2FEBpAhQAQYX3p225Yj30TMIBMR0cuAVOcbjqfIXK8R2kQC6P2I7oVLwOawRYoI%2BkS1Htnr%2Bb8HH2LgoJYA7qHNeoQl9xnyskNqB%2B8uFXlEZgPO1L9WgUHWkjnbD7dDyN3zoJeLfGUfMuvh9xBfolEqdwFe6mPRIh4IX4Nho4HDh0gEAYTotIerNTcuXkA9XrxI8pUsrzveY8rONtlXmltU0ilkVOyknCsBbaPvMGY%2FEBJ3IDTkqEr0BHVKVGv0F3j%2BbXZx2NshgR7Lc5Y3GuLI1EMRkHDtE36T01bLCO4CzIw4wDojbtNznannU4aCgzeIRp2dtoK%2FIQyVdZph0sYccgkSk930ZA1ua7K05%2BRs8nUgFc1kKEfpGNADuHcHCX02ZzBXCaI4y3HQheJwxPY%2BdAIq5ozZgECV4dmZc4wDzoWkACDdhijmBHwn%2BEBzhh3vo6EvuCnk2erjHFtqj83Xuir1LWk7RuMySP2NRXfe%2BI5QOtX2DCdX1FMh3PEo0JH7DuFr4imUBYbKOt2H%2B5Y%2Bw%2F6F%2F6PnimUruyYddj7Q5wwNmDnbxpO67j9%2BWG3ck2kYvDwgh0ItuF3y02nMHnc9hs%2BC50jse%2FMR%2Bjmn1SslwgW4sTg4BOOODM9CesNSvAr3gvJwNJMHdZh9tCVxDmIl3TxlxSf4sQ2EznjtZLgjEW%2FGzUhl7BAWY8GyBBY8r2zRKBYBUSyadSyAfzhUS7LtYI8BPNl23L5WVw4DqDDsV3%2BiHGg2SKsFeB56E%2FkimPp4R%2BSzlhta49jD9jOpW8pmHX1Wbdkm6dtYE5lcYDpTFsaMK1KP1Celfnx9P5EVmCdKosH1%2Bw69nuHyy1IrxjKsLDHwEbiPFixjwXQF7A1pBEAsQXHNjHtjKvEdGdzbZsKzuJ2NFGn8O%2BqTjwjXFpXAJfkKypeL5IJ3LiF7XBkYBKbGW0TZB%2BNkRSHFkzc4yXMQbL%2BppsCflmiVQZkAeCTwYu698amKXvI3FAylgqobac4IHspLbwOWiD1LVZzrYFz1ddAAdBJiNg0uN312xLVawfImC%2BAb0bc8LrGs%2BI%2FQPMB6w5Vb8Oy91BySmippBp9PwMqW3RlvEJDvvjN%2Fq7QzKc7FD%2BraC5p98ieS9Kl4hNj99Yznuwffm3Gj6dHMkE4EshndQGRlIMQXgmKqAn2YaAPdOFDBZMRDorgY8EwaOOJjqgtkWpcpPogrR9RKcZJ%2FkhO6AneKrJE8JTNWRygjJNNWwx2EO8VkmvQN4DF8YV0xlyDEXBsGZqrAPoc54jKe9E%2FJcy3o2RkgZzQDwCbNyGjBOcjfljPG%2FkLuyp9d%2FovT70F%2Bv6TN4LHMf8ecAYw0PCNUkqgraQ%2ByRP4CdB2aSogC6GTw799dlmymKxEyqsTchz2ExoS7YJ4QROFEG4h3SPB%2FyhfjeMBUmc%2BL2ib3MkY3PZ%2FofNHMFuZKziMT5HAjjGcVg7wKLwuQlmYtzDGLAn%2BBG2%2BoHgLaITdAUSJtW8nug9dK24J4FP0YfOFPzY85BkmPHWlAtq0HcSV%2FiGcGrdV%2F8CdPncE9sml8BitkVzpL%2BpuVQFeA705jUCGUy6OZOg2kRoUafC57TmaW0yHQWb8XyQvXPEtgTxBzAHzx9jLB%2B8nrIdXHBaQpKz6LPQCsnGmVZoS%2FSPYM8MCqxr4YtBLQHAwOGwqQbgdZdxDmGtFDTeaNuTVODwfyFR8XpbJBFkf8VckrJwnzo%2B6x2S2dArtL7pvbGOpw%2F%2FEmOiXj2QVJ3R3NGAZ5qDQcn%2BZfYNtkUmTzlouIItRjTVb86Rugg2o%2FgaMqwt8WmTruGybsS7HstVlqOw35MQQdKMh%2BAzrgv1q5BMIBs84bnFusVaw7odsGylNVijsEL3pI1gc7LXYpQR07axjzSpRN8CJdW6KBZIGJWL80FW0hix3miNeCknyiE9WCPgGvIcsq%2FN60vazgNue8C6APSktdAm%2BfeyLEFbul%2BijBn7g044gRldt32RRcDDPZf5OevfiewivVq3PbYP6LorPuOa%2FZUnnHiZeDtxxEYbUD%2BAo2L2tyPZCuwA7DtA90G3g4dlDwBzBN0DXQN%2FQeyIv7WQ7wKf1MY25BJ0LrC2%2Blgr%2BJJQfkts8UHA32XMBFzEfgjBtFL4BvKp0r0Sh%2F3n8C0wpu07jGnFj%2Bzhu1xsgOkRi09nBp9qX3AGYXrShzW3Z98y2WxZ4atdQv0HNurXfICCy8r1gadrsUtg38MH3pHg%2Fxlw4pxxCPiF9EkNfUtj4iQw7FuKYrGnItKt8OUfPOk3f5f1vWB8HBJg%2B17stD4niEOhBRyEIJ4mOQA%2FNlKgwU9LciKC7DeHBfoebFZ%2B7zTwBQ%2FA17LcmEO0JbkfofhlvzjFYYT1foGvqQ99F7Y52q%2FPBXwJKGwKrM%2F7VjyPSF3L8mGG%2FaYOSiAG3G%2BmZU9pifXUx7ouuXzN%2BjxUIqMG8FuUT%2FuNQwpzFO5gPNirhW%2FFtyCYLoU%2FDe%2BeMv8E4teGrMRazFkGdCGjXx4v%2ByWE1igFiD7PkUAcYyyQRlKOFdnjTZ3JaXgxOm11eovf8SCDG%2FyW5xhMVMc2BBe%2BnWP4arRVuDv2dyfB3o7bCs53gnHg7Qz9vLVzfh4Ejt%2Fyh855%2BBZt9TOjrd5OLqxHbT0Xj%2FUPnEr4m%2BJrf1aM8Ss5o7Dvvp1R2LKDB9r00%2FX06r6BQvY3Ugt6G8pZDlJoqzU%2BbHTjnwYd%2B4b4WwA6fkTamP5vm7T5vWL6f8aJhreY%2FreY%2Fm1Gmf90TP%2F%2BV2P6bWj%2BVzI6fj2G%2F5nTAH8xZL%2BBH7Yhen%2BVjCVrLz%2BerEXVl0nUXjwXVY9IM0QBJIg0pd%2FPvnysh6etB7Q5mnVslP8L0f0VPNlHPvoQF5ND9250lexODsub0eVdK768cMYf2rtHVYta5Q%2FjOnkY%2BR%2Bvjnjnaf6oz8l3ops6P3w%2FQ1x8%2FuHjIvc%2BV2NOOGNOGqSL%2FHJx%2BbQvcv%2FoMn0cnew%2FSQpvUjaffTlbjC5b87PofjY6XCyfuW%2BS3dD3Fg9npzePw9NgN79suaPL3p6N0T91kUSnomfuh196u8nsbvok8c5X08ZzZG%2FNOxVcrmF1fQRv9YkpPxw77NmfDZ5NI78eBS%2FRojSH9K7PUZd3ieMAO5hI%2BN9F6vBZj6PrkD49hbd8lruIXOsimgGeX94tmAeIyuW0IrwDgOLYHZe959gJ5zJxfG2%2BlXAZyKgoEf2U9hGVM79D5Kl8j6O5uR19S9K9s0cfO8a4%2Fpw0%2BsLp4Zt9TSLsPPDYEM3F5Yf0Oki4DMjnRMbaWyJCI322IMDHq8G0qNnTCq%2F2dP7VQjFrSfk5ZhR7w%2Bhtr%2BavNqhQBCknXJ8rlXI%2FOQlQ5JEofJE0RokyWE0qSAwwYi9nRchJ40%2Fk2nwrEwqbEUZCYcSrBRIjPOtLsnlLoQT7IJzsBddZoy%2B47tXNvnIpNh5bY5bkmmYAM5FFa9w0zLAPgZiCKGn0cXXPtCMare5leC5xkin2%2BRMtFYL38u8NDjT30gbN7D3Eq5W8X36wRB85hhXxRPQdLirQ%2BA5iFxGD7q%2B4cdm4pxzSTxr3kpL3IlBQYPWdivcE6fcGXe29Bm3tPaKvJ35z7AVhHxNl8BBznpukQPY72BPiPcRqRd9nEs5XZ158zaVlIy5IsPxP9iTJ%2FDMlK14saSSlEqRsJcpWrK7vafRLTptfo%2FwN9XT6bHmjHyo2i52iv1x6xjUFhkzpGZRl0dIzlRSlMAUmYi0pZwpMfNRiY0Xz9yqxBd21vEtmC3z6UhKG5suWXTTFImzBai0rY4qNJY4WmLDFxtJMCyFpIQvEIq2XvBmYkjimQJEWkzDl8nItDAo%2BNcVl00jfbYoe1VrQ1LwzlKJFfS%2BxBZrOuMSWKYJNbaWAeGYKtA6WWkLQtYWgMlP4wxSP6mjJyMRea8FRU3xNvxtr3%2FumwLwp%2FIm4QS3YZItNmMJppoCrawpgaT9IA6ZRsw3im7SIkyn6bYrRmbIztcxdbIo%2BmOIgdTIbbJSRaQe2tDP3tWfLNgs9bCHZpRa1WPEgyRguPWP7vmWlZ0gSIrKHi7thh%2F%2BvFncLtUjTqrioXisH2yLiWj69tOXjpcRGs2hTvVm0SQtyNoo2HW8WbQp0dZmyHFpM036HVsB74YzMlB2eB%2BsFu%2Fu2ZPJGaRbDGaaopy1qZd6BEoe2BExfygPb0sWRlhQ2nFCbksKmpLQpNUP4bWqKlM61DHFnjSar77RdKbDExVS1GOr8%2BbI5pnjqZy3dYkv1fJZyKKZETCTlUGj9mJVSdU1B0pM1ujuIlNUy3VoS2Bb9dNZpSNdSEidMbXkULcOmRarsO6w0NfRA%2BWBTYrnQYuuDtb4mhmfoequK%2FS1TiUdG%2FHv4A8X%2BVqUMbVl7W%2BzPfVLszxTBixItS2uKC0E%2B82wsrY4RSlZ2VdQLKaZkimQKF%2BHM2sYqsXJbi2bHgV0VkcpLU%2FDTFtq0sr2UVZHUto3I9tpwQWquZ7YMpJaCHdhysqaE2qp0WUfltFmNpqRux15r%2BTNDD7PCG6tzoDomMdzoZI3inM052CoOKxFxl3Baxx%2FgsFq00DqF21q%2BypYMNwXmbEkwK1MsEtIy47O%2BKeqn5Z%2BQHpLlvykpH5hrLZxcrv8uxfW03KTRFZXMeNsU2ltqSfdlagu8zU2Bv8poc5GLSP%2B5VnhuaRAQ9U2QiC0vGRvkYWRj1TUyypYcnwvysLQhdC5lXv1VSaqBFgy2bYSjp6a0PBf0M9fE%2BSJ%2FzTVHGnHZerPytExsbcvkVrqKSluYuh5oaTTD8b16o5SuY1CV6gknlQLKpfgKVkWlicttMeRkriVoTYHDSMrJmfK8WtKrWpUoWy%2FuB3SppTJtqV0tkF3bQq5aFteWU7MFso1etKXQ%2FNV3tEiiLXBYCDKNEqNvXC1r5q5K%2BA6krNmq7JcgMZyWtmtA1oMWva4sNpmJJWAKcHO0mUgYU87O13L13qqI4bJxHWsR88To6UpLplpeU91W2f6RZBXa5UYfqh7uOLaYolgKJSJGTTFFLX9qdHepRRsNZloqf5YG1SdKuyQz895WnGV19TI1pYttm0G1VVKw4lwMP6pnZytUKng%2BRul1vhbJFy8VPS1NETvzu8wqU7f5e5VYNKYl462kij0pamvKdyKOvb1sFNtergrjmhKZnXodA6zrpqfXnVJLkxqpVCr6LG1RPz5vzhjB9CPQUp2BRYZiu4LLjP3jriPltq%2FFIivFIqbvleXIKFeJaWnsSxG%2F2F0h1i0qdNvwNvxQodsqsfIlDlXHhcZKFYob%2FK%2FUjExxWLJVtKzyejnHtts1qG392tUSmMtUy2ymfOqI16cpK6nlHdsGpXnapjReDJLVogetHTIwhV49nVWvq2XXbbFtKXXo2JLKgvwqW5Y50nLpJ2u%2FO7b8perRlDhKv%2BmLrun5qS1D%2FV5sDLXt0llHZa6xBwfWTjP9TIyctt4HU2bTfNfikFXZ5fnaSnG13GmZGu9K1tc2g9LoIy2Ma%2FVgoiWmjT7GySTFHKqftGT0zHhOeo5Kltoi0JmuHFOWOpIitShPacvD82rrGb1fKw5yzPwjc4LQtTCeEUXp1iOB96tNmZvynmqHdkwJ2FDblKmRHoJhHFsyM8rV3rWeL0f0b9tIk6XqbPERwu4UnvHSA70WPBKkVfN3lpzSXnjds5hzdixlzG3hYMWcmcWpgdLU6KhQLRZbplakYrJc2b6KzWwhYWPHGklreNDo11jpayQgbFPGGQYb05yrbWz1eDtUr5Fn9bhghdDa05GWF7U4c7DB67F6lhJjsRDW%2B5hsyptt0skxjU4Knv9QoftmsVlZoY5ycKk6pkytj9Wsttxwxsr7ZHSO%2BBitztECxbWVxtFA%2FZRmtYHzZGa7Vi%2F3tDCuKTA8d7P1osaVSHD2xjRXATxHwuUnVmLJtSm2fNL83RYOXqrkLK0HKOoLWrMernYoY7NeMaK5sY4KU5ZbxmY9aUmtnjQrsSxOsRaEkXK2ZHioyL1M1r1glaH7Crn314sc1xb9qzcOms34IRbil56tWyGrAsUojb5e1DiR8u6rosazQrVJYcqOu%2BqXNpYLCmGLj8S2SSpF%2Bc2CvaI9jLaVMuLVqgS80eDWy1Wua4Ik0PlzVHLW%2Bo7Gd%2BfqzzC%2BehQ1Zqm0KlAsllmjQLHRfLaosfLZqo3OeW0t8nquRY0H1ppL1apPjd%2FElIk3ewK2aHNhrcbU3SLfNCiDTBDhj5VFV4TdWTbR9sp7lhkubvuCpq0v10igwFAutTtBRlcPgjWcQXpEJJC12cMNe1xXbeytbNpUd5sG1vMlM9g2nr9S%2FTCVwSqJYKTaeu2sx61n7e14zbfTX2oJbW9lFytWi0xZ8dh47QwuNfZ3aa%2FF5%2BFaTjL2oZUebbNDU1vs0lmucFZzDt5vFYch59qMdz9%2BgMPiZboa3bK7wWF2T8xwmPVHCtLb4EjXom3zvHJC1iisvk0aP%2BGMT%2FBB%2FZDGJ0zZ8LQGG95u%2F4m3m%2F1W7wQT1tB074aCHGLTNlSMafAe2RS57qwa%2B8DsMRkreFAaG8zuaApSWKa6C0iIJlQbS9f2wJXvtM3%2BkLey4K29I981a6xui%2Bawvsdcy9TbviLrgGhk49WvO776dnzTRjGzZ%2B2wzPgre%2BvfyYwvVTGxkfiz3F2%2FVjvFXutYV%2B0r3U8z8pPsyWPZT5sl6zS1%2FeyHBtubFdHNtsjirznTAXD1j1n8dhfQxBcQ9xsvuJHGlXq5S92tMl5vs4%2B%2F%2Frvd528brjConyz98eYuqfF8211S9RI0dkk%2Fbu6SagyCwTUSB2G879D76j9yredXPf5JZjWNajzjvejbfRl7zZySBBYvGq%2Btsawj9oQ3ri39aqt5ReM5ph8Ws1jPb6KWtcWptVqa5Wp%2FKFH7oLDYSHGb0U7G4%2BEqnWvdU8JZVYOhxRrHjoXgNkc9B671xm54v%2BGF1dVjYgxK3TOzOyld8ctVaWZsCjM%2BY5GO17Sz%2Bb1r%2FYkmJsFoa9Ulq%2Bvtii9AZNODZKH4EQ3bcZRyQPQidwzizYwsUw9nlihXm13QztJaW9aiMz53s4IHjvr1rc9Akba3YTk6ifG5RLkTr1uBYdoXX5a14mbqE0BcJFt18fN79Dby6LP427J%2B8%2FdyxSWKDQnv2T071UHGt6HRK6tVn%2BleuZUUZn%2FdSop6Fa1kVlfbXf9OT%2FcGrYXq6B5EZX17xuqbGbrb%2BAnXXgueDFfYV2lqooTIuhV%2F0mDDF7qyAnVvbmUFqn5cWY6x%2Bj57wSpuIVcLfmCtQFnVDW%2FDQuMjIhttpBKmZ6%2FjBgJjiaO7AhZTi%2FT0jDSxksGs6lrfsfpuqLg8XO0jCi5fWYGqV1dWYGnoaC1H4bNGG53z2ujvRPfsbCwL8bH6nlZWrq9rwMZuqERtWsq%2FTn83cWi9fMz9s6tPxRYdgvdbv8ch%2BP3tOY%2F2dgj%2Bq8eTXM93x8HueGcc5KOdIAyDnWHgDHcm%2Bb6%2FOxmPR44WeXk7nvR2CP4nHIL%2FysmnLTr1%2FpPPYL6OU%2B8b59NGk%2Fvhn2OZqp1c5urP8XBtmD%2FhsNrGKfub%2FPsO1q8E%2B3MH68%2BJMo3z6y3%2B31cPtX3zLNxi4wdQA1R%2FN9T32BuNE3bXD%2Fck2yY0SVerw3Hn08Wi0bED%2Ft9zR%2B539%2Ffddz79AoQxnayGc0Viu3E7mt7S26VbVzjNb192qtDBwx09CHhZsqz482pyv7y%2Bnd%2F9SeTW4b0b5vOC0w1sfOkfw0T%2BOibyvKeYyHWeAUV72w2KDGbbBlD0onAMZ%2B%2F920%2BPn%2F5z82WUd47Pr073%2Fpv%2Bpvr0dzzB%2FcuJEpyHBAvc851zP98logRElJHj0Jrww11nOGp5519NH7MdB%2FdfNYz6HgW9PZjKiL3fFVNtZAr41YmFvBfxz%2F%2BQWOh%2FTxIETqwkN9FeaK5tdiJcrNIT8ZXJT%2FTHd2cX%2Bo6yxrt7PxGS%2FI%2FZhUiDbfh3Nh03X0kv9B1v2kxUJMz65E3t29th1XjsBg%2FcbSyEbUplZFbLtqOkf72v4S19zzaCvx9S0T%2FZy%2Fca028ZtbE9JbX%2FRoAiOSlZMj4tHNy%2BuVlMcx3Xs0DmflLefxd6ab3sveH3rIESmntinxE%2FAKSg2oueDt%2F9EUbPeWI2XT2X0%2FGYkc%2FL3o4Nz9FG5sNnvCC5%2BHe0c39YL0UTtXxjvf1Mr8mO86e%2FH%2B6tYwT9zP8GYnx37aU73voLrs%2FPqbfbCyhar8Xt8o3%2Bvwbh%2FOZleFVehjcA9VcBVENRPlGLf7O7Zevtj1fqYGmq2X9V5uatcJiE%2FjfcHN%2FtMHnyptb3OUy2C73s%2B68EvWy9OHpzh7xp8%2B90h%2Fjbibj%2FVoW6mbQYSX2hCW8nw8tn3QSW8Yhw14SMql8SJaJv%2Fh5FHryoyJ%2BP0lh3AtD%2FvccLvhaLsRHU4e3tue7uE22sD4%2BHdxcWFvxoFuYXwk7Qd0UKrmeudbzOcxmc2Zcyue08TsSl4j4TLzJc3nnOn0r1fy4kZMff2P3YfSZONngmJCTY8pCQLSoW9UOSckurxLypwrewkN%2FRYfNydO2Gin5GIb%2B5Kf5hN8UGqqKP3T1cQkhvPZoK39DUb4OmvN8UTYXbg6belO2rV7ZvIPK3O371Yu%2BNMt4O3PQNGbdtFtc%2FiaKOhpej8fBZp9SkJBLIkJzb68XPKbO1gaLkvd%2BDoXb%2Fbgx1sOf67vvfEEMxzf9BBOVuAKj93wNA7W4PgPoh4bi7ncLxDUm8uaN%2BR4T84hq1WvmpDn5zQ%2F020TKtFyHNW7TM3xstE2wegf7haJlwE6q8jmiZ1isBMFsvjt6iZf6NmOyHQHdrO0H336hQew8TiOnd4SVM4qvR3U3Dh7ByRtiEN46EEavd97%2Bcp3FfVL%2B%2F3XmaX2HK727Y8v5LRvrveULG3R6t%2BSaW30zlf52pvPVo8MXes%2Fb7mm7bjl0TI%2BHeMMo%2FgFG8N4zyP2IUz%2FnXQxTjtHqDKG8Q5Q2ivEGU3w%2BieP96iKLpgemmZgimv%2BykfQu4fLq9HtPz7dMT%2FP95TrS4%2F5%2Bhy8tngX8IujzcX99pTEQDySwm5%2FdfjbG4uxnmxE8Z71%2FsBD8CXH75%2BZzNw7Z7TwMi3OciIvztjohovZbjt9%2Fo%2F7ZJlTe48OrhwhsM%2FqsbKC%2Fot69rr7c4iX8sTuJ%2FwiPvJnwa6%2BfikZePNL%2FhEYtH9n5TOLJF54Xf5P%2BbG%2BR3xDWvWz3%2BKAD5urraEvfIlmYa%2BEVwBDS8vr5vPHqIlZJAMtHN%2Fw8%3D%3C%2Fdiagram%3E%3C%2Fmxfile%3E)
#### DynamoDB Data Stream in Prod → Lambda in Beta 
Similar to the option above, with the difference being DynamoDB streams used to capture item-level changes in the Service Registry instead of KDS. As mentioned above, using DynamoDB Streams and lambda triggers [AWS docs: Streams.Lambda] has the prominent drawbacks: both the DynamoDB table and the Lambda function must belong to the same AWS account. This would force us to copy streaming data using Lambda functions in both accounts.
​
This setup is more suited for asynchronous architectures within the same stage/AWS account, as illustrated by our use of DDB streams and Lambda triggers in LA’s Task Manager [package LaunchAccelerationWorkflowCDK, file lib/stacks/taskInvocationStack.ts L58-L108].
#### AWS Glue Jobs
An alternative to the event-driven streaming architecture above would be to use periodic batch processing of data. AWS Glue would be a good fit for such an architecture. To perform cross account data replication using AWS Glue, we would need to create:
* In Prod, an S3 bucket to store the replicated data from DDB, and a Glue ETL Job to export the data from the table to S3.
* In Beta, a Glue crawler to fetch the data from the Prod S3 bucket, an AWS Athena data catalog to save the data schema from the crawler, and a Glue ETL Job to fetch the data from the catalog and store it in the Beta Service Registry.
This pattern is used by other team for their data replication needs, such as Alexa HEAT.
[image: image.png]source [wiki: Digital / Alexa / AOT / TPS / Tools / ALEXA-HEAT / Cross-AccountDynamoDBTableReplicationUsingAWSGlue]
​
This option has the following drawbacks:
* Initial setup will be more effort intensive, and there might be a learning curve involved for the team.
* Batch processing periodically means that Beta would be out of sync with Prod for quite a while (maybe a day, maybe even a week). In our case, we might prefer real-time event-driven replication, to ensure developers aren’t blocked with their work in Beta, and avoid tenants reaching out to our oncall to manually trigger the replication.
## 4. Potential Enhancements
### Support Document Uploads along with Application Registration
The current assumption is that we would not let users upload files, images, assets etc related to a given service or application via the admin console. All documentation would initially be collected as external links.
​
In the future, if we want the enable document uploads by the user with the intention of ingesting the content for the chatbot, we would [💬](#comment-32)need to support uploads to S3 a la [💬](#comment-33)DocHub. Once the document has been uploaded, we store the object identifier in the Service Registry record.
​
But documenting the solution for such a situation in detail would require us to finalize the requirements first.
## 5. Open Questions/Hotly Debated Topics
* Will the admin console let users provide images and other assets as inputs while registering new services/consoles?
* [💬](#comment-34)[💬](#comment-35)What will be our mechanism for approval/validation of submissions and edit requests? In the schema, we’re currently assuming that we would flag records as approved or not. But I do not see a reason to store records that haven’t been approved/validated as we don’t intend on supporting versioning.
* [💬](#comment-36)[💬](#comment-37)Will the admin console be completely absent in Digital Central Beta? Are we aligned with the current proposal for data replication across Prod and Beta?
## Appendix
### Appendix 1: References
#### Digital Central Documents
* Digital Central MLP Tech Strategy [Quip doc 8OPuA5vmQjkR]
* DC Admin Requirements [Quip doc mcCpAzgnHmXf]
* Digital Central Federated Documentation Website Tech Strategy [Quip doc 8inRAaI20WiA]
* Feature Gating in Digital Central \(Work in Progress\) [Quip doc GUzbAzfruj42]
* Access Management For Digital Central Tenants [Quip doc 4YEPAbRF4tJS]
#### External References
* Amazon Config Store \(ACS\) [wiki: INTech / AmazonConfigStore]
* Amazon Kinesis Data Streams [internal link removed: aws]
* Amazon RDS [AWS docs: Welcome]
* AWS AppConfig [AWS docs: Welcome]
* AWS Lambda [internal link removed: aws]
 * Invoke AWS Lambda functions from cross-account Amazon Kinesis Data Streams [internal link removed: aws]
* DynamoDB [AWS docs: Introduction]
 * Best practices [AWS docs: best-practices]
 * Storing Large Items in S3 [AWS docs: bp-use-s3-too]
* G2S2 [wiki: G2S2]
### Appendix 2: Alternatives Explored for Data Store
#### G2S2
G2S2 is a highly available hierarchical data management system that enables you to author hierarchically organized data, test the changes from your application’s pre-production environment, retain a snapshot of the changes as versions, and promote the changes for access by your application’s production environment.
For more information, refer to the G2S2 Wiki [wiki: G2S2].
​
**Pros:**
* G2S2 supports flexible schemas.
* G2S2 client support transactional writes with version control.
* Fast access to the data. Each part of the hierarchy can be reached directly using keys, that can be modeled to meet DC's querying needs.
* Optimal for storing data that requires a relatively huge query space, for example, to store the result of a wildcard query.
**Cons:**
* G2S2 is more suited for use cases close to application configuration than data stores. G2S2 doesn’t support flexible querying in the same manner that data stores such as DynamoDB do. Although you can obtain hierarchical fallback responses.
* G2S2 changes follow a release management process, with changes deployed to and tested in pre-production environments before being promoted to production. This is contrary to our mental model for the admin console in DC, where users will register services and make edits to the data in production, with an approval/validation process.
* We can't seamlessly trigger data ingestion for documentation/chatbot from G2S2 changes. The front-end might have to make a separate call to our backend data ingestion solution.
#### AWS AppConfig
AWS AppConfig is a tool in AWS Systems Manager. It is a configuration management system that helps software builders quickly and securely adjust application behavior in production environments without full code deployments.
For more information, refer to the AWS documentation [AWS docs: Welcome].
​
**Pros:**
* AWS AppConfig supports flexible schemas. It supports two types of config profiles: Freeform and Feature Flag. Freeform configurations give us the flexibility to provide our own schema (in JSON/YAML) to AWS AppConfig. This approach is similar to DynamoDB.
**Cons:**
* Like G2S2, AppConfig is used to adjust application behavior in production environments, with an accompanied release management system. This is contrary to our mental model for the admin console in DC.
* It doesn’t provide too much flexibility in querying. It fetches configs based on a hierarchy of Applications, Configuration Profiles, and Environment.
* Not a good fit within an event-driven architecture.
#### Amazon Config Store \(ACS\)
ACS is a wrapper on top of G2S2, that simplifies G2S2 interactions and adds additional features for config management. For more information, refer to the ACS documentation [wiki: INTech / AmazonConfigStore].
​
**Cons:**
* ACS is better suited for static configurations as opposed to dynamic ones with flexible schemas. As documented here [wiki: INTech / AmazonConfigStore], ACS is not right for us if we’re storing “data”, as opposed to “config”. [wiki: INTech / AmazonConfigStore / BasicConcepts]
* ACS does not support programmatic write. Only CLI command can write configuration data.
* Not a good fit within an event-driven architecture.
#### Amazon RDS
Amazon Relational Database Service (Amazon RDS) is a web service that makes it easier to set up, operate, and scale a relational database in the AWS Cloud. For more information, refer to the AWS documentation [AWS docs: Welcome].
​
**Pros:**
* As it is a relational DB, we have a lot of flexibility with respect to querying.
* It can be used within an event-driven architecture by using RDS Event Service.
**Cons:**
* The schema can’t be updated, as it is a relational database. So it is a bad fit for use cases involving unstructured data.
* Steeper learning curve in using RDS Event Service, as compared to enabling CDC in DynamoDB.
* As the scale increases, RDS becomes more expensive than DynamoDB.
### Appendix 3: Sample Service Registry Record

```
{  
  "Partition": "UIApplication#DCTenant",  
  "ApplicationId": "00000000-0000-0000-0000-000000000000#2.0",  
  "ApplicationType": "UIApplication",  
  "ApplicationSubType": "DCTenant",  
  "ApplicationName": "Launch Acceleration",  
  "ShortDescription": "Launch a new digital product or expand an existing product to a new market",  
  "LongDescription": "Launch a new digital product or expand an existing product to a new market",  
  "ConsoleType": "ManagementConsole",  
  "PrimaryDomain": "Subscription",  
  "UseCases": [  
    {  
        "description": "Launch a new digital subscription",  
        "isPrimary": true,  
        "url": "/features/launch"    
    },{  
        "description": "View all digital subscriptions launched",  
        "isPrimary": false,  
        "url": "/features/launch/subscriptions"    
    }  
  ],  
  "Ownership": {  
    "email": "da-onboarding-dev@amazon.com",  
    "cti": "",  
    "slack-channel": "https://amazon.enterprise.slack.com/archives/C073LLEEKNF"  
  },  
  "TenantApplicationMetadata": {  
    "tenantAccessBindle": ...,   
    "tenantLaunchWeblab": ...,  
    "userPersonas": ...  
  },  
  "ExternalDocumentation": [{  
    "title": "Launch workflow orchestrator HLD",  
    "documentType": "Design",  
    "url": "[Quip doc XVUaA1gibdMq: Launch Workflow Orchestration Framework HLD]"  
  }, {  
    ...  
  }],  
  "ApprovalStatus": "PendingApproval",  
  "AuditInfo": {  
    "approvalId": "XXXXXXXX",  
    "createdBy": "nitsekar",  
    "createdAt": "",  
    "lastUpdatedBy": "nitsekar",  
    "lastUpdatedAt": ""  
  }  
}
```
### Appendix 4: Meeting Notes
#### 01/30: Initial Review with the Team
* Need to get Hesham’s thoughts on the assumptions we’ve made with respect to data parity.
 * Are we okay with users directly registering applications/services in prod, without having tested it in beta?
 * Do we need a release management system of some sorts that lets users validate the changes pre-production, before making it available in prod.
* Need Hesham’s requirements on approvals/guardrails required for the registry.
 * Thought: Instead of having an explicit approval process, we could do an initial write to the service registry without marking it as live. This would ensure two things: the application wouldn’t show up on the DC home page in Prod, and the the data parity sync would ensure it does show up in Beta. This way, the user can preview and test the registration in Beta. Then, they could return to Prod and confirm that the record could go live (using a confirmation modal and providing their alias for auditing).
* Should the Admin Console be available in DC Beta? If so, should it be restricted to ClientX alone? The current assumption is that if we have the data sync between DC Prod and Beta, external users and tenants wouldn’t need access to it in Beta. Their updates would be sync’d near real-time. Only ClientX would have access to the console in Beta for testing purposes.
* We should add an `IsDeprecated` or `IsLive` field to the schema.
* The team aligned on creating a separate Lambda CLE stack for the data access APIs, instead of reusing `DigitalCentralService`. This goes with the proposal to create a separate front-end stack for the admin console.   
After sync’ing with Kyle and Rainy offline, we will create a new frontend stack that will host both the admin console and the documentation website, with the new Lambda CLE acting as the data access layer for both use cases.
**Action Items:**
* Add a component diagram highlighting all the integration points vis-a-vis data access, once we have the final requirements from Hesham.
### Appendix 5: Task Breakdown
|Category|Task|SIM|Status|Comment|
|---|---|---|---|---|
|Data Schema|Create Backend Stack and Pipeline|[SIM V1661717115]|In Progress|​|
|​|Create Registry DDB, and corresponding POJOs/Models|[SIM V1661737661]|​|​|
|Data Access|Document Data Access API Models and Integration Points|​|​|​|
|​|Create Smithy Models for APIs|[SIM V1661737904]|​|​|
|​|Create skeletal APIs|[SIM P198702172]|​|​|
|​|Implement GET methods|[SIM P198703142]|​|​|
|​|Implement POST Method (without approvals)|[SIM P198703219]|​|​|
|​|Implement DELETE Method|[SIM P198703425]|​|P1|
|​|Integrate POST method with Amazon Approvals|[SIM P198701161]|​|​|
|​|Create Service Registry listeners (lambdas)|​|​|​|
|​|Implement Approvals listener to update DDB|​|​|​|
|​|Integrate APIs with Admin Hub frontend|​|​|​|
|​|Integrate GET methods with DC Nav and Home Page|​|​|P1|
|Data Parity|Create Prod Kinesis data stream and configure it to the registry|​|​|P1, (P0 considering data ingestion?)|
|​|Create listener to consume Prod stream in Beta and update DDB|​|​|P1|
|Misc|Launch Readiness|​|​|​|


## Comments

### Comment Thread 1 {#comment-1}

> will be used to render documentation and a new discovery experience on the Digital Central home page.

Prashant Brahme: We probably shouldn't restrict the scope for how this data would be utilized. It can be leveraged for other use cases too. (Ex: DA intake)
👍 1

### Comment Thread 2 {#comment-2}

> Render

Rainy Jain: On admin console itself, right?

Nitish Sekar: That's the assumption. The view that lets users review/edit registered apps.
👍 1

### Comment Thread 3 {#comment-3}

> Ingest and parse documents whose links have been provided in the registry. This would be relevant for the DC chatbot and Documentation Website.

Rainy Jain: We are also planning to build an ingestion pipeline for document sanitization and knowledge base generation. Lets define boundaries wrt to parsing; which services owns and what would be contracts.

Nitish Sekar: The assumption here is that the ingestion pipeline would handle that, and the service registry would just store the initial references provided by the user.

i.e. The data stream created by the registry would be consumed by the ingestion pipeline.

Rainy Jain: So wiki scraping would be out of scope? Do we expect S3 locations of processed files here, I guess no

Nitish Sekar: Yes, wiki scraping is out of this doc's scope. I assume Dan's work would cover it, as a part of the ingestion pipeline.

And could you elaborate on "processed files"? The registry can store object identifiers for files uploaded via the Admin console (assuming we support that).

Rainy Jain: By processed I meant the wiki is scraped and stored in S3. But no connection with the Admin console data for those objects as they are scoped to different use cases.

Nitish Sekar: Perhaps it'd make sense to store those references in another store, as it isn't linked to the admin console. But we'd need more information vis-a-vis data ingestion before making that call.

### Comment Thread 4 {#comment-4}

> Render the Digital Central navigation CX

Deepika Balam: Did not quite understand how this would be related to the service registry, please explain.

Rainy Jain: How is this different from rendering homepage? I assume service registry provides some api like /get-all-ui-tools-and-services with UI tools and service names and associated metadata which should satisfy both requirements, UX would be different.

Nitish Sekar: This was one use case that was briefly touched upon by Hesham and Samarth during a discussion we had last week. That there might be some contextual components rendered on the nav based on information we might store in the registry. But this depends on the actual mocks and requirements.

### Comment Thread 5 {#comment-5}

> letting users review and edit information

Derrick Loke: Will this be access controlled? I.e. I can only edit information of the services/tools that I have permissions for?

Nitish Sekar: This was discussed partly during the review of https://quip.com/mcCpAzgnHmXf

We need more information on this, but Hesham's mental model was that anyone should be able to view the docs and edit them, with some mechanism for approving/validating the edits. But the "how" part of it is not clear yet.

### Comment Thread 6 {#comment-6}

> UI console or service

Sriram Thirunagari Parthasarathi: this is for the usecase where the UI console wouldn't be managed via DC but would be redirected ?

Nitish Sekar: Yes

Tianyu Qi: could you share an example of a service to be registered in DC

Rainy Jain: https://quip.com/TPP9EAsdUe6 some examples can be found here https://quip.com/INejAhUyinMT
👍 1

Sriram Thirunagari Parthasarathi: I think what she's clarifying is if a service apart from a UI console/tool could register within DC. I'm assuming its going to just UI entry points that will be registered ?

Rainy Jain: Oh yes so we have ui tools and services within DA, one example could be subscription service endpoints. For redirects from home page we may only have ui tools but services are also in scope for data capture, chatbot, documentation..

### Comment Thread 7 {#comment-7}

> provide comprehensive documentation about my service/console

Sriram Thirunagari Parthasarathi: In the form of quip/wiki or is it just clients writing a blurb about their service/console.

Nitish Sekar: Initially, the users would provide external links to documentation. But we will know more about the end goal once we have detailed reqs.
👍 1

For instance, one of the enhancements I've called out is letting users upload docs and images to S3, linked to the app.

### Comment Thread 8 {#comment-8}

> As a DA member onboarding a new federated application with Digital Central, I am able to register the application and gate it effectively in a self-service manner.

Prashant Brahme: Wouldn't 1a, 1b and 1c be applicable to this too?

Nitish Sekar: Yes. This is an addendum to 1abc, specific to DC tenant applications.

### Comment Thread 9 {#comment-9}

> approval

Prashant Brahme: whose approval?

Nitish Sekar: This wasn't clarified in the prelim reqs: https://quip.com/mcCpAzgnHmXf

This is one of the main open items w.r.t requirements.

### Comment Thread 10 {#comment-10}

> subject to approval.

Deepika Balam: Would the approval be required from the service owner?

Nitish Sekar: Not sure yet. Pending requirements.

### Comment Thread 11 {#comment-11}

> As a DA member

Tianyu Qi: Does this mean that admin console is by default open and only open to all DA members?

Nitish Sekar: Ideally yes. But that depends on the approval/validation mechanism we align on. If there is a guardrail like that, we can let any Midway authenticated user view and edit the content. Else, we might need some level of access control.

But the phrasing comes from Hesham's preliminary requirements.

### Comment Thread 12 {#comment-12}

> register services and UI

Sriram Thirunagari Parthasarathi: should be mainly UI consoles or tools right when you say services and UI

Nitish Sekar: That, and other DA services. Backend service info would be consumed for documentation and chatbot KD. UI related info would be used for rendering the home page as well as documentation and chatbot KB.

### Comment Thread 13 {#comment-13}

> different information for different application types

Deepika Balam: Please elaborate on this.

Nitish Sekar: We will be collecting some specific information related to each application type. For instance, we need to collect tenant application metadata, such as weblabs and bindles, for applications hosted on DC. External UI apps and backend services won't have that information.

### Comment Thread 14 {#comment-14}

> The service registry should have parity between Digital Central Beta and Prod, once submissions have been made in Prod.

Derrick Loke: Is this an assumption rather than a non-functional req because we aren't solving for it here?

Nitish Sekar: We are solving for it here: Section 3.4. 

It's an assumption because this wasn't explicitly called out by Hesham, but something I feel we need given his thoughts about users only interacting with DC Prod.

### Comment Thread 15 {#comment-15}

> The service registry should have parity between Digital Central Beta and Prod, once submissions have been made in Prod.

Derrick Loke: Is this an assumption rather than a non-functional req because we aren't solving for it here?

Nitish Sekar: We are solving for it here: Section 3.4. 

It's an assumption because this wasn't explicitly called out by Hesham, but something I feel we need given his thoughts about users only interacting with DC Prod.

### Comment Thread 16 {#comment-16}

> The service registry doesn’t require release management.

Prashant Brahme: What about versioning?

Rainy Jain: Looks like not a requirement from Heshams doc. Audits will be needed
👍 1

### Comment Thread 17 {#comment-17}

> The Admin Console won’t let users submit images and other assets to the service registry.

Kyle Short: Is that confirmed with Hesham? Last I looked I thought he was saying that they might be allowed to provide URLs (which linked to images) but I wasn't sure where he landed on that

Rainy Jain: Speaking from KB and chatbots we will need specialized models for image processing so only benefit we get is to collect info. Usually images are a part of wiki/docs.
👍 1

### Comment Thread 18 {#comment-18}

> The Admin Console won’t let users submit images and other assets to the service registry.

Kyle Short: Is that confirmed with Hesham? Last I looked I thought he was saying that they might be allowed to provide URLs (which linked to images) but I wasn't sure where he landed on that

Rainy Jain: Speaking from KB and chatbots we will need specialized models for image processing so only benefit we get is to collect info. Usually images are a part of wiki/docs.
👍 1

### Comment Thread 19 {#comment-19}

> table schema

Tahsin Kazi: Would we have multiple tables for different services?

Nitish Sekar: Nope. Single table.

### Comment Thread 20 {#comment-20}

> ConsoleType

Aditi Shukla: Should we have a separate schema for console info and let console type be part of that?

Nitish Sekar: Ideally, we shouldn't need multiple tables, given that we won't be dealing with a lot of records. A single schema should suffice.

### Comment Thread 21 {#comment-21}

> Map

Prashant Brahme: Benefits of a map over atomic elements?

### Comment Thread 22 {#comment-22}

> TenantApplicationMetadata

Sriram Thirunagari Parthasarathi: Will this also have Weblab or information to get this application from DC side ?

nvm its mentioned below

Nitish Sekar: Yes, this field would store information such as weblab, bindle etc

### Comment Thread 23 {#comment-23}

> ExternalDocumentation

Sriram Thirunagari Parthasarathi: nit: could be just Documentation as ExternalDocumentation I assume its a external application outside of DA but this holds DC_Tenant/External both

Tianyu Qi: just curious- will there ever be any docs/metadata related to the doc website being reflected in this schema?

### Comment Thread 24 {#comment-24}

> UseCases

Prashant Brahme: Could we have a hierarchy for use cases? Probably a question we should ask Product.

Rainy Jain: Could you share one example, just curious how they would look like.

Nitish Sekar: I'll add an example record in the appendix for this schema.

### Comment Thread 25 {#comment-25}

> isPrimary

Tianyu Qi: do we require only one use-case being marked primary?

Nitish Sekar: That's the assumption, unless we're dealing with monoliths :P

### Comment Thread 26 {#comment-26}

> 3.2.1. Querying Patterns

Prashant Brahme: I feel it would help if we have a one liner to tie the queries to how the information returned would be used

### Comment Thread 27 {#comment-27}

> approval

Tianyu Qi: do we need a separate method for approval?

Nitish Sekar: Open question. We don't know what the approval mechanism would look like right now. Pending clarification from Hesham.

Based on the latest mocks, we'd create Amazon approvals when submitting POST requests. We don't need a separate method for it. We can just have the submit API create the DDB record and create the approval request.

### Comment Thread 28 {#comment-28}

> Create New Lambda CLE Stack

Rainy Jain: More aligned only because I see this console as a tenant to DC and would want to stick to the (tenet in my mind) that only core variant features are developed in DC irrespective of team ownership. Also when I tie this back to approval flow the responsibility and size of websites increase. From aspects like logging and metrics as well I see it as a separate console and dont want to give an impression across DA that internal things can possibly be a part of DC. Open to discuss.
👍 1

Nitish Sekar: Ya let's discuss this further. I'm curious about others' thoughts on this.

Prashant Brahme: Can we add a component diagram to explain the integration points

Nitish Sekar: Didn't add one as I'm making assumptions regarding some of the integration points, but yes I'll add one once we have the requirements from Hesham.

### Comment Thread 29 {#comment-29}

> 3.4. Data Parity

Rainy Jain: This is the problem when we see it from the lens of reusing for AuthZ and would not arise for service registry and admin console I guess, please correct if I'm wrong here. If yes, we can think of having both beta and prod configs and solve sperately for integrated tenants as they are <10% of the services and tools we expect.
👍 1

Nitish Sekar: Sync'd with Hesham. Data parity would be P1.

### Comment Thread 30 {#comment-30}

> This would be an event-based data sync between Prod and Beta. We can process the stream and simply persist the data in Beta’s service registry. The sync would be near-real-time.

Tianyu Qi: I'm new to Kinesis. Wondering what would happen if deleting the synced data in beta? Does the streaming sends the incremental changes only or the whole record? Asking because today in LA, we create lots of testing records, and we clean them up frequently. Do we have to clean up testing records selectively in the future?

Nitish Sekar: Kinesis would simply stream the data DDB sends it, which would just be changed data. If we delete data in Beta that exists in Prod, we would encounter errors as the sync wouldn't automatically backfill missing data.

Prashant Brahme: But that's always a risk unless you have a data pipeline in place.

### Comment Thread 31 {#comment-31}

> This would be an event-based data sync between Prod and Beta. We can process the stream and simply persist the data in Beta’s service registry. The sync would be near-real-time.

Tianyu Qi: I'm new to Kinesis. Wondering what would happen if deleting the synced data in beta? Does the streaming sends the incremental changes only or the whole record? Asking because today in LA, we create lots of testing records, and we clean them up frequently. Do we have to clean up testing records selectively in the future?

Nitish Sekar: Kinesis would simply stream the data DDB sends it, which would just be changed data. If we delete data in Beta that exists in Prod, we would encounter errors as the sync wouldn't automatically backfill missing data.

Prashant Brahme: But that's always a risk unless you have a data pipeline in place.

### Comment Thread 32 {#comment-32}

> need to support uploads to S3

Rainy Jain: Might need from the start if wiki scraping takes too long and we face challenges.
👍 1

Prashant Brahme: What is our current plan for scraping? Are we building something from scratch or reuse existing resources, if any

Rainy Jain: Can discuss offline but trying to offload to Everest as they already have plans for doing that.

### Comment Thread 33 {#comment-33}

> DocHub

Kyle Short: Just playing devils advocate, what benefit do we get from leveraging DocHub other than the fact that it's already built? Do we see a scenario where we'd want to leverage the docuhub API to surface these documents? Or would be just be leveraging the S3 storage instance?

Nitish Sekar: I don't think it would be easy to leverage. 

1. The presigned URLs are LA specific, and we'd need to refactor this a lot to be generic enough to reuse here.

2. DocHub allows single uploads. Admin console might need multiple

Daniel Saw: The Data Ingestion Pipeline design will cover single and multi file S3 uploads via Admin portal

### Comment Thread 34 {#comment-34}

> What will be our mechanism for approval/validation of submissions and edit requests? In the schema, we’re currently assuming that we would flag records as approved or not. But I do not see a reason to store records that haven’t been approved/validated as we don’t intend on supporting versioning.

Kyle Short: We could also consider moving the approval process (if it's required) to the documentation website content generation process instead.
👍 1

In that scenario, approval would be to approve the content that would be displayed on the documentation website

Prashant Brahme: Would it make sense to have audits without versioning. Maybe I'm misunderstanding, let's discuss

### Comment Thread 35 {#comment-35}

> What will be our mechanism for approval/validation of submissions and edit requests? In the schema, we’re currently assuming that we would flag records as approved or not. But I do not see a reason to store records that haven’t been approved/validated as we don’t intend on supporting versioning.

Kyle Short: We could also consider moving the approval process (if it's required) to the documentation website content generation process instead.
👍 1

In that scenario, approval would be to approve the content that would be displayed on the documentation website

Prashant Brahme: Would it make sense to have audits without versioning. Maybe I'm misunderstanding, let's discuss

### Comment Thread 36 {#comment-36}

> Will the admin console be completely absent in Digital Central Beta? Are we aligned with the current proposal for data replication across Prod and Beta?

Kyle Short: This is tough, because technically we should be able to test the admin console functionality in beta, instead of prod. I don't know how to reconcile that though with replicating data from prod.

Nitish Sekar: We could have the console gated to just ClientX developers. But we don't really want this available to away team folks, just to avoid proliferation of test data. And we can have some mechanism to reconcile that with the replicated data. i.e. some test view vs replicated view with prod data. Open to thoughts.

But this is one of the major assumptions I'm making

Rainy Jain: Can we have bindle locks for beta which authorize only ClientX?

Nitish Sekar: Bindle locks wouldn't work just for Beta. We would need access control using Bindles, along the lines of Aditi's proposal.

### Comment Thread 37 {#comment-37}

> Will the admin console be completely absent in Digital Central Beta? Are we aligned with the current proposal for data replication across Prod and Beta?

Kyle Short: This is tough, because technically we should be able to test the admin console functionality in beta, instead of prod. I don't know how to reconcile that though with replicating data from prod.

Nitish Sekar: We could have the console gated to just ClientX developers. But we don't really want this available to away team folks, just to avoid proliferation of test data. And we can have some mechanism to reconcile that with the replicated data. i.e. some test view vs replicated view with prod data. Open to thoughts.

But this is one of the major assumptions I'm making

Rainy Jain: Can we have bindle locks for beta which authorize only ClientX?

Nitish Sekar: Bindle locks wouldn't work just for Beta. We would need access control using Bindles, along the lines of Aditi's proposal.


### Other Comments

> Thread 1

Nitish Sekar: We might not need this flag, depending on our solution for approvals/validation. But I'm keeping it for the time being, for the sake of discussion.

We discussed not having versioning while reviewing the prelim admin console requirements, which makes me think that we might not go down the Amazon Approvals route, and simply have some sort of validation. In such as case, we could just remove this flag.

Sriram Thirunagari Parthasarathi: If we are programmatically creating approvals for service registry, do we need something for ApprovalDetails etc i.e amazonApprovalId

Tianyu Qi: I think we could also store the alias who last approved the latest version.

Nitish Sekar: Alias info would be stored in AuditInfo. And since we don't yet have requirements vis-a-vis approvals, I didn't add a field for it. Audit info could cover it, but let's wait for the final reqs from Hesham.
👍 1

Replacing the IsAproved flag with Approval Status. Refer to mocks: https://www.figma.com/design/N9Jqfl0vcks2DRfxzvLVXe/DC-Platform?node-id=109-14786&t=F6u0HE5HhDrkEduZ-4

---

> Thread 2

Rainy Jain: Considering the record size to be small (~100) do we need in depth comparisons with config based options?

---

> Thread 3

Prashant Brahme: Enum?

Nitish Sekar: Yes, fixed it.

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | XVUaA1gibdMq |
| Quip doc | 8inRAaI20WiA |
| Quip doc | mcCpAzgnHmXf |
| Quip doc | GUzbAzfruj42 |
| Quip doc | 4YEPAbRF4tJS |
| Quip doc | ITqRAJGCApcb |
| Quip doc | 8OPuA5vmQjkR |
| Package | DigitalCentralService |
| Package | LaunchAccelerationWorkflowCDK |
| Wiki page | Digital/Alexa/AOT/TPS/Tools/ALEXA-HEAT/Cross-AccountDynamoDBTableReplicationUsingAWSGlue |
| Wiki page | INTech/AmazonConfigStore/ |
| Wiki page | G2S2 |
| Wiki page | INTech/AmazonConfigStore/BasicConcepts/ |
| SIM | V1661717115 |
| SIM | V1661737661 |
| SIM | V1661737904 |
| SIM | P198702172 |
| SIM | P198703142 |
| SIM | P198703219 |
| SIM | P198703425 |
| SIM | P198701161 |
| Figma file | N9Jqfl0vcks2DRfxzvLVXe |
