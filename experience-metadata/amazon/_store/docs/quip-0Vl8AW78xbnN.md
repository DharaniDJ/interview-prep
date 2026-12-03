# Federated KB’s Self Service Portal Bug Bash

| Field | Value |
|---|---|
| Type | Quip document |
| ID | 0Vl8AW78xbnN |
| Project | Federated KB |
| Words | 3195 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- Overview
- Pre-Requisites
- Out Of Scope
- Test Cases & Expected Behaviors:
- 1. Admin Console Landing Page
- 2. KB Dashboard (ListKBs API)
- 3. KB Registration (RegisterKB API)
- 4. Add Sources (File Upload - UpdateKB API)
- 5. KB Detail Page (GetKB API)
- 6. KB Metadata Edit
- 7. Source Deletion
- 8. Upload Status Detection
- 9. Ingestion Status Lifecycle
- 10. End-to-End Flows
- 11. Navigation & Breadcrumbs
- 12. Weblab Gating
- 13. Parker KB Metadata (Backend Verification)
- Bug Reported

## Content

## Overview
Conducting bug bash for the Federated KB’s Self Service Portal. Goal is to identify any bugs or issues in the self service portal for Federated KB’s for Parker. You can refer to the Design Document for more information: Federated Data Sources - Low Level Design [Quip doc lUZ4AWbZuZ1P]
## Pre-Requisites
* Install NeoWeblab extension on your browser: [wiki: NeoWeblab]
* Configure override: `REGISTER\_KB\_1384775`
## Out Of Scope
* Access Control of the portal is out of scope for the scope of this bug bash.
## **Test Cases & Expected Behaviors:**
## **1. Admin Console Landing Page**
||A|B|C|D|
|---|---|---|---|---|
|1|**#**|**Test Case**|**Steps**|**Expected Result**|
|2|1.1|Admin landing page loads|Navigate to `/admin/home`|Two cards displayed: Console Registry and Knowledge Base|
|3|1.2|KB card navigates to dashboard|Click Knowledge Base card|Navigates to `/admin/home/knowledge-base`|
|4|1.3|Console Registry card navigates|Click Console Registry card|Navigates to `/admin/home/onboard`|

## **2. KB Dashboard (ListKBs API)**
||A|B|C|D|
|---|---|---|---|---|
|1|**#**|**Test Case**|**Steps**|**Expected Result**|
|2|2.1|Dashboard loads with KBs if authorized|Navigate to `/admin/home/knowledge-base`|Table shows all registered KBs with columns: KB Name, Team,  Domain, Created By, Last Updated|
|3|2.2|Empty state|No KBs registered|Table shows empty state message|
|4|2.3|Register New KB button visible|Load dashboard|"Register New KB" button is visible|
|5|2.4|Click KB row navigates to detail|Click on a KB row|Navigates to `/admin/home/knowledge-base/details?kb-id={kbId}`|

## **3. KB Registration (RegisterKB API)**
||A|B|C|D|
|---|---|---|---|---|
|1|**#**|**Test Case**|**Steps**|**Expected Result**|
|2|3.1|Form loads with empty fields|Navigate to register KB page|All fields empty: Team Name, KB Name, Domain (dropdown),  Description, Source URL|
|3|3.2|Required field validation|Submit form with empty fields|Validation errors shown for all required fields|
|4|3.3|Successful registration|Fill all fields, click Submit|RegisterKB API called with action=Create, navigates to Add  Sources page with kbId|
|5|3.4|Domain dropdown options|Click Domain dropdown|Shows: Tax, Payments, Legal, Accounting, HR, Engineering,  Operations, Other|
|6|3.5|API error shows toast|RegisterKB API fails|Error toast displayed, stays on form|
|7|3.6|Cancel navigates back|Click Cancel|Navigates back to KB dashboard|

## **4. Add Sources (File Upload - UpdateKB API)**
||A|B|C|D|
|---|---|---|---|---|
|1|**#**|**Test Case**|**Steps**|**Expected Result**|
|2|4.1|Page loads with one file entry|Navigate to Add Sources|One file entry card shown with file input, Source URL, and Tags  fields|
|3|4.2|Add another file|Click "Add another file"|New file entry card appended|
|4|4.3|Remove file entry|Click trash icon on file card|File entry removed (only visible when >1 entries)|
|5|4.4|File name validation — valid|Select file named `report\_2026.pdf`|No error shown|
|6|4.5|File name validation — invalid|Select file named `my report  \(1\).pdf`|"File name contains invalid characters..." and form  submission blocked|
|7|4.6|File name validation — allowed chars|Select file with name using `A-Z`, `a-z`, `0-9`, `\_`, `.`, `-`|No error shown|
|8|4.7|Successful upload flow|Select valid file, fill tags, click Submit|1. GenerateUploadUrl API called per file  
2. File uploaded to pre-signed URL  
3. Navigates to KB detail page|
|9|4.8|Tags field accepts comma-separated|Enter "tax, faq, 2026" in tags|Tags stored correctly|
|10|4.9|Source URL optional|Leave Source URL empty, submit|No validation error, submits successfully|
|11|4.1|Multiple files upload|Add 3 files, submit|GenerateUploadUrl called 3 times, all files uploaded|

## **5. KB Detail Page (GetKB API)**
||A|B|C|D|
|---|---|---|---|---|
|1|**#**|**Test Case**|**Steps**|**Expected Result**|
|2|5.1|Detail page loads|Navigate to `/admin/home/knowledge-base/details?kb-id={kbId}`|KB metadata displayed: Team, Domain, Description, Source URL,  Created By, Last Updated|
|3|5.2|Sources table shows files|KB has uploaded sources|Table shows: File Name, Source Type, Tags, Upload Status,  Ingestion Status, Uploaded By, Last Updated, Actions|
|4|5.3|Missing kb-id redirects|Navigate to detail page without `kb-id` param|Redirects to KB dashboard (`/admin/home/knowledge-base`)|
|5|5.4|API error shows toast|GetKB API fails|Error toast displayed|
|6|5.5|Add Files button navigates|Click "Add Files"|Navigates to Add Sources page with kb-id|
|7|5.6|Empty sources state|KB has no sources|Table shows "No data sources added yet."|

## **6. KB Metadata Edit**
||A|B|C|D|
|---|---|---|---|---|
|1|**#**|**Test Case**|**Steps**|**Expected Result**|
|2|6.1|Edit mode toggle|Click "Edit" button|Fields become editable: Team, KB Name, Domain, Description,  Source URL|
|3|6.2|Cancel edit|Click "Cancel" in edit mode|Reverts to view mode with original values|
|4|6.3|Save metadata|Edit fields, click "Save"|RegisterKB API called with action=Update, success toast shown,  view mode restored|
|5|6.4|Save failure|API returns error|Error toast shown, stays in edit mode|
|6|6.5|Domain change|Change domain dropdown in edit mode|New domain value saved on Save|

## **7. Source Deletion**
||A|B|C|D|
|---|---|---|---|---|
|1|**#**|**Test Case**|**Steps**|**Expected Result**|
|2|7.1|Delete button visible for active sources|Source with `uploadStatus=Success`|"Delete 🗑️" shown in Actions column|
|3|7.2|Delete button hidden for deleted sources|Source with `uploadStatus=Deleted` or `Deletion\_Pending`|Actions column shows "-"|
|4|7.3|Delete button hidden for deleting sources|Source with `ingestionStatus=Deleting` or `Deleted`|Actions column shows "-"|
|5|7.4|Successful deletion|Click Delete on active source|1. UpdateKB API called with action=REMOVE_SOURCE  
2. Success toast: "Source deletion initiated."  
3. Source status updates to Deletion_Pending/Deleting|
|6|7.5|Delete failure (null response)|UpdateKB API returns null|Error toast: "Failed to delete source."|
|7|7.6|Delete failure (exception)|UpdateKB API throws exception|Error toast: "Failed to delete source."|
|8|7.7|Concurrent delete guard|Rapidly click Delete twice on same source|Only one API call made (second click ignored)|

## **8. Upload Status Detection**
||A|B|C|D|
|---|---|---|---|---|
|1|**#**|**Test Case**|**Steps**|**Expected Result**|
|2|8.1|Pending within 2 minutes|Source with `uploadStatus=Pending`, `uploadRequestedAt` < 2 min ago|Shows "Pending"|
|3|8.2|Upload failed (stale pending)|Source with `uploadStatus=Pending`, `uploadRequestedAt` > 2 min ago|Shows "Upload Failed"|
|4|8.3|Successful upload|Source with `uploadStatus=Success`|Shows "Success"|

## **9. Ingestion Status Lifecycle**
||A|B|C|D|
|---|---|---|---|---|
|1|**#**|**Test Case**|**Steps**|**Expected Result**|
|2|9.1|Upload complete, ingestion pending|Upload file, refresh page|`uploadStatus=Success`,  ingestionStatus shows Pending|
|3|9.2|Ingestion complete|Full pipeline done|`ingestionStatus=KB\_SYNCED`|

## **10. End-to-End Flows**
||A|B|C|D|
|---|---|---|---|---|
|1|**#**|**Test Case**|**Steps**|**Expected Result**|
|2|10.1|Full registration + upload|1. Register new KB with all fields  
2. Add 2 files with tags  
3. Submit|KB created, files uploaded, sources show as Pending → Success →  KB_SYNCED|
|3|10.2|Upload then delete|1. Upload file  
2. Wait for Success  
3. Delete source|Source transitions: Success → Deletion_Pending → Deleting →  Deleted|
|4|10.3|Edit metadata after creation|1. Register KB  
2. Go to detail  
3. Edit team name + domain  
4. Save|Metadata updated, sources unchanged|
|5|10.4|Re-upload same file name|1. Upload file.pdf  
2. Upload file.pdf again via Add Files|File and metadata overridden (version incremented in backend)|
|6|10.5|Upload binary files|Upload PDF, DOCX files|Files upload successfully, ingestion completes without  MalformedInputException|
|7|10.6|Upload failure recovery|1. Upload file  
2. Simulate network failure (close browser mid-upload)  
3. Refresh after 2 min|Source shows "Upload Failed", user can re-upload via  Add Files|

## **11. Navigation & Breadcrumbs**
||A|B|C|D|
|---|---|---|---|---|
|1|**#**|**Test Case**|**Steps**|**Expected Result**|
|2|11.1|Breadcrumb from detail to KB list|Click "Knowledge Base" breadcrumb on detail page|Navigates to `/admin/home/knowledge-base`|
|3|11.2|Breadcrumb from detail to admin|Click "Admin Console" breadcrumb|Navigates to `/admin/home`|
|4|11.3|Browser back from detail|Press browser back button|Returns to previous page|

## **12. Weblab Gating**
||A|B|C|D|
|---|---|---|---|---|
|1|**#**|**Test Case**|**Steps**|**Expected Result**|
|2|12.1|Treatment (T1) — admin routes|User in T1 for REGISTER_KB_1384775|`/admin/\*` routes  accessible, KB portal visible|
|3|12.2|Control (C) — no admin routes|User in C for REGISTER_KB_1384775|`/admin/\*` routes not  accessible, existing `/onboard/\*` routes work|
|4|12.3|Control — /onboard works|User in C navigates to `/onboard`|Shows existing RegisteredCapabilities page|
|5|12.4|Treatment — /onboard redirects|User in T1 navigates to `/onboard`|RedirectLandingPage shown with link to `/admin/home/onboard`|

## 13. Parker KB Metadata (Backend Verification)
Metadata is built by ``FederatedKbIngestionActivity.buildDocumentMetadata\(\)`` from FederatedKbDatabase records (``KB\_METADATA`` + ``DOCUMENT#``) and stored on ``AssetIngestionDetails.documentMetadata``. This metadata is what Bedrock uses for contextual retrieval augmentation in Parker.
||A|B|C|D|
|---|---|---|---|---|
|1|**#**|**Test Case**|**Steps**|**Expected Result**|
|2|13.1|Domain from KB_METADATA|Upload file to KB with Domain=Tax|``documentMetadata.domain`` = "Tax" (sourced from  KB_METADATA record)|
|3|13.2|TeamName from KB_METADATA|Upload file to KB with TeamName=TaxTeam|``documentMetadata.teamName`` = "TaxTeam" (sourced  from KB_METADATA record)|
|4|13.3|File-level sourceUrl used|Upload file with per-file sourceUrl set|``documentMetadata.sourceUrl`` = file-level sourceUrl (not  KB-level)|
|5|13.4|KB-level sourceUrl fallback|Upload file without per-file sourceUrl|``documentMetadata.sourceUrl`` = KB_METADATA sourceUrl  (fallback)|
|6|13.5|Tags from DOCUMENT# record|Upload file with tags=["tax", "faq"]|``documentMetadata.tags`` = ["tax",  "faq"] (sourced from DOCUMENT# record)|
|7|13.6|sourceType hardcoded|Upload any manual file|``documentMetadata.sourceType`` = "manual_upload"|
|8|13.7|documentType hardcoded|Upload any manual file|``documentMetadata.documentType`` = "FEDERATED_KB"|
|9|13.8|Metadata not null on AssetIngestionDetails|Upload file, check AssetIngestionDetails DDB|``documentMetadata`` field is populated (not null —  previously caused NPE in DataPreprocessor)|
|10|13.9|Metadata survives full pipeline|Upload file, wait for KB_SYNCED|Verify  metadata persists through DataPreprocessor → DataSynchronizer → Bedrock sync|
|11|13.1|Metadata after re-upload|Re-upload same file with different tags|``documentMetadata.tags`` reflects new tags, not old ones|
|12|13.11|Correct Bedrock data source|Upload file, check DataSynchronizer routing|File  routed to Federated KB data source (Beta: ``QP4MJ7U7NV``, Prod: ``OEAYFXCNYJ``), not default or service doc data source|
|13|13.12|Correct S3 bucket routing|Upload file, check DataPreprocessor output|Processed  file written to ``FederatedKbProcessedBucket``, not ``processed-asset-data-store-bucket``|

How to Verify
Pipeline: [pipeline DigitalCentralDataIngestionJavaLambda]
* **DDB: **Check ``AssetIngestionDetails`` table for ``serviceId=Sheet15!B15+Sheet15!B6+Sheet15!B15+Sheet15!B6+Sheet15!B14+Sheet15!B6+Sheet15!A15+Sheet15!D15+Sheet15!D6+Sheet15!A14+Sheet15!A15+{kbId}``, ``source=DOCUMENT#{fileName}`` — inspect ``documentMetadata`` field
* To get KbID refer to `FederatedKbDDB`
* **S3: **Check `FederatedKbProcessedBucket` for processed file at expected path `{KbId}/manual-upload/{fileName}`
* **Bedrock: **Query Parker with a question related to the uploaded document content
## Bug Reported
|#|Use Case/Scenario|KbId(If Applicable)|Screenshot|Issue Type|Found By|Fix Status|Comments|Priority|
|---|---|---|---|---|---|---|---|---|
|1|On admin console page the cards for UI console registry and Federated KB's Portal is of different sizes|N/A|[image: image.png]|Bug|vibhuvt|Fixed|​|P0|
|2|Hitting [Digital Central beta page /admin] renders an empty page|57ae01cc-0400-4de5-8f06-011ee6a41130|​|Potential Bug|nitsekar|Fixed|will remove it from mons  
RR: Now we see "You are not lost" page.|P0|
|3|Breadcrumb missing link to capabilities page|57ae01cc-0400-4de5-8f06-011ee6a41130|[image: Screenshot 2026-04-16 at 11.20.02 AM.png]|Bug|nitsekar|Fixed|​|P0|
|4|Should we add validation on the Team Reference Link?|158cf729-042a-4c32-9ae7-25e813f6bed9|[image: image.png]|Bug|sindhugi|Fixed|Clicking on the link here redirected me to - [Digital Central beta page /admin/home/knowledge-base/test]|P0|
|5|Required field validation message missing for Domain dropdown|​|[image: image.png]|Nice to Have|hankaizy|Fixed|RR: Fixed.|P1|
|6|sorting based on knowledge base name is not working as expected|​|[image: Screenshot 2026-04-16 at 11.25.23 AM.png]|Potential Bug|nvchinta|Fixed|RR: Fixed|P1|
|7|Refresh button on KB page Data sources section to see updated ingestion status|​|​|Nice to Have|sawdan|Fixed|RR: Fixed|P1|
|8|Enums or tags to replace source type with _|57ae01cc-0400-4de5-8f06-011ee6a41130|[image: Screenshot 2026-04-16 at 11.26.56 AM.png]|Nice to Have|nitsekar|​|​|P1|
|9|KB is not able to sync certain file types / we don't want to sync certain file types ie. xml or webp.|564ed590-bfbb-4c06-9a9c-430ebd5657c7|[image: Screenshot 2026-04-16 at 11.31.40 AM.png]|Potential Bug|aronlin|Fixed|RR: Fixed. now we expect only PDF, Txt, MD, docx, json. CSV is not accepted.|P0|
|10|If I upload the same docname again it replaces the current file. Should we add a toast that we are going to get replaced|​|​|Nice to Have|sindhugi|​|RR: this is expected.|P1|
|11|If your team reference link is not a full URL with http://, it will just use the local route instead. ie. if my team url is `test`, it routes me to [Digital Central beta page /admin/home/knowledge-base/test]|564ed590-bfbb-4c06-9a9c-430ebd5657c7|​|Duplicate|aronlin|Fixed|RR: we show error saying only urls are accepted.|N/A|
|12|Missing validations on edit|158cf729-042a-4c32-9ae7-25e813f6bed9|[image: image.png]|Bug|sindhugi|Fixed|i was able to edit fields to empty values  
  
RR: Edit is not part of phase 1. we can no longer see edit button.|P0|
|13|Editing the team link after a document has been synced doesn't update the metadata for existing docs|57ae01cc-0400-4de5-8f06-011ee6a41130|​|Bug|nitsekar|Fixed|RR: Edit is not part of phase 1. we can no longer see edit button.|P0|
|14|Maybe add a confirmation after clicking delete. Prevents accidental deletion|​|​|Nice to Have|sawdan|Fixed|RR: We now see confirmation for delete.|P0|
|15|1. Can't upload multiple files at the same time, new file selected will always replace existing uploaded file. 2. After uploaded a file, when we refresh the page, the uploaded file disappeared. 3. we can only upload one file at one time, that says after we click upload Files, the page will go to the knowlege base|kb-id=cdde7dfd-87fb-46ed-9a66-1b94fcbf3d66|​|Potential Bug|jianyume|​|if we upload a file we had uploaded earlier, that triggers a update event. Which means it will ovverride. So this is expected behaviour.|N/A|
|16|Incosistent enums for sync status. Goes from Pending to KB_SYNCED|​|[image: Screenshot 2026-04-16 at 11.39.18 AM.png]|Potential Bug|nitsekar|Fixed|​|P0|
|17|putting a wrong kb-id gives me infinite amout of error toasts|​|[image: image.png]|Bug|hankaizy|Fixed|RR: We now see only 1 message stating the error in getting KB.|P0|
|18|Need validations on editing knowledgebase metadata|​|[image: Screenshot 2026-04-16 at 11.40.03 AM.png]|Bug|dbalam|Fixed|RR: Edit is not part of phase 1. we can no longer see edit button.|P0|
|19|after the kb has been created, I can edit the KB and remove all information. Maybe we should make the KB name not editable|​|[image: Screenshot 2026-04-16 at 11.40.12 AM.png]|Duplicate|jinzhaof|Fixed|RR: Edit is not part of phase 1. we can no longer see edit button.|N/A|
|20|Weblab gating component can be updated to render a 404 or some softlanding if you're in C treatment. Currently, we show a blank screen|​|​|Nice to Have|nitsekar|​|​|P1|
|21|file name with special characters defaults to underscore, for example, finance$$$stuff.txt|​|[image: Screenshot 2026-04-16 at 11.41.13 AM.png]|Potential Bug|sawdan|​|This is done because for any special characters the s3 upload fails so we replace it with _|P1|
|22|Disable Create Knowledge Base button until validations are successful|​|​|Nice to Have|sindhugi|Fixed|RR: Create button is disabled|P1|
|23|Display text for delete pending seems like an enum. Can it just be Delete Pending? And should the enum of manual_upload be displayed in this manner as well?|​|[image: image.png]|Nice to Have|aronlin|​|​|P1|
|24|When create the KB, the team name, knwolege base name, domain etc should not be empty. But when editing, we can make them empty, and the end result is that that KB won't be clickable in the KB dashboard.|kb-id=cdde7dfd-87fb-46ed-9a66-1b94fcbf3d66|[image: Screenshot 2026-04-16 at 11.49.54 AM.png]|Bug|jianyume|Fixed|RR: Edit is not part of phase 1. we can no longer see edit button.|P0|
|25|We should add validations to the "Tags" field|​|[image: Screenshot 2026-04-16 at 11.45.11 AM.png]|Nice to Have|dbalam|​|​|P1|
|26|We have Team as free text. Since we already have domain, can we enforce validations on team input?|​|​|Nice to Have|sawdan|​|This can be done client side by calling this API - [bindles page] you'll see a list of matches. If the team name input is not exact, we can throw a validation error client side or load suggestions based on that API response. Another suggestion is changing "Team" to "Owner" and having an owner type such as "LDAP, POSIX, or Team"|P1|
|27|Deleting a file while in upload pending, shoes parker ingestion status as Error.|​|[image: Screenshot 2026-04-16 at 11.47.17 AM.png]|Potential Bug|dbalam|Fixed|RR: We dont see delete link till parker ingestion is completed.|P0|
|28|After adding a file, can we redirect to the specific kb page instead of the dashboard?|​|​|Nice to Have|sindhugi|Fixed|RR: We are redirected to KB details page.|P0|
|29|We can pobably have the Add Files button inline with DataSources|​|​|Nice to Have|dbalam|​|​|P1|
|30|After uploading the files user should be rerouted to the knowledgebase page currently ite being routed to dashboard|​|​|Duplicate|dbalam|Fixed|​|N/A|
|31|Should we display both upload status and ingestion status? or simply on status named as: Parker KB Sync Status|​|​|Nice to Have|vibhuvt|​|​|P1|

​


## Links found

| Kind | ID or name |
|---|---|
| Quip doc | lUZ4AWbZuZ1P |
| Pipeline | DigitalCentralDataIngestionJavaLambda |
