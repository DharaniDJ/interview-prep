# [💬](#comment-1)Document Hub HLD Design

| Field | Value |
|---|---|
| Type | Quip document |
| ID | bmYlAMmHdauR |
| Project | RAGAS gate (linked) |
| Words | 6732 |
| Depth | 2 |
| Found from | linked from 1tafAnci9zzV |

## Outline

- 1. Purpose
- [💬](#comment-3)2. Glossary
- [💬](#comment-4)​
- 3. Background
- 4. Problem statement
- 5. Scope
- [💬](#comment-6)6. Functional Requirements
- [💬](#comment-7)7. Non-Functional Requirements
- 8. Use cases
- 9. Proposed Solution Architecture
- 10. APIs
  - Sequence diagram
- 11. Alternatives
  - Option 1: Dochub service
  - Option 2 : Dochub service + Hamlet
  - Option 3 : Dochub service + Alexandria
- 12. Alternatives Analysis
- 13. Decision
- [💬](#comment-9)12. Engineering milestones (Option 2)
- 13. Open questions:
- 14. Appendix
  - Appendix C: Tax decision tree diagram
  - Appendix D: TRD upload flow
  - Appendix F: HDDS code examples
  - Appendix F: BRASS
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
  - Other Comments

## Content

​
## 1. Purpose
[💬](#comment-2)The purpose of this document is to outline the functional requirements and architectural solutions for a central management system aimed at enhancing document access, version control, and compliance assessment for product lines launching through the LA Console.
## [💬](#comment-3)2. Glossary
**BST**: Business support teams, these teams support launch onbording (Tax, Legal, Accounting)
**TRD**: Tax requirements document
**ARD**: Accounting requirements document
**LA:** Launch Acceleration is the platform we are building with DA team to accelerate the launch of digital products
**HDSS**: Hamlet Document Storage Service is a document storage service provided by Hamlet team business agnostic.
## [💬](#comment-4)​
## 3. Background
Multiple compliance and requirement documents (BRD, TRD, ARD) are used during a lunch of a digital subscription, these documents are an important part of the overall process, in fact, most of them are prerequisites to start the onboarding process. The process of tracking new versions of these documents is manual, often leading to delays in the approval process and outdated documents. The business support PMs and product line PMs had to rely on informal tracking mechanisms to identify the latest approved versions of documents, which was prone to errors and inconsistencies. The absence of an automated system for tracking document versions and maintaining a complete history of changes and approvals has made it difficult for the PMs to effectively manage the launch process and ensure compliance.
​
## 4. Problem statement
The inability track the upload details for new document versions has further hindered the transparency and accountability of the document management process. Additionally, the business support PMs have faced challenges in managing the dependencies between launch documents, such as the versions of BRD/TRDs used to issue/approve the latest ARD version. This information has been crucial for the product line PMs to maintain the integrity of the launch process and make informed decisions.
​
As we move forward with automatically generating documents, we need to make sure we are owning the storage and keeping track of versions, ensuring all business support teams have access to the latest version. Also, there is no control on the validation of the launch documents, which can lead to BSTs making changes in the documents impacting the onboarding time. BSTs need a centralized platform have access to manage the launch documents, including BRD, TRD and ARD, for various launches. They need the ability to have versioning of the documents and track the latest versions. Also, it should keep a complete history of the documents and track the upload date, the person who uploaded it and the latest approval status.
​
## 5. Scope
[💬](#comment-5)The scope of this document covers only the 8 requirements associated to the Document hub featured described in the BRD [Quip doc ZahbA07dCKBT: Launch Acceleration Business Processes BRD]** Req #40 to #47**
​
|ID|EPIC|Priority|LEADING PERSONA|USER STORY|ADDITIONAL DETAILS|
|---|---|---|---|---|---|
|40|Document Hub|P0|Business Support|As a business support PM, I want to be able to access launch documents for any launch on DC/LA Console|​|
|41|Document Hub|P0|Business Support|As a business support PM, I want to be able to upload a new version for a compliance requirement document (TRD/ARD) so that it can kick start approval process and keep the compliance documents up to date|​|
|42|Document Hub|P0|Business Support|As a business support PM and client PM, I want LA console to automatically track version numbers of documents so that I can easily identify and access the latest version. Only the last version should be visible on the console|​|
|43|Document Hub|P0|Business Support|As a business support PM, I want the console to automatically trigger an approval request for the document and notify relevant stakeholders when a new version of a document is uploaded so that they can review and approve it. Once document is approved, this should automatically trigger the next action in the worflow.|Document upload will be mandatory for TRD. ARD will be auto generated by Regen and added to the document hub.|
|44|Document Hub|P0|Business Support|As a business support PM, I want the console to maintain a history of all document versions and their approval status so that I can track changes and approvals over time.|approval status is based on the approval request (Amazon Approvals)|
|45|Document Hub|P0|Business Support|As a business support PM, I want to add comments to any new doc version Im uploading to provide reason for uploading a new document, and the console should automatically track the upload date and alias of the person uploaded the document so that its easily to track who/when/why this doc was uploaded|ARD/JEM documents that are auto generated from Regen, should have a comment (Auto generated) and alias should be empty.|
|46|Document Hub|P0|Business Support|As a business support PM, I should specify if the uploaded doc is a paved road template or not so this would be tracked to provide metrics on the template.|​|
|47|Document Hub|P1|Product Line PM|As a Product line PM, I should be able to know dependencies between my launch documents, for example I should easily know what versions of BRD/TRDs are used to issue/approve the latest ARD version.|​|

## [💬](#comment-6)6. Functional Requirements
|**S No.**|BRD req|Component|Functional requirement|**Priority**|Needs Mocks|Mocks provided|Open questions or comments|
|---|---|---|---|---|---|---|---|
|1|BRD#40|UI|LA console should have a section called **Launch documents** in the Requirements Automation page to show all documents uploaded for a launch|0|Y|Y (Appendix A)|​|
|2|BRD#42|UI|LA console should show only the latest version of the documents to the product line teams|0|Y|Y (Appendix A)|​|
|3|PENDING|UI|LA console should show all document versions to BSTs|0|Y|Y (Appendix A.B)|​|
|4|BRD#40|UI|LA console should have a dedicated page where BSTs can upload launch documents|0|Y|Y (Appendix B)|​|
|5|PENDING|UI|LA console should show an "manage documents" button in the Requirements Automation page only visible to BST so they can go to the upload form page|0|Y|N|​|
|6|PENDING|UI|LA console should allow BST upload documents of type Microsoft Word, PDF or Markdown (Supported by quip export)|0|N|Y (Appendix A)|​|
|7|BRD#47|UI|LA console should allow to select the document type from a preloaded list (ARD/JEM, TRD)|0|Y|N|​|
|8|BRD#40|UI|LA console should show a button or link to download the uploaded files|0|Y|Y (Appendix A, B)|​|
|9|BRD#42|UI|Product line teams should only be able to view and download documents|0|N|N|​|
|10|BRD#45|UI|LA console should show a text box section to allow user add comments when uploading new versions of the documents|0|Y|Y (Appendix B)|​|
|11|BRD#46|UI|LA console should render a checkbox to allow user select if the document is paved road or not|0|Y|Y (Appendix B)|​|
|12|BRD#40|UI|LA console should allow BSTs upload new versions of the files at any point of the onboarding|0|Y|N|​|
|13|BRD#42|Orchestrator UI task|LA console should bump the document version and update audit trail when a new document is uploaded|0|N|N|​|
|14|BRD#44|Orchestrator UI task|Launch Orchestrator should save a version of each one of the documents to track changes over time|0|N|N|​|
|15|BRD#43|Orchestrator Approval task|Launch Orchestra†or should create and send a new approval request when a new version of a document is uploaded only if the document type requires approvals|1|N|N|​|
|16|BRD#43|Orchestrator UI task|Launch Orchestrator should save in a table the relation between a document version and the approval task to keep track of the approval status|1|N|N|​|
|17|PENDING|Orchestrator UI task|Launch Orchestrator should allow BSTs configure which document types require approval|1|N|N|​|
|18|PENDING|Orchestrator UI task|Launch Orchestrator should have an approval template linked to each document type so BST can configure the required approvers|1|N|N|​|
|19|BRD#43|Orchestrator UI task|Launch Orchestrator should be able to map document upload actions as a task type of the Launch Orchestrator|1|N|N|​|
|20|PENDING|Orchestrator Approval task|Launch Orchestrator must cancel open approval requests and create a new one when a new version is uploaded.|1|N|N|​|
|21|PENDING|Orchestrator Edits feature|Launch Orchestrator should retrigger all dependent task when a new document version is uploaded (edit feature)|1|N|N|​|
|22|BRD#47|Orchestrator Edits feature|Launch orchestrator should allow to register dependencies between tasks (i.g ARD is dependent on TRD)|1|N|N|​|
|23|BRD#47|UI|When uploading a new document, the Launch Orchestrator should display a list of dependent documents and their last approved versions.|1|Y|N|​|
|24|PENDING|DocHub integration|Regen should be able to upload auto generated ARD/JEM in document hub|1|N|N|* Is this dependency between files something we should allow BSTs configure? or this something we own?|
|25|BRD#43|Orchestrator Approval task|Launch orchestrator should send an approval request for the uploaded ARD by regen|1|N|N|​|
|26|PENDING|Orchestrator Approval task|Launch orchestrator should have a link to the document version that is being requested to be approved|1|N|N|Explore the option to include the document as an attachement if possible (TRD or ARD, BRD will be a link to the review page)|
|27|PENDING|Orchestrator Approval task|Launch orchestrator should include a link to the upload document form inside the approval request descriptions in case the approver wanted to upload a new version|1|N|N|​|

## [💬](#comment-7)7. Non-Functional Requirements
​
|**S No.**|Component|Functional requirement|**Priority**|Needs Mocks|Mocks provided|Open questions or comments|
|---|---|---|---|---|---|---|
|NF1|UI|LA Console must implement a robust authentication mechanism that provides team-based or user-based access control|0|N|N|​|
|NF2|UI|LA console must implement a permissions mechanism to offer different experiences to BSTs and Product Line teams.|0|N|N|​|
|NF3|UI/Backend|LA console and Dochub service should be red app compliance|0|N|N|​|

​
##  8. Use cases 
* Tax team should be able to upload TRD documents after tax compliance approvals (Appendix D [Quip doc bmYlAMmHdauR: Document Hub HDL Design])
* Regen should be able to update automatically the generated ARD to dochub (Appendix E [Quip doc bmYlAMmHdauR: Document Hub HLD Design])
* Accounting team should be able to update new versions of the ARD to dochub (Appendix E [Quip doc bmYlAMmHdauR: Document Hub HLD Design])
* Product lines should be able to see the lastest approved (if required) version of all launch documents
* BSTs and PLs should be able to download any launch file
## 9. Proposed Solution Architecture
​
For document storage we propose implementing our own service to orchestrate upload and download files from LA console, which we will call DocumentHub service, the underlying logic and storage mechanism of DocHub service could be implemented in different ways as we show on the next sections, as part of the facade of this service to interact with LA console we will need to implement the following operations:
* Get documents with all versions by launch id
* Get latest version of all documents by launch id
* Get URL target to upload a document
* Save document details (invoked when a files is uploaded successfully)
​
We also need to include the upload document action as part of the launch workflow task tracker, we can accomplish this reusing the UI task from Launch Orchestrator, once a BST uploads a new document version we can invoke Launch Orchestrator task manager to notify that an UI task was complete (or edited in case of new versions are uploaded), Launch orchestrator can register this action in the task execution details and (re)trigger any downstream tasks in the workflow.
​
Approval task handler will be extended to have a new behavior for `DOCUMENT\_APPROVAL` subtype task, similar to the approach for compliance [Quip doc tzS6A2FardeZ: Standalone Approvals task for Launch Orchestrator LLD], we will have a `DocumentAdapter` in the approval task to create approvals for the documents using approval engine. The adapter will save the approvals reusing `ApprovalRecord` structure and allow us query the approvals for all documents with a single query. Once the approval task is executed, it will read the client inputs storage to obtain the saved document type and id, verify if this is configured to get approvals and create the approvals.
​
​
**Upload document**
[image: no caption]* User access the upload document form and uploads a new document
* LA console invokes DocHub service to get the presigned URL
* DocHub creates the presignedUrl S3 and send it back to LA console
* LA console uploads the file using the presigned URL
* If the file is uploaded successfully, LA console invokes DocHub service again to save the document ID and audit trail (version, actor, upload date)
 * If the document type already exists for this onboarding then register a new version for the document in Documents DDB
* DocumentId is saved in Documents DDB
* DocumentId is saved in clients input DDB in case Approval Task need it later
* When file upload is complete, LA console invokes Launch Orchestrator task manager to notify UI task was complete (or edited in case of new versions)
* LA console executes the UI task handler and sends SUCCESS message to orchestrator to log task details execution
* If the UI task for the uploaded document type has an approval task registered in the workflow, Launch Orchestrator invokes the approval task handler passing `DOCUMENT\_TASK` as subtype task
* Approval task reads documentId from clients input
* Approval task creates the approval request using document Id as part of the primary key in Approvals Task DB
​
​
#### View and download documents
[image: no caption]* PL or BST access the launch summary page where launch documents section is rendered
* LA console hits DocHub service to get the documents for the launch
* DocHub queries Documents DDB
* DocHub queries approvals DDB (one query using taskId as sort key to get all approvals)
* DocHub returns the list of documents with the latest approval status
 * If requester is a PL only the latest versions
 * If requester is a BST all the versions
[image: no caption]​
* User clicks download link in LA console
* LA console invokes DocumentHub service to get the presigned URL for the requested document
* Client downloads the file from LA console
​
## 10. APIs 
#### Get documents with all versions 
This API receives as parameter an onboardingId and onboarding version, and returns a list of all document versions uploaded to this `onboardingId+onboardingVersion` key
​
`GET <api>/document/<onboardingId>/<onboardingVersion>`

```
  
interface Request {  
    onboardingId: string;  
    onboardingVersion: string;  
    requester: string;  
}  
  
interface Response {  
    documents: List<Document>;  
}  
  
interface Document {  
    id: string;  
    version: string;  
    type: FileType;  
    status: ApprovalStatus;  
}  
  
enum ApprovalStatus {  
    APPROVED,  
    REJECTED,  
    PENDING  
}  
  
enum FileType {  
    BRD,  
    TRD,  
    ARD  
}
```
​
​
#### Get URL target to upload documents
`GET <api>/upload-url`
​
API to obtain the target URL to upload a file, this API is not applicable to option 3 of the solutions below, as Alexandria uses multi-part forms with signed document.

```
interface Request {  
    onboardingId: string;  
    onboardingVersion: string;  
}  
  
interface Response {  
    url: string;  
    documentId: string;  
}
```
​
#### Save documents details
Once the document is uploaded successfully to the target URL or the upload mechanism, LA console invokes save document API to record the audit trail data of the upload, also registers a new version of the document if it’s not the first document uploaded for that document type (BRD, ARD, TRC, etc).
​
`POST <api>/document/<id>`
​
Payload:

```
interface Request {  
    onboardingId: string;  
    onboardingVersion: string;  
    documents: List<string>; // list of documents ids saved pushed to the presigned url  
    requester: string; // amazon alias  
}  
  
interface Response {  
    url: string;  
}
```
#### Get latest version of all documents
As for Product lines we want to show only the latest approved documents, we can reuse the same API for getting all documents versions [Quip doc bmYlAMmHdauR: Document Hub HLD Design] mentioned above but extended to consume any type of filter, for the use case of Product lines we want to return only the latest approved version. Authentication feature will be implemented by DA team, which will let us get the requester id from the console and pass it back to the console when invoking GET /documents API.
​
​
`GET <api>/document/<onboardingId>/<onboardingVersion>?latest=true&approved=true`
​
​

```
interface Request {  
    onboardingId: string;  
    onboardingVersion: string;  
    requester: string;  
    approved: boolean;  
    latest: boolean;  
}  
  
interface Response {  
    documents: List<Document>;  
}
```
​
​
### Sequence diagram
​
[image: no caption]​
source [internal link removed: plantuml.corp]
​
​
​
​
## 11. Alternatives
The underling implementation of DocHub service could take multiple forms, below you can find three options.
### **Option 1: Dochub service**
This option consist on implementing the end to end service using AWS SDK library to upload, download and maintain files stored in S3 buckets. DocHub service will provide presigned S3 URLs to LA console so users can upload and download files without sharing AWS credentials. DocHub will also register the document Id in a Documents DDB with the audit trail information.
​
​
Pros
* No need to onboard in third-party solutions
Cons
* We need to implement basic S3 operation to generate presigned URL
* We need to guarantee files security and encryption ([💬](#comment-8)Be compliant with Amazon **red** data classification policies)
 * We may need to register our application in [internal link removed: asr.security]
#### Upload document with approval request
[image: no caption][image: no caption]* PL or BST access the launch summary page where launch documents section is rendered
* LA console hits DocHub service to get the documents for the launch
* DocHub queries Documents DDB
* DocHub queries approvals DDB (one query using taskId as sort key to get all approvals)
* DocHub returns the list of documents with the latest approval status
 * If requester is a PL only the latest versions
 * If requester is a BST all the versions
[image: no caption]​
* User clicks download link in LA console
* LA console invokes DocumentHub service to get the presigned URL for the requested document
* Client downloads the file from LA console
​
### Option 2 : Dochub service + Hamlet 
Hamlet Document Storage Services was designed to supply the need from Hamlet team to storage documents for multiple projects. Rather than implementing separate storage solutions for each feature, Hamlet team built a business-agnostic document storage service that can be utilized by other Hamlet services or external clients. Some of the features offered are:
* Meets current and future document storage needs of Hamlet services.
* Doesn't have client specific features/logic.
* Requires all clients to follow the same workflow for uploading/downloading documents.
* Provides search capability.
* Provides intuitive and user-friendly APIs.
More information on [wiki: Hamlet / Bender / Projects / DocumentStorageServiceDesign]
​
HDSS provides a set of APIs to generate S3 presigned URLs to upload and download documents to S3 buckets, LA console will get the signed URL through our DocumentHub service which will be a proxy to invoke HDSS API and get the presigned URL. We will need to save documentId returned by HDSS in our documents DDB to obtain the presignedURLs directly for downloads.
​
HDSS is designed to allow clients create their own S3 buckets for data separation, data governance and cost management, once the infrastructure is ready we can start onboarding [Quip doc AkTCAl0V3Sgh: Onboarding tenant account in HDSS] which is mainly add AWS permissions to HDSS to generate presigned URLs on out S3 buckets.
​
​
​
Pros
* HDDS is certified red app [wiki: Hamlet / Bender / Projects / DocumentStorageServiceDesign] which allow us to upload data which high confidential level of privacy
* HDDS already has java client implemented on top of S3 to create presigned urls and search documents
Cons
* Versioning is not managed natively, we need to keep document versioning in Documents DDB
​
#### Upload document
[image: no caption]This solutions follows the same sequence of steps than option 1, the only difference here is that the presigned url (3) is created by HDSS accessing our S3 bucket and returning a documentId with a presigned url, then DocumentHub service saves this data in Documents DDB and Clients input DDB and continues with the same flow that option 1.
​
#### View and download documents
View documents stays the same than option 1 because no external system is involved in this operation, for download operation DocumentHub service will ask HDDS to generate the presigned url for us and return it to LA console.
​
​
​
### Option 3 : Dochub service + Alexandria 
Alexandria [wiki: AlexandriaV2] is a storage document service built inside Amazon for internal and external use, it has been used for a long time and has a large list of clients using it. We can also use it to store documents, similar to Hamlet, the big difference is that upload is done through a multi-part form that points to Alexandria endpoints, to download documents, Document hub service will need to invoke an API from alexandria to get a token then build the download url and return it to the console.
​
[image: no caption]​
​
[image: no caption]​
​
TODO: Add Alexandria arquitecture
​
Pros
* Offers upload and download features for applications outside of Amazon network (external customers)
* Offers download multiple files in one request with Zip files.
* Document stitching, group multiple files in one PDF document
* Notifications when a customer uploads or downloads a file
​
Cons
* No metadata based search
* Onboarding time 2-3 weeks, 2-months for prod testing.
* Onboarding and integration is complex due to the increased security mechanisms for external customers (outside of amazon network)
* Upload is highly tight with html form upload
​
​
##  12. Alternatives Analysis 
​
|​|​|​|​|
|---|---|---|---|
|​|Alexandria|Hamlet|S3|
|Authentication|AAA / CloudAuth|IAM roles|IAM roles|
|Approved to store high confidential data|Yes|Yes|Yes (ref [internal link removed: skb.highcastle])|
|Multiple file search|Yes|Yes|No|
|Encryption at rest|Yes|Yes|Yes|
|Encryption at transit|Yes|Yes|Yes|
|Onboarding time|2 months|2 days|none|
|Ease of implementation|Use service documentation and existing onboarded clients code|Use service documentation and existing onboarded clients code|Globally used with tons of samples and documentation|
|OE load|None, the load is handled by Alexandria team|We own OE for S3 buckets|We own SAS risks for s3 buckets|
|Versioning|Supported|No, store all versions of the document in same key/value but does not track current version|Yes, versioned [AWS docs: Versioning] bucket|
|Expiricy|Customizable, no limit and depends on the client configuration|We should use S3 lyfecycle [AWS docs: intro-lifecycle-rules] and storage classes [internal link removed: aws] to handle retention policies and reduce costs|We should use S3 lyfecycle [AWS docs: intro-lifecycle-rules] and storage classes [internal link removed: aws] to handle retention policies and reduce costs|
|Upload|multi-part html form directly to Alexandria endpoint|Presigned Url|Presigned Url|
|​|​|​|​|

​
​
## 13. Decision
Our recommendation is to go with option 2 and reuse the existing work implemented by Hamlet team, we can focus the effort on the specific business logic for launch orchestrator like create approvals for document uploads and also notify launch orchestrator when the UI task is triggered and take advantage of the fast onboarding from Hamlet service. This is a** two-way **door solution, all the interactions between high level components will be implemented on top the interfaces, allowing us to switch to a different storage solution (Alexandria or our own S3 logic) with minimum effort required.
​
## [💬](#comment-9)12. Engineering milestones (Option 2)
​
|​|​|Description|Dependency|Task estimate weeks|Priority|
|---|---|---|---|---|---|
|1|LA console|Upload form UI components|​|0.5|0|
|2|LA console|Launch Documents components UI components|​|1|0|
|3|DocHub service|DocumentHub service infrastructure|​|0|0|
|4|DocHub service|Onboard to HDSS|​|0.5|0|
|5|DocHub service|DocumentHub service GetPresignedUrl implementation|​|1|0|
|6|DocHub service|DocumentHub service SaveDocument implementation|​|1|0|
|7|DocHub service|DocumentHub service GetDocuments implementation|​|1|0|
|8|Approval Engine|Approval task handler DOCUMENT_SUBTASK implementation|​|1|1|
|9|LA console|Upload form integration with DocumentHub service to upload file|​|1|0|
|10|LA console|Launch Documents section integration with DocumentHub service to get documents|​|0.5|0|
|11|LA console|Upload form integration with LA console to complete/retrigger UI task|​|0.5|1|
|12|DocHub service|Documents DB and Clients input DAO implementation|​|2|0|
|13|LA console / DocHub service|Implement bindle lock or permission access to GetDocuments API|​|0|1|
|15|​|Integration tests|​|1|​|
|16|​|buffer|​|1|​|
|17|​|Launch readiness (Monitoring, Alerts, SOPs)|​|1|​|
|18|​|QA|​|1|​|
|19|​|Demo|​|0|​|
|20|​|Post launch clean up|​|0.5|​|
|21|​|​|​|​|​|
|22|​|Total (Option 2)|​|14.5|​|
|​|​|​|​|​|​|
|​|​|​|​|​|​|

​
## 13. Open questions:
​
​
## 14. Appendix
​
Appendix A - Launch Documents section
[image: no caption]### Appendix B - Tax Requirement Docs
[image: no caption]​
​
​
### Appendix C: Tax decision tree diagram
This diagram shows the decision tree for the tax onboarding process and provides details of when the user should upload the TRD to dochub.
​
[image: no caption]Double click to zoom (open in preview app for better experience)
​
​
### Appendix D: TRD upload flow
​
[image: no caption]### Appendix E: ARD upload flow
[image: no caption]​
### Appendix F: HDDS code examples
​
HDSS has already a java client we can consume right away, some examples:
​
​
Java:
* HdssFacade consuming Java client API [package HamletResellerPortalServiceLambda, file src/com/amazon/hamletresellerportalservice/facade/HdssFacade.java]
* Download sample in Java [package HamletResellerPortalServiceLambda, file src/com/amazon/hamletresellerportalservice/util/S3Downloader.java]
Typescript
* Get presigned URL and upload [package HamletResellerPortalReactWebsite, file src/pages/UploadReturnOrderPage.tsx L58-L62]
* Download file [package HamletResellerPortalReactWebsite, file src/pages/UploadReturnOrderPage.tsx L115-L122]
​
### Appendix F: BRASS
​
BRASS [wiki: BRASS] is a highly available and scalable Tier-1 authorization service that provides authorization APIs for resources that are managed in Bindles. SWAYAM application used this tool as a feature flag tool, we can explore the options to use BRASS as an authorization mechanism to allow LA console user see some components of the application based on their amazon alias and bindles.
​
​
​
---
4/29
​
list down all the use-cases
* ARD/JEM (ReGen programmatic upload and FBI manual upload)
* TRD
* Test Plan (?)
and figure out how a manual process could work
​
​
​


## Comments

### Comment Thread 1 {#comment-1}

> Document Hub HLD Design

Juan Barajas: Can we add numbers to the sections? This will help ease out document navigation.

Can we specify if this a high level or low level design?

Felipe Diaz: Sue, this is an HLD

Umm but it seems the scope is not that big, f I add underlying details this could be just an LLD, will check it with Shrikant

### Comment Thread 2 {#comment-2}

> The purpose of this document is to outline the functional requirements and architectural solutions for a central management system aimed at enhancing document access, version control, and compliance assessment for product lines launching through the LA Console.

Juan Barajas: https://quip.com/UMJ9EAht9O1, can we include a purpose for this document? It will help readers that are not familiar with this document.

Felipe Diaz: Like explaining what is the content we are showing in this doc? or like the purpose of the project?

Juan Barajas: The purpose of this doc.

Felipe Diaz: Oh I see

### Comment Thread 3 {#comment-3}

> 2. Glossary

Juan Barajas: It's not that many acronyms, I believe we could eliminate this section by just spelling out the acronym the first time. What do you think?

Felipe Diaz: We normally include this section in all documents, acronyms can be confusing sometimes, specially when they are similar so I think is fine it to leave it for now
👍 1

### Comment Thread 4 {#comment-4}

> ​

Juan Barajas: This is great. To me this sounds like the problem statement.

I recommend repurposing this section as the Problem Statement, and bring over any other details related to the Problem Statement from the next section. Then we can use section 5 to describe the high level design / vision.

Felipe Diaz: Alright, I can do that

### Comment Thread 5 {#comment-5}

> The scope of this document covers only  the 8 requirements associated to the Document hub featured described  in the BRD Req #40 to #47

Juan Barajas: Can we list the BRD requirements on this document as well? Ideally it would be great for them to come up first with a column "Implemented By" showing the Functional Requirement numbers.

Felipe Diaz: I can do that but in the past we discussed that is better to keep references instead of copy pasting the requirements between multiple documents. 

But in this case is a small set so is fine, I can copy them one Hesham there are no more updates in the BRD reqs

Juan Barajas: I see your point. Yet, once we sign off on this there should be no REQ changes or new REQs without notifying the owner of HL Design, as they would need to be re-evaluated again.

### Comment Thread 6 {#comment-6}

> 6. Functional Requirements

Felipe Diaz: Good point, I added a couple of that in the non-funcional requirements section, I need to gather more data to have the clarity on the access pattern. I will add this as an action item

Prashant Brahme: To add to this, clients should only be allowed to download and not upload I'm guessing?

Hesham Darwish: correct - clients can only download

### Comment Thread 7 {#comment-7}

> 7. Non-Functional Requirements

Juan Barajas: Can we also define scalability and performance requirements? Considering we will be storing documents, what are our SLAs and how will we handle overload or loss of data/files?

Felipe Diaz: Sure I can some information around scalability and SLAs

### Comment Thread 8 {#comment-8}

> Be compliant with Amazon red data classification policies

Juan Barajas: If this is a requirement, it should be included on the non functional table.

Felipe Diaz: Adding

### Comment Thread 9 {#comment-9}

> 12. Engineering milestones (Option 2)

Hesham Darwish: Do we have a task to track the following? 

1. Client facing doc summary that only is showing latest version docs

2. retrieving approval status for the doc and displaying it in UI

Felipe Diaz: For number 1 the tasks that enable this are (1, 7, 10 and 13)

For number 2 the tasks that enable this are (7, 8)

### Comment Thread 10 {#comment-10}

> 

Felipe Diaz: This is the launch documents section we care


### Other Comments

> Thread 1

Prashant Brahme: Also, audit trail i.e who uploaded and when etc.
👍 1

Shrikant Nigam: when the version is updated, do other related docs become inactive? so if a new TRD is uploaded, what happens to an already approved ARD?

Felipe Diaz: Good point, let's discuss

Juan Barajas: Would this be the dependencies that we are referring to on the other requirements?

Felipe Diaz: Yes, this is referring to the dependencies between documents

---

> Thread 2

Hesham Darwish: Accounting team wanted it to be tightly coupled to ensure that any version is reviewed and approved with atleast 2 people

That said, I think it should be optional because im not sure tax need the same

Prashant Brahme: Agreed, this can be optional though right? In the future we might have upload use cases for artifacts that do not require approvals

https://quip.com/UMJ9EAht9O1 Let's also consider how the orchestrator already in execution acts on such uploads and new approvals. The impact is quite similar to editing any UI input.

Felipe Diaz: Good point, will add more functional requirements around this

---

> Thread 3

Hesham Darwish: will add - the opposite is an example, to create an ARD you need TRD

Prashant Brahme: +1. A use case here would help understand the requirement

Felipe Diaz: Will add an example here AI

Phyllis Jin: Is that true? I thought we discussed that only BRD and SOR approval is required for ARD creation..

Felipe Diaz: I don't have all the details, https://quip.com/fGZ9EAMFFkX can you help me with Phyllis question here

Juan Barajas: Also, wondering how the scope of this requirement will be, will it be a doc to doc dependency linking, or doc.section to doc.section dependency? Would be good idea to clarify the scope.

Hesham Darwish: https://quip.com/FbA9EAkbXGp is correct, the Approval of the ARD is dependent on the TRD not the creation

we should update this - to be dependency on other tasks vs dependency on the other doc
👍 1

---

> Thread 4

Shrikant Nigam: could we please include the mocks here, at least which are already provided?

Felipe Diaz: Yeah, I will add the screenshots to the appendix and link them here

---

> Thread 5

Shrikant Nigam: how would ARD upload be handled since thats not manual upload?

Felipe Diaz: I understand ARD is autogenerated and someone then have to upload it manually https://quip.com/fGZ9EAMFFkX can you confirm if that's correct?

Hesham Darwish: No it will be auto generated and auto uploaded to the document hub. Any revisions to the ARD will be uploaded manually by Accounting team
👍 1

---

> Thread 6

Shrikant Nigam: lets add BRD to the list as well

Felipe Diaz: Sure

Prashant Brahme: Had a sync with Thomas from FBI today and we might need something similar for Accounting/Payment Test Plan too

Felipe Diaz: We should design it then extensible to multiple file types
👍 1

---

> Thread 7

Shrikant Nigam: what about versioned documents?

Felipe Diaz: do you mean the ones that are not the latest version? based on the reqs we should only show the latest

---

> Thread 8

Juan Barajas: Let's please include a number for each row to identify specific reqs

Felipe Diaz: Added

---

> Thread 9

Shrikant Nigam: can we use a template for each document type rather than just having a list of approvers?

Felipe Diaz: Good suggestion, we can do that too

---

> Thread 10

Shrikant Nigam: please also illustrate how this fits in our long term vision to have no documents.

---

> Thread 11

Prashant Brahme: Types of access: upload only, download only, admin access.

---

> Thread 12

Juan Barajas: If these documents are required for the reader to move forward, we should spell out why, otherwise I believe is better to bump them down to Appendix :)

Felipe Diaz: Sure, let me check on this and how relevant this docs are to understand the rest of the doc. If they are not that important I can move them down

---

> Thread 13

Hesham Darwish: we do have a comp for this

Felipe Diaz: Oh i think you are referring to the upload form, I can include it

Or is it a different one?

Hesham Darwish: yea

---

> Thread 14

Juan Barajas: This paragraph does go into high level design. We should repurpose this section for describing Document Hub at a high level.

This paragraph does go into high level design. We should repurpose this section for describing Document Hub at a high level.

Felipe Diaz: The section you selected is more like a functional requirements, here we still don't talk about the solution yet.

The section you selected is more like a functional requirements, here we still don't talk about the solution yet.

Should I talk about the high level design after the functional requirements section?

Should I talk about the high level design after the functional requirements section?

Juan Barajas: Thank you, Felipe. I mean more like a description as to what we are going to build, so that any person that reads it can understand it, without going too low level. 

That way the document would flow from Problem Statement to a brief description of the High Level Solution, and then how that is broken down into BRD Reqs -> Fun / Non-Fun Reqs
👍 1

Thank you, Felipe. I mean more like a description as to what we are going to build, so that any person that reads it can understand it, without going too low level. 

That way the document would flow from Problem Statement to a brief description of the High Level Solution, and then how that is broken down into BRD Reqs -> Fun / Non-Fun Reqs
👍 1

Felipe Diaz: got it

got it

Will restructure it that way

Will restructure it that way

---

> Thread 15

Juan Barajas: This paragraph does go into high level design. We should repurpose this section for describing Document Hub at a high level.

Felipe Diaz: The section you selected is more like a functional requirements, here we still don't talk about the solution yet.

Should I talk about the high level design after the functional requirements section?

Juan Barajas: Thank you, Felipe. I mean more like a description as to what we are going to build, so that any person that reads it can understand it, without going too low level. 

That way the document would flow from Problem Statement to a brief description of the High Level Solution, and then how that is broken down into BRD Reqs -> Fun / Non-Fun Reqs
👍 1

Felipe Diaz: got it

Will restructure it that way

---

> Thread 16

Hesham Darwish: Need to understand this task better - what do we mean by document subtask

Felipe Diaz: So Approval Task in LA Orchestrator is designed to be extensible to any type of resource, for example the case of compliance, we will implement a dedicated logic to create approvals based on compliance definitions, for the case of documents, I plan to also have a similar approach so we can link the approval to the document and show the approval status later when querying the documents.

This is still need to evaluate if this is trylly required but I will need to find a way to create that linking between documents and approvals and make it visible to the console

Hesham Darwish: got it. This is definitely required imo, we should make it a P0

---

> Thread 17

Hesham Darwish: why are we building this as part of this project? This will be done separately and we will use the mechanism to show "Manage Documents" and give access to upload docs to BST

Felipe Diaz: Oh, interesting, I will sync up with Prashant on this then, I thought this was not initially planned.

Hesham Darwish: Yea we have it planned because we need it as PLs need to access only their projects but BSTs need to access all

---

> Thread 18

Hesham Darwish: Is this for confidential projects?

Felipe Diaz: Yes and also for the use case of showing only the latest document to the PLs and all the versions to the BSTs

Hesham Darwish: got it

---

> Thread 19

Juan Barajas: Wondering if we could define bigger milestones from a functionality perspective that we could validate? For example, by row X we would be able to upload and download but no permissions will be implemented. By row Y we would be able to now manage the user access. By row Z we would be able to...

---

> Thread 20

Hesham Darwish: I dont think you need to go deeper there. Phillis is leading the Regen integration, it should be added to her doc

---

> Thread 21

Hesham Darwish: I think this will be solved by the authorization work on LA

---

> Thread 22

Hesham Darwish: This should just reference that it uses the LA auth

---

> Thread 23

Hesham Darwish: this could be 1

---

> Thread 24

Hesham Darwish: This should be a P0

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | ZahbA07dCKBT |
| Quip doc | tzS6A2FardeZ |
| Quip doc | AkTCAl0V3Sgh |
| Package | HamletResellerPortalServiceLambda |
| Package | HamletResellerPortalReactWebsite |
| Wiki page | Hamlet/Bender/Projects/DocumentStorageServiceDesign/ |
| Wiki page | AlexandriaV2/ |
| Wiki page | BRASS |
