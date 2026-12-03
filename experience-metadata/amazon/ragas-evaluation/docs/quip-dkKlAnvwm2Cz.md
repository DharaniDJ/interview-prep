# Authorization Requirements For Contracts

| Field | Value |
|---|---|
| Type | Quip document |
| ID | dkKlAnvwm2Cz |
| Project | RAGAS gate (linked) |
| Words | 979 |
| Depth | 2 |
| Found from | linked from 4YEPAbRF4tJS |

## Outline

- [💬](#comment-1)P0 Requirements
- P1 Requirements
- P2 Requirements
  - Open Questions
  - Requirements from 2024
  - Queries for DC
  - References
- Comments
  - Comment Thread 1 {#comment-1}
  - Comment Thread 2 {#comment-2}
  - Comment Thread 3 {#comment-3}
  - Other Comments

## Content

​
## [💬](#comment-1)P0 Requirements
* Restrict access at BusinessUnitId and GLCode and region level in Contracts explorer
 * View / View + Edit / View + Approve + edit / Admin access
* Restrict access in Details page if the user doesn’t have access.
* Marketplace-based access restriction due to EU compliance needs.
* UX enhancement to present a clear access-denied error message and enable users to request access.
## P1 Requirements
* Restrict access to view, search and edit contracts marked [💬](#comment-2)as highly confidential
* Restrict read/write/approve access at few business attributes such as Contract Type, Marketplace within a business.
 * We need to standardize these attributes on what attributes we let the business configure access restrictions
## P2 Requirements
* [💬](#comment-3)Restrict access at section level within a Contract.
### Open Questions
* P0 requirements are supported by DC but do we have a tracking date by when do we need P1 req?
* Should users with Approve permissions have Edit permissions to a contract?  
A- We should keep them seperate
* Highly confidential requirements are not clear. Are there multiple categories within highly confidential contracts, each with its own user-specific access permissions? Should there be option for view, edit highly confidential contracts or If the person has edit permissions to other contracts should we grant edit for highly confidential as well? Do we want to keep highly confidential contract access at business level or is this required even in sub-categories?  
AI- Nam to check with audible on this.
* Other than Marketplace and Highly confidential is there any other attribute which clients want to restrict permissions on?
* When a user is granted access to highly confidential contracts, should they also have access to all other contracts for that business by default?
* Admin usecase is it required?  
A- Yes, as P0
* Can there be an overlap between persons within businesses? As in a person has access to more than 1 business like audible and Ebooks for example?  
Yes
* Right now approve operation is not part of DC plan by when do we need this and by when  
A- DC can support this
​
AI:
UI mocks to auth to request permissions.
Will audible have to create bindle or DC creates it from them as in does this have tech team dependency from business team.
Approve access by DC with ldap - p1
Marketplace level access by when can we get from DC?
Contracts requires highly confidential at business config level
​
---
DO NOT READ
Write access in tenant gives write access to all businesses they have access to?? Is there a way to give edit access to Audible Studios business line Read access and Audible
Business team requires tenant dependency to get permissions added??
Can business hireaerchy be tenant specific??
No, only supported in edge cases
if tenant wants a different hirearchy how to configure it?? Who defines business config?
section level permissions will set in business config or in tenant bindle??
If there is someting specific to product can it still be added to business config like section level permisisons?
​
​
### Requirements from 2024
* I can restrict users from viewing and searching specific contracts **\(July 2025\)**
 * Business A should only see Business A contracts
 * NA contracts should be visible only to NA vendor managers
* I can restrict users from viewing and searching specific contracts **\(July 2025\)**
 * Ability configure approval permissions based on fields defined in business settings
 * Example - Ability to restrict access to contracts belonging to a region (e.g. NA, EU, FE)
 * Example - Ability to restrict access to contracts belonging to a certain contract type (e.g. Audible Studios, Audible Originals, Appstore SBAP, Managed Appstore etc.)
* I can restrict users from approving specific contracts **\(July 2025\)**
 * select list of users that can approve a contract
* I can restrict users from viewing and editing specific contracts **\(July 2025\)**
 * Ability to restrict access to contracts belonging to a region (e.g. NA, EU, FE)
 * Ability to restrict access to contracts belonging to a certain contract type (e.g. Audible Studios, Audible Originals, Appstore SBAP, Managed Appstore etc.)
* I can restrict users from viewing and searching contracts classified as highly confidential **\(2026+\)**
 * Ability to select group of users that have view access to the contract
* I can restrict users from viewing and editing contracts classified as highly confidential
 * Ability to select group of users that have view+edit access to the contract
* I can restrict users from viewing and searching parts of the contract classified as highly confidential (**2026+\)**
 * define list of users that can access specific sections of a contract
 * Ability to click on section properties of contract
 * Ability to select group of users that have access to the section
 * Ability to select permissions to view/view+edit for each section
* I can restrict users from viewing and editing parts of the contract classified as highly confidential (**2026+\)**
### Queries for DC
* Since the solution proposed is one way door decision why not move directly to helis rather than short term solution using bindles  
The solution is still in progress
* When we say the recommended approach is policy authoring using bindles- do we have to create bindle for each permission or can we leverage bindle locks?  
Bindle locks is not scalable as there is no programatic way to create locks.
​
### References
* Caspian Contracts PRD - Detailed Requirements [Quip doc ztytA3aZxPiv]
* Digital Central Access Management [Quip doc ikUgASInM7AS]
* CMS permissions [Quip doc 2aawA2VN8diA]
​
​
​
​


## Comments

### Comment Thread 1 {#comment-1}

> P0

Namrata Maheshwari: Does Audible need access at vertical level or BU level?

### Comment Thread 2 {#comment-2}

> as highly confidential

Namrata Maheshwari: https://quip.com/eBL9EAyydbj to check with Audible on when we need restricted access

### Comment Thread 3 {#comment-3}

> Restrict access

Namrata Maheshwari: check usecase with Audible


### Other Comments

> Thread 1

Abilash R S: also, these attributes would be different per business, right

Apoorva Narla: yes

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | ztytA3aZxPiv |
| Quip doc | ikUgASInM7AS |
| Quip doc | 2aawA2VN8diA |
