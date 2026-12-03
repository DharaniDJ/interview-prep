# LA - Dynamic BRD Requirements

| Field | Value |
|---|---|
| Type | Quip document |
| ID | OdLaA0Cgzvdd |
| Project | Dynamic BRD |
| Words | 967 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- Current State
- Proposed Solution
- Requirements
  - Functional Requirements
  - Non-Functional Requirements

## Content

_Descoped - Q4 Scoped Design will be captured in a different doc_
## **Current State**
**Launch Acceleration**_\(LA\)_ provides a standardized **Business Requirements Document**_\(BRD\)_ template that maps client inputs to predefined fields. While this standardization ensures consistency, it creates limitations for diverse business units with unique requirements and terminology.
[image: BRD_currentstate.png]## **Problem****Statement**
Different **business units**_\(Prime, Alexa, Music, etc.\)_ have distinct vocabularies, processes, and documentation standards that does not align with the current one-size-fits-all BRD template. This mismatch results in:
* **Inadequate documentation**that doesn't capture business-unit-specific requirements
* **Forced adoption**of generic terminology that doesn't reflect actual business processes
* **Missing critical fields** that are essential for specific business units but absent from the standard template
These gaps encourages business units to onboard to LA with a completed BRD and then translating it to LA’s format which is redundant.
​
## **Proposed Solution**
Implement a federated configuration system that enables business units to **customize** BRD templates while maintaining Launch Acceleration's core standardization benefits.
[image: brdAfter.png]## Customer Impact Analysis
The target customers that will benefit from this feature are...
* **Business Unit Owners**_\(Managers\)_
 * **Role -** Defines BRD template
* **Business Unit Members**_\(Program Managers, TPMs, SDEs\)_
 * **Role -** Fills out inputs in the BRD generation form
* **Business Stakeholders**_\(SVP, VP, Directors, Managers\)_
 * **Role -** Reviews the generated BRD
* **Business Legal Team**
 * **Role - **References BRD for legal requirements _\(privacy, intellectual property management, liability, SOX\)_
* **Business Accounting/Finance Team**
 * **Role - **References BRD for accounting and finance requirements to determine standard vs non standard features.
​
Project expectations are...
* **Eliminates redundant BRD translation**
 * By allowing business units to create custom templates with their own terminology and required fields, teams can generate compliant BRDs directly in LA without needing to first create external documents and then translate them to LA's format.
* **Captures business unit specific requirements**
 * Custom input fields and validation rules ensure that critical information unique to each business unit _\(Prime's subscription models, Alexa's feature tiers \(Alexa+ Base vs Multi-Prem\), Music's licensing requirements & eMandates\)_ is properly documented rather than lost in a generic template.
* **Maintains standardization while enabling customization**
 * The federated configuration system preserves LA's core data model compatibility while allowing business units to use familiar terminology and processes, eliminating the forced adoption of generic language that may not reflect actual business operations.
​
This comprehensive documentation enables cross-functional teams (legal, finance, accounting) to reference business requirements that directly map to digital entities _\(ASIN\)_ and operational systems _\(Digital Publishing, Payment Methods, Reconciliation\)_, positioning LA as the authoritative source for downstream entity creation and management processes.
---
## Requirements
### Functional Requirements
As a **business unit owner/manager**, I want to...
|Priority|Requirement|Acceptance Criteria|
|---|---|---|
|P0|Create and save multiple re-usable BRD templates to aligns with different project or stakeholder groups within my business unit.|* Create a BRD template with name, description, and stakeholder group for my business unit.
* Save template with a confirmation message.
* Template contains audit metadata - Create timestamp, Last Updated Timestamp, Created By, Updated By|
|P0|Customize field terminology and descriptions with my business unit specific language that aligns with my stakeholder’s established vocabulary and processes.|* Select launch inputs and edit field name and description
* Present ability to revert changes to LA default definition|
|P1|Use an AI assited description recommendation option after writing my custom description.|* Opt in/out of the AI generated description
* Maintain same level of technical detail|
|P0|Configure additional business specific input fields.|* Select launch inputs and edit field name and description
* Present ability to revert changes to LA default definition|
|P0|Configure optional custom client side validation rules to all input fields.|* Set character count limits.
* Defined regex patterns for input validation.
* Create custom validation message.|
|P1|Configure optional server side validation rules to all input fields.|* Integrate external modules with with LADM service [package LaunchAccelerationDataManagementService, file src/main/java/com/amazon/launchaccelerationdatamanagementservice/validation]
* Defined validation modules in Client Launch Input Validator [package LaunchAccelerationClientInputValidation, file src/com/amazon/launchaccelerationdatamanagementservice/inputvalidation/validator] package|
|P0|Generate a preview of the complete BRD to ensure my template outputs the expected document.|* See that the filled out BRD that matches the template format.
* Switch between templates based on defined stakeholder groups|
|P1|Generate a downloadable BRD that aligns with an established communication process that I have with my stakeholders.|* Download BRD in PDF format that is properly formatted
* Generated BRD contains all fields including custom fields|

---
As a **Launch Acceleration user**, I want to...
|Priority|Requirement|Acceptance Criteria|
|---|---|---|
|P0|Complete the BRD generation form using familiar terminology specific to my business unit.|* See field names and descriptions using my business unit’s template
* Navigate form sections based on what was defined in the template
* Custom defined validation rules work as expected|
|P0|Access contextual help by referring to business specific SOPs and examples to ensure input accuracy.|* Access help text sections in the form itself
* Access help text sections next to the field tool tips
* See example values and outcomes of selected field
* External documentation links open a new tab|
|P1|Use Parker to explain field definitions on demand|* Able to click on a mechanism to prompt a parker response without manually typing the prompt
* Returns a not able to answer response when context is missing|

---
### Non-Functional Requirements
* Custom configurations must map to Launch Acceleration’s launch input data model.
* Must maintain backwards compatibility with existing launches while business units migrate to custom templates.
* System must be scalable to support concurrent configuration management across multiple business units.


## Links found

| Kind | ID or name |
|---|---|
| Package | LaunchAccelerationDataManagementService |
| Package | LaunchAccelerationClientInputValidation |
