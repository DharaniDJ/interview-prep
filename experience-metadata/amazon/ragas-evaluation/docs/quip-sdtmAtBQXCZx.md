# RAGAS Evaluation Metrics Overview After Service Document Sync

| Field | Value |
|---|---|
| Type | Quip document |
| ID | sdtmAtBQXCZx |
| Project | RAGAS gate |
| Words | 14171 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

  - Old vs New – Answer Relevancy & Answer Correctness
- Comments
  - Other Comments

## Content

After syncing the latest service documents into the knowledge base, we re-evaluated all 15 queries. Below are the new metrics for each query, along with a detailed per-question comparison of answer relevancy and answer correctness versus the previous evaluation. This comparison highlights how the updated knowledge base influenced scoring outcomes across individual questions.
||A|B|C|D|E|F|G|
|---|---|---|---|---|---|---|---|
|1|user_input|response|faithfulness|context_precision|context_recall|answer_relevancy|answer_correctness|
|2|how do I launch a new digital  subscription?|To launch a new digital subscription, you'll use the Launch Acceleration (LA) console within the Digital Central platform. Here's the process:  
  
 <b>Pre-requisites:</b>  
 Before starting, ensure you have completed General Ledger (GL) creation with your finance partners. This includes setting up GLPL (General Ledger Product Line), GLPG (General Ledger Product Group), and GLPG Text. Note that GL creation can take up to 3 months and is not handled by Digital Acceleration.  
  
 <b>Launch Process Steps:</b>  
  
 1. <b>Launch Initiation:</b> Create a new launch in Digital Central with basic business information including:  
 - Business information  
 - Country of launch  
 - Target marketplace(s)  
 - Launch date (must be in the future)  
 - Team email for notifications  
  
 2. <b>Requirements Collection:</b> Complete the launch requirements form with subscription details, including subscription benefits description  
  
 3. <b>BRD Review and Approval:</b> Share the Business Requirements Document with stakeholders for review  
  
 4. <b>Tax and Accounting Requirements:</b> Generate Tax Requirement Documents (TRD), Accounting Requirement Documents (ARD), and related files  
  
 5. <b>System Onboarding:</b> Complete onboarding to various DA systems, tax systems, and accounting systems  
  
 6. <b>User Acceptance Testing (UAT):</b> Validate all functionality through testing  
  
 7. <b>Launch:</b> Deploy to production and go live  
  
 The Launch Acceleration application supports launching web subscriptions (1P) sold on Amazon.com and In-App Purchase (IAP) subscriptions for Apple iOS and Google Android platforms. The system is designed as a self-service console to streamline the complex launch process and aims to enable launches in under one week without requiring SDE effort from clients.|1|1|1|0.81311|0.89234|
|3|what types of products can I launch using  launch acceleration?|Based on the information available, Launch Acceleration supports launching the following types of digital products:  
  
 <b>Digital Subscriptions:</b>  
 1. <b>Web Subscriptions (1P):</b> Digital subscriptions sold on Amazon.com  
 2. <b>In-App Purchase (IAP) Subscriptions:</b> Digital subscriptions sold through mobile applications on Apple (iOS) and Google (Android) platforms  
  
 The Launch Acceleration application is specifically designed as a one-stop shop for business clients to launch new digital products, with a focus on subscriptions, a la carte (ALC) products, and bundles across various channels and global marketplaces.  
  
 Currently, Launch Acceleration supports <b>B2C (Business to Customer)</b> business types, while B2B (Business to Business) is not currently supported.  
  
 The platform aims to enable digital client product managers to launch these digital products to any channel (such as Amazon website or in-app purchase) and anywhere in the world in under one week, without requiring significant development effort from clients or Digital Acceleration.|1|0.25|1|0.80984|0.66516|
|4|what is the tax process involved in  launching a new digital product?|The tax process for launching a  new digital product involves several key steps:  
  
  <b>1. Seller of Record (SOR) Approval</b>  
  After submitting your launch requirements through Digital Central, an  automated approval request is sent to the tax planning team for SOR  selection. The SOR is the legal entity responsible for selling goods and  services and handling associated taxes. Many subsequent tax and accounting  actions depend on this approval.  
  
  <b>2. Tax Planning Process</b>  
  - The tax planning team requires an intake request to allocate resources  for Tax Requirements Document (TRD) creation  
  - Digital Central sends an automated request for approving the product tax  classification  
  - Once SOR and product classification are approved, the tax planning team  creates the TRD  
  
  <b>3. TRD Creation Timeline</b>  
  - <b>Standard features:</b> TRD creation takes less than 2  weeks because standard requirement TRDs are templatized  
  - <b>Non-standard features:</b> The tax team reviews these for  tax implications and updates the TRD accordingly, which may require  additional onboarding not tracked in Digital Central  
  
  <b>4. Tax Onboarding</b>  
  After TRD creation:  
  - A request is sent to the tax engine team, which may create a Tax Engine  Business Specification (TEBS) document  
  - The tax team completes deployment to Tacoma (tax calculation engine)  through AIM intake  
  - For specific marketplaces like Mexico, India, and Brazil, additional tax  invoicing system onboarding is required via a separate SIM intake  
  
  <b>Note for IAP Subscriptions:</b> For In-App Purchase subscriptions,  Apple and Google often handle tax calculations in many marketplaces. In these  cases, a full TRD and tax onboarding to Amazon systems may not be required,  but tax approval is still obtained for every launch.|1|1|1|0.9427|0.953|
|5|what are the accounting artifacts  required to launch a new digital product?|To launch a new digital product,  you need two accounting artifacts:  
  
  1. <strong>Accounting Requirements Documents (ARD)</strong> -  This document contains the accounting requirements that are automatically  generated from your business requirements and features/configurations.  
  
  2. <strong>Journal Entry Mapping (JEM) files</strong> - These  are Excel files from accounting and/or finance teams that ensure entries in  the General Ledger (GL) are written correctly and serve as the foundation for  Amazon's accounting automation. They contain accounting use cases and  business requirements.  
  
  Both ARD and JEM files can be created using the ReGen Console, where you  create a new launch project, select relevant accounting use cases (AUC), and  start the process to generate these artifacts. Once your SOR is approved,  Digital Central automates the ARD generation, and the accounting FBI point of  contact reviews and approves both the ARD and JEM files before you can  proceed with your launch.|1|1|1|0.98147|0.73202|
|6|what are the steps I need to take before  I can start a new digital subscription launch?|Before you can start a new digital  subscription launch, you need to complete these key pre-requisites:  
  
  <b>General Ledger (GL) Creation</b> - This is the most critical  step and must be completed with your finance partners before beginning the  launch process. You'll need:  
  
  1. <b>GLPL (General Ledger Product Line)</b> - A four-character  code used to track revenue and cost by product or service type  
  2. <b>GLPG (General Ledger Product Group)</b> - A grouping that  distinguishes your product and maps to the GLPL  
  3. <b>GLPG Text</b> - Usually prefixed with 'gl_' (example:  gl_digital_music)  
  
  Important considerations for GL setup:  
  - This process can take up to 3 months and requires creation and setup in  multiple systems  
  - GL creation is not handled by Digital Acceleration (DA) or Digital  Central  
  - You should begin this process early as it's not included in the standard  onboarding timeline  
  - If you believe your business requires a new GLPG, start the process  immediately  
  - Re-using an existing GLPG may have complications, so ensure the product  or service type aligns properly  
  
  <b>Additional Preparation</b>  
  - Ensure you have your business information ready  
  - Determine your target marketplace(s) and country of launch  
  - Set your target launch date (must be in the future)  
  - Have your team email ready for notifications  
  
  Once these pre-requisites are in place, you can begin the actual launch  process in Digital Central, which follows a structured 7-step process from  launch initiation through production deployment.|0.9|0.5|1|0.83957|0.87042|
|7|what is the difference between GLPG and  GLPL?|GLPG (General Ledger Product  Group) and GLPL (General Ledger Product Line) are both components of Amazon's  accounting system, but they serve different purposes:  
  
  <b>GLPL (General Ledger Product Line):</b>  
  - A four-character code used in the seven-segment accounting string  
  - Has direct financial implications for recording financial activity  
  - Used to track revenue and cost of sales by product or service type  
  - Represents a group of products that are managed together  
  - New product lines are created only if they will be reviewed at the SVP  level  
  - Required for ASIN activity to be translated into financial activity  recorded in the general ledger  
  
  <b>GLPG (General Ledger Product Group):</b>  
  - A distinct product grouping that distinguishes different types of  products (like Echo devices from watches or video games)  
  - More technical in nature and used for systems  
  - Maps to a GLPL (this mapping is required)  
  - Has an associated GLPG Text that's usually prefixed with 'gl_' (example:  gl_digital_music)  
  
  The key relationship is that a GLPG must be mapped to a GLPL at the time of  setup. GLPG setup can take up to 3 months since it requires creation and  setup in multiple systems. Both are essential prerequisites for launching  digital subscriptions, and many dependencies in the DA onboarding process  require these values.|1|​|1|0.78947|0.81354|
|8|how long does it take to set up a new  GLPL?|GLPG setup may take up to 3 months  and requires creation and setup in multiple systems. If you believe your  business requires a new GLPG, you should begin the process early since many  dependencies in the DA onboarding process require these values.  
  
  It's important to note that GL creation is not handled by Digital  Acceleration (DA) or Digital Central - this process must be completed with  finance partners and is not included in the standard onboarding timeline.|1|1|1|0.72495|1|
|9|what is a payment preference name?|A Payment Preference Name  identifies a pre-set default payment method configuration for customers to  use in future payment operations like charges, refunds, or disbursements. For  businesses embarking on their initial launch into the digital marketplace -  for example, if Amazon acquired a company like Wondery and Wondery wants to  sell subscriptions on Amazon - it's essential to establish their payment  preference name and type.  
  
  Here are some important points about Payment Preference Name onboarding:  
  
  ‚Ä¢ Payment Preference Name onboarding is completed through a separate  onboarding process via PayStation  
  ‚Ä¢ It takes 2-3 months to complete  
  ‚Ä¢ It can be started in parallel with other processes - clients don't need  to wait for the completion of their business requirement document (BRD) to  initiate the creation of their business name, payment preference name, and  type  
  ‚Ä¢ Many DA system onboarding steps depend on the payment preference name  and type|1|1|1|0.78658|0.99825|
|10|how can I tell if my digital product  launch is standard or non-standard?|A digital product launch is  categorized as <strong>Standard</strong> if it meets ALL of these  criteria:  
  
  1. <strong>Targets a Standard Marketplace</strong> - Currently  supported standard marketplaces include:  
  ‚Ä¢ US  
  ‚Ä¢ Australia (serves both  Australia and New Zealand)  
  ‚Ä¢ EU9 (Germany, France, Italy,  Spain, Netherlands, UK, Belgium, Poland, and Sweden)  
  ‚Ä¢ Japan  
  ‚Ä¢ Canada  
  ‚Ä¢ Mexico  
  
  2. <strong>Uses an Approved Seller of Record (SOR)</strong> -  Must use pre-approved SORs with existing tax forms and bank letters for  payment and tax onboarding  
  
  3. <strong>Implements Standard DA Features</strong> - Only uses  features that require minimal effort (less than 2 weeks) with pre-defined  accounting, tax requirements, and test plans  
  
  4. <strong>Utilizes Standard Payment Methods</strong> - Uses  approved payment methods for each marketplace (primarily credit/debit cards  and bank transfers)  
  
  5. <strong>Business-to-Customer (B2C) business type</strong> -  Currently only B2C launches are supported as standard  
  
  Your launch becomes <strong>Non-Standard</strong> if it deviates  from any of these standard elements, such as:  
  ‚Ä¢ Using a non-standard marketplace  
  ‚Ä¢ Opting for a non-standard seller of record  
  ‚Ä¢ Requiring workflows currently not supported  
  ‚Ä¢ Adopting non-standard DA features  
  ‚Ä¢ Using non-standard payment methods  
  ‚Ä¢ Requesting new features or significant modifications  
  
  The key benefit of standard launches is a guaranteed 15-week timeline from  requirements submission to launch. Non-standard launches may require  extensive evaluation, manual configurations, and cannot guarantee this  timeline.|0.96875|0.83333|1|0.82005|0.93603|
|11|can I use the SOR 'Servicios Comerciales  Amazon Mexico S. de R.L. de C.V' in Mexico?|Yes, you can use the SOR 'Servicios Comerciales Amazon Mexico S. de R.L. de C.V' in Mexico. This is actually the standard SOR for the Mexico marketplace, referred to as SAM/SCAM (Servicios Comerciales Amazon Mexico) in the documentation.  
  
  
  
  
  
  
However, keep in mind that you cannot choose an SOR based on your preference - it's a tax decision. If you've previously launched a digital product in Mexico, you can use the same SOR. Otherwise, the tax team determines the appropriate SOR for your specific launch based on business operations, offering, and regulatory requirements.|0.63636|1|0.8|0.99926|0.83671|
|12|Is India a standard marketplace in Launch  Acceleration (LA)?|No, India is not a standard  marketplace in Launch Acceleration (LA).   
  
  The standard marketplaces currently supported by LA are:  
  
  ‚Ä¢ US  
  ‚Ä¢ Australia (serves both Australia and New Zealand)  
  ‚Ä¢ EU9 (includes Germany, France, Italy, Spain, Netherlands, UK, Belgium,  Poland, and Sweden)  
  ‚Ä¢ Japan  
  ‚Ä¢ Canada  
  ‚Ä¢ Mexico  
  
  Since India is not included in this list of standard marketplaces, any  launch targeting India would be classified as a non-standard launch, which  means it would deviate from the standard elements and require additional  handling with potentially longer timelines than the guaranteed 15-week SLA  for standard launches.|1|0.83333|1|1|0.86396|
|13|is a TRD required for launching IAP  subscriptions?|For IAP (In-App Purchase)  subscriptions, a full TRD and tax onboarding to Amazon systems may not be  required in many marketplaces, since Apple and Google handle tax calculations  in these cases. However, tax approval is still obtained for every launch.  
  
  In some cases, the tax team provides testing scenarios for pre-launch  validation even when a full TRD isn't needed. The specific requirements  depend on the marketplace where you're launching the IAP subscription.|0.75|0.25|1|0.71979|0.86664|
|14|what is the difference between ARK and  Axon?|ARK and Axon are both financial  record keeping systems used by Amazon's digital businesses, but they  represent different generations of technology:  
  
  <b>Axon (Legacy System):</b>  
  Axon is the legacy financial record keeping orchestrator that combines  business events and self-service tenant rules. It's a system where business  tech teams are responsible for writing configurations that instruct which  financially significant events to listen to and what journal entries should be  created. This self-service approach led to configuration and system  proliferation across digital businesses. Axon uses the FLASH platform for  mapping business events to financial journal entry mappings (JEMs) and  requires more technical expertise and management from the client side.  
  
  <b>ARK (Next-Generation System):</b>  
  ARK is a next-generation multi-tenant system built by Digital Acceleration  for automating Financial Record Keeping for Amazon Digital businesses. It consumes  data from Amazon Digital's business systems of record (DOWEN, SUBEN, Caspian)  and transforms this data into accounting entries in Amazon's Financial  Systems. ARK abstracts onboarding to downstream systems like Flash and PSAA  for payment accounting, provides reconciliation dashboards (R4A) for tracking  stock transactions, and offers robust failure tracking and redriving  capabilities. It can handle data volumes comparable to current FRK systems  (hundreds of millions of transactions per day).  
  
  <b>Migration Timeline:</b>  
  Amazon is actively migrating all digital businesses from Axon to ARK, with  the goal of completing this migration by the end of 2026 or early 2027. New  businesses and those already migrated are onboarded automatically through  Digital Central without manual effort, while businesses still on Axon must  complete onboarding manually through a SIM intake process.|1|1|1|0.76976|0.80213|
|15|should I onboard onto Axon or ARK for my  digital subscription?|Based on the current migration  timeline, you should onboard onto ARK rather than Axon. Here's why:  
  
  ARK is the next-generation multi-tenant system that Digital Acceleration  built specifically for automating Financial Record Keeping for Amazon Digital  businesses. It offers several advantages over the legacy Axon system:  
  
  - New businesses and those already migrated from Axon are onboarded  automatically through Digital Central without manual effort  
  - It provides better scalability and can handle hundreds of millions of  transactions per day  
  - It includes built-in reconciliation dashboards (R4A) for tracking stock  transactions  
  - It offers robust failure tracking and redriving capabilities  
  - It abstracts onboarding to downstream systems like Flash and PSAA  
  
  In contrast, Axon is the legacy system that requires manual onboarding  through a SIM intake process, needs more technical expertise and management  from the client side, and requires businesses to own the configuration  process themselves.  
  
  Most importantly, all clients will be migrated from Axon to ARK by the end  of 2026 or early 2027 as part of Amazon's financial systems modernization  efforts. Since you're starting a new digital subscription launch, it makes  sense to go directly with ARK to avoid having to migrate later.|0.80952|0.5|1|0.95089|0.78523|
|16|what are the dependencies to start DA  systems onboarding to launch a new subscription?|Based on the launch process, DA  systems onboarding has specific dependencies that must be completed  first:  
  
  <b>Primary Dependencies:</b>  
  
  1. <b>TRD (Tax Requirement Document) completion</b> - DA system  onboarding occurs "after TRD" and takes approximately 2 weeks once  the TRD process is finished  
  
  2. <b>SOR (System of Record) approval</b> - This is part of the  tax and accounting requirements phase that must be completed before DA  systems onboarding can begin  
  
  <b>Process Flow:</b>  
  The standard timeline shows that DA systems onboarding is scheduled after  the SOR and TRD processes are complete (which take about 2 weeks), and it  runs in parallel with other onboarding activities like FRK onboarding (which  depends on ARD completion).  
  
  <b>Additional Context:</b>  
  For non-standard launches, separate SIM intakes may be required for the DA  team, and manual SDE effort might be expected from clients, which could  affect the dependencies and timeline.  
  
  The 2-week DA systems onboarding period assumes standard web subscriptions  with standard features in standard marketplaces. Non-standard requirements may  extend this timeline and introduce additional dependencies.|0.71429|0.25|1|0.81287|0.47291|

### Old vs New – Answer Relevancy & Answer Correctness
||A|B|C|D|E|F|G|H|I|
|---|---|---|---|---|---|---|---|---|---|
|1|Question|Old Response|New Response|Old Relevance|New Relevance|Relevance Change|Old Correctness|New Correctness|Correctness Change|
|2|how do I launch a new digital  subscription?|To launch a new digital subscription, you'll use the Launch Acceleration (LA) console within the Digital Central platform. Here's the process:  
  
 <b>Prerequisites:</b>  
 Before starting, ensure you have a General Ledger (GL) setup completed with your finance partners. This includes GLPL (General Ledger Product Line) and GLPG (General Ledger Product Group) creation, which can take up to 3 months.  
  
 <b>Launch Process Steps:</b>  
  
 1. <b>Launch Initiation:</b> Create a new launch in Digital Central with basic business information including:  
 - Business information  
 - Country of launch  
 - Target marketplace(s)  
 - Launch date (must be in the future)  
 - Team email for notifications  
  
 2. <b>Requirements Collection:</b> Complete the launch requirements form with subscription details, including subscription benefits description  
  
 3. <b>BRD Review and Approval:</b> Share the Business Requirements Document with stakeholders for review  
  
 4. <b>Tax and Accounting Requirements:</b> Generate Tax Requirement Documents (TRD), Accounting Requirement Documents (ARD), and related files  
  
 5. <b>System Onboarding:</b> Complete onboarding to various DA systems, tax systems, and accounting systems  
  
 6. <b>User Acceptance Testing (UAT):</b> Validate all functionality through testing  
  
 7. <b>Launch:</b> Deploy to production and go live  
  
 The Launch Acceleration application supports launching web subscriptions (1P) sold on Amazon.com and In-App Purchase (IAP) subscriptions for Apple iOS and Google Android platforms. The system is designed as a self-service console to streamline the complex launch process and aims to enable launches in under one week without requiring SDE effort from clients.|To launch a new digital  subscription, you'll use the Launch Acceleration (LA) console within the  Digital Central platform. Here's the process:  
  
  <b>Pre-requisites:</b>  
  Before starting, ensure you have completed General Ledger (GL) creation  with your finance partners. This includes setting up GLPL (General Ledger  Product Line), GLPG (General Ledger Product Group), and GLPG Text. Note that  GL creation can take up to 3 months and is not handled by Digital  Acceleration.  
  
  <b>Launch Process Steps:</b>  
  
  1. <b>Launch Initiation:</b> Create a new launch in Digital  Central with basic business information including:  
  - Business information  
  - Country of launch  
  - Target marketplace(s)  
  - Launch date (must be in the  future)  
  - Team email for  notifications  
  
  2. <b>Requirements Collection:</b> Complete the launch  requirements form with subscription details, including subscription benefits  description  
  
  3. <b>BRD Review and Approval:</b> Share the Business  Requirements Document with stakeholders for review  
  
  4. <b>Tax and Accounting Requirements:</b> Generate Tax  Requirement Documents (TRD), Accounting Requirement Documents (ARD), and  related files  
  
  5. <b>System Onboarding:</b> Complete onboarding to various DA  systems, tax systems, and accounting systems  
  
  6. <b>User Acceptance Testing (UAT):</b> Validate all  functionality through testing  
  
  7. <b>Launch:</b> Deploy to production and go live  
  
  The Launch Acceleration application supports launching web subscriptions  (1P) sold on Amazon.com and In-App Purchase (IAP) subscriptions for Apple iOS  and Google Android platforms. The system is designed as a self-service  console to streamline the complex launch process and aims to enable launches  in under one week without requiring SDE effort from clients.|0.8322|0.8131|🔻 Slightly lower|0.9397|0.8923|🔻 Lower|
|3|what types of products can I launch using  launch acceleration?|Based on the information available, Launch Acceleration supports launching the following types of digital products:  
  
 <b>Digital Subscriptions:</b>  
 1. <b>Web Subscriptions (1P):</b> Digital subscriptions sold directly on Amazon.com  
 2. <b>In-App Purchase (IAP) Subscriptions:</b> Digital subscriptions sold through mobile applications on both Apple (iOS) and Google (Android) platforms  
  
 <b>Other Digital Products:</b>  
 - A la carte (ALC) products  
 - Bundles  
  
 Launch Acceleration is specifically designed as a one-stop shop for business clients to launch new digital products, focusing primarily on subscription-based offerings across web and mobile app channels. The platform aims to enable digital client product managers to launch these products to any channel and anywhere in the world.  
  
 Currently, Launch Acceleration supports <b>B2C (Business to Customer)</b> business types, while B2B (Business to Business) is not currently supported.|Based on the Launch Acceleration  capability, you can launch the following types of digital products:  
  
  <b>Digital Subscriptions:</b>  
  1. <b>Web Subscriptions (1P):</b> Digital subscriptions sold  directly on Amazon.com  
  2. <b>In-App Purchase (IAP) Subscriptions:</b> Digital  subscriptions sold through mobile applications on both Apple (iOS) and Google  (Android) platforms  
  
  <b>Other Digital Products:</b>  
  - A la carte (ALC) products  
  - Bundles  
  
  Launch Acceleration is designed as a one-stop shop for business clients to  launch these new digital products across different channels (Amazon website,  in-app purchase) and globally to various marketplaces. The system currently  supports B2C (Business to Customer) business types, though B2B (Business to  Business) is not currently supported.  
  
  The platform aims to enable digital client product managers to launch these  products in under one week without requiring significant development effort  from clients or Digital Acceleration teams.|0.7375|0.8098|🔺 Higher|0.9628|0.6652|🔻 **Much lower**|
|4|what is the tax process involved in  launching a new digital product?|The tax process for launching a new digital product involves several key steps:  
  
 <b>1. Seller of Record (SOR) Approval</b>  
 After submitting your launch requirements through Digital Central, an automated approval request is sent to the tax planning team for SOR selection. The SOR is the legal entity responsible for selling goods and services and handling associated taxes. Many subsequent tax and accounting actions depend on this approval.  
  
 <b>2. Tax Planning Process</b>  
 - The tax planning team requires an intake request to allocate resources for Tax Requirements Document (TRD) creation  
 - Digital Central sends an automated request for approving the product tax classification  
 - Once SOR and product classification are approved, the tax planning team creates the TRD  
  
 <b>3. TRD Creation Timeline</b>  
 - For standard features: Less than 2 weeks (uses templatized standard requirement TRD)  
 - For non-standard features: Additional time required as the tax team reviews these for tax implications and updates the TRD accordingly  
  
 <b>4. Tax Onboarding</b>  
 After TRD creation:  
 - A request is sent to the tax engine team, which may create a Tax Engine Business Specification (TEBS) document  
 - The tax team completes deployment to Tacoma (tax calculation engine) through AIM intake  
 - For specific marketplaces like Mexico, India, and Brazil, additional tax invoicing system onboarding is required via a separate SIM intake  
  
 <b>Special Note for IAP Subscriptions:</b>  
 For In-App Purchase subscriptions in many marketplaces, Apple and Google handle tax calculations. In these cases, a full TRD and tax onboarding to Amazon systems may not be required, but tax approval is still obtained for every launch.|The tax process for launching a  new digital product involves several key steps:  
  
  <b>1. Seller of Record (SOR) Approval</b>  
  After submitting your launch requirements through Digital Central, an  automated approval request is sent to the tax planning team for SOR  selection. The SOR is the legal entity responsible for selling goods and  services and handling associated taxes. Many subsequent tax and accounting  actions depend on this approval.  
  
  <b>2. Tax Planning Process</b>  
  - The tax planning team requires an intake request to allocate resources  for Tax Requirements Document (TRD) creation  
  - Digital Central sends an automated request for approving the product tax  classification  
  - Once SOR and product classification are approved, the tax planning team  creates the TRD  
  
  <b>3. TRD Creation Timeline</b>  
  - <b>Standard features:</b> TRD creation takes less than 2  weeks because standard requirement TRDs are templatized  
  - <b>Non-standard features:</b> The tax team reviews these for  tax implications and updates the TRD accordingly, which may require  additional onboarding not tracked in Digital Central  
  
  <b>4. Tax Onboarding</b>  
  After TRD creation:  
  - A request is sent to the tax engine team, which may create a Tax Engine  Business Specification (TEBS) document  
  - The tax team completes deployment to Tacoma (tax calculation engine)  through AIM intake  
  - For specific marketplaces like Mexico, India, and Brazil, additional tax  invoicing system onboarding is required via a separate SIM intake  
  
  <b>Note for IAP Subscriptions:</b> For In-App Purchase subscriptions,  Apple and Google often handle tax calculations in many marketplaces. In these  cases, a full TRD and tax onboarding to Amazon systems may not be required,  but tax approval is still obtained for every launch.|0.939|0.9427|🔺 Slightly higher|0.9294|0.953|🔺 Higher|
|5|what are the accounting artifacts  required to launch a new digital product?|To launch a new digital product, you need two accounting artifacts:  
  
 1. <strong>Accounting Requirements Documents (ARD)</strong> - This document contains the accounting requirements converted from business requirements and features/configurations  
  
 2. <strong>Journal Entry Mapping (JEM) files</strong> - These are Excel files from accounting and/or finance teams that ensure entries in the General Ledger (GL) are written correctly, serve as the foundation for Amazon's accounting automation, and contain accounting use cases and business requirements  
  
 Both ARD and JEM files can be created using the ReGen Console, where users create a new launch project and select relevant accounting use cases (AUC) to generate these artifacts. Once the SOR is approved, Digital Central automates the ARD generation using ReGen, and the accounting FBI point of contact reviews and approves both the ARD and JEM files before the launch can proceed.|To launch a new digital product,  you need two accounting artifacts:  
  
  1. <strong>Accounting Requirements Documents (ARD)</strong> -  This document contains the accounting requirements that are automatically  generated from your business requirements and features/configurations.  
  
  2. <strong>Journal Entry Mapping (JEM) files</strong> - These  are Excel files from accounting and/or finance teams that ensure entries in  the General Ledger (GL) are written correctly and serve as the foundation for  Amazon's accounting automation. They contain accounting use cases and  business requirements.  
  
  Both ARD and JEM files can be created using the ReGen Console, where you  create a new launch project, select relevant accounting use cases (AUC), and  start the process to generate these artifacts. Once your SOR is approved,  Digital Central automates the ARD generation, and the accounting FBI point of  contact reviews and approves both the ARD and JEM files before you can  proceed with your launch.|0.9815|0.9815|➖ Same|0.6593|0.732|🔺 Higher|
|6|what are the steps I need to take before  I can start a new digital subscription launch?|Before starting a new digital subscription launch in Digital Central, you need to complete these key prerequisites:  
  
 <b>General Ledger (GL) Creation</b> - This is the most critical step and must be completed with finance partners before beginning the launch process. You'll need:  
  
 1. <b>GLPL (General Ledger Product Line)</b> - A four-character code used to track revenue and cost by product or service type  
 2. <b>GLPG (General Ledger Product Group)</b> - A grouping that distinguishes products and maps to GLPL  
 3. <b>GLPG Text</b> - Usually prefixed with 'gl_' (example: gl_digital_music)  
  
 Important considerations for GL setup:  
 - This process is not handled by Digital Acceleration (DA) or Digital Central  
 - GLPG setup may take up to 3 months as it requires creation and setup in multiple systems  
 - You should begin this process early if your business requires a new GLPG  
 - Re-using an existing GLPG may have complications, so ensure the product or service type matches appropriately  
  
 <b>Merchant Creation</b> - You'll need to create merchant information for payment infrastructure setup. The recommendation is to create a new merchant per GL/Business per Marketplace to ensure proper tax implications and guardrails.  
  
 Once these prerequisites are in place, you can proceed with creating your launch in Digital Central, where you'll provide business information, country of launch, target marketplace(s), launch date, and team email for notifications.|Before you can start a new digital  subscription launch, you need to complete these key pre-requisites:  
  
  <b>General Ledger (GL) Creation</b> - This is the most critical  step and must be completed with your finance partners before beginning the  launch process. You'll need:  
  
  1. <b>GLPL (General Ledger Product Line)</b> - A four-character  code used to track revenue and cost by product or service type  
  2. <b>GLPG (General Ledger Product Group)</b> - A grouping that  distinguishes your product and maps to the GLPL  
  3. <b>GLPG Text</b> - Usually prefixed with 'gl_' (example:  gl_digital_music)  
  
  Important considerations for GL setup:  
  - This process can take up to 3 months and requires creation and setup in  multiple systems  
  - GL creation is not handled by Digital Acceleration (DA) or Digital  Central  
  - You should begin this process early as it's not included in the standard  onboarding timeline  
  - If you believe your business requires a new GLPG, start the process  immediately  
  - Re-using an existing GLPG may have complications, so ensure the product  or service type aligns properly  
  
  <b>Additional Preparation</b>  
  - Ensure you have your business information ready  
  - Determine your target marketplace(s) and country of launch  
  - Set your target launch date (must be in the future)  
  - Have your team email ready for notifications  
  
  Once these pre-requisites are in place, you can begin the actual launch  process in Digital Central, which follows a structured 7-step process from  launch initiation through production deployment.|0.8074|0.8396|🔺 Higher|0.8839|0.8704|🔻 Slightly lower|
|7|what is the difference between GLPG and  GLPL?|GLPG and GLPL are both components of Amazon's financial accounting system, but they serve different purposes:  
  
 <b>GLPL (General Ledger Product Line)</b> is a four-character code used as an element of the seven-segment accounting string. It has direct financial implications for recording financial activity and is used to track revenue and cost of sales by product or service type. GLPL represents a group of products that are managed together and new product lines are created only if they will be reviewed at the SVP level.  
  
 <b>GLPG (General Ledger Product Group)</b> is a distinct product grouping that distinguishes different types of products (like Echo devices from watches or video games). It's more technical and used for systems purposes. GLPG must be mapped to a GLPL at the time of setup, which is required for ASIN activity to be translated into financial activity recorded in the general ledger.  
  
 The key relationship is that GLPG maps to GLPL - the GLPG serves as a technical grouping mechanism while GLPL is the actual financial tracking code used in accounting strings. GLPG setup can take up to 3 months since it requires creation and setup in multiple systems.|GLPG (General Ledger Product  Group) and GLPL (General Ledger Product Line) are both components of Amazon's  accounting system, but they serve different purposes:  
  
  <b>GLPL (General Ledger Product Line):</b>  
  - A four-character code used in the seven-segment accounting string  
  - Has direct financial implications for recording financial activity  
  - Used to track revenue and cost of sales by product or service type  
  - Represents a group of products that are managed together  
  - New product lines are created only if they will be reviewed at the SVP  level  
  - Required for ASIN activity to be translated into financial activity  recorded in the general ledger  
  
  <b>GLPG (General Ledger Product Group):</b>  
  - A distinct product grouping that distinguishes different types of  products (like Echo devices from watches or video games)  
  - More technical in nature and used for systems  
  - Maps to a GLPL (this mapping is required)  
  - Has an associated GLPG Text that's usually prefixed with 'gl_' (example:  gl_digital_music)  
  
  The key relationship is that a GLPG must be mapped to a GLPL at the time of  setup. GLPG setup can take up to 3 months since it requires creation and  setup in multiple systems. Both are essential prerequisites for launching  digital subscriptions, and many dependencies in the DA onboarding process  require these values.|0.7866|0.7895|🔺 Slightly higher|0.8385|0.81354|🔻 Slightly lower|
|8|how long does it take to set up a new  GLPL?|GLPG setup may take up to 3 months and requires creation and setup in multiple systems. If you believe your business requires a new GLPG, you should begin the process early since many dependencies in the DA onboarding process require these values.  
  
 It's important to note that GL creation is not handled by Digital Acceleration (DA) or Digital Central - this process must be completed with finance partners and is not included in the standard onboarding timeline.|GLPG setup may take up to 3 months  and requires creation and setup in multiple systems. If you believe your  business requires a new GLPG, you should begin the process early since many  dependencies in the DA onboarding process require these values.  
  
  It's important to note that GL creation is not handled by Digital  Acceleration (DA) or Digital Central - this process must be completed with  finance partners and is not included in the standard onboarding timeline.|0.7156|0.7249|🔺 Slightly higher|0.9063|1|🔺 **Perfect now**|
|9|what is a payment preference name?|A Payment Preference Name identifies a pre-set default payment method configuration for customers to use in future payment operations like charges, refunds, or disbursements. For businesses embarking on their initial launch into the digital marketplace - for example, if Amazon acquired a company and that company wants to sell subscriptions on Amazon - it's essential to establish their payment preference name and type.  
  
 Here are some important points about Payment Preference Name onboarding:  
  
 ‚Ä¢ Payment Preference Name onboarding is completed through a separate onboarding process via PayStation  
 ‚Ä¢ It takes 2-3 months to complete  
 ‚Ä¢ It can be started in parallel with other processes - clients don't need to wait for the completion of their business requirement document to initiate the creation of their business name, payment preference name, and type  
 ‚Ä¢ Many DA system onboarding steps depend on the payment preference name and type|A Payment Preference Name  identifies a pre-set default payment method configuration for customers to  use in future payment operations like charges, refunds, or disbursements. For  businesses embarking on their initial launch into the digital marketplace -  for example, if Amazon acquired a company like Wondery and Wondery wants to  sell subscriptions on Amazon - it's essential to establish their payment  preference name and type.  
  
  Here are some important points about Payment Preference Name onboarding:  
  
  ‚Ä¢ Payment Preference Name onboarding is completed through a separate  onboarding process via PayStation  
  ‚Ä¢ It takes 2-3 months to complete  
  ‚Ä¢ It can be started in parallel with other processes - clients don't need  to wait for the completion of their business requirement document (BRD) to  initiate the creation of their business name, payment preference name, and  type  
  ‚Ä¢ Many DA system onboarding steps depend on the payment preference name  and type|0.7371|0.7866|🔺 Higher|0.904|0.9983|🔺 Much higher|
|10|how can I tell if my digital product  launch is standard or non-standard?|A digital product launch is categorized as <strong>Standard</strong> if it meets ALL of the following criteria:  
  
 1. <strong>Targets a Standard Marketplace</strong> - Currently supported standard marketplaces include:  
 ‚Ä¢ US  
 ‚Ä¢ Australia (serves both Australia and New Zealand)  
 ‚Ä¢ EU9 (Germany, France, Italy, Spain, Netherlands, UK, Belgium, Poland, and Sweden)  
 ‚Ä¢ Japan  
 ‚Ä¢ Canada  
 ‚Ä¢ Mexico  
  
 2. <strong>Uses an Approved Seller of Record (SOR)</strong> - Must use pre-approved SORs with existing tax forms and bank letters for payment and tax onboarding  
  
 3. <strong>Implements Standard DA Features</strong> - Only features that require minimal effort (less than 2 weeks) with pre-defined accounting, tax requirements, and test plans  
  
 4. <strong>Utilizes Standard Payment Methods</strong> - Approved payment methods for each marketplace, primarily credit/debit cards and bank transfer  
  
 5. <strong>Business-to-Customer (B2C) business type</strong> - Currently only B2C launches are supported as standard  
  
 The key advantage of standard launches is a guaranteed timeline of 15 weeks from requirements submission to launch.  
  
 Your launch becomes <strong>Non-Standard</strong> if it deviates from any of these standard elements, such as using a non-standard marketplace, requiring unsupported workflows, adopting non-standard DA features, using non-standard payment methods, or requesting new features. Non-standard launches require additional handling and cannot guarantee the 15-week timeline.  
  
 Digital Central will automatically categorize your launch and highlight any implications when you select non-standard features during the requirements submission process.|A digital product launch is  categorized as <strong>Standard</strong> if it meets ALL of these  criteria:  
  
  1. <strong>Targets a Standard Marketplace</strong> - Currently  supported standard marketplaces include:  
  ‚Ä¢ US  
  ‚Ä¢ Australia (serves both  Australia and New Zealand)  
  ‚Ä¢ EU9 (Germany, France, Italy,  Spain, Netherlands, UK, Belgium, Poland, and Sweden)  
  ‚Ä¢ Japan  
  ‚Ä¢ Canada  
  ‚Ä¢ Mexico  
  
  2. <strong>Uses an Approved Seller of Record (SOR)</strong> -  Must use pre-approved SORs with existing tax forms and bank letters for  payment and tax onboarding  
  
  3. <strong>Implements Standard DA Features</strong> - Only uses  features that require minimal effort (less than 2 weeks) with pre-defined  accounting, tax requirements, and test plans  
  
  4. <strong>Utilizes Standard Payment Methods</strong> - Uses  approved payment methods for each marketplace (primarily credit/debit cards  and bank transfers)  
  
  5. <strong>Business-to-Customer (B2C) business type</strong> -  Currently only B2C launches are supported as standard  
  
  Your launch becomes <strong>Non-Standard</strong> if it deviates  from any of these standard elements, such as:  
  ‚Ä¢ Using a non-standard marketplace  
  ‚Ä¢ Opting for a non-standard seller of record  
  ‚Ä¢ Requiring workflows currently not supported  
  ‚Ä¢ Adopting non-standard DA features  
  ‚Ä¢ Using non-standard payment methods  
  ‚Ä¢ Requesting new features or significant modifications  
  
  The key benefit of standard launches is a guaranteed 15-week timeline from  requirements submission to launch. Non-standard launches may require  extensive evaluation, manual configurations, and cannot guarantee this  timeline.|0.7814|0.8201|🔺 Higher|0.9086|0.936|🔺 Higher|
|11|can I use the SOR 'Servicios Comerciales  Amazon Mexico S. de R.L. de C.V' in Mexico?|Yes, you can use the SOR 'Servicios Comerciales Amazon Mexico S. de R.L. de C.V' in Mexico. This is actually the standard SOR for the Mexico marketplace according to the documentation. It has the company code MS and supports Visa, Mastercard, Amex, and Carnet payment methods with MXN currency.  
  
However, keep in mind that you cannot choose an SOR based solely on preference - it's a tax decision. If you've previously launched a digital product in Mexico, you can use the same SOR. Otherwise, the tax team determines the appropriate SOR based on business operations, offering, and country of launch.|Yes, you can use the SOR 'Servicios Comerciales Amazon Mexico S. de R.L. de C.V' in Mexico. This is actually the standard SOR for the Mexico marketplace, referred to as SAM/SCAM (Servicios Comerciales Amazon Mexico) in the documentation.  
  
  
  
  
  
  
However, keep in mind that you cannot choose an SOR based on your preference - it's a tax decision. If you've previously launched a digital product in Mexico, you can use the same SOR. Otherwise, the tax team determines the appropriate SOR for your specific launch based on business operations, offering, and regulatory requirements.|0.9993|0.9993|➖ Same|0.9478|0.8367|🔻 Lower|
|12|Is India a standard marketplace in Launch  Acceleration (LA)?|No, India is not listed as a standard marketplace in Launch Acceleration (LA).   
  
 The standard marketplaces currently supported by LA are:  
  
 ‚Ä¢ US  
 ‚Ä¢ Australia (serves both Australia and New Zealand)  
 ‚Ä¢ EU9 (includes Germany, France, Italy, Spain, Netherlands, UK, Belgium, Poland, and Sweden)  
 ‚Ä¢ Japan  
 ‚Ä¢ Canada  
 ‚Ä¢ Mexico  
  
 Since India is not among these standard marketplaces, any launch targeting India would be classified as a non-standard launch, which means it would require additional handling and evaluation, and the guaranteed 15-week timeline from requirements submission to launch would not apply.|No, India is not a standard  marketplace in Launch Acceleration (LA).   
  
  The standard marketplaces currently supported by LA are:  
  
  ‚Ä¢ US  
  ‚Ä¢ Australia (serves both Australia and New Zealand)  
  ‚Ä¢ EU9 (includes Germany, France, Italy, Spain, Netherlands, UK, Belgium,  Poland, and Sweden)  
  ‚Ä¢ Japan  
  ‚Ä¢ Canada  
  ‚Ä¢ Mexico  
  
  Since India is not included in this list of standard marketplaces, any  launch targeting India would be classified as a non-standard launch, which  means it would deviate from the standard elements and require additional  handling with potentially longer timelines than the guaranteed 15-week SLA  for standard launches.|0.9483|1|🔺 Higher|0.8461|0.864|🔺 Slightly higher|
|13|is a TRD required for launching IAP  subscriptions?|For IAP (In-App Purchase) subscriptions, a full TRD and tax onboarding to Amazon systems may not be required in many marketplaces, since Apple and Google handle tax calculations in these cases. However, tax approval is still obtained for every launch.  
  
 In some cases, the tax team provides testing scenarios for pre-launch validation even when a full TRD isn't needed. The specific requirements depend on the marketplace where you're launching the IAP subscription.|For IAP (In-App Purchase)  subscriptions, a full TRD and tax onboarding to Amazon systems may not be  required in many marketplaces, since Apple and Google handle tax calculations  in these cases. However, tax approval is still obtained for every launch.  
  
  In some cases, the tax team provides testing scenarios for pre-launch  validation even when a full TRD isn't needed. The specific requirements  depend on the marketplace where you're launching the IAP subscription.|0.7198|0.7198|➖ Same|0.9413|0.8666|🔻 Lower|
|14|what is the difference between ARK and  Axon?|ARK and Axon are both Financial Record Keeping (FRK) systems, but they serve different roles in Amazon's digital business infrastructure:  
  
 <b>ARK (Accelerated Record Keeping):</b>  
 ARK is a next-generation multi-tenant system built by Digital Acceleration for automating Financial Record Keeping for Amazon Digital businesses. It's designed to replace the legacy Axon system. Key features include automatic onboarding through Digital Central without manual SDE effort, consumption of data from Amazon Digital's business systems of record (DOWEN, SUBEN, Caspian), transformation of data into accounting entries in Amazon's Financial Systems, and abstraction of onboarding to downstream systems like Flash and PSAA for payment accounting. ARK also provides reconciliation dashboards (R4A) for tracking stock transactions, scales independently for each Business System of Record, offers robust failure tracking and redriving capabilities, and supports high data volumes (hundreds of millions of transactions per day).  
  
 <b>Axon:</b>  
 Axon is the legacy financial record keeping orchestrator that combines business events and self-service tenant rules. It's currently being phased out by ARK. Businesses not yet migrated from Axon must complete onboarding manually through a SIM intake, with clients owning the configuration process. Axon uses the FLASH platform for mapping business events to financial journal entry mappings (JEMs) and requires more technical expertise and management from the client side.  
  
 All clients will be migrated from Axon to ARK by the end of 2026 or early 2027 as part of Amazon's financial systems modernization efforts.|ARK and Axon are both financial  record keeping systems used by Amazon's digital businesses, but they  represent different generations of technology:  
  
  <b>Axon (Legacy System):</b>  
  Axon is the legacy financial record keeping orchestrator that combines  business events and self-service tenant rules. It's a system where business  tech teams are responsible for writing configurations that instruct which  financially significant events to listen to and what journal entries should be  created. This self-service approach led to configuration and system  proliferation across digital businesses. Axon uses the FLASH platform for  mapping business events to financial journal entry mappings (JEMs) and  requires more technical expertise and management from the client side.  
  
  <b>ARK (Next-Generation System):</b>  
  ARK is a next-generation multi-tenant system built by Digital Acceleration  for automating Financial Record Keeping for Amazon Digital businesses. It consumes  data from Amazon Digital's business systems of record (DOWEN, SUBEN, Caspian)  and transforms this data into accounting entries in Amazon's Financial  Systems. ARK abstracts onboarding to downstream systems like Flash and PSAA  for payment accounting, provides reconciliation dashboards (R4A) for tracking  stock transactions, and offers robust failure tracking and redriving  capabilities. It can handle data volumes comparable to current FRK systems  (hundreds of millions of transactions per day).  
  
  <b>Migration Timeline:</b>  
  Amazon is actively migrating all digital businesses from Axon to ARK, with  the goal of completing this migration by the end of 2026 or early 2027. New  businesses and those already migrated are onboarded automatically through  Digital Central without manual effort, while businesses still on Axon must  complete onboarding manually through a SIM intake process.|0.8075|0.7698|🔻 Lower|0.8966|0.8021|🔻 Lower|
|15|should I onboard onto Axon or ARK for my  digital subscription?|You should onboard onto ARK rather than Axon for your digital subscription launch. Here's why:  
  
 ARK is the next-generation multi-tenant system built by Digital Acceleration for automating Financial Record Keeping for Amazon Digital businesses. It offers several advantages over Axon:  
  
 - New businesses and those already migrated from Axon are onboarded automatically through Digital Central without manual SDE effort  
 - It provides better scalability, handling hundreds of millions of transactions per day  
 - Offers robust failure tracking and redriving capabilities  
 - Includes reconciliation dashboards (R4A) for tracking stock transactions  
 - Abstracts onboarding to downstream systems like Flash and PSAA  
  
 In contrast, Axon is the legacy system that requires manual onboarding through a SIM intake process, needs more technical expertise and management from the client side, and is being phased out.  
  
 All clients will be migrated to ARK by the end of 2026 or early 2027 as part of Amazon's financial systems modernization efforts, so choosing ARK now will save you from having to migrate later.|Based on the current migration  timeline, you should onboard onto ARK rather than Axon. Here's why:  
  
  ARK is the next-generation multi-tenant system that Digital Acceleration  built specifically for automating Financial Record Keeping for Amazon Digital  businesses. It offers several advantages over the legacy Axon system:  
  
  - New businesses and those already migrated from Axon are onboarded  automatically through Digital Central without manual effort  
  - It provides better scalability and can handle hundreds of millions of  transactions per day  
  - It includes built-in reconciliation dashboards (R4A) for tracking stock  transactions  
  - It offers robust failure tracking and redriving capabilities  
  - It abstracts onboarding to downstream systems like Flash and PSAA  
  
  In contrast, Axon is the legacy system that requires manual onboarding  through a SIM intake process, needs more technical expertise and management  from the client side, and requires businesses to own the configuration  process themselves.  
  
  Most importantly, all clients will be migrated from Axon to ARK by the end  of 2026 or early 2027 as part of Amazon's financial systems modernization  efforts. Since you're starting a new digital subscription launch, it makes  sense to go directly with ARK to avoid having to migrate later.|0.8658|0.9509|🔺 **Higher**|0.9031|0.7852|🔻 Much lower|
|16|what are the dependencies to start DA  systems onboarding to launch a new subscription?|Based on the launch process, there are several key dependencies that must be completed before DA systems onboarding can begin:  
  
 <b>Primary Dependencies:</b>  
  
 1. <b>Tax Requirement Document (TRD) Completion</b> - DA systems onboarding occurs after the TRD process is completed, which typically takes 2 weeks  
  
 2. <b>Launch Requirements Collection</b> - You must complete the launch requirements form with all subscription details in Digital Central  
  
 3. <b>BRD Review and Approval</b> - The Business Requirements Document must be shared with stakeholders and approved  
  
 4. <b>General Ledger (GL) Creation</b> - This is a critical prerequisite that must be completed with finance partners before any launch activities. This includes:  
 - GLPL (General Ledger Product Line) setup  
 - GLPG (General Ledger Product Group) creation and mapping  
 - Note: GL setup can take up to 3 months and is not handled by DA  
  
 5. <b>System of Record (SOR) Process</b> - This runs in parallel with TRD and typically takes 2 weeks  
  
 <b>Additional Considerations:</b>  
  
 - For standard web subscriptions, DA systems onboarding takes approximately 2 weeks after TRD completion  
 - The launch must be created in Digital Central with basic business information, country of launch, target marketplace(s), and future launch date  
 - Merchant creation may be required during the process, with recommendations to create new merchants per GL/Business per Marketplace  
  
 The GL creation is particularly important to start early since it's the longest dependency and not included in the standard 15-week onboarding timeline.|Based on the launch process, DA  systems onboarding has specific dependencies that must be completed  first:  
  
  <b>Primary Dependencies:</b>  
  
  1. <b>TRD (Tax Requirement Document) completion</b> - DA system  onboarding occurs "after TRD" and takes approximately 2 weeks once  the TRD process is finished  
  
  2. <b>SOR (System of Record) approval</b> - This is part of the  tax and accounting requirements phase that must be completed before DA  systems onboarding can begin  
  
  <b>Process Flow:</b>  
  The standard timeline shows that DA systems onboarding is scheduled after  the SOR and TRD processes are complete (which take about 2 weeks), and it  runs in parallel with other onboarding activities like FRK onboarding (which  depends on ARD completion).  
  
  <b>Additional Context:</b>  
  For non-standard launches, separate SIM intakes may be required for the DA  team, and manual SDE effort might be expected from clients, which could  affect the dependencies and timeline.  
  
  The 2-week DA systems onboarding period assumes standard web subscriptions  with standard features in standard marketplaces. Non-standard requirements may  extend this timeline and introduce additional dependencies.|0.8008|0.8129|🔺 Slightly higher|0.7914|0.4729|🔻 **Much lower**|

**Answer Comparison Table \(Old vs. New\)**
||A|B|C|
|---|---|---|---|
|1|Question|New Response|Old Response|
|2|how do I launch a new digital  subscription?|To launch a new digital  subscription, you'll use the Launch Acceleration (LA) console within the  Digital Central platform. Here's the process:  
  
  <b>Pre-requisites:</b>  
  Before starting, ensure you have completed General Ledger (GL) creation  with your finance partners. This includes setting up GLPL (General Ledger  Product Line), GLPG (General Ledger Product Group), and GLPG Text. Note that  GL creation can take up to 3 months and is not handled by Digital  Acceleration.  
  
  <b>Launch Process Steps:</b>  
  
  1. <b>Launch Initiation:</b> Create a new launch in Digital  Central with basic business information including:  
  - Business information  
  - Country of launch  
  - Target marketplace(s)  
  - Launch date (must be in the  future)  
  - Team email for  notifications  
  
  2. <b>Requirements Collection:</b> Complete the launch  requirements form with subscription details, including subscription benefits  description  
  
  3. <b>BRD Review and Approval:</b> Share the Business  Requirements Document with stakeholders for review  
  
  4. <b>Tax and Accounting Requirements:</b> Generate Tax  Requirement Documents (TRD), Accounting Requirement Documents (ARD), and  related files  
  
  5. <b>System Onboarding:</b> Complete onboarding to various DA  systems, tax systems, and accounting systems  
  
  6. <b>User Acceptance Testing (UAT):</b> Validate all  functionality through testing  
  
  7. <b>Launch:</b> Deploy to production and go live  
  
  The Launch Acceleration application supports launching web subscriptions  (1P) sold on Amazon.com and In-App Purchase (IAP) subscriptions for Apple iOS  and Google Android platforms. The system is designed as a self-service  console to streamline the complex launch process and aims to enable launches  in under one week without requiring SDE effort from clients.|To launch a new digital subscription, you'll use the Launch Acceleration (LA) console within the Digital Central platform. Here's the process:  
  
 <b>Prerequisites:</b>  
 Before starting, ensure you have a General Ledger (GL) setup completed with your finance partners. This includes GLPL (General Ledger Product Line) and GLPG (General Ledger Product Group) creation, which can take up to 3 months.  
  
 <b>Launch Process Steps:</b>  
  
 1. <b>Launch Initiation:</b> Create a new launch in Digital Central with basic business information including:  
 - Business information  
 - Country of launch  
 - Target marketplace(s)  
 - Launch date (must be in the future)  
 - Team email for notifications  
  
 2. <b>Requirements Collection:</b> Complete the launch requirements form with subscription details, including subscription benefits description  
  
 3. <b>BRD Review and Approval:</b> Share the Business Requirements Document with stakeholders for review  
  
 4. <b>Tax and Accounting Requirements:</b> Generate Tax Requirement Documents (TRD), Accounting Requirement Documents (ARD), and related files  
  
 5. <b>System Onboarding:</b> Complete onboarding to various DA systems, tax systems, and accounting systems  
  
 6. <b>User Acceptance Testing (UAT):</b> Validate all functionality through testing  
  
 7. <b>Launch:</b> Deploy to production and go live  
  
 The Launch Acceleration application supports launching web subscriptions (1P) sold on Amazon.com and In-App Purchase (IAP) subscriptions for Apple iOS and Google Android platforms. The system is designed as a self-service console to streamline the complex launch process and aims to enable launches in under one week without requiring SDE effort from clients.|
|3|what types of products can I launch using  launch acceleration?|Based on the Launch Acceleration  capability, you can launch the following types of digital products:  
  
  <b>Digital Subscriptions:</b>  
  1. <b>Web Subscriptions (1P):</b> Digital subscriptions sold  directly on Amazon.com  
  2. <b>In-App Purchase (IAP) Subscriptions:</b> Digital  subscriptions sold through mobile applications on both Apple (iOS) and Google  (Android) platforms  
  
  <b>Other Digital Products:</b>  
  - A la carte (ALC) products  
  - Bundles  
  
  Launch Acceleration is designed as a one-stop shop for business clients to  launch these new digital products across different channels (Amazon website,  in-app purchase) and globally to various marketplaces. The system currently  supports B2C (Business to Customer) business types, though B2B (Business to  Business) is not currently supported.  
  
  The platform aims to enable digital client product managers to launch these  products in under one week without requiring significant development effort  from clients or Digital Acceleration teams.|Based on the information available, Launch Acceleration supports launching the following types of digital products:  
  
 <b>Digital Subscriptions:</b>  
 1. <b>Web Subscriptions (1P):</b> Digital subscriptions sold directly on Amazon.com  
 2. <b>In-App Purchase (IAP) Subscriptions:</b> Digital subscriptions sold through mobile applications on both Apple (iOS) and Google (Android) platforms  
  
 <b>Other Digital Products:</b>  
 - A la carte (ALC) products  
 - Bundles  
  
 Launch Acceleration is specifically designed as a one-stop shop for business clients to launch new digital products, focusing primarily on subscription-based offerings across web and mobile app channels. The platform aims to enable digital client product managers to launch these products to any channel and anywhere in the world.  
  
 Currently, Launch Acceleration supports <b>B2C (Business to Customer)</b> business types, while B2B (Business to Business) is not currently supported.|
|4|what is the tax process involved in  launching a new digital product?|The tax process for launching a  new digital product involves several key steps:  
  
  <b>1. Seller of Record (SOR) Approval</b>  
  After submitting your launch requirements through Digital Central, an  automated approval request is sent to the tax planning team for SOR  selection. The SOR is the legal entity responsible for selling goods and  services and handling associated taxes. Many subsequent tax and accounting  actions depend on this approval.  
  
  <b>2. Tax Planning Process</b>  
  - The tax planning team requires an intake request to allocate resources  for Tax Requirements Document (TRD) creation  
  - Digital Central sends an automated request for approving the product tax  classification  
  - Once SOR and product classification are approved, the tax planning team  creates the TRD  
  
  <b>3. TRD Creation Timeline</b>  
  - <b>Standard features:</b> TRD creation takes less than 2  weeks because standard requirement TRDs are templatized  
  - <b>Non-standard features:</b> The tax team reviews these for  tax implications and updates the TRD accordingly, which may require  additional onboarding not tracked in Digital Central  
  
  <b>4. Tax Onboarding</b>  
  After TRD creation:  
  - A request is sent to the tax engine team, which may create a Tax Engine  Business Specification (TEBS) document  
  - The tax team completes deployment to Tacoma (tax calculation engine)  through AIM intake  
  - For specific marketplaces like Mexico, India, and Brazil, additional tax  invoicing system onboarding is required via a separate SIM intake  
  
  <b>Note for IAP Subscriptions:</b> For In-App Purchase subscriptions,  Apple and Google often handle tax calculations in many marketplaces. In these  cases, a full TRD and tax onboarding to Amazon systems may not be required,  but tax approval is still obtained for every launch.|The tax process for launching a new digital product involves several key steps:  
  
 <b>1. Seller of Record (SOR) Approval</b>  
 After submitting your launch requirements through Digital Central, an automated approval request is sent to the tax planning team for SOR selection. The SOR is the legal entity responsible for selling goods and services and handling associated taxes. Many subsequent tax and accounting actions depend on this approval.  
  
 <b>2. Tax Planning Process</b>  
 - The tax planning team requires an intake request to allocate resources for Tax Requirements Document (TRD) creation  
 - Digital Central sends an automated request for approving the product tax classification  
 - Once SOR and product classification are approved, the tax planning team creates the TRD  
  
 <b>3. TRD Creation Timeline</b>  
 - For standard features: Less than 2 weeks (uses templatized standard requirement TRD)  
 - For non-standard features: Additional time required as the tax team reviews these for tax implications and updates the TRD accordingly  
  
 <b>4. Tax Onboarding</b>  
 After TRD creation:  
 - A request is sent to the tax engine team, which may create a Tax Engine Business Specification (TEBS) document  
 - The tax team completes deployment to Tacoma (tax calculation engine) through AIM intake  
 - For specific marketplaces like Mexico, India, and Brazil, additional tax invoicing system onboarding is required via a separate SIM intake  
  
 <b>Special Note for IAP Subscriptions:</b>  
 For In-App Purchase subscriptions in many marketplaces, Apple and Google handle tax calculations. In these cases, a full TRD and tax onboarding to Amazon systems may not be required, but tax approval is still obtained for every launch.|
|5|what are the accounting artifacts  required to launch a new digital product?|To launch a new digital product,  you need two accounting artifacts:  
  
  1. <strong>Accounting Requirements Documents (ARD)</strong> -  This document contains the accounting requirements that are automatically  generated from your business requirements and features/configurations.  
  
  2. <strong>Journal Entry Mapping (JEM) files</strong> - These  are Excel files from accounting and/or finance teams that ensure entries in  the General Ledger (GL) are written correctly and serve as the foundation for  Amazon's accounting automation. They contain accounting use cases and  business requirements.  
  
  Both ARD and JEM files can be created using the ReGen Console, where you  create a new launch project, select relevant accounting use cases (AUC), and  start the process to generate these artifacts. Once your SOR is approved,  Digital Central automates the ARD generation, and the accounting FBI point of  contact reviews and approves both the ARD and JEM files before you can  proceed with your launch.|To launch a new digital product, you need two accounting artifacts:  
  
 1. <strong>Accounting Requirements Documents (ARD)</strong> - This document contains the accounting requirements converted from business requirements and features/configurations  
  
 2. <strong>Journal Entry Mapping (JEM) files</strong> - These are Excel files from accounting and/or finance teams that ensure entries in the General Ledger (GL) are written correctly, serve as the foundation for Amazon's accounting automation, and contain accounting use cases and business requirements  
  
 Both ARD and JEM files can be created using the ReGen Console, where users create a new launch project and select relevant accounting use cases (AUC) to generate these artifacts. Once the SOR is approved, Digital Central automates the ARD generation using ReGen, and the accounting FBI point of contact reviews and approves both the ARD and JEM files before the launch can proceed.|
|6|what are the steps I need to take before  I can start a new digital subscription launch?|Before you can start a new digital  subscription launch, you need to complete these key pre-requisites:  
  
  <b>General Ledger (GL) Creation</b> - This is the most critical  step and must be completed with your finance partners before beginning the  launch process. You'll need:  
  
  1. <b>GLPL (General Ledger Product Line)</b> - A four-character  code used to track revenue and cost by product or service type  
  2. <b>GLPG (General Ledger Product Group)</b> - A grouping that  distinguishes your product and maps to the GLPL  
  3. <b>GLPG Text</b> - Usually prefixed with 'gl_' (example:  gl_digital_music)  
  
  Important considerations for GL setup:  
  - This process can take up to 3 months and requires creation and setup in  multiple systems  
  - GL creation is not handled by Digital Acceleration (DA) or Digital  Central  
  - You should begin this process early as it's not included in the standard  onboarding timeline  
  - If you believe your business requires a new GLPG, start the process  immediately  
  - Re-using an existing GLPG may have complications, so ensure the product  or service type aligns properly  
  
  <b>Additional Preparation</b>  
  - Ensure you have your business information ready  
  - Determine your target marketplace(s) and country of launch  
  - Set your target launch date (must be in the future)  
  - Have your team email ready for notifications  
  
  Once these pre-requisites are in place, you can begin the actual launch  process in Digital Central, which follows a structured 7-step process from  launch initiation through production deployment.|Before starting a new digital subscription launch in Digital Central, you need to complete these key prerequisites:  
  
 <b>General Ledger (GL) Creation</b> - This is the most critical step and must be completed with finance partners before beginning the launch process. You'll need:  
  
 1. <b>GLPL (General Ledger Product Line)</b> - A four-character code used to track revenue and cost by product or service type  
 2. <b>GLPG (General Ledger Product Group)</b> - A grouping that distinguishes products and maps to GLPL  
 3. <b>GLPG Text</b> - Usually prefixed with 'gl_' (example: gl_digital_music)  
  
 Important considerations for GL setup:  
 - This process is not handled by Digital Acceleration (DA) or Digital Central  
 - GLPG setup may take up to 3 months as it requires creation and setup in multiple systems  
 - You should begin this process early if your business requires a new GLPG  
 - Re-using an existing GLPG may have complications, so ensure the product or service type matches appropriately  
  
 <b>Merchant Creation</b> - You'll need to create merchant information for payment infrastructure setup. The recommendation is to create a new merchant per GL/Business per Marketplace to ensure proper tax implications and guardrails.  
  
 Once these prerequisites are in place, you can proceed with creating your launch in Digital Central, where you'll provide business information, country of launch, target marketplace(s), launch date, and team email for notifications.|
|7|what is the difference between GLPG and  GLPL?|GLPG (General Ledger Product  Group) and GLPL (General Ledger Product Line) are both components of Amazon's  accounting system, but they serve different purposes:  
  
  <b>GLPL (General Ledger Product Line):</b>  
  - A four-character code used in the seven-segment accounting string  
  - Has direct financial implications for recording financial activity  
  - Used to track revenue and cost of sales by product or service type  
  - Represents a group of products that are managed together  
  - New product lines are created only if they will be reviewed at the SVP  level  
  - Required for ASIN activity to be translated into financial activity  recorded in the general ledger  
  
  <b>GLPG (General Ledger Product Group):</b>  
  - A distinct product grouping that distinguishes different types of  products (like Echo devices from watches or video games)  
  - More technical in nature and used for systems  
  - Maps to a GLPL (this mapping is required)  
  - Has an associated GLPG Text that's usually prefixed with 'gl_' (example:  gl_digital_music)  
  
  The key relationship is that a GLPG must be mapped to a GLPL at the time of  setup. GLPG setup can take up to 3 months since it requires creation and  setup in multiple systems. Both are essential prerequisites for launching  digital subscriptions, and many dependencies in the DA onboarding process  require these values.|GLPG and GLPL are both components of Amazon's financial accounting system, but they serve different purposes:  
  
 <b>GLPL (General Ledger Product Line)</b> is a four-character code used as an element of the seven-segment accounting string. It has direct financial implications for recording financial activity and is used to track revenue and cost of sales by product or service type. GLPL represents a group of products that are managed together and new product lines are created only if they will be reviewed at the SVP level.  
  
 <b>GLPG (General Ledger Product Group)</b> is a distinct product grouping that distinguishes different types of products (like Echo devices from watches or video games). It's more technical and used for systems purposes. GLPG must be mapped to a GLPL at the time of setup, which is required for ASIN activity to be translated into financial activity recorded in the general ledger.  
  
 The key relationship is that GLPG maps to GLPL - the GLPG serves as a technical grouping mechanism while GLPL is the actual financial tracking code used in accounting strings. GLPG setup can take up to 3 months since it requires creation and setup in multiple systems.|
|8|how long does it take to set up a new  GLPL?|GLPG setup may take up to 3 months  and requires creation and setup in multiple systems. If you believe your  business requires a new GLPG, you should begin the process early since many  dependencies in the DA onboarding process require these values.  
  
  It's important to note that GL creation is not handled by Digital  Acceleration (DA) or Digital Central - this process must be completed with  finance partners and is not included in the standard onboarding timeline.|GLPG setup may take up to 3 months and requires creation and setup in multiple systems. If you believe your business requires a new GLPG, you should begin the process early since many dependencies in the DA onboarding process require these values.  
  
 It's important to note that GL creation is not handled by Digital Acceleration (DA) or Digital Central - this process must be completed with finance partners and is not included in the standard onboarding timeline.|
|9|what is a payment preference name?|A Payment Preference Name  identifies a pre-set default payment method configuration for customers to  use in future payment operations like charges, refunds, or disbursements. For  businesses embarking on their initial launch into the digital marketplace -  for example, if Amazon acquired a company like Wondery and Wondery wants to  sell subscriptions on Amazon - it's essential to establish their payment  preference name and type.  
  
  Here are some important points about Payment Preference Name onboarding:  
  
  ‚Ä¢ Payment Preference Name onboarding is completed through a separate  onboarding process via PayStation  
  ‚Ä¢ It takes 2-3 months to complete  
  ‚Ä¢ It can be started in parallel with other processes - clients don't need  to wait for the completion of their business requirement document (BRD) to  initiate the creation of their business name, payment preference name, and  type  
  ‚Ä¢ Many DA system onboarding steps depend on the payment preference name  and type|A Payment Preference Name identifies a pre-set default payment method configuration for customers to use in future payment operations like charges, refunds, or disbursements. For businesses embarking on their initial launch into the digital marketplace - for example, if Amazon acquired a company and that company wants to sell subscriptions on Amazon - it's essential to establish their payment preference name and type.  
  
 Here are some important points about Payment Preference Name onboarding:  
  
 ‚Ä¢ Payment Preference Name onboarding is completed through a separate onboarding process via PayStation  
 ‚Ä¢ It takes 2-3 months to complete  
 ‚Ä¢ It can be started in parallel with other processes - clients don't need to wait for the completion of their business requirement document to initiate the creation of their business name, payment preference name, and type  
 ‚Ä¢ Many DA system onboarding steps depend on the payment preference name and type|
|10|how can I tell if my digital product  launch is standard or non-standard?|A digital product launch is  categorized as <strong>Standard</strong> if it meets ALL of these  criteria:  
  
  1. <strong>Targets a Standard Marketplace</strong> - Currently  supported standard marketplaces include:  
  ‚Ä¢ US  
  ‚Ä¢ Australia (serves both  Australia and New Zealand)  
  ‚Ä¢ EU9 (Germany, France, Italy,  Spain, Netherlands, UK, Belgium, Poland, and Sweden)  
  ‚Ä¢ Japan  
  ‚Ä¢ Canada  
  ‚Ä¢ Mexico  
  
  2. <strong>Uses an Approved Seller of Record (SOR)</strong> -  Must use pre-approved SORs with existing tax forms and bank letters for  payment and tax onboarding  
  
  3. <strong>Implements Standard DA Features</strong> - Only uses  features that require minimal effort (less than 2 weeks) with pre-defined  accounting, tax requirements, and test plans  
  
  4. <strong>Utilizes Standard Payment Methods</strong> - Uses  approved payment methods for each marketplace (primarily credit/debit cards  and bank transfers)  
  
  5. <strong>Business-to-Customer (B2C) business type</strong> -  Currently only B2C launches are supported as standard  
  
  Your launch becomes <strong>Non-Standard</strong> if it deviates  from any of these standard elements, such as:  
  ‚Ä¢ Using a non-standard marketplace  
  ‚Ä¢ Opting for a non-standard seller of record  
  ‚Ä¢ Requiring workflows currently not supported  
  ‚Ä¢ Adopting non-standard DA features  
  ‚Ä¢ Using non-standard payment methods  
  ‚Ä¢ Requesting new features or significant modifications  
  
  The key benefit of standard launches is a guaranteed 15-week timeline from  requirements submission to launch. Non-standard launches may require  extensive evaluation, manual configurations, and cannot guarantee this  timeline.|A digital product launch is categorized as <strong>Standard</strong> if it meets ALL of the following criteria:  
  
 1. <strong>Targets a Standard Marketplace</strong> - Currently supported standard marketplaces include:  
 ‚Ä¢ US  
 ‚Ä¢ Australia (serves both Australia and New Zealand)  
 ‚Ä¢ EU9 (Germany, France, Italy, Spain, Netherlands, UK, Belgium, Poland, and Sweden)  
 ‚Ä¢ Japan  
 ‚Ä¢ Canada  
 ‚Ä¢ Mexico  
  
 2. <strong>Uses an Approved Seller of Record (SOR)</strong> - Must use pre-approved SORs with existing tax forms and bank letters for payment and tax onboarding  
  
 3. <strong>Implements Standard DA Features</strong> - Only features that require minimal effort (less than 2 weeks) with pre-defined accounting, tax requirements, and test plans  
  
 4. <strong>Utilizes Standard Payment Methods</strong> - Approved payment methods for each marketplace, primarily credit/debit cards and bank transfer  
  
 5. <strong>Business-to-Customer (B2C) business type</strong> - Currently only B2C launches are supported as standard  
  
 The key advantage of standard launches is a guaranteed timeline of 15 weeks from requirements submission to launch.  
  
 Your launch becomes <strong>Non-Standard</strong> if it deviates from any of these standard elements, such as using a non-standard marketplace, requiring unsupported workflows, adopting non-standard DA features, using non-standard payment methods, or requesting new features. Non-standard launches require additional handling and cannot guarantee the 15-week timeline.  
  
 Digital Central will automatically categorize your launch and highlight any implications when you select non-standard features during the requirements submission process.|
|11|can I use the SOR 'Servicios Comerciales  Amazon Mexico S. de R.L. de C.V' in Mexico?|Yes, you can use the SOR 'Servicios Comerciales Amazon Mexico S. de R.L. de C.V' in Mexico. This is actually the standard SOR for the Mexico marketplace, referred to as SAM/SCAM (Servicios Comerciales Amazon Mexico) in the documentation.  
  
  
  
  
  
  
However, keep in mind that you cannot choose an SOR based on your preference - it's a tax decision. If you've previously launched a digital product in Mexico, you can use the same SOR. Otherwise, the tax team determines the appropriate SOR for your specific launch based on business operations, offering, and regulatory requirements.|Yes, you can use the SOR 'Servicios Comerciales Amazon Mexico S. de R.L. de C.V' in Mexico. This is actually the standard SOR for the Mexico marketplace according to the documentation. It has the company code MS and supports Visa, Mastercard, Amex, and Carnet payment methods with MXN currency.  
  
However, keep in mind that you cannot choose an SOR based solely on preference - it's a tax decision. If you've previously launched a digital product in Mexico, you can use the same SOR. Otherwise, the tax team determines the appropriate SOR based on business operations, offering, and country of launch.|
|12|Is India a standard marketplace in Launch  Acceleration (LA)?|No, India is not a standard  marketplace in Launch Acceleration (LA).   
  
  The standard marketplaces currently supported by LA are:  
  
  ‚Ä¢ US  
  ‚Ä¢ Australia (serves both Australia and New Zealand)  
  ‚Ä¢ EU9 (includes Germany, France, Italy, Spain, Netherlands, UK, Belgium,  Poland, and Sweden)  
  ‚Ä¢ Japan  
  ‚Ä¢ Canada  
  ‚Ä¢ Mexico  
  
  Since India is not included in this list of standard marketplaces, any  launch targeting India would be classified as a non-standard launch, which  means it would deviate from the standard elements and require additional  handling with potentially longer timelines than the guaranteed 15-week SLA  for standard launches.|No, India is not listed as a standard marketplace in Launch Acceleration (LA).   
  
 The standard marketplaces currently supported by LA are:  
  
 ‚Ä¢ US  
 ‚Ä¢ Australia (serves both Australia and New Zealand)  
 ‚Ä¢ EU9 (includes Germany, France, Italy, Spain, Netherlands, UK, Belgium, Poland, and Sweden)  
 ‚Ä¢ Japan  
 ‚Ä¢ Canada  
 ‚Ä¢ Mexico  
  
 Since India is not among these standard marketplaces, any launch targeting India would be classified as a non-standard launch, which means it would require additional handling and evaluation, and the guaranteed 15-week timeline from requirements submission to launch would not apply.|
|13|is a TRD required for launching IAP  subscriptions?|For IAP (In-App Purchase)  subscriptions, a full TRD and tax onboarding to Amazon systems may not be  required in many marketplaces, since Apple and Google handle tax calculations  in these cases. However, tax approval is still obtained for every launch.  
  
  In some cases, the tax team provides testing scenarios for pre-launch  validation even when a full TRD isn't needed. The specific requirements  depend on the marketplace where you're launching the IAP subscription.|For IAP (In-App Purchase) subscriptions, a full TRD and tax onboarding to Amazon systems may not be required in many marketplaces, since Apple and Google handle tax calculations in these cases. However, tax approval is still obtained for every launch.  
  
 In some cases, the tax team provides testing scenarios for pre-launch validation even when a full TRD isn't needed. The specific requirements depend on the marketplace where you're launching the IAP subscription.|
|14|what is the difference between ARK and  Axon?|ARK and Axon are both financial  record keeping systems used by Amazon's digital businesses, but they  represent different generations of technology:  
  
  <b>Axon (Legacy System):</b>  
  Axon is the legacy financial record keeping orchestrator that combines  business events and self-service tenant rules. It's a system where business  tech teams are responsible for writing configurations that instruct which  financially significant events to listen to and what journal entries should be  created. This self-service approach led to configuration and system  proliferation across digital businesses. Axon uses the FLASH platform for  mapping business events to financial journal entry mappings (JEMs) and  requires more technical expertise and management from the client side.  
  
  <b>ARK (Next-Generation System):</b>  
  ARK is a next-generation multi-tenant system built by Digital Acceleration  for automating Financial Record Keeping for Amazon Digital businesses. It consumes  data from Amazon Digital's business systems of record (DOWEN, SUBEN, Caspian)  and transforms this data into accounting entries in Amazon's Financial  Systems. ARK abstracts onboarding to downstream systems like Flash and PSAA  for payment accounting, provides reconciliation dashboards (R4A) for tracking  stock transactions, and offers robust failure tracking and redriving  capabilities. It can handle data volumes comparable to current FRK systems  (hundreds of millions of transactions per day).  
  
  <b>Migration Timeline:</b>  
  Amazon is actively migrating all digital businesses from Axon to ARK, with  the goal of completing this migration by the end of 2026 or early 2027. New  businesses and those already migrated are onboarded automatically through  Digital Central without manual effort, while businesses still on Axon must  complete onboarding manually through a SIM intake process.|ARK and Axon are both Financial Record Keeping (FRK) systems, but they serve different roles in Amazon's digital business infrastructure:  
  
 <b>ARK (Accelerated Record Keeping):</b>  
 ARK is a next-generation multi-tenant system built by Digital Acceleration for automating Financial Record Keeping for Amazon Digital businesses. It's designed to replace the legacy Axon system. Key features include automatic onboarding through Digital Central without manual SDE effort, consumption of data from Amazon Digital's business systems of record (DOWEN, SUBEN, Caspian), transformation of data into accounting entries in Amazon's Financial Systems, and abstraction of onboarding to downstream systems like Flash and PSAA for payment accounting. ARK also provides reconciliation dashboards (R4A) for tracking stock transactions, scales independently for each Business System of Record, offers robust failure tracking and redriving capabilities, and supports high data volumes (hundreds of millions of transactions per day).  
  
 <b>Axon:</b>  
 Axon is the legacy financial record keeping orchestrator that combines business events and self-service tenant rules. It's currently being phased out by ARK. Businesses not yet migrated from Axon must complete onboarding manually through a SIM intake, with clients owning the configuration process. Axon uses the FLASH platform for mapping business events to financial journal entry mappings (JEMs) and requires more technical expertise and management from the client side.  
  
 All clients will be migrated from Axon to ARK by the end of 2026 or early 2027 as part of Amazon's financial systems modernization efforts.|
|15|should I onboard onto Axon or ARK for my  digital subscription?|Based on the current migration  timeline, you should onboard onto ARK rather than Axon. Here's why:  
  
  ARK is the next-generation multi-tenant system that Digital Acceleration  built specifically for automating Financial Record Keeping for Amazon Digital  businesses. It offers several advantages over the legacy Axon system:  
  
  - New businesses and those already migrated from Axon are onboarded  automatically through Digital Central without manual effort  
  - It provides better scalability and can handle hundreds of millions of  transactions per day  
  - It includes built-in reconciliation dashboards (R4A) for tracking stock  transactions  
  - It offers robust failure tracking and redriving capabilities  
  - It abstracts onboarding to downstream systems like Flash and PSAA  
  
  In contrast, Axon is the legacy system that requires manual onboarding  through a SIM intake process, needs more technical expertise and management  from the client side, and requires businesses to own the configuration  process themselves.  
  
  Most importantly, all clients will be migrated from Axon to ARK by the end  of 2026 or early 2027 as part of Amazon's financial systems modernization  efforts. Since you're starting a new digital subscription launch, it makes  sense to go directly with ARK to avoid having to migrate later.|You should onboard onto ARK rather than Axon for your digital subscription launch. Here's why:  
  
 ARK is the next-generation multi-tenant system built by Digital Acceleration for automating Financial Record Keeping for Amazon Digital businesses. It offers several advantages over Axon:  
  
 - New businesses and those already migrated from Axon are onboarded automatically through Digital Central without manual SDE effort  
 - It provides better scalability, handling hundreds of millions of transactions per day  
 - Offers robust failure tracking and redriving capabilities  
 - Includes reconciliation dashboards (R4A) for tracking stock transactions  
 - Abstracts onboarding to downstream systems like Flash and PSAA  
  
 In contrast, Axon is the legacy system that requires manual onboarding through a SIM intake process, needs more technical expertise and management from the client side, and is being phased out.  
  
 All clients will be migrated to ARK by the end of 2026 or early 2027 as part of Amazon's financial systems modernization efforts, so choosing ARK now will save you from having to migrate later.|
|16|what are the dependencies to start DA  systems onboarding to launch a new subscription?|Based on the launch process, DA  systems onboarding has specific dependencies that must be completed  first:  
  
  <b>Primary Dependencies:</b>  
  
  1. <b>TRD (Tax Requirement Document) completion</b> - DA system  onboarding occurs "after TRD" and takes approximately 2 weeks once  the TRD process is finished  
  
  2. <b>SOR (System of Record) approval</b> - This is part of the  tax and accounting requirements phase that must be completed before DA  systems onboarding can begin  
  
  <b>Process Flow:</b>  
  The standard timeline shows that DA systems onboarding is scheduled after  the SOR and TRD processes are complete (which take about 2 weeks), and it  runs in parallel with other onboarding activities like FRK onboarding (which  depends on ARD completion).  
  
  <b>Additional Context:</b>  
  For non-standard launches, separate SIM intakes may be required for the DA  team, and manual SDE effort might be expected from clients, which could  affect the dependencies and timeline.  
  
  The 2-week DA systems onboarding period assumes standard web subscriptions  with standard features in standard marketplaces. Non-standard requirements may  extend this timeline and introduce additional dependencies.|Based on the launch process, there are several key dependencies that must be completed before DA systems onboarding can begin:  
  
 <b>Primary Dependencies:</b>  
  
 1. <b>Tax Requirement Document (TRD) Completion</b> - DA systems onboarding occurs after the TRD process is completed, which typically takes 2 weeks  
  
 2. <b>Launch Requirements Collection</b> - You must complete the launch requirements form with all subscription details in Digital Central  
  
 3. <b>BRD Review and Approval</b> - The Business Requirements Document must be shared with stakeholders and approved  
  
 4. <b>General Ledger (GL) Creation</b> - This is a critical prerequisite that must be completed with finance partners before any launch activities. This includes:  
 - GLPL (General Ledger Product Line) setup  
 - GLPG (General Ledger Product Group) creation and mapping  
 - Note: GL setup can take up to 3 months and is not handled by DA  
  
 5. <b>System of Record (SOR) Process</b> - This runs in parallel with TRD and typically takes 2 weeks  
  
 <b>Additional Considerations:</b>  
  
 - For standard web subscriptions, DA systems onboarding takes approximately 2 weeks after TRD completion  
 - The launch must be created in Digital Central with basic business information, country of launch, target marketplace(s), and future launch date  
 - Merchant creation may be required during the process, with recommendations to create new merchants per GL/Business per Marketplace  
  
 The GL creation is particularly important to start early since it's the longest dependency and not included in the standard 15-week onboarding timeline.|

## Comments


### Other Comments

> Thread 1

Hesham Darwish: In both cases, old vs new the response mention aLC and bundles while LA does not support that - Im not getting the same response when I ask Parker too.

## Links found

_No links found._
