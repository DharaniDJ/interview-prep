# [💬](#comment-1)Digital Central Business Identifier

| Field | Value |
|---|---|
| Type | Quip document |
| ID | ZtYZAuNqTicc |
| Project | Federated KB / Dynamic BRD (linked) |
| Words | 5817 |
| Depth | 1 |
| Found from | linked from INejAhUyinMT |

## Outline

- Objective
- Glossary
- Problem Statement
- Mental Model
- Semantic Meaning
- [💬](#comment-3)Use Cases
- Key Decisions
  - \[Open Decision\] When to onboard a business
- Reviews & Comments
- Appendix
- Decision Summary
  - Business Identifier
  - Client Identifier
  - How businessID is defined and[💬](#comment-5) should be defined.
  - Who defines the businessID.
  - Who defines the businessID.
- Comments
  - Comment Thread 1 {#comment-1}
  - Comment Thread 2 {#comment-2}
  - Comment Thread 3 {#comment-3}
  - Comment Thread 4 {#comment-4}
  - Comment Thread 5 {#comment-5}
  - Other Comments

## Content

## Objective 
The objective of this document is to establish a mental model and framework for the businessId concept within the Digital Central platform and the broader Digital Acceleration org. It discusses the key motivations and drivers behind the need for a consistent business identifier as well as the various approaches and considerations for defining and implementing this concept across the DC platform and DA tools and services. The document establishes a common understanding for the _businessId_ that can be used to guide the design implementation and integration of this identifier across the Digital Central platform and can be extended to DA capabilities.
​
> Out of Scope: Business Profile registration and user journey for collecting business attributes.---
## Glossary
**Digital Central :**_ Digital Central _is a comprehensive portal that enables digital businesses to self-service launch and grow their DA capabilities across the full e-commerce lifecycle.
​
**Digital Central Tenant**: The team that owns a specific capabilities or service that they want to make available to digital businesses through the DC platform.
---
## **Problem Statement**
Currently, different teams and capabilities within the DA ecosystem use various identifiers specific to their domains or applications, such as standard amazon finance identifier like GL, PL, SOR-id or custom identifiers like Business Unit Id (bu_Id). This fragmented approach can lead to siloed operations and challenges in data aggregation, access control and duplicate collection and persistence of data.
​
Additionally, there is a lack of standard terminology or a singular definition that describes a digital business within DA. There are scattered configurations across DA systems and catalogs that govern how a digital business operates, built over the years as these businesses and DA systems grew organically. DA systems also have different configuration schemas, for example, DICE configuration is keyed off GL, while SubscriptionService relies on subscription provider id. This results in the following challenges:
* Challenges in streamlining and unifying digital offerings across the DA tools.
* Challenges in isolating data, access and operations for individual businesses within the DC platform.
* Inconsistent user experience and collection and persistence of duplicate information at multiple capabilities levels.
**Proposal** To address these challenges, the DC platform proposes the introduction of the _businessId_ concept. The businessId will serve as a unique identifier for each business entity onboarding onto the DA capabilities and the DC platform. It will facilitate logical segregation, isolation of data, access control and operational management for individual businesses within DC and the broader DA ecosystem.
---
## Mental Model
As DC aims to be a multi-tenant platform the introduction of a common and unique business identifier becomes a foundational design consideration. The primary motivation behind defining and implementing the businessId within the DC platform is to ensure effective data isolation, access control and operational management for each individual business within DC and holistically DA in future.
​
Currently, individual DA teams use a variety of identifiers such as GLPL/GLPG (Axon) or SOR Id or custom identifiers like buId_GL (Caspian) specific to their use cases. DC proposes a concept of businessId that provides a consistent way to manage the businesses across DC while allowing adaptation to each tenant's preferred identifiers and business definitions encapsulated in business profile.
​
DC businessId does not enforce the limitation of being tied to a single identifier used across DA or a standard identifier (GLPL/GLPG) used across Amazon. Instead, the businessId concept allows for a [💬](#comment-2)one-to-many mapping with the various identifiers used across different DA tenants and capabilities. This means the businessId is not constrained to aligning with just one GLPL or other standard identifier, but can represent the unique business entity in DC and map it to multiple identifiers to be used across DA tenants. Given the diverse needs of the DA tenants and their use cases, a one-size-fits-all approach to defining a _business_ is not feasible using standard identifiers like GLPL etc.
---
## Semantic Meaning 
The businessId serves as a central pillar for enabling effective data isolation, access control and operational management across the DC platform and its tenants. By providing a unique identifier for each onboarding business entity, DC can ensure logical segregation of data, resources, and permissions creating a multi-tenant environment.
​
Acknowledging the diverse needs and use cases of DA tenants, the businessId concept proposes flexibility as a core principle. A one-size-fits-all approach using standard identifiers like GLPL/GLPG may not be feasible or optimal for all scenarios, for example : users onboard onto Launch Acceleration(LA) to create a GL. Therefore, the proposed solution allows for a flexible mapping between the businessId and the various identifiers employed by different DA teams and capabilities across DA. This approach promotes interoperability and seamless integration while respecting the existing practices and preferences of individual tenants.
​
A business, in the context of DC, represents a unique group of users onboarded onto the platform to launch and manage a set of digital capabilities. Each business is assigned an independent namespace and identifier and all the operations associated with that business are encapsulated within this namespace. This ensures a high degree of isolation and security allowing DC platform to effectively manage and maintain the data and resources for each individual business,
​
The businessID is generated during the business onboarding process and comprises two key components: a UUID and a human-readable name provided by the business owners (Product/Tech teams). This dual-component approach ensures that the businessID is both machine-readable and user-friendly, catering to the needs of both automated systems and human stakeholders.  While the businessID will be mapped to bindle (P0 approach to solve access control use cases of LA, FRK) provided by the user during onboarding, its scope is not limited to these attributes alone. DC platform offers the flexibility to incorporate multiple business-specific attributes that are available at the time of onboarding. These attributes which will be encapsulated in the business profile, may include, business LDAP group, team email and CTI.
​
\[The following section focuses on the Business Profile concept to provide a comprehensive mental model surrounding it.\]
​
It is important to note that certain standard business attributes, such as GLPL/GLPG, sor-id, productId, and ASIN may or may not be readily available during the initial business onboarding phase. To accommodate this, DC platform defines a one-to-many relationship between the businessID and these attributes allowing for the gradual enrichment of the business profile as additional information becomes available. By encapsulating these diverse attributes within the business profile, the DC platform ensures a singular representation of each digital business enabling seamless data management, access control and consistent user experience throughout the business lifecycle in DA.
​
---
## [💬](#comment-3)Use Cases 
**\[P0\] Authorization **DC platform will use the businessId to implement access control and permissions for users and teams to access data and resources specific to business for a tenant. This ensures logical data isolation and security. The platform will also use the businessId to map users to the appropriate business context based on their persona allowing them to perform operations and view data relevant to their role.
​
**\[2025 Scope\] Centralized Data Repository **DC platform will use the businessID as a key identifier to persist and retrieve business profile data, configurations and metadata associated to the business in a centralized repository. This business profile store will serve as a single source of truth for DC tenants to collect and manage data across DA tenants tools and services.
​
**\[Future Scope\] Insights **Leveraging the businessId DC platform aims to aggregate and report on metrics, adoption of DA capabilities and performance data at the business level. This reporting capability, combined with hierarchical roll-up to client level and drill-down to for example GL level will provide stakeholders with tailored, actionable insights aligned with their specific responsibilities and organizational levels.
---
## Key Decisions 
|Decision|Options|Rationale|
|---|---|---|
|BusinessId Definition|It comprises of two key components: a unique identifier such as UUID and a human-readable name provided by the business owners.|The approach is preferred because a human-readable name for the business name will be easier for users to understand and navigate when working across multiple businesses within the DC platform. DC expects users to be aware of the business name so a more user-friendly identifier is preferred over a more complex and generated one. However, to maintain the integrity DC platform will need to implement validations to ensure the uniqueness across the id and hence for backend service to service interactions DC also proposes a unique generated identifier. Having a UUID will also address backfill use cases in case of potential conflicts in business name.|
|​|A comparatively complex approach is to have an attribute based definition that incorporates relevant business information which may include line of business, GL etc. It provides more context and meaning to the businessId making it easier to isolate businesses at a certain level, for example : GL. However, this approach may also introduce additional complexity and potential for inconsistencies across DA products as it might not be compatible with existing products or available in the phase of lifecycle.|​|
|Control Over Business Name|Either DC platform should have complete control over the generation of business name ensuring consistency and alignment with the platform's overall architecture and flexibility to allow platform owners create business segregations and aggregations based on defined set of rules (which may lossely map to a structure like_ PrimeVideo\_PrimeVideo\_Channels\_Team_|_The preferred approach is to allow businesses to have a degree of input and control over the businessID definition, enabling them to define a meaningful and intuitive identifier within their specific business context._|
|​|Allowing businesses to have some input or control over the business name definition could foster a sense of ownership and flexibility for their users experience. For example, _My\_Awesome\_PV\_Channel\_Team_|​|
|Attributes in Business ID|The businessId + businessName could be defined based on attributes such as organization name, jurisdictions, marketplace, etc.|Limiting the businessId to a single identifier like a GL group is restrictive and might not cater to all of the DA products use cases. Expanding the attributes to include relevant business information (Orgname, GL, PL) provides more context and flexibility but those will be encapsulated in the business profile. DC platform can iteratively define a one-to-many mapping between the businessId and these attributes.|
|​|The businessId and name defined as human redable name not necessarily mapping to any standard attribute like GL.|​|
|**Structure: Hierarchical vs. Flat**|A hierarchical structure, where the businessId reflects the structure of the business, for example, Alexa is an organization and line of businesses within Alexa, Alexa Communications etc could be unique business identifiers. The hierarchical approach may provide more contextual information, but it also adds complexity and introduce challenges in managing changes to the business structure and defining the granularity of hierarchy rollups.|A two level hierarchy of clientId and businessId is preferred which is analogous to AWS account Id and fleet mapping and is chosen to enable the aggregation of data and permissions at the client level and business levels to create a flexible model that can accommodate the diverse use cases of the DC tenants and customers.|
|​|A flat identifier, similar to the AWS Account ID, which does not inherently convey any organizational information.|​|

### **\[Open Decision\] When to onboard a business**
**Approach 1: One BusinessID per GL**. In this approach businessId would be mapped one-to-one with GL allowing for seamless integration with tenants who rely on GL as their primary identifier.
​
**Example:**
[image: Screenshot 2024-10-09 at 9.21.36 AM.png]​
**Advantages:**
* Accommodates use cases where tenants query business profiles based on GL.
* Simplifies data integration and querying for teams that use GL as their primary identifier.
* Provides a flexible mechanism of tenant integration where they do not have to be aware of businessId.
* Provides customers a standard guidance on deciding when to onboard a new business.
**Potential Drawbacks:**
* May not accommodate scenarios where users need to access multiple GLs. Current approach would solve this by adding the user to multiple bindles for each business.
* Teams that do not rely on GL may need to maintain additional mappings.
**Approach 2: Multiple Businesses Mapped to a GL**, where businessId would be decoupled from the GL. Instead, the business profile would model a list of GLs with each GL having associated metadata stored.
​
**Example:**
[image: Screenshot 2024-10-09 at 9.18.53 AM.png]**Advantages:**
* Accommodates scenarios where multiple businesses are associated with a single GL and users need access to all GLs by selecting one business.
* Provides flexibility for teams that use identifiers other than GL.
**Potential Drawbacks:**
* Introduces an additional layer of indirection for teams that primarily rely on GL to be businessId aware.
* May require additional mappings or adapters for teams accustomed to querying based on GL.
---
**Architectural Implications and Future Roadmap**
The businessId will serve as a logical segregation mechanism and consistent reference point across the DC platform and associated DC tenant applications. It enables proper isolation of business information and data while ensuring a seamless customer experience across DC tenants.
​
The businessID will govern low-level designs of DC tenant platform APIs and databases enabling authorization, insights generation and streamlined data retrieval.
​
Going forward, the DC team will be custodians and evangelists of business profiles, iteratively improving the attribute collection and persistence . A centralized data repository for business profile is planned serving as a single source of truth for tenants, enabling a singular repository of data management and integration across the DA ecosystem.
The businessId establishes a scalable architecture for the DC platform accommodating enhanced use cases, improved data governance and seamless user experience as the DC integrations with DA ecosystem evolves.
---
## Reviews & Comments
**Shashank’s Inputs**
* I was just talking to dasarath@ about the grouping/granularity/businessIdentify problem. Learnt a ton from that session. We should probably review our mental model with him. For now, adding my notes here
* DigitalClient: this is the client which can operate one or multiple businesses ex: PrimeVideo, Prime, Audible, Kindle
* DigitalBusiness: Each Digital business in DA means a unique GL. Businesses use GL as a way to segment their business metrics/PL/etc. A Digital client can own multiple DigitalBusinesses
* Example
 * PrimeVideo[DigitalClient]
  * PrimeVideoChannels[GL]
  * PrimeVideo subscription [GL]
 * Kindle[DigitalClient]
  * KU[GL]
  * Kindle ALC[GL]
 * Audible[DigitalClient]
  * Audible Subs & Audible ALC[ Part of the same GL]
* Based on the above, I think we want to have the concept of DigitalBusinesses at the GL level
* Should we have some concept that runs at DigitalClient level?
#### Discussion Notes with Mitul and Prashant
* Inline with Shashank’s inputs we should definitely have a hierarchical structure for LOB and the DC businessID which loosely maps to GL or Service Provider Id.
* The definition would be owned by the DC team.
* BusinessID will be a unique human readable string and will not necessarily contain of any information about LOB/GL/SOR.
* The generation of businessID will not be self serve and would require approvals from DC stakeholders to create the identifier as part of business onbaording.
* The businessID could map to a GL or SOR but this is not a requirement for DC to define a businessID. However, DC will map the businessID to GL/SOR and expects it to be a 1:1 mapping.
* We do want to introduce the concept of DigitalClient and do not recommend defining any level of aggregation/identifier above that.
* Users must be aware of the businessID for which they want to perform actions.
* For seamless aggregations and read/write operations the business and client identifiers must be coupled with data and APIs in downstream services as well.
* Service owners across DA must have knowledge of the concept and teams might have to own adapters/logic for conversions if required.
#### Discussion Notes with Saran
* Different teams in DA have a different set of identifiers, mostly GL or teams. For example, Axon creates configurations at GL level.
* Leadership tracks adoption insights at business level where business translates to Amazon org, for example : Alexa.
* DC must have an identifier to aggregate insights at org levels for leadership and adoption metrics.
* BusinessId might not directly map to existing applications identifiers. We can have team as an identifier for access controls and management but there are use cases where one team for example, FBI would need to have access for all or multiple business. DC Platform team will have to accommodate such use cases.
#### Offline notes from Prashant Gaur
* Axon has a concept of Tenant ID, and Caspian has a concept of Business Unit ID. Additionally, in the onboarding processes around these, we developed a concept around some sort of business profile. Would be great to think through how a DA-wide Business ID could replace these (and other solutions across DA) . This could include things like defining CTIs for different verticals (e.g. for AMU issues related to catalog, contact X. For issues related to FRK, contact Y, etc). Recommend discussing the above with khshort
* The onboarding process developed above included linkage back to a Bindle. A bindle may or may not be the right thing for defining ownership across DA (our use case was tied more to engineering teams) but linkage with Teams seems reasonable
* It would be good to define features around ongoing client registry maintenance. One of the regular pain points we see is trying to figure out who would be the right contact for a particular business, and finding our contacts are out of date. A regular baselining process , where we contact the owner and ensure the related business profile is still accurate, could help with this
## Appendix 
Recommended to skip this section for now, Keeping only to keep track of comments.
## Decision Summary 
The document proposes a two-level hierarchy of identifiers defined by DC platform. At the top level, there is the _clientId _which will serve as the organizational identifier for the business and at lower level _businessId_ which will be defined by teams onboarding onto DC. The client is the parent of the business and has a one-to-many relationship with the business. This hierarchy is analogous to AWS account Id and fleet mapping and is chosen to enable the aggregation of data and permissions at the client level and business levels to create a flexible model that can accommodate the diverse use cases of the DC tenants and customers.
### **Business Identifier**
* **Unique Identifier** : businessID
* **Semantic Meaning** : _Digital Business _is an individual, standalone business stream offering a set of products and services to customers using DA capabilities. For example, Prime Video Channels , Prime Video Subscriptions etc. The _businessID_ serves as the unique identifier for the business within the DC platform allowing for the isolation and management of data, access and operations for each digital business.
* **When**** is an entity instance generated** : During business onboarding life-cycle on DC.
* **Who generates the entity instance** : DC Platform customers create a businessId. It is a human readable name mapped to a bindle with one or many LDAP groups during onboarding and can be extended to multiple client specific attributes subsequently in the business registration process.
* **Who**** defines the human readable name****/description of the entity** : A business team owner.
* **Use Cases**: Authorization and Insights for all persona.
### **Client Identifier**
* **Unique Identifier** : clientID
* **Semantic Meaning** : _Digital Client_****is a larger organization that encompasses multiple individual digital businesses. For example, Prime Video , Twitch. The _clientID_ serves as the unique identifier for the clients.
* **When**** is an entity instance generated** : Derived from the Amazon organization entity name. Persisted during business onboarding.
* **Who generates the entity instance** : Predefined or generated as new organization is formed??
* **Who defines the human readable name/description of the entity** : Same as organization names across Amazon.
* **Use Cases**: Authorization and Insights for specific personas, for example : access to DA adoption metrics to L7+
> **_Note_**
> _ - The businessId is not an _
> _enforcement from DC but rather a way to identify a business within the DA ecosystem._
> _ Tenants are not forced to have a single universal businessId and can choose to use their own standard identifiers like GLPL/GLPG or _
> _SOR Id_
> _ or a custom identifier if required which will be encapsulated in the business profile. The businessId concept recommends a consistent way for DC to manage the multi-tenant environment while accommodating the diverse needs and preferences of the individual tenants. Tenants or customers must not assume businessID = GL/service-provider-id or any other identifier._[image: image]---
### How businessID is defined and[💬](#comment-5) should be defined.
### Who defines the businessID.
The responsibility for defining the businessId is another open question.
* Either DC platform should have complete control over the generation of businessId ensuring consistency and alignment with the platform's overall architecture and flexibility to allow platform owners create business segregations and aggregations as required.
* Allowing businesses to have some input or control over the businessId definition could foster a sense of ownership and flexibility for users. However, for DC platform and DA capabilities aggregations, for example, getAllLaunchesForAlexa etc will not be possible.The name of the identifier will be defined by business owners.
_\[Preferred\]__ The preferred approach is to allow businesses to have input and control over the definition of the businessId. This fosters a sense of flexibility for the user as they can define an identifier that is meaningful and intuitive for their specific business context._
### Who defines the businessID.
The responsibility for defining the businessId is another open question.
* Either DC platform should have complete control over the generation of businessId ensuring consistency and alignment with the platform's overall architecture and flexibility to allow platform owners create business segregations and aggregations as required.
* Allowing businesses to have some input or control over the businessId definition could foster a sense of ownership and flexibility for users. However, for DC platform and DA capabilities aggregations, for example, getAllLaunchesForAlexa etc will not be possible.The name of the identifier will be defined by business owners.
_\[Preferred\]__ The preferred approach is to allow businesses to have input and control over the definition of the businessId. This fosters a sense of flexibility for the user as they can define an identifier that is meaningful and intuitive for their specific business context._
​
​


## Comments

### Comment Thread 1 {#comment-1}

> Digital Central Business Identifier

Phyllis Jin: It would be helpful to define the business requirements and non-functional requirements (if any), and reader could give me thoughts based on the requirements (take away from today's discussion :) )

### Comment Thread 2 {#comment-2}

> one-to-many mapping

Shashank Agarwal: Based on the above diagram, I thought a BusinessID would map to only 1 other identifier(like GL). May be the other way round [n:1 :: BId: otherIdentifiers]?

Rainy Jain: Yes, I'll make this correction.

Hesham Darwish: I think we need to discuss this, we do have clients that manage multiple GLs

Example: Same Alexa team manages AEA and Banyan - 2 different GLs

Prashant Brahme: Then this should be handled at the access control level. We capture them as separate businessIDs but the bindle has the same LDAP.
👍 1

Rainy Jain: +1

### Comment Thread 3 {#comment-3}

> Use Cases

Shashank Agarwal: +1 on the segmentation of the use-cases and scope

### Comment Thread 4 {#comment-4}

> 

Hesham Darwish: we should have a relation between marketplace and SOR

Rainy Jain: A bindle can have multiple teams. We will use bindle for AuthZ use cases alongside information like team email, CTI etc during onboarding.

A bindle can have multiple teams. We will use bindle for AuthZ use cases alongside information like team email, CTI etc during onboarding.

A bindle can have multiple teams. We will use bindle for AuthZ use cases alongside information like team email, CTI etc during onboarding.

In businessId or should we persist it?

In businessId or should we persist it?

In businessId or should we persist it?

In business profile.

In business profile.

In business profile.

Nitish Sekar: +1. I think we need to clarify the individual relationships between businessId and the other metadata called out here.

+1. I think we need to clarify the individual relationships between businessId and the other metadata called out here.

+1. I think we need to clarify the individual relationships between businessId and the other metadata called out here.

Rainy Jain: businessId is an identifier for a business profile. The graph is expansion of business details.

businessId is an identifier for a business profile. The graph is expansion of business details.

businessId is an identifier for a business profile. The graph is expansion of business details.

Business profile would encapsulate all these identifiers.

Business profile would encapsulate all these identifiers.

Business profile would encapsulate all these identifiers.

Nitish Sekar: As I mentioned above, my understanding is that multiple business can launch products mapped to the same GL. So a N:1 relationship. But would that be the case with SOR? Can a single businessId be mapped to multiple values for these metadata?

As I mentioned above, my understanding is that multiple business can launch products mapped to the same GL. So a N:1 relationship. But would that be the case with SOR? Can a single businessId be mapped to multiple values for these metadata?

As I mentioned above, my understanding is that multiple business can launch products mapped to the same GL. So a N:1 relationship. But would that be the case with SOR? Can a single businessId be mapped to multiple values for these metadata?

Rainy Jain: Depends, for marketplaceId it can be true but not for GL

Depends, for marketplaceId it can be true but not for GL

Depends, for marketplaceId it can be true but not for GL

Prashant Brahme: Maybe this also depends on the data model for business profile which is undefined as of now?

Maybe this also depends on the data model for business profile which is undefined as of now?

Maybe this also depends on the data model for business profile which is undefined as of now?

Rainy Jain: Yes business profile is out of scope of the document. This diagram provides a mental model on flexibility and limitations of business profile schema.

Yes business profile is out of scope of the document. This diagram provides a mental model on flexibility and limitations of business profile schema.

Yes business profile is out of scope of the document. This diagram provides a mental model on flexibility and limitations of business profile schema.

### Comment Thread 5 {#comment-5}

> should be defined.

Shashank Agarwal: I am not sure if we need to have the same attribute solve for both the problems

I am not sure if we need to have the same attribute solve for both the problems

may be we could have UUID/BID and BusinessName [I am sure I am missing something though :) ]

may be we could have UUID/BID and BusinessName [I am sure I am missing something though :) ]

Phyllis Jin: If businessId is unique, should business name be unique as well? If yes, we could let client provide business name, and we could generate business id for them based on the name

If businessId is unique, should business name be unique as well? If yes, we could let client provide business name, and we could generate business id for them based on the name

Rainy Jain: We can have the concept of name and id but since the users when selecting and tracking adoption or performing operation will always be using business name as it is human readable I would recommend having a name as identifier. This is to also have guardrails around duplicate names by two different teams and then if a user happens to be a part of both teams gets confused as business name is same.

We can have the concept of name and id but since the users when selecting and tracking adoption or performing operation will always be using business name as it is human readable I would recommend having a name as identifier. This is to also have guardrails around duplicate names by two different teams and then if a user happens to be a part of both teams gets confused as business name is same.

Shashank Agarwal: Interesting, I forget but in the Vendor world we used to have concepts around ID, VendorCode, VendorName etc - I wonder if we can almost borrow some of this modeling

Interesting, I forget but in the Vendor world we used to have concepts around ID, VendorCode, VendorName etc - I wonder if we can almost borrow some of this modeling


### Other Comments

> Thread 1

Hesham Darwish: we should have a relation between marketplace and SOR

Rainy Jain: In businessId or should we persist it?

In businessId or should we persist it?

In businessId or should we persist it?

In business profile.

In business profile.

In business profile.

---

> Thread 2

Rainy Jain: A bindle can have multiple teams. We will use bindle for AuthZ use cases alongside information like team email, CTI etc during onboarding.

A bindle can have multiple teams. We will use bindle for AuthZ use cases alongside information like team email, CTI etc during onboarding.

A bindle can have multiple teams. We will use bindle for AuthZ use cases alongside information like team email, CTI etc during onboarding.

---

> Thread 3

Rainy Jain: A bindle can have multiple teams. We will use bindle for AuthZ use cases alongside information like team email, CTI etc during onboarding.

---

> Thread 4

Rainy Jain: In businessId or should we persist it?

In business profile.

---

> Thread 5

Nitish Sekar: +1. I think we need to clarify the individual relationships between businessId and the other metadata called out here.

+1. I think we need to clarify the individual relationships between businessId and the other metadata called out here.

+1. I think we need to clarify the individual relationships between businessId and the other metadata called out here.

Rainy Jain: businessId is an identifier for a business profile. The graph is expansion of business details.

businessId is an identifier for a business profile. The graph is expansion of business details.

businessId is an identifier for a business profile. The graph is expansion of business details.

Business profile would encapsulate all these identifiers.

Business profile would encapsulate all these identifiers.

Business profile would encapsulate all these identifiers.

Nitish Sekar: As I mentioned above, my understanding is that multiple business can launch products mapped to the same GL. So a N:1 relationship. But would that be the case with SOR? Can a single businessId be mapped to multiple values for these metadata?

As I mentioned above, my understanding is that multiple business can launch products mapped to the same GL. So a N:1 relationship. But would that be the case with SOR? Can a single businessId be mapped to multiple values for these metadata?

As I mentioned above, my understanding is that multiple business can launch products mapped to the same GL. So a N:1 relationship. But would that be the case with SOR? Can a single businessId be mapped to multiple values for these metadata?

Rainy Jain: Depends, for marketplaceId it can be true but not for GL

Depends, for marketplaceId it can be true but not for GL

Depends, for marketplaceId it can be true but not for GL

Prashant Brahme: Maybe this also depends on the data model for business profile which is undefined as of now?

Maybe this also depends on the data model for business profile which is undefined as of now?

Maybe this also depends on the data model for business profile which is undefined as of now?

Rainy Jain: Yes business profile is out of scope of the document. This diagram provides a mental model on flexibility and limitations of business profile schema.

Yes business profile is out of scope of the document. This diagram provides a mental model on flexibility and limitations of business profile schema.

Yes business profile is out of scope of the document. This diagram provides a mental model on flexibility and limitations of business profile schema.

---

> Thread 6

Nitish Sekar: +1. I think we need to clarify the individual relationships between businessId and the other metadata called out here.

Rainy Jain: businessId is an identifier for a business profile. The graph is expansion of business details.

Business profile would encapsulate all these identifiers.

Nitish Sekar: As I mentioned above, my understanding is that multiple business can launch products mapped to the same GL. So a N:1 relationship. But would that be the case with SOR? Can a single businessId be mapped to multiple values for these metadata?

Rainy Jain: Depends, for marketplaceId it can be true but not for GL

Prashant Brahme: Maybe this also depends on the data model for business profile which is undefined as of now?

Rainy Jain: Yes business profile is out of scope of the document. This diagram provides a mental model on flexibility and limitations of business profile schema.

---

> Thread 7

Hesham Darwish: Yes we should

We want to ensure we have a centralized place that defines the business in any MP

Rainy Jain: I have added this data as a placeholder what data goes in business profile I'm keeping as out of scope for now. But suggestions and discussions are welcome here.

Prashant Brahme: yeah, currently this data model is confusing. We can mention we would have a sort key to collect data for businessIDs across markets

Rainy Jain: I'm keeping as out of scope for this document as we would need more use cases to justify each key in the data model.
👍 1

---

> Thread 8

Shashank Agarwal: I am not sure if we need to have the same attribute solve for both the problems

may be we could have UUID/BID and BusinessName [I am sure I am missing something though :) ]

Phyllis Jin: If businessId is unique, should business name be unique as well? If yes, we could let client provide business name, and we could generate business id for them based on the name

Rainy Jain: We can have the concept of name and id but since the users when selecting and tracking adoption or performing operation will always be using business name as it is human readable I would recommend having a name as identifier. This is to also have guardrails around duplicate names by two different teams and then if a user happens to be a part of both teams gets confused as business name is same.

Shashank Agarwal: Interesting, I forget but in the Vendor world we used to have concepts around ID, VendorCode, VendorName etc - I wonder if we can almost borrow some of this modeling

## Links found

_No links found._
