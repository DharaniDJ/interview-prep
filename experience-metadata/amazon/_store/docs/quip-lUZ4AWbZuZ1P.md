# Federated Knowledge Bases - Low Level Design

| Field | Value |
|---|---|
| Type | Quip document |
| ID | lUZ4AWbZuZ1P |
| Project | Federated KB |
| Words | 5231 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- 1. Overview
- 2. Requirements
  - 2.1. Goals
  - 2.2 User Roles
  - 2.3. Functional Requirements
- 3. Evaluation & POC Findings
  - 3.1. Approaches Evaluated
- 4. Proposed Solution: Self-Service Portal
  - [💬](#comment-4)4.1 Portal Capabilities
- [💬](#comment-8)5. Proposed Design:
  - High Level Design
- 6. Execution Flow for Manual Upload:
- 7. Design Decisions:
  - [💬](#comment-10)7.1. FederedatedKB DDB Schema Field Definitions
- 8. Open Questions
- [💬](#comment-19)9. API Models
  - 9.1.1. [💬](#comment-20)RegisterKB API
  - 9.1.2 UpdateKB API
  - 9.1.3. GetKB API
  - 
- Appendix:
  - Task Breakdown for PO requirements:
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
  - Other Comments

## Content

## 1. Overview
Parker KB currently operates as a centralized, non-federated knowledge base with two primary data sources:
​
1. **Service Documentation** - Ingested from the service documentation website
2. **UI Application Documents** - Ingested through Console Registry
​
While this provides a solid foundation, teams both within Digital Acceleration and across other organizations (such as Tax, Accounting team) maintain their own domain-specific knowledge bases in various formats and locations (S3 buckets, Quick Suite Spaces, etc.). This distributed knowledge is not accessible through Parker KB, limiting its comprehensiveness and utility.
​
To make Parker KB truly comprehensive, we need to federate these distributed knowledge sources into a unified system while respecting team ownership and existing workflows.
---
## 2. Requirements
### 2.1. Goals
* Enable teams (both within Digital Acceleration and external organizations) to independently integrate their knowledge bases with Parker KB
* Maintain team ownership and control over their data
* Standardize metadata collection for better discoverability
* Expand Parker KB beyond service documentation and Console Registry data
### **2.2 User Roles**
**Portal Admin** - Team member who can manage KB registrations, update metadata, and delete source
**Portal Viewer** - Team member who can only view registered KBs (read-only access)
### **2.3. Functional Requirements**
**Manual Document Upload**
* [P0] - As a Portal Admin, I can upload documents directly through the portal to my team's KB
* [P0] - As a Portal Admin, I can upload documents in [💬](#comment-1)common formats (PDF, DOCX, TXT, MD, MDX, [💬](#comment-2)JSON, XML)
* [P0] - As a Portal Admin, I can delete manually uploaded documents from my team's KB
**Metadata Collection**
* [P0] - As a Portal Admin, I can provide metadata (domain, description, tags) when registering a KB
* [P0] - As a Portal Admin, I can update metadata for my team's registered KB
**User Authentication & Authorization**
* [P0] - As a Portal Admin, I can access the portal only if I have been granted access through Digital Central
* [P0] - As a Portal Viewer, I can view all registered KBs but cannot make changes
* [P0] - As a Portal Admin, I can upload documents and register KBs for my team
* [P0] - As a Portal Admin, I can delete KB registrations and manage sources
**S3 Bucket Integration**
* [P1] - As a Portal Admin, I can register my team's S3 buckets as data sources
* [P1] - As a Portal Admin, I can view setup instructions for configuring S3 bucket policies and event notifications
* [P1] - As a Portal Admin, I can remove S3 bucket sources from my team's KB
​
**KB Management**
* [P0] - As a Portal Viewer, I can view a list of all registered KBs with summary information
* [P0] - As a Portal Admin, I can view detailed information about my team's registered KB
* [P0] - As a Portal Admin, I can update my team's KB by adding or removing sources
​
**Scope** - The purpose of this review is to go over the requirements, proposed design, schema, and API models. Frontend UI flow, access control, and detailed execution flow for S3 Buckets are out of scope for this document. For frontend UI flow and access control details, refer to the (Federated Data Sources - UI Flow & Access Control [Quip doc x6JOAjhY5NOy])
​
**Note:** Parker KB uses Amazon Bedrock Knowledge Bases, which supports up to 5 data sources per knowledge base ([internal link removed: aws]). Since we copy data from teams' S3 buckets into our centralized data source S3 bucket rather than querying data in place, this is an **aggregated/multi-source KB** rather than true federation.
---
## 3. Evaluation & POC Findings
Conducted a proof of concept to evaluate different approaches for federating data sources. Full details are available in the POC document [Quip doc JXN6ARMbfKbF: Federated KBs POC].
### 3.1. Approaches Evaluated
**Quick Suite Spaces Integration** -
**Finding:** Quick Suite Spaces does not provide programmatic export capabilities
**Limitation:** Files manually uploaded to Spaces cannot be transferred to S3 for federation
**Conclusion:** Not viable for teams using Spaces with manual uploads
​
[💬](#comment-3)**Direct S3 Bucket Federation** -
**Finding:** Successfully connected multiple S3 buckets as data sources to Parker KB
**Capability:** Can add metadata during ingestion
**Conclusion:** Viable approach for S3-backed knowledge bases
---
## 4. Proposed Solution: Self-Service Portal
Based on the POC findings, and on alignment with product we are implementing a self-service portal that enables teams to independently register and manage their knowledge base integrations with Parker KB.
### [💬](#comment-4)4.1 Portal Capabilities
The portal serves three primary functions:
​
**1. Metadata Collection**
[💬](#comment-5)- Standardized form to collect required metadata (team name, domain, tags, description)
- Ensures consistency across all federated knowledge bases
- Enables better search and discovery in Parker KB
​
**2. S3 Bucket Registration **
- Teams can register their S3-backed knowledge bases
[💬](#comment-6)- Portal provides setup instructions for bucket policy and event notifications
- Teams configure cross-account access on their S3 buckets
​
**3. Manual Document Upload**
UI for uploading documents directly to Parker KB
- Addresses the Quick Suite Spaces limitation
[💬](#comment-7)- Allows teams to contribute documents without maintaining S3 infrastructure
- Particularly useful for teams with existing Quick Suite Spaces with manually uploaded documents.
---
## [💬](#comment-8)5. Proposed Design:
### High Level Design
[image: federated kb source.png]### Low Level Design
[image: federated KBs (5).png]​
While the existing DataConnectorLambda from the Data Ingestion Pipeline handles data source onboarding and fetching, the proposed design introduces a dedicated FederatedKBIngestion Lambda to maintain clear separation of concerns. The
DataConnectorLambda is optimized for consuming DCSR streams and classifying them into asset metadata, with the assumption that streams are pre-filtered for approved services at the DCSR layer[2.2.3 Data Connector Lambda - Data Source Onboarding Implementation: Digital Central - Data Ingestion Pipeline LLD [Quip doc MvvxAf7PooY4]]. In contrast, FederatedKBIngestionLambda handles a fundamentally different workflow: processing portal-initiated requests, copying data from user-owned S3 buckets across accounts, handling manual document uploads, and managing specific files KB-specific metadata in AssetIngestionDetails DDB. Combining these distinct responsibilities into a single lambda would violate the Single Responsibility Principle and introduce unnecessary complexity through strategy pattern overhead. A dedicated lambda ensures cleaner code, easier maintenance, independent scaling, and clearer ownership boundaries between the DCSR ingestion pipeline and the federated KB feature.
---
## 6. Execution Flow for Manual Upload:
[image: image.png][Edit [internal link removed: drive-render.corp]]
---
## 7. Design Decisions:
### **[💬](#comment-10)7.1. FederedatedKB DDB Schema Field Definitions**

```
{  
 [💬](#comment-11)// PRIMARY KEYS  
 "KbId": String,    // PK - UUID (one per team, immutable)  
 "Source": String,  // [💬](#comment-12)SK - bucket name | file name  
   
 // KB METADATA (all mutable)  
[💬](#comment-13) "TeamName": String,  
 "KbName": String,  
 "KbDescription": String,  
 "Domain":String, (e.g., "Tax", "Payments", "Accounting") Can make this enum as well  
   
 // SOURCE CONFIGURATION  
 "SourceType": Enum["s3_bucket", "manual_upload"],   
 "S3Path": String, // Path in raw bucket: "{KbId}/bucket-name or /manual-upload"  
   
 // S3 BUCKET FIELDS  
 "S3BucketDescription": String,  
 "AwsAccountId": String,  
 "AwsRegion": [💬](#comment-14)String,   
 "BucketName": String,  
  
   
 // MANUAL UPLOAD FIELDS  
 "FileDescription": String,  
 "Tags": Array<String>,  
 "UploadStatus": enum ("Pending","Success")  
   
 // OWNERSHIP  
 "UserAlias": String,  
 "LastUpdatedBy": String,  
   
 // VERSIONING & TIMESTAMPS  
 "Version": String,  
 "CreatedAt": String,   // ISO 8601  
 "UpdatedAt": String    // ISO 8601  
}
```
**Example S3 Bucket Record: **

```
{  
 "KbId": "550e8400-e29b-41d4-a716-446655440000",  
 "Source": "tax-compliance-bucket",  
   
 "TeamName": "TaxTeam",  
 "KbName": "Tax Compliance KB",  
 "KbDescription": "Tax compliance documentation repository",  
 "Domain": "Tax",  
   
 "SourceType": "s3_bucket",  
 "S3Path": "550e8400-e29b-41d4-a716-446655440000/tax-compliance-bucket",  
   
 "S3BucketDescription": "Compliance documents from finance team",  
 "AwsAccountId": "123456789012",  
 "AwsRegion": "us-east-1",  
 "BucketName": "tax-compliance-bucket",  
   
 "UserAlias": "vibhuvt",  
 "LastUpdatedBy": "vibhuvt",  
 "Version": "1",  
 "CreatedAt": "2026-03-04T11:00:00Z",  
 "UpdatedAt": "2026-03-04T12:00:00Z"  
}  

```
**Manual Upload Example:**

```
{  
 "KbId": "550e8400-e29b-41d4-a716-446655440000",  
 "Source": "tax-guidelines-2026[💬](#comment-15).pdf",  
   
 "TeamName": "TaxTeam",  
 "KbName": "Tax Compliance KB",  
 "KbDescription": "Tax compliance documentation repository",  
 "Domain": "Tax",  
   
 "SourceType": "manual_upload",  
 "S3Path": "550e8400-e29b-41d4-a716-446655440000/manual-upload",  
   
 "FileDescription": "2026 tax filing guidelines for US entities",  
 "Tags": ["tax", "compliance"],  
   
 "UserAlias": "vibhuvt",  
 "LastUpdatedBy": "vibhuvt",  
 "Version": "1",  
 "CreatedAt": "2026-03-04T11:30:00Z",  
 "UpdatedAt": "2026-03-04T11:30:00Z"  
}  

```
#### **Query Pattern for this DDB:**
**Query Pattern 1: Get All Sources for a Team \(Self Service Portal UI\)**
**Uses:****Main Table** with PK query
Portal UI - Show all s3 buckets and files for this KB
​
**Query Pattern 2: Get Specific Source \(Update/Delete Operations\)**
get_item(KbId, Source) uses the **primary key** directly:
- PK: KbId
- SK: Source
​
**Optional**
**Query Pattern 3: Get KB by Team Name**
Use Case: for Portal UI
GSI Needed: team-name-index
PK: TeamName
SK: Source
​
## **8. Open Questions**
* Do we want to only use Tenant Level Access Control for the self service portal? If yes, then that means if a user is given access to the self service portal then they will be able to update other teams KB’s as well. [💬](#comment-16)Currently the same holds true for Admin Console (UI Registry)
* Product asked to build the self service portal for KB’s within the Admin Console. So, how to display the KB’s on UI? As it can’t be done within the same Table as both uses different DDB and even the API models are different.
* **[💬](#comment-17)Upload Mode: Async vs Sync** - Should the manual document upload be asynchronous (fire-and-forget, user doesn't wait for upload completion, files show as "Pending") or synchronous (user waits for upload to complete before proceeding)? Async is the current proposed design. Sync would result in significantly higher latency, especially for large files or multiple uploads, as the user would need to wait for each file to upload to S3 via pre-signed URL before the UI proceeds.
* **[💬](#comment-18)File Upload Limit** - Should there be a cap on the number of files a user can upload in a single submission? If yes, what should the limit be?
## [💬](#comment-19)9. API Models
### **9.1.1. [💬](#comment-20)RegisterKB API**
**Endpoint:** POST /register-kb
​
**Description:** Registers/Update a knowledge base
​
Model:

```
Request Model  
typescript  
{  
  KbId?: string;              // Optional: omit for create, include for update  
  TeamName: string;           // Required  
  KbName: string;             // Required  
  KbDescription: string;      // Required  
  Domain: string;             // Required (e.g., "Tax", "Payments", "Legal")  
}  
  
Response Model (Success)  
typescript  
{  
  KbId: string;               // UUID  
  Action: "Created" | "Updated";  
  Message: string;  
}
```
Example:

```
Request  
{  
 "KbId": "550e8400-...", // Optional: omit for create, include for update  
 "TeamName": "NewTeamName",  
 "KbName": "Updated KB Name",  
 "KbDescription": "Updated description",  
 "Domain": "Tax"  
}  
  
Behavior:  
- If KbId not provided: Create new KB  
- If KbId provided: Update KB metadata for all sources  
  
Response:  
json  
{  
 "KbId": "550e8400-e29b-41d4-a716-446655440000",  
 "Action": "Updated", // or "Created"  
 "Message": "KB metadata updated successfully"  
}  
  
Errors:  
{  
 "Error": "InvalidInput",  
 "Message": "TeamName is required"  
}
```
### **9.1.2 UpdateKB API**
**Endpoint:** PUT /federated-kb/update
**Description:** Add/Update or remove sources (S3 buckets or manual uploads)
​
Example:

```
Request  
{  
"KbId": "550e8400-e29b-41d4-a716-446655440000",  
 "Action": "AddS3Bucket",  
 "BucketName": "tax-compliance-bucket",  
 "AwsAccountId": "123456789012",  
 "AwsRegion": "us-east-1",  
 "S3BucketDescription": "Compliance documents from finance team"  
}  
  
  
Response:  
json  
{  
 "Status": "Success",  
 "Message": "S3 bucket added successfully",  
 "Source": "tax-compliance-bucket",  
 "S3Path": "550e8400-.../tax-compliance-bucket"  
}  

```
### **9.1.3. GetKB API**
**Endpoint:** GET /federated-kb/get
**Description:** Retrieves detailed KB registration information for a specific team. Used when user clicks on a KB row in the Portal UI table.
​
Model:

```
Request Model  
Query Parameters:  
  KbId: string                // Required - UUID  
  
Response Model (Success)  
{  
  KbId: string;  
  TeamName: string;  
  KbName: string;  
  KbDescription: string;  
  Domain: string;  
  CreatedAt: string;          // ISO 8601 timestamp  
  UpdatedAt: string;          // ISO 8601 timestamp  
  Sources: Source[];          // Array of sources  
}  
  
type Source = S3BucketSource | ManualUploadSource;  
  
interface S3BucketSource {  
  Source: string;             // Bucket name  
  SourceType: "s3_bucket";  
  S3Path: string;  
  S3BucketDescription: string;  
  AwsAccountId: string;  
  AwsRegion: string;  
  BucketName: string;  
  UserAlias: string;  
  CreatedAt: string;  
  UpdatedAt: string;  
}  
  
interface ManualUploadSource {  
  Source: string;             // File name  
  SourceType: "manual_upload";  
  S3Path: string;  
  FileName: string;  
  FileDescription: string;  
  Tags: string[];  
  UserAlias: string;  
  CreatedAt: string;  
  UpdatedAt: string;  
}
```
​
Example:

```
**Request****:****  
json  
GET /get-kb?KbId=550e8400-e29b-41d4-a716-446655440000  
  
Response:  
json  
{  
 "KbId": "550e8400-e29b-41d4-a716-446655440000",  
 "TeamName": "TaxTeam",  
 "KbName": "Tax Compliance KB",  
 "KbDescription": "Tax compliance documentation repository",  
 "Domain": "Tax",  
 "CreatedAt": "2026-03-04T11:00:00Z",  
 "UpdatedAt": "2026-03-04T12:00:00Z",  
 "Sources": [  
 {  
 "Source": "tax-compliance-bucket",  
 "SourceType": "s3_bucket",  
 "S3Path": "550e8400-.../tax-compliance-bucket",  
 "S3BucketDescription": "Compliance documents from finance team",  
 "AwsAccountId": "123456789012",  
 "AwsRegion": "us-east-1",  
 "BucketName": "tax-compliance-bucket",  
 "UserAlias": "vibhuvt",  
 "CreatedAt": "2026-03-04T11:00:00Z",  
 "UpdatedAt": "2026-03-04T12:00:00Z"  
 },  
 {  
 "Source": "tax-guidelines-2026.pdf",  
 "SourceType": "manual_upload",  
 "S3Path": "550e8400-.../manual-upload/tax-guidelines-2026.pdf",  
 "FileName": "tax-guidelines-2026.pdf",  
 "FileDescription": "2026 tax filing guidelines",  
 "Tags": ["guidelines", "2026"],  
 "UserAlias": "vibhuvt",  
 "CreatedAt": "2026-03-04T11:30:00Z",  
 "UpdatedAt": "2026-03-04T11:30:00Z"  
 }  
 ]  
****}**  
  
**Errors****:  
json  
{  
 "Error": "NotFound",  
 "Message": "KB not found"  
}  
**
```
###   
**9.1.4. ListKBs API**
**Endpoint:** GET /list
**Description:** Lists all registered KBs with summary information. Used to populate the Portal UI table showing all team registrations.
​
Model:

```
Request Model  
No parameters required  
  
Example:  
GET /list-kbs  
  
Response Model (Success)  
typescript  
{  
  KnowledgeBases: KBSummary[];  
  Count: number;              // Total number of KBs  
}  
  
interface KBSummary {  
  KbId: string;  
  TeamName: string;  
  KbName: string;  
  KbDescription: string;  
  Domain: string;  
  UserAlias: string;          // Creator  
  LastUpdatedBy: string;  
  CreatedAt: string;          // ISO 8601 timestamp  
  UpdatedAt: string;          // ISO 8601 timestamp  
  SourceCount: number;        // Number of sources (buckets + files)  
}
```
Example:

```
**Request****:  
GET /list-kbs  
  
Response:  
{  
 "KnowledgeBases": [  
 {  
 "KbId": "550e8400-e29b-41d4-a716-446655440000",  
 "TeamName": "TaxTeam",  
 "KbName": "Tax Compliance KB",  
 "KbDescription": "Tax compliance documentation repository",  
 "Domain": "Tax",  
 "UserAlias": "vibhuvt",  
 "LastUpdatedBy": "vibhuvt",  
 "CreatedAt": "2026-03-04T11:00:00Z",  
 "UpdatedAt": "2026-03-04T12:00:00Z",  
 "SourceCount": 4  
 },  
 {  
 "KbId": "7c9e6679-7425-40de-944b-e07fc1f90ae7",  
 "TeamName": "PaymentsTeam",  
 "KbName": "Payments Documentation KB",  
 "KbDescription": "Payment processing documentation",  
 "Domain": "Payments",  
 "UserAlias": "johndoe",  
 "LastUpdatedBy": "johndoe",  
 "CreatedAt": "2026-03-01T09:00:00Z",  
 "UpdatedAt": "2026-03-01T09:00:00Z",  
 "SourceCount": 1  
 }  
 ],  
 "Count": 2  
}  
**
```
---
## Appendix:
Based upon the initial discussion with Product will start with the implementation of the manually uploaded documents first. As we need that for Tax and Accounting team. In future, we can complete the S3 integration as well for use cases like EP Team KB’s.
### Task Breakdown for PO requirements:
|Task Description|Estimate in Days|Status|Owner|Asana Link|Notes|
|---|---|---|---|---|---|
|S3EventListner Lambda, FederatedKbIngestion Stack|1|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|https://app.asana.com/1/8442528107068/project/1211632763523695/task/1213637821904732?focus=true|​|
|FederatedKB DDB Stack|1|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|https://app.asana.com/1/8442528107068/project/1211632763523695/task/1213637821904726?focus=true|​|
|Raw & Processed Bucket S3 Stack|1|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|https://app.asana.com/1/8442528107068/project/1211632763523695/task/1213637821904727?focus=true|​|
|Implement KBRegistrationHandler|2|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|https://app.asana.com/1/8442528107068/project/1211632763523695/task/1213637821904735?focus=true|​|
|Implement FederatedKbIngestionLambda|3|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|https://app.asana.com/1/8442528107068/project/1211632763523695/task/1213689802522275?focus=true|​|
|Implement S3 Event Listner|1|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|https://app.asana.com/1/8442528107068/project/1211632763523695/task/1213689802522276?focus=true|​|
|Implement Ingestion Manager|2|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|https://app.asana.com/1/8442528107068/project/1211632763523695/task/1213689802522277?focus=true|​|
|Implement Data Preprocessor|1|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|https://app.asana.com/1/8442528107068/project/1211632763523695/task/1213689802522278?focus=true|​|
|Implement Data Sync|1|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|https://app.asana.com/1/8442528107068/project/1211632763523695/task/1213689802522279?focus=true|​|
|[UI] Spike - Access Control|3|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|https://app.asana.com/1/8442528107068/project/1211632763523695/task/1213750144666282?focus=true|​|
|Create the Smithy Models for the API's|2|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|https://app.asana.com/1/8442528107068/project/1211632763523695/task/1213637821904745?focus=true|​|
|Implement GetKbs,ListKbs, RegisterKb and UpdateKB API's|3|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|https://app.asana.com/1/8442528107068/project/1211632763523695/task/1213637821904751?focus=true|​|
|[UI] Implement data sources form|4|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|https://app.asana.com/1/8442528107068/project/1211632763523695/task/1213689802522286?focus=true|​|
|[UI] Adjust Admin Console UI to be used for UI Console Registry and Federation Kb's|1|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|https://app.asana.com/1/8442528107068/project/1211632763523695/task/1213750144666279?focus=true|​|
|[UI] Create and Implement the Table for Displaying all register KB|2|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|https://app.asana.com/1/8442528107068/project/1211632763523695/task/1213689802522283?focus=true|​|
|[UI] Implement the UI Registration Form|2|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|https://app.asana.com/1/8442528107068/project/1211632763523695/task/1213689802522284?focus=true|​|
|[OE] Write Integration Tests|3|Completed|​|https://app.asana.com/1/8442528107068/project/1211632763523695/task/1213689802522287?focus=true|​|
|[OE] Create Alarms, Metrics and Dashboard|2|Completed|​|https://app.asana.com/1/8442528107068/project/1211632763523695/task/1213689802522288?focus=true|​|
|Bug Fixes & End to End Testing|5|Completed|[Quip doc DdL9EAlqYct]Vaibhav Tyagi [Quip doc DdL9EAlqYct]|https://app.asana.com/1/8442528107068/project/1211632763523695/task/1213750144666283?focus=true|​|
|Buffer|10|Completed|​|​|​|
|Total|50|​|​|​|​|

**For S3 Buckets:**
​
**Step 1: Fill Form**
Team Name: Example-TaxTeam
[💬](#comment-21)S3 Bucket Name: tax-compliance-bucket
Region: us-east-1
Account ID: 123456789012
Domain: Tax
Description: Tax compliance docs
[Next Button]
​
**Step 2: Setup Instructions (Before Registration)**
⚠️ Setup Required Before Registration
Add the following to your S3 bucket "tax-compliance-bucket"

```
1. Bucket Policy  
 [Copy Policy Button]  
   
 {  
 "Version": "2012-10-17",  
 "Statement": [{  
 "Effect": "Allow",  
 "Principal": {"AWS": "arn:aws:iam::PARKER_ACCOUNT:role/DataConnectorLambdaRole"},  
 "Action": ["s3:GetObject", "s3:ListBucket"],  
 "Resource": ["arn:aws:s3:::tax-compliance-bucket", "arn:aws:s3:::tax-compliance-bucket/*"]  
 }]  
 }  
  
2. Event Notification  
 [Copy Config Button]  
   
 Target: SQS Queue  
 Queue ARN: arn:aws:sqs:us-east-1:PARKER_ACCOUNT:federated-kb-sync-queue  
 Events: All object create events, All object delete events  
[Back] [Validate & Register]
```
​
**FederatedKBIngestion Lambda will programmatically updates SQS queue policy:**

```
public class SQSPolicyUpdater {  
      
    private static final String QUEUE_URL = "[AWS endpoint sqs.us-east-1]";  
    private static final String QUEUE_ARN = "arn:aws:sqs:us-east-1:PARKER_ACCOUNT_ID:federated-kb-sync-queue";  
      
    private final AmazonSQS sqsClient;  
    private final ObjectMapper objectMapper;  
      
    public SQSPolicyUpdater() {  
        this.sqsClient = AmazonSQSClientBuilder.defaultClient();  
        this.objectMapper = new ObjectMapper();  
    }  
      
    public void addBucketToSqsPolicy(String bucketName, String accountId) throws Exception {  
        // Get current policy  
        GetQueueAttributesRequest getRequest = new GetQueueAttributesRequest()  
                .withQueueUrl(QUEUE_URL)  
                .withAttributeNames("Policy");  
          
        GetQueueAttributesResult result = sqsClient.getQueueAttributes(getRequest);  
        String policyJson = result.getAttributes().get("Policy");  
          
        // Parse current policy  
        ObjectNode currentPolicy = (ObjectNode) objectMapper.readTree(policyJson);  
        ArrayNode statements = (ArrayNode) currentPolicy.get("Statement");  
          
        // Create new statement for this bucket  
        ObjectNode newStatement = objectMapper.createObjectNode();  
        newStatement.put("Sid", "AllowS3-" + bucketName);  
        newStatement.put("Effect", "Allow");  
          
        ObjectNode principal = objectMapper.createObjectNode();  
        principal.put("Service", "[AWS endpoint s3]");  
        newStatement.set("Principal", principal);  
          
        newStatement.put("Action", "sqs:SendMessage");  
        newStatement.put("Resource", QUEUE_ARN);  
          
        ObjectNode condition = objectMapper.createObjectNode();  
        ObjectNode stringEquals = objectMapper.createObjectNode();  
        stringEquals.put("aws:SourceAccount", accountId);  
        condition.set("StringEquals", stringEquals);  
          
        ObjectNode arnLike = objectMapper.createObjectNode();  
        arnLike.put("aws:SourceArn", "arn:aws:s3:::" + bucketName);  
        condition.set("ArnLike", arnLike);  
          
        newStatement.set("Condition", condition);  
          
        // Add new statement to policy  
        statements.add(newStatement);  
          
        // Update queue policy  
        Map<String, String> attributes = new HashMap<>();  
        attributes.put("Policy", objectMapper.writeValueAsString(currentPolicy));  
          
        SetQueueAttributesRequest setRequest = new SetQueueAttributesRequest()  
                .withQueueUrl(QUEUE_URL)  
                .withAttributes(attributes);  
          
        sqsClient.setQueueAttributes(setRequest);  
    }  
}
```
​
**Meeting Notes**
03/09/2026
* Discuss with product whether we want to have async or sync upload, if sync then latency will be very high for the upload. And should we have a cap on number of files a user can upload in one go?
03/02/2026
* Use S3 pre-signed URLs for manual document uploads instead of base64 encoding/decoding
* Create separate sequence diagrams for each major component/flow
* Add frontend access control details showing Digital Central integration & sequence of how frontend will interact with the backend.
​


## Comments

### Comment Thread 1 {#comment-1}

> common formats

Prashant Brahme: let's just callout what we can't support if there is no exhaustive list of what we can

Vaibhav Tyagi: we can support any format since we are not doing any pre-processing any document format which we upload would reach the parker KB. But added this in requirement just to be clear that we will support all common formats.

### Comment Thread 2 {#comment-2}

> JSON, XML

Nitish Sekar: Not these. We need textual content for the knowledge base. Structured data would not yield the best results.
👍 1

Kyle Short: Should also support MDX if possible

Vaibhav Tyagi: yes, let me add MDX

### Comment Thread 3 {#comment-3}

> Direct S3 Bucket Federation -

Prashant Brahme: How would non tech teams set this up?

Vaibhav Tyagi: Non tech teams wont be able to set this up on their own. As this requires teams to provide DC iam role permission to access the s3 bucket. As per discussion with hesham: tax and accounting teams wants to use the manual document upload feature and not s3 bucket. S3 bucket use case could be for EP team s3 buckets.

### Comment Thread 4 {#comment-4}

> 4.1 Portal Capabilities

Phyllis Jin: Any guardrails we will add to this self-service portal? Approvals?

### Comment Thread 5 {#comment-5}

> - Standardized form to collect required metadata (team name, domain, tags, description)

Kyle Short: should probably include custom metadata fields as well (think how the custom features works in LA)

unless that's just covered by tags

Vaibhav Tyagi: yes, that should be covered by tags. We will let user decide what they want to tag the document to. And they can select multiple tags or add custom tags.
👍 1

### Comment Thread 6 {#comment-6}

> - Portal provides setup instructions for bucket policy and event notifications

Kyle Short: Can we just do this through CDK constructs/automation? We should investigate LOE and ROE. Might be worth it though to simplify the onboarding process

Vaibhav Tyagi: S3 bucket overall flow is out of scope for this document as in phase 1 we want to pick only manual upload. In phase 2 we can have a spike task to evaluate this.

Daniel Saw: Just food for thought, Andes Dataset creation has a similar use case where they solved it by launching premade CFTs.
👍 3

Kyle Short: Nice! I was thinking of a step even further though, were we'd create an app type on builderhub that would let teams just plugin in their account and bindles, etc. and then generate a CDK app for them

### Comment Thread 7 {#comment-7}

> - Allows teams to contribute documents without maintaining S3 infrastructure

Prashant Brahme: Is this truly federation then?

So they be able to manage the S3 bucket hosted within DC using this portal? Basically CRUD operations

Vaibhav Tyagi: yes

they will be able to add, delete or update the documents

using the Self Service Portal

### Comment Thread 8 {#comment-8}

> 5. Proposed Design:

Prashant Brahme: Let's number the arrows and maybe a short writeup for each component and it's responsibilities

Nitish Sekar: I think you need a section on how the frontend application will be implemented - including routes to be registered, call patterns and how we will model access control.

### Comment Thread 9 {#comment-9}

> 

Daniel Saw: What's the use case for a UUID? If it's for querying use cases, would it make more sense to build the key using teamName+kbName+domain?

maybe also like this

teamName+kbName+domain+(4 digit UUID)

Nitish Sekar: Should we be calling UpdateKB prior to the S3 POST request? 

The order for DocHub is Upload then Submit

Why fire and forget? What if the upload fails?

Vaibhav Tyagi: we don't want to do that so as to support delete event as well. Since the document upload is async upload we are fine to call it on submit event.

the UI dashboard will show this. We want to fire and forget so that we don't make the user wait for Async upload to finish. As it might take long for the upload event to finish, so API will take really long to give the response. If we dont make this async.

Prashant Brahme: would there be failures where the user is expected to take an action? would async still work?

### Comment Thread 10 {#comment-10}

> 7.1. FederedatedKB DDB Schema Field Definitions

Sachin Kariyattin: What about source URLs for these manually uploaded files? 

Parker wont be showing these sources?

Vaibhav Tyagi: This was a question i asked hesham. We are thinking of collecting one input for source url using the self service portal and tie it to all the documents for now based upon the initial discussion with product. Once that is clear i will add that to the ddb schema.

### Comment Thread 11 {#comment-11}

> // PRIMARY KEYS

Nitish Sekar: Upon reviewing the examples, the current schema could be improved further. It seems redundant to have fields like KB name and desc from every file uploaded to a registered KB. 

We could instead have data be partitioned based on the KB ID, have a `METADATA` record with KB details, and separate `BUCKET#` and `DOCUMENT#` records with details relevant to those resources.

Avoiding redundant info would also reduce the overall cost.

Vaibhav Tyagi: ack, will update.

### Comment Thread 12 {#comment-12}

> SK - bucket name | file name

Nitish Sekar: NIT: You can have prefixes for each type. i.e. `BUCKET#bucket-name` and `DOCUMENT#doc-name`. Similar to the Parker table.
👍 1

### Comment Thread 13 {#comment-13}

> "TeamName":String,

Prashant Brahme: From a UI pov, can this be free form? or are we thinking of surfacing this as a dropdown?

Vaibhav Tyagi: for UI flow please refer to this document: https://quip.com/x6JOAjhY5NOy

### Comment Thread 14 {#comment-14}

> String

Prashant Brahme: enum
👍 1

### Comment Thread 15 {#comment-15}

> .pdf

Nitish Sekar: NIT: Let's not have extensions
👍 1

Kyle Short: I think we'd need the extension (in some form) to support downloads right? Do we need that though (downloads)?

### Comment Thread 16 {#comment-16}

> Currently the same holds true for Admin Console (UI Registry)

Prashant Brahme: The repercussions are different. Also, DA only vs outside DA in this case

### Comment Thread 17 {#comment-17}

> Upload Mode: Async vs Sync

Vaibhav Tyagi: aligned to implement the async approach

### Comment Thread 18 {#comment-18}

> File Upload Limit

Vaibhav Tyagi: since we are going ahead with async approach we dont need to enforce file upload limit.

### Comment Thread 19 {#comment-19}

> 9. API Models

Sachin Kariyattin: I dont see the service where these APIs will be hosted in the diagram?

### Comment Thread 20 {#comment-20}

> RegisterKB

Nitish Sekar: NIT: Should we call it `UpdateKB`? It seems weird calling an API call register when we might already have a UUID

Vaibhav Tyagi: registerKb is the API which will return the UUID

i.e. KbId

also registerKb api wont do update it will be used for delete and register Kb event only

### Comment Thread 21 {#comment-21}

> S3 Bucket Name: tax-compliance-bucket

Daniel Saw: Is the assumption that each team will own 1 bucket? Can a team own more than 1 bucket?

Vaibhav Tyagi: a team can have more than one bucket. And they can integrate multiple buckets using the self service portal with parker KB.

Daniel Saw: Gotcha, so it will be still one form, but list of S3 bucket names? 

Also what if s3 buckets live in different AWS accounts. 

Maybe consider having a List of Map.Entry<bucketName, awsAcountId>
👍 1


### Other Comments

> Thread 1

Phyllis Jin: We should move the requirement section up. The goal listed here look like requirements to me as well.

Vaibhav Tyagi: will do

---

> Thread 2

Sachin Kariyattin: P1? will we just start with manual uploads?

Nitish Sekar: Yup, prioritization from Hesham.

Vaibhav Tyagi: yes, as tax and accounting teams need manual upload. And we want to work on implementation of this self service portal in phases. In phase 1 we will support manually uploaded documents.

---

> Thread 3

Nitish Sekar: What does KB registration mean w.r.t doc uploads?

---

> Thread 4

Aaron Lin: NIT: can we be consistent with snake case here: user_alias.

---

> Thread 5

Phyllis Jin: For functional requirements, I always recommend to use sentences like "As a [role], I can do xxx".

There should be different roles to this portal: user, admin, and so on.

Vaibhav Tyagi: will update

---

> Thread 6

Prashant Brahme: Any restrictions on text format? Tables?

---

> Thread 7

Nitish Sekar: We need more information on the manual upload flow. How would we get the pre-signed URL for the upload? Wouldn't we reuse the same pattern as DocHub, i.e. frontend gets the pre-signed URL that it posts the document to?

---

> Thread 8

Aaron Lin: Do we own the bucket or the other teams? How many buckets do we want to allow them to have? I'm not sure if having both source and source_type is necessary.

Vaibhav Tyagi: i dont think we should restrict in terms of number of buckets we want to allow. Can check with product on this.

we should have both source and source type as it is solving different purposes. Source is used for creating the s3_path and source type tells what type of source it is: s3Bucket or manual upload

Daniel Saw: I feel we should keep sourceType so that we can extend this for MS Office or other compatible data sources in the future.
👍 1

Aaron Lin: Yeah if there's going to be more than two types in the future I'm good with keeping it. In regards to that then, should we have a more generic naming convention for s3_path and s3_description, or will they just be blank for source types that aren't S3

---

> Thread 9

Phyllis Jin: Is the service portal connect with a S3 bucket? Where do we upload the files to?

---

> Thread 10

Prashant Brahme: What about authorization? We won't have Tax etc teams as businesses. How would that work?

---

> Thread 11

Nitish Sekar: NIT: All fields in a DDB record must follow PascalCasing

---

> Thread 12

Phyllis Jin: For each step, could you add the sequence and description for our understandings?

---

> Thread 13

Phyllis Jin: Is this the external team bucket for P1?

Vaibhav Tyagi: yes

---

> Thread 14

Phyllis Jin: Minor: have a block for step function component instead of making it a standalone component

---

> Thread 15

Sachin Kariyattin: fileContent? How will this be invoked?

Vaibhav Tyagi: file content here refers to the file uploaded. We are going to store it on the client side till the time register api is not called.

---

> Thread 16

Prashant Brahme: enum
👍 1

---

> Thread 17

Prashant Brahme: enum
👍 1

---

> Thread 18

Phyllis Jin: One thing I'm not clear, why manual upload is not s3 bucket as well? Can we upload them into a raw S3 bucket so we only need to define the S3 path?

---

> Thread 19

Phyllis Jin: For manual upload, do you need file name? One team can only update one doc?

Vaibhav Tyagi: one team can upload multiple documents. We will be getting the file name as well.

---

> Thread 20

Prashant Brahme: are we saying all the manually uploaded files will lie in one bucket only even if the domains are different?

Vaibhav Tyagi: yes

---

> Thread 21

Nitish Sekar: This should either be a required field (which might not be the CX we want), or it should not be a param, since the alias will be fetched from the Mons header.

---

> Thread 22

Nitish Sekar: Do we want to implement pagination as P0?

---

> Thread 23

Aaron Lin: what does a partial_success look like? how are we addressing the retry mechanism for this?

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | x6JOAjhY5NOy |
| Quip doc | JXN6ARMbfKbF |
| Quip doc | MvvxAf7PooY4 |
| Quip doc | DdL9EAlqYct |
