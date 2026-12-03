# Federated Data Sources - UI Flow & Access Control

| Field | Value |
|---|---|
| Type | Quip document |
| ID | x6JOAjhY5NOy |
| Project | Federated KB |
| Words | 1820 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- 1. Overview
- 2. Access Control
  - 2.1 Digital Central Integration
  - 2.2 User Roles
  - 2.3 Access Control Flow
  - 2.4 Open Question
- 3. Portal UI Pages
  - 3.1 Page 1: KB Dashboard \(Landing Page\)
  - 3.2 Page 2: KB Registration Form \(Page 1 of 2\)
  - 3.3 Page 3: Add Data Sources \(Page 2 of 2\)
  - 3.4 Page 4: KB Details Page
- 4. UI Flow Diagram
  - 4.1 Complete Navigation Flow
  - 4.2 Back Button Handling
- 5. Role-Based UI Visibility
- 6. API to Page Mapping
- Comments
  - Comment Thread 1 {#comment-1}
  - Comment Thread 2 {#comment-2}
  - Comment Thread 3 {#comment-3}
  - Comment Thread 4 {#comment-4}
  - Other Comments

## Content

## 1. Overview
This document covers the frontend UI flow, access control, and user experience for the Federated Data Sources Self-Service Portal. This portal is built within the existing Admin Console and enables teams to register and manage their knowledge bases with Parker KB.
​
For backend design details (DDB schema, API models, ingestion pipeline), refer to the Federated Data Sources - Low Level Design [Quip doc lUZ4AWbZuZ1P: Federated Data Sources Low Level Design].
---
## 2. Access Control
### 2.1 Digital Central Integration
The Self-Service Portal uses **Digital Central tenant-level access control** for authentication and authorization.
​
**Bindle:**`FederatedKBPortal`
### 2.2 User Roles
||Role|Permissions|
|---|---|---|
|1|**Portal Admin**|View all KBs, Register new KBs, Upload documents, Update KB metadata, Delete sources|
|2|**Portal Viewer**|View all KBs (read-only)|

### 2.3 Access Control Flow

```
User → Portal UI → Digital Central (Bindle: FederatedKBPortal)  
                         │  
                         ├── Access Granted → Check Role (Admin/Viewer)  
                         │                        │  
                         │                        ├── Admin → Full access  
                         │                        └── Viewer → Read-only access  
                         │  
                         └── Access Denied → [💬](#comment-1)Redirect to Digital Central  
                                             access request page  

```
### 2.4 Open Question
[💬](#comment-2)Do we want to only use Tenant Level Access Control for the self-service portal? If yes, then that means if a user is given access to the self-service portal then they will be able to update other teams' KBs as well. Currently the same holds true for Admin Console (UI Registry).
---
## 3. Portal UI Pages
### 3.1 Page 1: KB Dashboard \(Landing Page\)
**Description:** Displays a table of all registered KBs. This is the first page users see after authentication. Data is populated by the **ListKBs API**.
​
**Visible to:** Portal Admin, Portal Viewer
#### UI Mockup

```
┌──────────────────────────────────────────────────────────────────────────────┐  
│  Admin Console  >  Knowledge Bases                                 │  
├──────────────────────────────────────────────────────────────────────────────┤  
│                                                                              │  
│  Registered Knowledge Bases                          [+ Register New KB]     │  
│                                                      (Admin only)            │  
│  ┌────────────┬────────────┬──────────┬───────────┬────────────┬──────────┐  │  
│  │ KB Name    │ Team Name  │ Domain   │ Sources   │ Created By │ Updated  │  │  
│  ├────────────┼────────────┼──────────┼───────────┼────────────┼──────────┤  │  
│  │ Tax        │ TaxTeam    │ Tax      │ 4         │ vibhuvt    │ Mar 4,   │  │  
│  │ Compliance │            │          │           │            │ 2026     │  │  
│  │ KB         │            │          │           │            │          │  │  
│  ├────────────┼────────────┼──────────┼───────────┼────────────┼──────────┤  │  
│  │ Payments   │ Payments   │ Payments │ 1         │ johndoe    │ Mar 1,   │  │  
│  │ Docs KB    │ Team       │          │           │            │ 2026     │  │  
│  ├────────────┼────────────┼──────────┼───────────┼────────────┼──────────┤  │  
│  │ Legal      │ LegalTeam  │ Legal    │ 2         │ janedoe    │ Feb 28,  │  │  
│  │ Policies   │            │          │           │            │ 2026     │  │  
│  └────────────┴────────────┴──────────┴───────────┴────────────┴──────────┘  │  
│                                                                              │  
│  Showing 3 of 3 KBs                                                         │  
└──────────────────────────────────────────────────────────────────────────────┘  

```
#### API Call

```
GET /list-kbs → Populates table  

```
#### User Actions
* **Click on a KB row** → Navigate to KB Details Page (Page 4)
* **Click "+ Register New KB"** → Navigate to KB Registration Form (Page 2) _\(Admin only\)_
---
### 3.2 Page 2: KB Registration Form \(Page 1 of 2\)
**Description:** Form to register a new KB or edit existing KB metadata. On submit, calls **RegisterKB API** which returns a KbId.
​
**Visible to:** Portal Admin only
#### UI Mockup

```
┌──────────────────────────────────────────────────────────────────────────────┐  
│  Admin Console  >  Federated Knowledge Bases  >  Register New KB             │  
├──────────────────────────────────────────────────────────────────────────────┤  
│                                                                              │  
│  Register Knowledge Base                                        Step 1 of 2  │  
│                                                                              │  
│  ┌────────────────────────────────────────────────────────────────────────┐  │  
│  │                                                                        │  │  
│  │  Team Name *                                                           │  │  
│  │  ┌──────────────────────────────────────────────────────────────────┐  │  │  
│  │  │ TaxTeam                                                          │  │  │  
│  │  └──────────────────────────────────────────────────────────────────┘  │  │  
│  │                                                                        │  │  
│  │  Knowledge Base Name *                                                 │  │  
│  │  ┌──────────────────────────────────────────────────────────────────┐  │  │  
│  │  │ Tax Compliance KB                                                │  │  │  
│  │  └──────────────────────────────────────────────────────────────────┘  │  │  
│  │                                                                        │  │  
│  │  Domain *                                                              │  │  
│  │  ┌──────────────────────────────────────────────────────────────────┐  │  │  
│  │  │ Tax                                                          ▼   │  │  │  
│  │  └──────────────────────────────────────────────────────────────────┘  │  │  
│  │  Options: Tax, Payments, Legal, Accounting, HR, Engineering, Other     │  │  
│  │                                                                        │  │  
│  │  Description *                                                         │  │  
│  │  ┌──────────────────────────────────────────────────────────────────┐  │  │  
│  │  │ Tax compliance documentation repository for US entities          │  │  │  
│  │  │                                                                  │  │  │  
│  │  └──────────────────────────────────────────────────────────────────┘  │  │  
│  │                                                                        │  │  
│  │                                          [Cancel]  [Next →]            │  │  
│  │                                                                        │  │  
│  └────────────────────────────────────────────────────────────────────────┘  │  
│                                                                              │  
└──────────────────────────────────────────────────────────────────────────────┘  

```
#### Form Fields
||Field|Type|Required|Validation|
|---|---|---|---|---|
|1|Team Name|Text Input|Yes|Non-empty string|
|2|Knowledge Base Name|Text Input|Yes|Non-empty string|
|3|Domain|Dropdown|Yes|Enum: Tax, Payments, Legal, Accounting, HR, Engineering, Operations, Other|
|4|Description|Text Area|Yes|Non-empty string|

#### On "Next" Click

```
// 1. Call RegisterKB API  
const response = await registerKB({  
  TeamName: formData.teamName,  
  KbName: formData.kbName,  
  Domain: formData.domain,  
  KbDescription: formData.kbDescription  
});  
  
// 2. Store KbId in session  
sessionStorage.setItem('kbId', response.KbId);  
sessionStorage.setItem('teamName', formData.teamName);  
  
// 3. Navigate to Page 3 (Add Sources)  

```
#### API Call

```
POST /register-kb → Returns { KbId, Action: "Created" }  

```
---
### 3.3 Page 3: Add Data Sources \(Page 2 of 2\)
**Description:** Upload documents and/or register S3 buckets. Uses **UpdateKB API** to generate pre-signed URLs for manual uploads and register S3 buckets.
​
**Visible to:** Portal Admin only
#### UI Mockup

```
┌──────────────────────────────────────────────────────────────────────────────┐  
│  Admin Console  >  Federated Knowledge Bases  >  Add Data Sources            │  
├──────────────────────────────────────────────────────────────────────────────┤  
│                                                                              │  
│  Add Data Sources                                               Step 2 of 2  │  
│  KB: Tax Compliance KB (TaxTeam)                                             │  
│                                                                              │  
│  ┌─── Upload Documents ─────────────────────────────────────────────────┐    │  
│  │                                                                      │    │  
│  │  ┌──────────────────────────────────────────────────────────────┐    │    │  
│  │  │                                                              │    │    │  
│  │  │         📄 Drag & drop files here or [Browse Files]          │    │    │  
│  │  │                                                              │    │    │  
│  │  │    Supported: PDF, DOCX, TXT, MD, JSON, XML                 │    │    │  
│  │  │                                                              │    │    │  
│  │  └──────────────────────────────────────────────────────────────┘    │    │  
│  │                                                                      │    │  
│  │  Selected Files:                                                     │    │  
│  │  ┌──────────────┬──────────────────────────┬──────────┬──────────┐  │    │  
│  │  │ File Name    │ Description              │ Tags     │ Status   │  │    │  
│  │  ├──────────────┼──────────────────────────┼──────────┼──────────┤  │    │  
│  │  │ tax-guide    │ [2026 tax filing guide ] │ [tax,    │ ⏳ Ready │  │    │  
│  │  │ lines-2026   │                          │  2026]   │ to       │  │    │  
│  │  │ .pdf         │                          │          │ upload   │  │    │  
│  │  ├──────────────┼──────────────────────────┼──────────┼──────────┤  │    │  
│  │  │ compliance-  │ [Internal compliance   ] │ [check   │ ⏳ Ready │  │    │  
│  │  │ checklist    │                          │  list]   │ to       │  │    │  
│  │  │ .docx        │                          │          │ upload   │  │    │  
│  │  └──────────────┴──────────────────────────┴──────────┴──────────┘  │    │  
│  │                                                                      │    │  
│  └──────────────────────────────────────────────────────────────────────┘    │  
│                                                                              │  
│  ┌─── Add S3 Bucket (P1) ───────────────────────────────────────────────┐   │  
│  │                                                                      │    │  
│  │  Bucket Name *          AWS Account ID *       Region *              │    │  
│  │  [tax-compliance-  ]    [123456789012     ]    [us-east-1  ▼]       │    │  
│  │                                                                      │    │  
│  │  Description *                                                       │    │  
│  │  [Compliance documents from finance team                        ]    │    │  
│  │                                                                      │    │  
│  │                                              [+ Add Bucket]          │    │  
│  │                                                                      │    │  
│  │  Registered Buckets:                                                 │    │  
│  │  (No buckets registered yet)                                         │    │  
│  │                                                                      │    │  
│  └──────────────────────────────────────────────────────────────────────┘    │  
│                                                                              │  
│                                          [← Back]  [Submit]                  │  
│                                                                              │  
└──────────────────────────────────────────────────────────────────────────────┘  

```
#### File Upload Fields \(Per File\)
||Field|Type|Required|Validation|
|---|---|---|---|---|
|1|File|File Input|Yes|Supported formats: PDF, DOCX, TXT, MD, JSON, XML|
|2|Description|Text Input|Yes|Non-empty string|
|3|Tags|Tag Input|Yes|Comma-separated strings|

#### S3 Bucket Fields \(P1\)
||Field|Type|Required|Validation|
|---|---|---|---|---|
|1|Bucket Name|Text Input|Yes|Valid S3 bucket name|
|2|AWS Account ID|Text Input|Yes|12-digit number|
|3|Region|Dropdown|Yes|Valid AWS region|
|4|Description|Text Input|Yes|Non-empty string|

#### On "Submit" Click \(Manual Upload\)

```
// For each selected file:  
for (const file of selectedFiles) {  
  // 1. Call UpdateKB API to get pre-signed URL and create DDB record (Pending)  
  const response = await updateKB({  
    KbId: sessionStorage.getItem('kbId'),  
    Action: 'GenerateUploadUrl',  
    FileName: file.name,  
    ContentType: file.type,  
    FileDescription: file.description,  
    Tags: file.tags  
  });  
  
  // 2. Upload file to pre-signed URL (async, fire-and-forget)  
  // UI does NOT wait for upload to complete  
  fetch(response.PresignedUrl, {  
    method: 'PUT',  
    body: file.data,  
    headers: { 'Content-Type': file.type }  
  });  
}  
  
// 3. Navigate to KB Details page immediately  
// Files will show as "Pending" until upload + ingestion completes  

```
#### API Calls

```
POST [💬](#comment-3)/update-kb (Action: GenerateUploadUrl) → Returns { PresignedUrl, S3Path }  
POST /update-kb (Action: AddS3Bucket)       → Returns { Status, Source, S3Path }  

```
#### Upload Status Flow

```
User clicks Submit  
  → UpdateKB creates DDB record (UploadStatus = "Pending")  
  → Pre-signed URL returned to frontend  
  → File uploaded async to Raw S3 Bucket  
  → S3 Listener Lambda detects upload event  
  → Sends message to SQS  
  → FederatedKB Ingestion Lambda polls SQS  
  → Updates DDB (UploadStatus = "Success")  
  → Creates batch and triggers Ingestion Pipeline Step Function  
  → User sees ✓ Success on page refresh  

```
---
### 3.4 Page 4: KB Details Page
**Description:** Shows detailed information about a specific KB including all sources and their statuses. Data is populated by the **GetKB API**.
​
**Visible to:** Portal Admin, Portal Viewer
#### UI Mockup

```
┌──────────────────────────────────────────────────────────────────────────────┐  
│  Admin Console  >  Federated Knowledge Bases  >  Tax Compliance KB           │  
├──────────────────────────────────────────────────────────────────────────────┤  
│                                                                              │  
│  Tax Compliance KB                              [Edit KB]  [Delete KB]       │  
│                                                 (Admin only)                 │  
│  ┌────────────────────────────────────────────────────────────────────────┐  │  
│  │  Team: TaxTeam                    Domain: Tax                          │  │  
│  │  Description: Tax compliance documentation repository                  │  │  
│  │  Created: Mar 4, 2026             Last Updated: Mar 4, 2026            │  │  
│  │  Created By: vibhuvt             KB ID: 550e8400-e29b-41d4-...        │  │  
│  └────────────────────────────────────────────────────────────────────────┘  │  
│                                                                              │  
│  Data Sources                                    [+ Add Source]              │  
│                                                  (Admin only)                │  
│                                                                              │  
│  ── Manual Uploads ──────────────────────────────────────────────────────    │  
│  ┌──────────────────┬──────────────────┬──────────┬──────────┬──────────┐   │  
│  │ File Name        │ Description      │ Tags     │ Status   │ Actions  │   │  
│  ├──────────────────┼──────────────────┼──────────┼──────────┼──────────┤   │  
│  │ tax-guidelines-  │ 2026 tax filing  │ tax,     │ ✓ Success│ [Delete] │   │  
│  │ 2026.pdf         │ guidelines       │ 2026     │          │          │   │  
│  ├──────────────────┼──────────────────┼──────────┼──────────┼──────────┤   │  
│  │ compliance-      │ Internal         │ check    │ ⏳Pending│          │   │  
│  │ checklist.docx   │ compliance       │ list     │          │          │   │  
│  │                  │ checklist        │          │          │          │   │  
│  └──────────────────┴──────────────────┴──────────┴──────────┴──────────┘   │  
│                                                                              │  
│  ── S3 Buckets (P1) ────────────────────────────────────────────────────    │  
│  ┌──────────────────┬──────────────┬──────────┬──────────────┬──────────┐   │  
│  │ Bucket Name      │ Account ID   │ Region   │ Description  │ Actions  │   │  
│  ├──────────────────┼──────────────┼──────────┼──────────────┼──────────┤   │  
│  │ tax-compliance-  │ 123456789012 │ us-east-1│ Compliance   │ [Delete] │   │  
│  │ bucket           │              │          │ docs from    │          │   │  
│  │                  │              │          │ finance      │          │   │  
│  └──────────────────┴──────────────┴──────────┴──────────────┴──────────┘   │  
│                                                                              │  
│  [← Back to Dashboard]                                                       │  
└──────────────────────────────────────────────────────────────────────────────┘  

```
#### API Call

```
GET /get-kb?KbId={KbId} → Returns KB metadata + Sources array  

```
#### User Actions \(Admin Only\)
* **Edit KB** → Navigate to Page 2 (pre-filled with existing data, KbId in session)
* **Delete KB** → Confirmation modal → Remove all sources
* **+ Add Source** → Navigate to Page 3 (with existing KbId)
* **Delete \(per source\)** → Confirmation modal → `POST /update-kb { Action: "RemoveSource", Source: "..." }`
---
## 4. UI Flow Diagram
### 4.1 Complete Navigation Flow

```
                    ┌─────────────────┐  
                    │   User Access    │  
                    │   Portal URL     │  
                    └────────┬────────┘  
                             │  
                    ┌────────▼────────┐  
                    │ Digital Central  │  
                    │ Authentication   │  
                    └────────┬────────┘  
                             │  
                   ┌─────────┴─────────┐  
                   │                   │  
            Access Granted       Access Denied  
                   │                   │  
          ┌────────▼────────┐  ┌───────▼────────┐  
          │  Page 1:        │  │ Redirect to    │  
          │  KB Dashboard   │  │ DC Request     │  
          │  (ListKBs API)  │  │ Page           │  
          └───┬─────────┬───┘  └────────────────┘  
              │         │  
     Click KB Row    Click "+ Register"  
              │      (Admin only)  
              │         │  
    ┌─────────▼───┐  ┌──▼──────────────┐  
    │  Page 4:    │  │  Page 2:         │  
    │  KB Details │  │  Registration    │  
    │  (GetKB)    │  │  Form            │  
    └──┬──────┬───┘  │  (RegisterKB)    │  
       │      │      └────────┬─────────┘  
  Edit KB  Add Source         │ Next  
  (Admin)  (Admin)            │  
       │      │      ┌────────▼─────────┐  
       │      └─────►│  Page 3:         │  
       │             │  Add Sources     │◄──── Back  
       └────────────►│  (UpdateKB)      │────► (Page 2)  
                     └────────┬─────────┘  
                              │ Submit  
                              │  
                     ┌────────▼─────────┐  
                     │  Page 4:         │  
                     │  KB Details      │  
                     │  (files show     │  
                     │  as Pending)     │  
                     └──────────────────┘  

```
### 4.2 Back Button Handling
When user clicks "Back" on Page 3 to return to Page 2:

```
async function handleBackButton() {  
  // KbId is in session from RegisterKB call  
  let kbId = [💬](#comment-4)sessionStorage.getItem('kbId');  
  
  if (!kbId) {  
    // Session cleared - fetch from backend  
    const teamName = sessionStorage.getItem('teamName');  
    const response = await getKB({ TeamName: teamName });  
    kbId = response.KbId;  
    sessionStorage.setItem('kbId', kbId);  
  }  
  
  // Navigate to Page 2 (pre-fill form with existing data)  
}  

```
When user edits metadata on Page 2 and clicks "Next" again:

```
const existingKbId = sessionStorage.getItem('kbId');  
  
const response = await registerKB({  
  KbId: existingKbId,  // Include existing KbId for update  
  TeamName: formData.teamName,  
  KbName: formData.kbName,  
  Domain: formData.domain,  
  KbDescription: formData.kbDescription  
});  
// Response: { KbId: "...", Action: "Updated" }  

```
---
## 5. Role-Based UI Visibility
||UI Element|Portal Admin|Portal Viewer|
|---|---|---|---|
|1|KB Dashboard Table|✅ View|✅ View|
|2|"+ Register New KB" Button|✅ Visible|❌ Hidden|
|3|KB Details Page|✅ View|✅ View|
|4|"Edit KB" Button|✅ Visible|❌ Hidden|
|5|"Delete KB" Button|✅ Visible|❌ Hidden|
|6|"+ Add Source" Button|✅ Visible|❌ Hidden|
|7|"Delete" Source Button|✅ Visible|❌ Hidden|
|8|Upload Documents|✅ Allowed|❌ Not Allowed|
|9|Register S3 Bucket|✅ Allowed|❌ Not Allowed|

---
## 6. API to Page Mapping
||Page|API Used|Method|Purpose|
|---|---|---|---|---|
|1|KB Dashboard|ListKBs|GET /list-kbs|Populate KB table|
|2|Registration Form|RegisterKB|POST /register-kb|Create/Update KB metadata|
|3|Add Sources|UpdateKB|POST /update-kb|Generate upload URLs, Add S3 buckets|
|4|KB Details|GetKB|GET /get-kb?KbId=...|Show KB details + sources|
|5|KB Details|UpdateKB|POST /update-kb|Remove sources|


## Comments

### Comment Thread 1 {#comment-1}

> Redirect

Nitish Sekar: NIT: Render the soft-landing page. No redirects involved
👍 1

### Comment Thread 2 {#comment-2}

> Do we want to only use Tenant Level Access Control for the self-service portal?

Nitish Sekar: For the time being, yes. We're building this solution to bridge the gap that currently exists between us and non-tech stakeholders manually uploading docs to Quick Suite. We do not know the eventual engagement with this application, and the shelf life for it. So we don't need the perfect access control mechanism. We can let anyone upload docs to any "KB", but they shouldn't be able to delete documentation. As admins, we'd have the guardrail to remove docs and fix the KB if necessary.
👍 1

### Comment Thread 3 {#comment-3}

> /update-kb

Nitish Sekar: Q. Should we just have a `create-presigned-url` API, similar to LADMS? Semantically, it doesn't make sense for `update-kb` to do this.

Vaibhav Tyagi: we can have but the purpose of update-kb is not limited to adding files to s3 but also to add metadata to the ddb. And even to delete. Thats why its better to use update-kb api

### Comment Thread 4 {#comment-4}

> sessionStorage

Nitish Sekar: As discussed in the backend doc review, we prefer query param or navigate state over session storage to persist `kbId`
👍 1


### Other Comments

> Thread 1

Nitish Sekar: Is having these many granular permissions required? From what I see, you can consolidate these into 3 operations: View KBs (read-only), Edit KBs, Delete KBs.

You could consolidate edit and delete, but having that granularity would be required to avoid inadvertent deletes.

Too many operations would result in increased `GetUserPermissions` latency.

Vaibhav Tyagi: I was thinking of having only two operations: edit/delete and view. A person with edit permission can even delete. So, only two level of permissions.

---

> Thread 2

Nitish Sekar: NIT: Let's not use the word "federated" here, as it might not mean anything to our stakeholders.
👍 1

---

> Thread 3

Nitish Sekar: As discussed in the backend doc, no JSON or XML

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | lUZ4AWbZuZ1P |
