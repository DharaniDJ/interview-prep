# Digital Central: Model Update Evaluation Results - Sonnet 4 + Sonnet 3.7 \(Critic\)

| Field | Value |
|---|---|
| Type | Quip document |
| ID | 9PD9AYj1UFem |
| Project | RAGAS gate (linked) |
| Words | 8853 |
| Depth | 1 |
| Found from | CR-231404216 |

## Outline

- Digital Central: Model Update Evaluation Results - Sonnet 4 + Sonnet 3.7 \(Critic\)
- Standard Launches
- Non-Standard Launches
- Seller of Record (SOR) Approval
- Tax Planning Process
- Standard vs. Non-Standard TRD Timeline
- Tax Onboarding
- Pre-requisites
- Standard Launches
- Non-Standard Launches
- Digital Central: Model Update Evaluation Results - Sonnet 4 + Nova Micro \(Critic\)
- ​
  - ​

## Content

## Digital Central: Model Update Evaluation Results - Sonnet 4 + Sonnet 3.7 \(Critic\)
​
||user_input|response|faithfulness|context_precision|context_recall|answer_relevancy|answer_correctness|
|---|---|---|---|---|---|---|---|
|1|**how do I launch a new digital subscription?**|To launch a new digital subscription, you'll use the Launch Acceleration (LA) console within the Digital Central platform. Here's the general process:  
  
**Launch Process Steps:**  
1. **Launch Initiation**: Create a new launch in Digital Central with basic business information  
2. **Requirements Collection**: Complete the launch requirements form with subscription details  
3. **BRD Review and Approval**: Share the Business Requirements Document with stakeholders for review  
4. **Tax and Accounting Requirements**: Generate Tax Requirement Documents (TRD), Accounting Requirement Documents (ARD), and related files  
5. **System Onboarding**: Complete onboarding to various DA systems, tax systems, accounting systems, etc.  
6. **User Acceptance Testing (UAT)**: Validate all functionality through testing  
7. **Launch**: Deploy to production and go live  
  
**Prerequisites:**  
Before starting, you'll need to ensure General Ledger (GL) creation is completed with finance partners. This includes setting up GLPL (General Ledger Product Line) and GLPG (General Ledger Product Group), which can take up to 3 months.  
  
**Launch Creation Requirements:**  
When creating the launch in Digital Central, you'll need to provide:  
• Business information  
• Country of launch  
• Target marketplace(s)  
• Launch date (must be in the future)  
• Team email for notifications  
• Subscription benefits description  
  
The Launch Acceleration console is designed as a self-service platform that supports both 1P web subscriptions and In-App Purchase (IAP) subscriptions for Apple and Google platforms, with the goal of enabling launches in under one week without requiring SDE effort.|0.95|1.00|1|0.82238|0.89838|
|2|**what types of products can I launch using launch acceleration?**|Based on the Launch Acceleration capabilities, you can launch the following types of digital products:  
  
**Digital Subscriptions:**  
• Web Subscriptions (1P) - Digital subscriptions sold on Amazon.com [internal link removed: site]  
• In-App Purchase (IAP) Subscriptions - Digital subscriptions sold through mobile applications on Apple (iOS) and Google (Android) platforms  
  
**Other Digital Products:**  
• A la carte (ALC) products  
• Bundles  
  
Launch Acceleration is designed as a one-stop shop for business clients to launch these new digital products across various channels (Amazon website, in-app purchase) and globally. The platform currently supports Business to Customer (B2C) business types, though Business to Business (B2B) is not currently supported.  
  
The system aims to enable digital product managers to launch these products to any channel and anywhere in the world in under one week, without requiring significant development effort from clients or Digital Acceleration teams.|1|0.25|1|0.80472|0.72074|
|3|**what is the tax process involved in launching a new digital product?**|The tax process for launching a new digital product involves several key steps:  
  
**1. Seller of Record (SOR) Approval**  
After submitting your launch requirements through Digital Central, an automated approval request is sent to the tax planning team for SOR selection. This is critical because many subsequent tax and accounting actions depend on this approval.  
  
**2. Tax Planning Process**  
• Tax planning team needs an intake request to allocate resources for Tax Requirements Document (TRD) creation  
• Digital Central sends an automated request for approving the product tax classification  
• Once SOR and product classification are approved, tax planning creates the TRD  
  
**3. TRD Creation Timeline**  
• **Standard features**: TRD creation takes less than 2 weeks because standard requirement TRDs are templatized  
• **Non-standard features**: Tax team reviews additional requirements for tax implications and updates the TRD accordingly, which may require additional onboarding not tracked in Digital Central  
  
**4. Tax Onboarding**  
After TRD creation:  
• A request is sent to the tax engine team, which may create a Tax Engine Business Specification (TEBS) document  
• Tax team completes deployment to Tacoma (tax calculation engine) through AIM intake  
• For specific marketplaces like Mexico, India, and Brazil, additional tax invoicing system onboarding is required via a separate SIM intake  
  
**Special Note for IAP Subscriptions**: For In-App Purchase subscriptions in many marketplaces, Apple and Google handle tax calculations. In these cases, a full TRD and tax onboarding to Amazon systems may not be required, but tax approval is still obtained for every launch, and the tax team may provide testing scenarios for pre-launch validation.|1|0.5|1|0.9374|0.95496|
|4|**what are the accounting artifacts required to launch a new digital product?**|To launch a new digital product, you need two key accounting artifacts:  
  
1. **Accounting Requirements Document (ARD)** - This document converts business requirements and features into accounting requirements that ensure proper financial record keeping.  
  
2. **Journal Entry Mappings (JEM) file** - This is an Excel file from accounting and/or finance teams that ensures entries in the General Ledger are written correctly and serves as the foundation for Amazon's accounting automation. It contains accounting use cases and business requirements.  
  
These artifacts are automatically generated through Digital Central using a tool called ReGen once the Seller of Record (SOR) is approved. The ReGen Console allows digital business users to create these accounting artifacts by selecting relevant accounting use cases and starting the generation process. Both documents require review and approval from the accounting FBI point of contact before the launch can proceed.|0.6875|1|1|0.95444|0.84869|
|5|**what are the steps I need to take before I can start a new digital subscription launch?**|Before you can start a new digital subscription launch, you need to complete these key prerequisites:  
  
**General Ledger (GL) Creation** - This is the most critical step and must be completed with your finance partners before beginning the launch process:  
  
• **GLPL (General Ledger Product Line)**: A four-character code used to track revenue and cost by product or service type  
• **GLPG (General Ledger Product Group)**: A grouping that distinguishes your product and maps to the GLPL  
• **GLPG Text**: Usually prefixed with 'gl_' (example: gl_digital_music)  
  
Important considerations for GL creation:  
• This process is not handled by Digital Acceleration (DA) or Digital Central  
• GLPG setup can take up to 3 months as it requires creation and setup in multiple systems  
• You should start this process early if you need a new GLPG  
• Consider whether you can reuse an existing GLPG, but ensure the product/service type matches (tax calculations may differ between digital vs physical products)  
  
**Additional Early Steps:**  
• **AC3 Customer Service Support onboarding** - Should be initiated early in the process as it's required for subscription onboarding  
• **Merchant Creation** - You may need to create merchant information for payment infrastructure setup  
  
Once these prerequisites are in place, you can then proceed to create your launch in Digital Central with the basic business information, country of launch, target marketplaces, launch date, and team email for notifications.|0.9|0|1|0.86958|0.86125|
|6|**what is the difference between GLPG and GLPL?**|Based on the information provided, here are the key differences between GLPG and GLPL:  
  
**GLPL (General Ledger Product Line):**  
- A four-character code used in Amazon's seven-segment accounting string  
- Has direct financial implications for recording financial activity  
- Used to track revenue and cost of sales by product or service type  
- Represents a group of products that are managed together  
- New product lines are only created if they will be reviewed at the SVP level  
- Required for ASIN activity to be translated into financial activity in the general ledger  
  
**GLPG (General Ledger Product Group):**  
- A distinct product grouping that distinguishes different types of products (like Echo devices from watches or video games)  
- More technical in nature and used for systems  
- Maps to a GLPL - this mapping is required for proper financial recording  
- Setup can take up to 3 months as it requires creation and setup in multiple systems  
- Has an associated GLPG Text that is usually prefixed with 'gl_' (example: gl_digital_music)  
  
In essence, GLPL is the financial tracking code used in accounting strings, while GLPG is the broader product categorization system that gets mapped to the appropriate GLPL for financial reporting purposes.|1|0.5|1|0.79813|0.92601|
|7|**how long does it take to set up a new GLPL?**|GLPG setup may take up to 3 months, as it requires creation and setup in multiple systems. If you believe your business requires a new GLPG, you should begin the process early since many dependencies in the Digital Acceleration onboarding process require these values.  
  
It's important to note that GL creation is not handled by Digital Acceleration or Digital Central - this process must be completed with finance partners and is not included in the standard onboarding timeline.|1|1|1|0.7318|0.93936|
|8|**what is a payment preference name?**|A Payment Preference Name identifies a pre-set default payment method configuration for customers to use in future payment operations like charges, refunds, or disbursements. For businesses embarking on their initial launch into the digital marketplace - such as if Amazon acquired a company like Wondery and Wondery wants to sell subscriptions on Amazon - it's essential to establish their payment preference name and type.  
  
The onboarding process for Payment Preference Names is completed through a separate process via PayStation, takes 2-3 months to complete, and can be started in parallel with other processes. Many DA system onboarding steps depend on having the payment preference name and type established.|1|1|1|0.6562|0.95161|
|9|**how can I tell if my digital product launch is standard or non-standard?**|A digital product launch is categorized as **Standard** or **Non-Standard** based on specific criteria:  
  
## Standard Launches  
Your launch is considered standard if it meets ALL of these criteria:  
  
• **Target a Standard Marketplace**: US, Australia (serves both Australia and New Zealand), EU9 (Germany, France, Italy, Spain, Netherlands, UK, Belgium, Poland, and Sweden), Japan, Canada, or Mexico  
  
• **Use an Approved Seller of Record (SOR)**: With pre-approved tax forms and bank letters for payment and tax onboarding  
  
• **Implement Standard DA Features**: Features requiring minimal effort (less than 2 weeks) with pre-defined accounting, tax requirements, and test plans  
  
• **Utilize Standard Payment Methods**: Approved payment methods for each marketplace (credit/debit cards and bank transfer)  
  
• **Business-to-Customer (B2C) business type**: Currently the only supported business type  
  
Standard launches guarantee a timeline of 15 weeks from requirements submission to launch.  
  
## Non-Standard Launches  
Your launch is non-standard if it deviates from standard elements in one or more ways, including:  
  
• Using a non-standard marketplace  
• Opting for a non-standard seller of record  
• Requiring workflows currently not supported  
• Adopting known non-standard DA features  
• Using non-standard payment methods  
• Requesting new features or significant modifications to existing systems  
  
Non-standard launches require extensive evaluation, mandatory SIM for tax and accounting setup, manual configurations, and cannot guarantee the 15-week timeline.  
  
Digital Central will automatically categorize your launch and highlight the implications when you select non-standard features during the requirements submission process.|0.85714|0|1|0.85759|0.96472|
|10|**can I use the SOR 'Servicios Comerciales Amazon Mexico S. de R.L. de C.V' in Mexico?**|Yes, you can use the SOR 'Servicios Comerciales Amazon Mexico S. de R.L. de C.V' in Mexico. This is actually the standard SOR for the Mexico marketplace for standalone/1P subscriptions, with company code MS and support for Visa, Mastercard, Amex, and Carnet payment methods in MXN currency.  
  
However, keep in mind that you cannot choose an SOR based on preference alone - it's a tax decision. If you've previously launched a digital product in Mexico, you can use the same SOR. Otherwise, the tax team determines the appropriate SOR based on business operations, offering, and regulatory requirements.|1|0.33333|1|0.99926|0.74013|
|11|**Is India a standard marketplace in Launch Acceleration \(LA\)?**|No, India is not listed as a standard marketplace in Launch Acceleration (LA).   
  
The current standard marketplaces supported by LA are:  
  
• US  
• Australia (serves both Australia and New Zealand)  
• EU9 (includes Germany, France, Italy, Spain, Netherlands, UK, Belgium, Poland, and Sweden)  
• Japan  
• Canada  
• Mexico  
  
Since India is not among these standard marketplaces, any launch targeting India would be classified as a non-standard launch, which means it would deviate from the standard elements and require additional handling without the guaranteed 15-week timeline that standard launches offer.|1|1|1|0.94827|0.84872|
|12|**is a TRD required for launching IAP subscriptions?**|For IAP (In-App Purchase) subscriptions, a full TRD and tax onboarding to Amazon systems may not be required in many marketplaces, since Apple and Google handle tax calculations in these cases. However, tax approval is still obtained for every launch, even when a complete TRD isn't needed.  
  
In some cases where a full TRD isn't required, the tax team will still provide testing scenarios for pre-launch validation to ensure compliance requirements are met.|0.83333|0.25|1|0.71979|0.87485|
|13|**what is the difference between ARK and Axon?**|ARK and Axon are both Financial Record Keeping (FRK) systems, but they serve different roles in Amazon's digital business infrastructure:  
  
**ARK (Accelerated Record Keeping):**  
- Next-generation multi-tenant system built by Digital Acceleration  
- Automates Financial Record Keeping for Amazon Digital businesses  
- New businesses and those migrated from Axon are onboarded automatically through Digital Central without manual effort  
- Consumes data from Amazon Digital's business systems of record and transforms it into accounting entries  
- Abstracts onboarding to downstream systems and provides reconciliation dashboards  
- Scales independently and offers robust failure tracking capabilities  
- Supports high data volumes (hundreds of millions of transactions per day)  
  
**Axon:**  
- Legacy financial record keeping orchestrator  
- Combines business events and self-service tenant rules  
- Businesses not yet migrated must complete onboarding manually through a SIM intake  
- Uses FLASH platform for mapping business events to financial journal entry mappings  
- Requires more technical expertise and management from the client side  
- Being phased out by ARK  
  
The key difference is that ARK is the modern replacement system that provides automated onboarding and better scalability, while Axon is the legacy system being phased out. All clients will be migrated to ARK by the end of 2026 or early 2027 as part of Amazon's financial systems modernization efforts.|0.96154|0.5|1|0.80747|0.90743|
|14|**should I onboard onto Axon or ARK for my digital subscription?**|You should onboard onto ARK rather than Axon for your digital subscription launch. Here's why:  
  
ARK is the next-generation multi-tenant system that's replacing the legacy Axon system. It offers several advantages including automatic onboarding through Digital Central without manual effort, better scalability, robust failure tracking capabilities, and reconciliation dashboards. ARK can handle hundreds of millions of transactions per day and abstracts the complexity of onboarding to downstream systems.  
  
Axon is the legacy system that requires manual onboarding, more technical expertise, and client-side management. All clients will be migrated from Axon to ARK by the end of 2026 or early 2027 as part of Amazon's financial systems modernization efforts.  
  
If your business is new or has already been migrated from Axon to ARK, you'll be onboarded automatically through Digital Central. Only businesses that haven't yet been migrated from Axon would need to use the legacy system temporarily.|0.875|1|0.66667|0.85094|0.62099|
|15|**what are the dependencies to start DA systems onboarding to launch a new subscription?**|Based on the launch process, DA systems onboarding has specific dependencies that must be completed first:  
  
**Primary Dependencies:**  
1. **TRD (Tax Requirement Document) completion** - DA systems onboarding occurs 2 weeks after TRD is completed  
2. **SOR (System of Record) process completion** - This is part of the tax and accounting requirements phase  
  
**Prerequisites that must be in place before DA systems onboarding:**  
- Launch creation in Digital Central with basic business information  
- Completion of launch requirements form with subscription details  
- BRD (Business Requirements Document) review and approval  
- Tax and accounting requirements generation (TRD, ARD, and related files)  
  
The timeline shows that DA systems onboarding takes 2 weeks and runs in parallel with other processes like FRK onboarding (which depends on ARD completion) and payments onboarding (which depends on SOR completion). This means the tax requirements phase must be fully resolved before DA systems onboarding can begin.|0.6875|0|0.55556|0.81581|0.47436|

​
​
||Query|Groundtruth|Notes|Deviation on Answer Correctness|
|---|---|---|---|---|
|1|**how do I launch a new digital subscription?**|To launch a new digital subscription using the Launch Acceleration (LA) console, follow this general process:  
  
**Launch Process Steps:**  
1. **Launch Initiation**: Create a new launch in Digital Central with basic business information  
2. **Requirements Collection**: Complete the launch requirements form with subscription details  
3. **BRD Review and Approval**: Share the Business Requirements Document (BRD) with stakeholders for review  
4. **Tax and Accounting Requirements**: Generate Tax Requirement Documents (TRD), Accounting Requirement Documents (ARD), and related files  
5. **System Onboarding**: Complete onboarding to various DA systems, tax systems, accounting systems, etc.  
6. **User Acceptance Testing (UAT)**: Validate all functionality through testing  
7. **Launch**: Deploy to production and go live  
  
**Prerequisites Before Starting:**  
- **General Ledger (GL) Creation**: You must work with finance partners to create GLPL (General Ledger Product Line) and GLPG (General Ledger Product Group). This can take up to 3 months and is not handled by Digital Acceleration.  
  
**Launch Creation Requirements:**  
When starting a launch in Digital Central, you'll need to provide:  
• Business information  
• Country of launch  
• Target marketplace(s)  
• Launch date (must be in the future)  
• Team email for notifications  
• Subscription benefits description  
  
The Launch Acceleration console supports launching web subscriptions (1P) sold on Amazon.com and In-App Purchase (IAP) subscriptions for Apple (iOS) and Google (Android) platforms. The goal is to enable launches in under one week without requiring SDE effort from clients.|answer_relevancy answer_correctness  
     0.762501      0.736824  
     0.761670      0.826348  
     0.762501      0.756841  
     0.793777      0.752644  
     0.776250      0.636395  
     0.762501      0.802398  
     0.736555      0.887877  
     0.829273      0.839016  
     0.760140      0.915131  
     0.737755      0.845124|0.07752|
|2|**what types of products can I launch using launch acceleration?**|Based on the Launch Acceleration capabilities, you can launch the following types of digital products:  
  
**Subscription Types:**  
• **Web Subscriptions (1P)** - Digital subscriptions sold directly on Amazon.com  
• **In-App Purchase (IAP) Subscriptions** - Digital subscriptions sold through mobile applications on both Apple (iOS) and Google (Android) platforms  
  
**Other Digital Products:**  
• **A la carte (ALC) products** - Individual digital items  
• **Bundles** - Packaged combinations of digital products  
  
Launch Acceleration is specifically designed as a one-stop shop for business clients to launch these new digital products across various channels (Amazon website, in-app purchase) and marketplaces worldwide. The platform aims to streamline the complex launch process and deliver launches in under one week without requiring significant development effort from clients.  
  
Currently, Launch Acceleration supports **B2C (Business to Customer)** business types, but **B2B (Business to Business)** launches are not yet supported.|answer_relevancy answer_correctness  
     0.886982      0.940573  
     0.869586      0.880743  
     0.869586      0.902804  
     0.869586      0.845225  
     0.886982      0.925905  
     0.785653      0.832689  
     0.869586      0.880894  
     0.869586      0.913250  
     0.886982      0.897760  
     0.886982      0.967712|0.03917|
|3|**what is the tax process involved in launching a new digital product?**|The tax process for launching a new digital product involves several key steps:  
  
## Seller of Record (SOR) Approval  
After submitting your launch requirements through Digital Central, an automated approval request is sent to the tax planning team for SOR selection. The SOR is the legal entity responsible for selling goods/services and associated taxes. Many subsequent tax and accounting actions depend on this approval.  
  
## Tax Planning Process  
The tax planning team follows these steps:  
1. **Resource Allocation**: An intake request is needed to allocate resources for Tax Requirements Document (TRD) creation  
2. **Product Classification**: Digital Central sends an automated request for approving the product tax classification based on your answers about product type, consumption model, and customer rights  
3. **TRD Creation**: Once SOR and product classification are approved, the tax planning team creates the Tax Requirements Document  
  
## Standard vs. Non-Standard TRD Timeline  
• **Standard features**: TRD creation takes less than 2 weeks using templatized requirements  
• **Non-standard features**: Requires additional review for tax implications and may need extra onboarding not tracked in Digital Central  
  
## Tax Onboarding  
After TRD creation:  
1. A request is sent to the tax engine team, which may create a Tax Engine Business Specification (TEBS) document  
2. The tax team completes deployment to Tacoma (tax calculation engine) through AIM intake  
3. For specific marketplaces like Mexico, India, and Brazil, additional tax invoicing system onboarding is required via separate SIM intake  
  
**Note**: For In-App Purchase (IAP) subscriptions, Apple and Google often handle tax calculations in many marketplaces, so full TRD and Amazon tax system onboarding may not be required, though tax approval is still obtained for every launch.|answer_relevancy answer_correctness  
     0.890509      0.959754  
     0.899814      0.922653  
     0.899814      0.895341  
     0.886232      0.903067  
     0.879390      0.941423  
     0.895287      0.917480  
     0.852300      0.959747  
     0.863494      0.857863  
     0.919589      0.829108  
     0.890759      0.959641|0.04234|
|4|**what are the accounting artifacts required to launch a new digital product?**|Based on the information provided, there are two main accounting artifacts required to launch a new digital product:  
  
1. **Accounting Requirements Document (ARD)** - This document converts business requirements (features and configurations) into accounting requirements and is automatically generated by Digital Central using the ReGen tool.  
  
2. **Journal Entry Mappings (JEM) file** - This is an Excel file from accounting and/or finance teams that ensures entries in the General Ledger (GL) are written correctly, serves as the foundation for Amazon's accounting automation, and contains accounting use cases and business requirements.  
  
Both artifacts are generated through the ReGen Console, where digital business users can create a new launch project, select relevant accounting use cases (AUC), and start the process to generate these required documents. Once the Seller of Record (SOR) is approved, Digital Central automates the ARD generation, and both the ARD and JEM files must be reviewed and approved by the accounting FBI point of contact before the launch can proceed.|answer_relevancy answer_correctness  
     0.948815      0.874568  
     0.950736      0.757824  
     0.950736      0.905198  
     0.950736      0.836195  
     0.947855      0.806138  
     0.950736      0.904975  
     0.950736      0.905198  
     0.950736      0.826010  
     0.950736      0.904975  
     0.950736      0.81010|0.05042|
|5|**what are the steps I need to take before I can start a new digital subscription launch?**|Based on the launch guide, here are the key steps you need to complete before starting a new digital subscription launch:  
  
## Pre-requisites  
  
**1. General Ledger (GL) Creation**  
This is the most critical prerequisite and must be completed with finance partners before starting:  
• GLPL (General Ledger Product Line): A four-character code for tracking revenue and costs  
• GLPG (General Ledger Product Group): A grouping that distinguishes your product type  
• GLPG Text: Usually prefixed with 'gl_' (example: gl_digital_music)  
  
**Important notes about GL creation:**  
• This process is NOT handled by Digital Acceleration (DA) or Digital Central  
• GLPG setup can take up to 3 months and requires creation in multiple systems  
• You should begin this process early as it's not included in the standard onboarding timeline  
• Re-using an existing GLPG may have complications, so ensure the product type matches  
  
**2. Merchant Creation**  
You'll need to create merchant information for payment infrastructure:  
• Create a new merchant per GL/Business per Marketplace  
• Use the Create Your Merchant (CYM) tool as a prerequisite to the Swayam console  
• Obtain proper access permissions per region from your manager  
  
Once these prerequisites are in place, you can then initiate the actual launch process in Digital Central, which involves providing business information, country of launch, target marketplaces, launch date, and team email for notifications.|answer_relevancy answer_correctness  
     0.906932      0.759100  
     0.916686      0.839938  
     0.903391      0.953206  
     0.880102      0.757160  
     0.902250      0.865510  
     0.903391      0.793467  
     0.906932      0.737792  
     0.915815      0.661959  
     0.887865      0.927906  
     0.886988      0.766236|0.08541|
|6|**what is the difference between GLPG and GLPL?**|Based on the information provided, here are the key differences between GLPG and GLPL:  
  
**GLPL (General Ledger Product Line):**  
• A four-character code used in Amazon's seven-segment accounting string  
• Has direct financial implications for recording financial activity  
• Used to track revenue and cost of sales by product or service type  
• Represents a group of products that are managed together  
• New product lines are only created if they will be reviewed at the SVP level  
• Required for ASIN activity to be translated into financial activity in the general ledger  
  
**GLPG (General Ledger Product Group):**  
• A distinct product grouping that distinguishes different types of products (like Echo devices from watches or video games)  
• More technical in nature and used for systems  
• Maps to a GLPL - this mapping is required during setup  
• Has an associated GLPG Text (usually prefixed with 'gl_', example: gl_digital_music)  
• Setup can take up to 3 months as it requires creation and setup in multiple systems  
  
**Key Relationship:**  
A GLPG must be mapped to a GLPL at the time of setup. The GLPL mapping is what enables the financial tracking, while the GLPG serves as the technical product grouping mechanism within Amazon's systems.|answer_relevancy answer_correctness  
     0.756877      0.866387  
     0.756877      0.919838  
     0.756877      0.886849  
     0.756877      0.915406  
     0.756877      0.826961  
     0.756877      0.830392  
     0.756877      0.953013  
     0.756877      0.912143  
     0.756877      0.953012  
     0.756877      0.858280|0.04361|
|7|**how long does it take to set up a new GLPL?**|Based on the information provided, GLPG setup may take up to 3 months. The document explains that this lengthy timeframe is because GLPG setup requires creation and setup in multiple systems.   
  
Since GLPL (General Ledger Product Line) mapping is required when setting up a GLPG (General Ledger Product Group), and they are closely related processes, the setup time would be part of this same 3-month timeframe. The document recommends beginning this process early if you believe your business requires a new GLPG/GLPL due to this extended timeline.  
  
It's also important to note that GL creation is not handled by Digital Acceleration (DA) or Digital Central - this process must be completed with finance partners and is not included in the standard onboarding timeline.|answer_relevancy answer_correctness  
     0.000000      0.684391  
     0.708580      0.757566  
     0.706622      0.756587  
     0.684333      0.805528  
     0.674495      0.790680  
     0.686327      0.741724  
     0.706622      0.789675  
     0.709701      0.792644  
     0.684784      0.741373  
     0.678042      0.743425|0.03413|
|8|**what is a payment preference name?**|A Payment Preference Name identifies a pre-set default payment method configuration for customers to use in future payment operations like charges, refunds, or disbursements.   
  
For businesses launching their first digital marketplace offering (for example, if Amazon acquired a company like Wondery and they wanted to sell subscriptions on Amazon), establishing their payment preference name and type is essential. Here are the key points about Payment Preference Name onboarding:  
  
• It's completed through a separate onboarding process via PayStation  
• Takes 2-3 months to complete  
• Can be started in parallel with other processes  
• Many Digital Acceleration system onboarding steps depend on having the payment preference name and type  
• Businesses don't need to wait for their Business Requirements Document (BRD) completion to start creating their payment preference name and type|answer_relevancy answer_correctness  
     0.640271      0.948578  
     0.666658      0.942227  
     0.640271      0.948578  
     0.668995      0.949079  
     0.658641      0.949364  
     0.659585      0.949079  
     0.666658      0.944874  
     0.666658      0.949396  
     0.666658      0.948109  
     0.666658      0.839820|0.03244|
|9|**how can I tell if my digital product launch is standard or non-standard?**|A digital product launch is categorized as **Standard** or **Non-Standard** based on specific criteria:  
  
## Standard Launches  
Your launch is considered standard if it meets ALL of these criteria:  
  
• **Standard Marketplace**: Targets one of the supported standard marketplaces (US, Australia/New Zealand, EU9 countries, Japan, Canada, or Mexico)  
• **Approved Seller of Record (SOR)**: Uses a pre-approved SOR with existing tax forms and bank letters  
• **Standard DA Features**: Implements only features that require minimal effort (less than 2 weeks) with pre-defined requirements  
• **Standard Payment Methods**: Uses approved payment methods for the marketplace (credit/debit cards and bank transfers)  
• **B2C Business Type**: Operates as Business-to-Customer (B2B and third-party sellers are not supported)  
  
The key advantage of standard launches is a **guaranteed 15-week timeline** from requirements submission to launch.  
  
## Non-Standard Launches  
Your launch becomes non-standard if it deviates from standard elements in one or more ways, including:  
  
• Using a non-standard marketplace  
• Requiring a non-standard Seller of Record  
• Needing workflows currently not supported  
• Adopting non-standard DA features  
• Using non-standard payment methods  
• Requesting new features or significant system modifications  
  
Non-standard launches require additional evaluation, manual configurations, and cannot guarantee the 15-week timeline. They may need extensive handling including mandatory SIM requirements, UAT, and potentially significant development effort depending on complexity.  
  
Digital Central will automatically highlight when your feature selections push your launch into the non-standard category during the requirements process.|answer_relevancy answer_correctness  
     0.912409      0.928301  
     0.737585      0.938858  
     0.737585      0.922212  
     0.737585      0.890714  
     0.885842      0.937886  
     0.912409      0.905209  
     0.737585      0.939243  
     0.737585      0.925071  
     0.737585      0.955630  
     0.737585      0.926381|0.01746|
|10|**can I use the SOR 'Servicios Comerciales Amazon Mexico S. de R.L. de C.V' in Mexico?**|Yes, you can use the SOR 'Servicios Comerciales Amazon Mexico S. de R.L. de C.V' in Mexico. According to the standard SOR mappings, this is the standard Seller of Record for the Mexico (MX) marketplace for standalone/1P subscriptions, with company code MS and support for Visa, Mastercard, Amex, and Carnet payment methods in MXN currency.  
  
However, keep in mind that you cannot choose an SOR based solely on preference - it's ultimately a tax decision. If you've previously launched a digital product in Mexico, you can use the same SOR. Otherwise, the tax planning team will determine the appropriate SOR for your specific launch requirements.|answer_relevancy answer_correctness  
     0.996888      0.999606  
     0.996888      0.924690  
     0.996888      0.924545  
     0.996888      0.924655  
     0.996888      0.924550  
     0.996888      0.924592  
     0.996888      0.915933  
     0.996888      0.916121  
     0.996888      0.916325  
     0.996888      0.881171|0.02779|
|11|**can I launch a new digital product in India using LA?  
  
  
vs  
  
Is India a standard marketplace in Launch Acceleration \(LA\)?  
  
  
**|Based on the information available, Launch Acceleration (LA) currently supports launches in specific standard marketplaces, and India is not listed among them.   
  
The currently supported standard marketplaces are:  
• US  
• Australia (serves both Australia and New Zealand)  
• EU9 (includes Germany, France, Italy, Spain, Netherlands, UK, Belgium, Poland, and Sweden)  
• Japan  
• Canada  
• Mexico  
  
Since India is not a standard marketplace, your launch would be classified as a "Non-Standard Launch." Non-standard launches deviate from standard elements and don't guarantee the 15-week timeline that standard launches offer. However, Launch Acceleration still provides a guided experience through Digital Central for all subscription launches, including non-standard ones.  
  
You would still be able to use the Launch Acceleration workflows, but the process may take longer and require additional considerations for tax, legal, and compliance requirements specific to the Indian marketplace.|answer_relevancy answer_correctness  
     0.833866      0.805075  
     0.833866      0.783211  
     0.833866      0.818312  
     0.675185      0.966919  
     0.675185      0.906880  
     0.833866      0.793028  
     0.833866      0.859516  
     0.675185      0.901678  
     0.833866      0.837732  
     0.833866      0.799051|0.0575|
|12|**is a TRD required for launching IAP subscriptions?**|Based on the information provided, a TRD (Tax Requirements Document) is **not always required** for IAP (In-App Purchase) subscriptions.  
  
For IAP subscriptions, in many marketplaces, Apple and Google handle tax calculations themselves. In these cases, a full TRD and tax onboarding to Amazon systems may not be required. However, tax approval is still obtained for every launch, and in some cases, the tax team provides testing scenarios for pre-launch validation.  
  
The requirement depends on the specific marketplace and whether Apple/Google are handling the tax calculations for that region.|answer_relevancy answer_correctness  
     0.823084      0.743487  
     0.807981      1.000000  
     0.803567      0.942308  
     0.000000      0.862362  
     0.812396      1.000000  
     0.000000      0.897569  
     0.803567      1.000000  
     0.850450      0.999639  
     0.825101      0.778874  
     0.850450      0.943681|0.09022|
|13|**what is the difference between ARK and Axon?**|Based on the information provided, here are the key differences between ARK and Axon:  
  
**ARK (Accelerated Record Keeping):**  
• Next-generation multi-tenant system built by Digital Acceleration  
• Automated onboarding through Digital Central without manual SDE effort  
• Consumes data from Amazon Digital's business systems (DOWEN, SUBEN, Caspian)  
• Abstracts onboarding to downstream systems like Flash and PSAA  
• Provides reconciliation dashboards (R4A) for tracking stock transactions  
• Scales independently for each Business System of Record  
• Offers robust failure tracking and redriving capabilities  
• Supports high data volumes (hundreds of millions of transactions per day)  
  
**Axon:**  
• Legacy financial record keeping orchestrator  
• Combines business events and self-service tenant rules  
• Requires manual onboarding with SIM intake creation  
• Clients own the configuration process  
• Uses FLASH platform for mapping business events to financial journal entry mappings  
• Requires more technical expertise and management from the client side  
  
**Migration Status:**  
ARK is replacing Axon as part of Amazon's financial systems modernization. All clients will be migrated from Axon to ARK by the end of 2026 or early 2027. New businesses and those already migrated are automatically onboarded to ARK, while businesses still on Axon must complete manual onboarding processes.|answer_relevancy answer_correctness  
     0.852448      0.897320  
     0.852448      0.849004  
     0.880615      1.000000  
     0.908781      0.999631  
     0.936947      0.960157  
     0.936947      0.934964  
     0.852448      0.897320  
     0.852448      0.930468  
     0.936947      0.979730  
     0.852448      0.937861|0.04601|
|14|**should I onboard onto Axon or ARK for my digital subscription?**|Based on the information available, you should onboard to **ARK (Accelerated Record Keeping)** rather than Axon for your digital subscription.  
  
Here's why:  
  
**ARK is the recommended choice because:**  
• It's the next-generation multi-tenant system built specifically for automating Financial Record Keeping for Amazon Digital businesses  
• New businesses and those already migrated from Axon are onboarded automatically through Digital Central without manual effort  
• It offers better scalability, robust failure tracking, and redriving capabilities  
• It provides reconciliation dashboards (R4A) for tracking stock transactions  
  
**Axon should be avoided because:**  
• It's a legacy system that's being phased out  
• It requires manual onboarding with more technical expertise and management from your side  
• All clients will be migrated from Axon to ARK by the end of 2026 or early 2027 as part of Amazon's financial systems modernization  
  
Since ARK is the future-focused solution that Amazon is actively investing in, and Axon is being deprecated, choosing ARK will save you from having to migrate later and provide you with better automation and support capabilities from the start.|answer_relevancy answer_correctness  
     0.931426      0.762773  
     0.944774      0.892191  
     0.902390      0.792602  
     0.944774      0.856020  
     0.902390      0.809579  
     0.944774      0.777174  
     0.944774      0.957896  
     0.860006      0.847148  
     0.944774      0.820977  
     0.944774      0.804414|0.05569|
|15|**what are the dependencies to start DA systems onboarding to launch a new subscription?**|Based on the information provided, the key dependencies to start DA (Digital Acceleration) systems onboarding for launching a new subscription are:  
  
**Primary Dependencies:**  
1. **TRD (Tax Requirement Document) completion** - DA system onboarding can only begin after the TRD process is completed, which typically takes 2 weeks  
2. **General Ledger (GL) creation** - This includes GLPL (General Ledger Product Line) and GLPG (General Ledger Product Group) setup, which must be completed with finance partners and can take up to 3 months  
3. **Launch creation in Digital Central** - You need to have initiated the launch with basic business information, country of launch, target marketplace(s), launch date, and team email  
4. **Requirements collection completion** - The launch requirements form with subscription details must be completed  
5. **BRD (Business Requirements Document) review and approval** - Stakeholder approval of the BRD is required before proceeding  
  
**Additional Context:**  
- The DA system onboarding itself typically takes 2 weeks once these dependencies are met  
- For standard web (1P) subscriptions in standard marketplaces, this fits into the overall 15-week timeline  
- The GL creation is particularly critical as it's not handled by DA or Digital Central and must be coordinated separately with finance partners  
  
It's important to note that GL creation should be initiated early in the process due to its extended timeline, as it requires creation and setup across multiple systems.|answer_relevancy answer_correctness  
     0.823576      0.831961  
     0.823576      0.765140  
     0.871459      0.753734  
     0.823576      0.823770  
     0.871459      0.820302  
     0.873277      0.796204  
     0.823576      0.792707  
     0.823576      0.707952  
     0.823576      0.806298  
     0.823576      0.860615|0.04176|

​
​
## Digital Central: Model Update Evaluation Results - Sonnet 4 + Nova Micro \(Critic\)
​
||Query|Groudtruth|Notes|Deviation on Answer Correctness|
|---|---|---|---|---|
|1|**how do I launch a new digital subscription?**|Here are the steps to launch a new digital subscription:  
 1. Launch Initiation: Create a new launch in Digital Central with basic business information  
 2. Requirements Collection: Complete the launch requirements form with subscription details  
 3. BRD Review and Approval: Share Business Requirements Document with stakeholders  
 4. Tax and Accounting Requirements: Generate Tax and Accounting Requirement Documents  
 5. System Onboarding: Complete onboarding to DA systems, tax systems, and accounting systems  
 6. User Acceptance Testing (UAT): Validate all functionality  
 7. Launch: Deploy to production and go live  
 Before starting, ensure you have the prerequisites in place, particularly the General Ledger (GL) creation which typically takes 4-8 weeks and must be completed with finance partners.  
 When creating the launch, you'll need to provide:  
 • Business information  
 • Country of launch  
 • Target marketplace(s)  
 • Launch date  
 • Team email for notifications|answer_relevancy answer_correctness  
     0.732469      0.838877  
     0.755200      0.468089  
     0.753204      0.744231  
     0.750421      0.788128  
     0.751863      0.822222  
     0.757998      0.693699  
     0.751863      0.891979  
     0.751863      0.665414  
    0.778462      0.836072  
     0.761873      0.692651|0.11615|
|2|**what types of products can I launch using launch acceleration?**|The Launch Acceleration (LA) console supports launching two main types of digital subscriptions:  
1. Web Subscriptions (1P) - Digital subscriptions sold on Amazon.com [internal link removed: site], also known as Amazon Wallet subscriptions  
2. In-App Purchase (IAP) Subscriptions - Digital subscriptions sold through:  
• Apple (iOS) platforms  
• Google (Android) platforms  
Currently, Launch Acceleration only supports B2C (Business to Customer) subscriptions.|answer_relevancy answer_correctness  
     0.000000      0.619901  
     0.785653      0.626874  
     0.869840      0.573840  
     0.785653      0.686326  
     0.869586      0.571416  
     0.869586      0.646852  
     0.875554      0.572742  
     0.869586      0.593033  
     0.869586      0.648856  
     0.869840      0.581088|0.03787|
|3|**what is the tax process involved in launching a new digital product?**|The tax and compliance process for launching a new digital product involves several key steps:  
1. Seller of Record (SOR) Approval  
• Digital Central automatically sends an approval request to the tax planning team  
• SOR approval is foundational as it affects subsequent tax and accounting actions  
2. Tax Planning Process  
• Requires an intake request for Tax Requirements Document (TRD) creation  
• Product tax classification needs approval  
• Tax planning team creates the TRD once SOR and classification are approved  
3. TRD Classification  
• Standard features: TRD creation takes less than 2 weeks using templates  
• Non-standard features: Requires additional review and may need extra onboarding  
• All additional requirements are reviewed for tax implications  
4. Tax Onboarding  
• Tax engine team may create a Tax Engine Business Specification (TEBS)  
• Deployment to Tacoma (tax calculation engine) through AIM intake  
• Special marketplaces (Mexico, India, Brazil) require additional tax invoicing system onboarding  
• For IAP subscriptions, Apple and Google often handle tax calculations, though tax approval is still required|answer_relevancy answer_correctness  
     0.907253      0.835306  
     0.907253      0.702747  
     0.904774      0.807909  
     0.907253      0.984195  
     0.907253      0.844042  
     0.904774      0.853107  
     0.907253      0.981423  
     0.907253      0.827411  
     0.907253      0.863010  
     0.907253      0.813884|0.07808|
|4|**what are the accounting artifacts required to launch a new digital product?**|The following accounting artifacts are required for launching a new digital product:  
1. Accounting Requirement Document (ARD)  
• Automatically generated using ReGen tool within DA  
• Contains accounting requirements derived from business requirements  
• Draft is sent to accounting FBI point of contact for review  
2. Journal Entry Mappings (JEM) file  
• Excel file from accounting/finance teams  
• Ensures correct General Ledger (GL) entries  
• Contains accounting use cases and business requirements  
• Serves as foundation for accounting automation  
Both documents need to be reviewed and approved by the accounting FBI POC. For standard launches, this approval process typically takes less than 2 weeks. However, for non-standard features or additional requirements, the approval process may take longer and requires an intake to the accounting process.  
Additionally, before these documents can be created, you need:  
• An approved Seller of Record (SOR)  
• General Ledger Product Line (GLPL)  
• General Ledger Product Group (GLPG)|answer_relevancy answer_correctness  
     0.944667      0.946526  
     0.944667      0.703799  
     0.944667      0.743030  
     0.944667      0.687578  
     0.944667      0.835415  
     0.944667      0.815213  
     0.944667      0.786804  
     0.944667      0.823274  
     0.944667      0.742928  
     0.944667      0.799360|0.07122|
|5|**what are the steps I need to take before I can start a new digital subscription launch?**|Before launching a new digital subscription, ensure you have your General Ledger (GL) creation completed with finance partners, which typically takes 4-8 weeks. This includes:  
• GLPL (General Ledger Product Line)  
• GLPG (General Ledger Product Group)  
• GLPG Text  
This GL creation process is not included in the standard 15-week onboarding timeline.  
  
During the launch, you would be asked to create or provide merchant information. It is recommended to create a new merchant per GL/business per marketplace. You can create new merchants using the CYM tool.  
  
If your business is launching for the first time in any Amazon marketplace, or is an acquisition, you need to complete the payment preference name onboarding as well.  
Other pre-requisites include:  
1. Voltron and DPW onboarding, for businesses launching for the first time.  
2. Accounting FBI intake, if the launch is non-standard.|answer_relevancy answer_correctness  
     0.902703      0.762781  
     0.828349      0.491376  
     0.840202      0.632327  
     0.898992      0.525154  
     0.843954      0.390934  
     0.891570      0.562106  
     0.902703      0.500485  
     0.955030      0.869514  
     0.902703      0.611349  
     0.891570      0.526370|0.13287|
|6|**what is the difference between GLPG and GLPL?**|Here are the key differences between GLPG (General Ledger Product Group) and GLPL (General Ledger Product Line):  
GLPG (General Ledger Product Group):  
• A technical grouping that distinguishes different types of products (e.g., Echo devices from video games)  
• Usually prefixed with 'gl_' (Example: gl_digital_music)  
• Must be mapped to a GLPL at setup  
• Setup can take up to 3 months due to multiple system requirements  
GLPL (General Ledger Product Line):  
• A four-character code used in the seven-segment accounting string  
• Used to track revenue and cost of sales by product or service type  
• Created only if they will be reviewed at SVP level  
• Used for recording financial activity in the general ledger  
  
The key relationship is that each GLPG must be mapped to a GLPL for ASIN activity to be translated into financial activity in the general ledger.  
Note that reusing a GLPG should be done carefully, as different product types may have different requirements (like tax calculations).|answer_relevancy answer_correctness  
     0.761501      0.749322  
     0.742820      0.783077  
     0.808698      0.664128  
     0.751196      0.866758  
     0.751196      0.862174  
     0.820522      0.771560  
     0.756485      0.812415  
     0.743939      0.896546  
     0.751196      0.865752  
     0.756616      0.711595|0.07213|
|7|**how long does it take to set up a new GLPL?**|Setting up a new GLPL (General Ledger Product Line) and GLPG (General Ledger Product Group) can take up to 3 months. This process must be handled with finance partners and is not managed by Digital Acceleration (DA) or Digital Central. It's important to note that this timeline is not included in the standard onboarding timeline.|answer_relevancy answer_correctness  
     0.704933      0.889023  
     0.743583      0.621410  
     0.000000      0.634762  
     0.000000      0.553372  
     0.743073      0.612107  
     0.000000      0.613464  
     0.653995      0.637523  
     0.746058      0.673542  
     0.000000      0.612583  
     0.749269      0.788927|0.09478|
|8|**what is a payment preference name?**|A Payment Preference Name identifies a pre-set default payment method configuration for customers to use in future payment operations like charges, refunds, or disbursements.  
It is a required business identifier that must be established for businesses launching for the first time in any Amazon marketplace, or for acquisitions. For example, if Amazon acquired a company like Wondery and they wanted to sell subscriptions on Amazon, they would need to go through this payment preference name onboarding process.  
It is set up through PayStation's onboarding process. It takes 2-3 months to complete, but it can be started in parallel with other processes. You need not wait until the completion of your BRD to initiate the creation of a payment preference name.  
It is a critical prerequisite as many Digital Authorization (DA) system onboarding steps depend on it.|answer_relevancy answer_correctness  
     0.674660      0.943229  
     0.631005      0.801327  
     0.677601      0.710347  
     0.725400      0.953488  
     0.669346      0.825422  
     0.648850      0.665959  
     0.643911      0.655001  
     0.664420      0.837346  
     0.657471      0.738204  
     0.696956      0.824303|0.09867|
|9|**how can I tell if my digital product launch is standard or non-standard?**|A standard launch must meet ALL of these criteria:  
1. Uses a Standard Marketplace (one of these 14):  
• US  
• Australia (serves Australia and New Zealand)  
• EU9 (Germany, France, Italy, Spain, Netherlands, UK, Belgium, Poland, Sweden)  
• Japan  
• Canada  
• Mexico  
2. Uses an Approved Seller of Record (SOR) that has been tax/legal approved for digital launches  
3. Implements only Standard DA Features (features that can be adopted with minimal effort, <2 weeks)  
4. Uses Standard Payment Methods (approved credit/debit cards and bank transfer for each marketplace)  
A launch would be considered non-standard if it deviates from any of these criteria, such as:  
• Using a non-standard Marketplace  
• Opting for a non-standard Seller of Record  
• Adopting non-standard features  
• Using non-standard payment methods  
• Requesting new features or significant modifications  
Non-standard launches may require additional review time and don't guarantee the standard 15-week timeline from requirements submission to launch.|answer_relevancy answer_correctness  
     0.896867      0.778253  
     0.929332      0.872003  
     0.964747      0.964897  
     0.994261      0.859222  
     0.929332      0.778253  
     0.994261      0.872169  
     0.896867      0.716662  
     0.905719      0.779638  
     0.929332      0.815022  
     0.929332      0.815753|0.06597|
|10|**can I use the SOR 'Servicios Comerciales Amazon Mexico S. de R.L. de C.V' in Mexico?**|Yes - 'Servicios Comerciales Amazon Mexico S. de R.L. de C.V' (also known as SCAM) is the standard Seller of Record (SOR) for Mexico (MX) marketplace with company code MS. This SOR supports payment methods including Visa, Mastercard, Amex, and Carnet in Mexican Pesos (MXN).  
However, you cannot choose an SOR based on preference alone - it must be approved by the tax team based on your specific business case and tax requirements.  
If you've previously launched a digital product in Mexico, you can use the same SOR. Otherwise, the tax team will need to determine the appropriate SOR for your specific case.|answer_relevancy answer_correctness  
     0.896867      0.778253  
     0.929332      0.872003  
     0.964747      0.964897  
     0.994261      0.859222  
     0.929332      0.778253  
     0.994261      0.872169  
     0.896867      0.716662  
     0.905719      0.779638  
     0.929332      0.815022  
     0.929332      0.815753|0.06597|
|11|**can I launch a new digital product in India using LA?**|India is not listed as a standard marketplace for Launch Acceleration (LA). The standard marketplaces currently supported are:  
• US  
• Australia (serves both Australia and New Zealand)  
• EU9 (DE, France, Italy, Spain, Netherlands, UK, Belgium, Poland, Sweden)  
• Japan  
• Canada  
• Mexico  
Launching in India would be considered a non-standard launch since it falls outside these standard marketplaces. While you can still launch a digital product in India, the 15-week timeline cannot be guaranteed as non-standard launches may require extensive evaluation and handling. This includes a mandatory SIM for tax and accounting setup, manual configurations and approvals for DA systems, as well as assessments for net new features.|answer_relevancy answer_correctness  
     0.675185      0.700024  
     0.833866      0.937513  
     0.833866      0.982361  
     0.831978      0.752816  
     0.833866      0.876915  
     0.712655      0.756669  
     0.832922      0.658070  
     0.632685      0.869849  
     0.000000      0.682252  
     0.675185      0.897364|0.1092|
|12|**is a TRD required for launching IAP subscriptions?**|For IAP (In-App Purchase) subscriptions, the TRD (Tax Requirements Document) requirements vary by marketplace. In many marketplaces, Apple and Google handle tax calculations, and hence a full TRD and tax onboarding to Amazon systems may not be required. But tax approval is still obtained for every launch. In some cases, the tax team will provide testing scenarios for pre-launch validation.|answer_relevancy answer_correctness  
        0.0      0.988340  
        0.0      0.987719  
        0.0      0.733246  
        0.0      0.699879  
        0.0      0.683425  
        0.0      0.880572  
        0.0      0.988340  
        0.0      0.730328  
        0.0      0.775287  
        0.0      0.816496|0.11766|
|13|**what is the difference between ARK and Axon?**|Here are the key differences between ARK (Accelerated Record Keeping) and Axon:  
1. System Type  
• ARK: A modern, multi-tenant system built by Digital Acceleration  
• Axon: A legacy orchestrator for digital accounting built by Digital Acceleration  
2. Onboarding Process  
• ARK: Automatic onboarding through Digital Central without manual SDE effort  
• Axon: Requires manual onboarding with client-owned configuration process and SIM intake  
3. Technical Requirements  
• ARK: Less technical overhead as implementation ownership lies with Digital Acceleration  
• Axon: Requires more technical expertise and management from the client side  
4. Features of ARK:  
• Automated data consumption from business systems  
• Independent scaling for each Business System of Record  
• Robust failure tracking  
• Built-in reconciliation dashboards  
• Handles hundreds of millions of transactions daily  
Note: All clients currently on Axon will be migrated to ARK by the end of 2026 or early 2027 as part of Amazon's financial systems modernization efforts.|answer_relevancy answer_correctness  
     0.969311      0.855587  
     0.969311      0.880125  
     0.969311      0.799897  
     0.969311      0.811040  
     0.969311      0.866242  
     0.939204      0.818225  
     0.969311      0.901564  
     0.969311      0.780351  
     0.969311      0.856153  
     0.969311      0.780351|0.04047|
|14|**should I onboard onto Axon or ARK for my digital subscription?**|You should onboard to ARK (Accelerated Record Keeping). Here's why:  
1. ARK is the next-generation system specifically built for automating Financial Record Keeping for Amazon Digital businesses  
2. New businesses are automatically onboarded through Digital Central without manual SDE effort for the standard use cases.  
3. ARK requires less technical overhead as implementation ownership lies with Digital Acceleration rather than business tech teams for the standard use cases.  
4. ARK provides reconciliation dashboards (R4A) for tracking stock transactions.  
5. All clients will be required to migrate to ARK by the end of 2026 or early 2027.  
Axon is a legacy system that's being phased out, requires more technical expertise, and needs manual onboarding. Starting with ARK now would avoid the need to migrate later.|answer_relevancy answer_correctness  
     0.572787      0.783806  
     0.548861      0.766661  
     0.764120      0.803065  
     0.546077      0.819512  
     0.782766      0.596124  
     0.778111      0.804444  
     0.898608      0.691412  
     0.875439      0.933652  
     0.666442      0.923698  
     0.528198      0.852921|0.09542|
|15|**what are the dependencies to start DA systems onboarding to launch a new subscription?**|Before starting DA systems onboarding for a new subscription launch, you need:  
1. General Ledger (GL) components:  
• GLPL (General Ledger Product Line)  
• GLPG (General Ledger Product Group)  
• GLPG Text  
2. Tax and Accounting approvals:  
• Tax Requirements Document (TRD) approval  
• Accounting Requirements Document (ARD) approval  
Note that GL creation is not handled by Digital Acceleration (DA) and typically takes 4-8 weeks to complete with finance partners. This process must be completed first as many dependencies in the DA onboarding process require these values. While you can start some aspects of the launch in Digital Central without a GLPL, the actual systems onboarding cannot proceed without these prerequisites.|answer_relevancy answer_correctness  
     0.877651      0.466961  
     0.898724      0.530507  
     0.860523      0.525206  
     0.851835      0.518917  
     0.870947      0.472474  
     0.869285      0.444058  
     0.857453      0.514654  
     0.869285      0.410570  
     0.869467      0.398549  
     0.873192      0.455177|0.04528|

## ​
​
### ​


## Links found

_No links found._
