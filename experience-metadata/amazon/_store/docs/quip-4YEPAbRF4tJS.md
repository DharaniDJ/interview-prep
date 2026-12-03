# Access Management For Digital Central Tenants

| Field | Value |
|---|---|
| Type | Quip document |
| ID | 4YEPAbRF4tJS |
| Project | RAGAS gate (linked) |
| Words | 6584 |
| Depth | 1 |
| Found from | FXnSALyZD6X0 / BPe4Ay4coRg1 / EkKGAIhVeTYR |

## Outline

- Purpose
- Glossary
- Background
- [💬](#comment-1)Functional Requirements
  - Business Client Permissions
  - Tenant App Team Member Permissions
  - Digital Central team Permissions
- [💬](#comment-8)Managing User Personas for Tenants on DC
  - Digital Central Namespace and Resource Structure
- Onboarding a New Tenant under DC Access Management
  - Centralized Access Management
  - Access Control Flow in Digital Central Application
  - Dynamo DB table -
  - User Profile Cookie -
  - GetUserPermission API -
  - CreateDCTenant API -
- Managing permissions for Business Clients on DC Apps
  - Task Breakdown
- Appendix
  - Meeting with Caspian \(01/02/2025\)
- Caspian-Requirements Specific
  - Digital Central Bindle and Permissions Structure
  - FAQs
  - Functional Requirements for LA
  - User Personas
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
  - Other Comments

## Content

## Purpose 
The purpose of this document is to define a comprehensive and persona-driven access control solution for the Digital Central (DC) platform. This solution aims to provide a standardized, scalable, and extensible framework for managing permissions across tenant applications, such as Launch Acceleration (LA), while ensuring minimal operational overhead for DC tenants. By leveraging Bindle resources, the proposed model enforces granular control over applications, data, and actions, streamlining user access management and supporting seamless integration for both the DC platform team and tenant teams.
​
## Glossary
* **Launch Acceleration \(LA\):** A new initiative from DA to accelerate all launch required task executions including Tax, Accounting, Payment etc. across all digital businesses.
* **BRASS**: Bindles Resource Authorization Support System
* **Bindle**: A Bindle [wiki: Bindles] is a team-owned collection of related resources for which permissions should be managed as a single entity.
* **Business Group**: Businesses like Ring, Blink
* **Bindle Locks**: A Lock is an object that represents a single permission. That permission can be granted to people, Groups, Teams, and service identities.
* **Tenant**: Any application launched within Digital Central
​
## Background
Currently, we manage admin permissions for DC and LA teams using centralized Bindle locks. This has limited functionality as we could only disable/enable admin permissions through lock/unlock operation. Anyone who needs access to DC apps will need to be added to the bindle lock and will have full access to the app. We need to have more granular control over application features and user actions. For eg: Provide read only permission to DA/non-DA users for the LA app **_OR_** FRK team must only access the FRK app and not any other application on DC as per requirement. For business clients, currently we only support admin persona for all users that are part of the business. The goal is to enable persona based authorization where different users can have permissions to view/modify parts of application as per requirement.
​
## [💬](#comment-1)Functional Requirements
As of now, we have the following requirements considering business clients and tenant applications on Digital Central -
### Business Client Permissions
* As a business client, I should have [💬](#comment-2)business level access across all applications in Digital Central, for eg: If I belong to AlexaBanyan, I should be able to see launches, documents, etc w.r.t AlexaBanyan across several DC apps
* As a business client, [💬](#comment-3)if I have edit permission I should be able to makes changes to business specific data in DC applications for the businesses that I am a part of, for eg: In _Launch Acceleration application_ I should be able to _Create/Submit/Edit_ a launch
* As a business client, if I have [💬](#comment-4)read permission I should be able to only read business specific data in DC applications for the businesses that I am a part of, for eg: In _Launch Acceleration application_ I should be able to see all launches for the businesses that I have permissions to
* As a business client, if I have read permission I should not be able to take any actions, for eg: In Launch Acceleration application I should not be able to Create/Submit/Edit a new launch
### Tenant App Team Member Permissions
* As a tenant, I should only have access to my tenant app on Digital Central
* As a tenant, I should [💬](#comment-5)not be able to view data for other applications unless explicitly granted access, I should still see cards for all applications
* As a tenant, I should own and manage permissions to my application in DC
* As a tenant, I should be able to add business clients and other users/teams/posix/ldap to my tenant application
* As a tenant, I should be able to assign specific permissions to users or groups for my application
* As a tenant, I should be able to define custom operations(eg: Can Approve, etc) for my applications
###  Digital Central team Permissions
* [💬](#comment-6)[💬](#comment-7)As a Digital Central team member, I should have read permission for all applications in Digital Central
​
## [💬](#comment-8)Managing User Personas for Tenants on DC
### Digital Central Namespace and Resource Structure
> What is a namespace?
> 
> 
> Before we start defining resources in Bindles, we need a namespace. For instance, the Apollo Environment resource type is defined in the "apollo" namespace. Similarly,
> _**DigitalCentral**_
> is our dedicated namespace for DC-related resources. A namespace specifies who can modify resources, whether the resource types are visible to others, and who owns the definitions inside them.​
The DigitalCentral namespace [bindles page] is
* Owned by the DC team.
* Used to define and manage resources for Digital Central and its tenant applications (e.g., Launch Acceleration).
​
> What is a resource type?
> 
> 
> Resource types are definitions for objects \(or 'resources'\) in your system. You should control the lifecycle of objects you create a resource type for. The objects you create resource types for should also have \(or need\) strong ownership. Here are the
> guidelines [wiki: Bindles / Bindles_Onboarding_Guidance / Definition]
> from the bindles team for creating new bindle resource types.​
For instance, in Digital Central
* The Launch Acceleration resource type under the DigitalCentral namespace governs access and operations for the Launch Acceleration app.
* New applications onboarded to Digital Central will have their own resource types defined under this namespace.
​
[image: no caption]_DC and LA resource types under DC namespace_
​
#### Current DC and LA Resource Types
The DigitalCentral namespace currently includes resource types for:
* Digital Central (DC)
* Launch Acceleration (LA) Application
Supported Operations by DC:
* _Can View_: Allows users to see resources without modifying them.
* _Can Edit_: Allows users to modify resources.
_Bindles team suggests to keep the operations list minimal and intuitive for managing permissions. _
​
​
[image: no caption]​
_Operations and Actor Types_
​
​
**_Below is an example_** of DC bindle which currently holds the bindle lock resource, I have additionally created DC Application and LA Application resources. Later we will create LA application in LA bindle and not in DC bindle.
[image: Screenshot 2024-12-15 at 10.32.35 PM.png]​
Adding view permissions for myself for LA Application -
[image: Screenshot 2024-12-16 at 9.07.57 AM.png]​
Now this can help me get just the view permission **just** for the LA Application.
​
## Onboarding a New Tenant under DC Access Management
### Centralized Access Management
DC offers a single platform to manage access and permissions for all tenant applications. Tenants do not need to build or maintain separate access control systems for their applications. Tenant autonomy with federated management allows tenants to independently manage user access, assign permissions, and define and operations through their bindles.
​
For any new tenant on DC, we will have a bindle owned by the tenant team, create resource types within it for each tenant application for which they control access and let them grant permissions to users/teams/posix/ldap for their own bindle resources(_Bindle resources will represent their application interface on DC_).
​
[image: image]​
​
_Digital Central Bindle and Permissions Structure_
​
​
Below is the detailed approach and steps for onboarding a new tenant under Digital Central Access management -
​
* Any tenant application who wants to onboard with DC will provide us with a bindle which they want to use for Digital Central access permissions
* The [💬](#comment-9)DC team will create a resource type for them under the DigitalCentral namespace in gamma environment [bindles page].
 * Go to the gamma environment , [bindles page] enter DigitalCentral in the input field for Namespace name and click on Modify Existing Definition
* Create the tenant resource type following the guidelines [wiki: Bindles / Bindles_Onboarding_Guidance / Definition] and set up the default operations(_View_ and _Edit_) [_radio buttons_]
* Verify the changes in gamma **before****promoting to prod** from the bindles UI
* Then DC team will create bindle resources in the format `_Tenant\_DC\_Access_` under the tenant bindle.
* After this, tenants will be able to add **_Users/Business LDAP groups_** with required permissions for their resource within their bindle, _for example_: give FBI team _Edit_ permissions on `Access\_DC\_Regen` bindle resource under the Regen bindle or give `_UserX_`_ View _permissions_ on `LaunchAcceleration\_DC\_Access` bindle resource under the _LaunchAcceleration team bindle
​
The tenant teams own and manage permissions for their applications, reducing the operational overhead for the DC team. This will follow the federated model approach. This approach will enable easy addition of new personas, as it will only require addition of new bindles for every new tenant _**OR**_ a set of permissions to a set of users in the existing bindle.
​
​
> Note: We will create tenant bindle resources in both gamma and prod, so we need gamma and prod bindles from the tenant. Gamma resources will be used in digital central beta environment as our backend in beta can only make calls to the bindles gamma.​
DC will provide this basic layer of authorization for tenant apps and then the tenants will be able to build on top of this if they would like to enforce more granular permissions for eg: adding additional operations eg: _Can approve, etc._
​
> Note: When deciding what operations you need, take a minimalist approach. The more operations you choose between, the more likely you are to choose incorrectly. If your model has more than 5 operations, your model is probably too complicated. Can any of your operations be combined?## How will we manage this access?
**Determine User Context **- When a user accesses the DC application, the system first determines whether the user belongs to a _Business Group_ and then determines to which _Tenant Application _user has permissions for:
* If the user belongs to a business group, we proceed with the current access control mechanism
* If the user does not belong to any business group, we will hide the business specific data from the user and render the applications data as per their permissions
**Access Control Page and API Calls -**
* The GetBusinessGroup API is invoked to fetch the businesses the user belongs to if any
* The GetUserPermission API is invoked to fetch the user’s permissions on all applications
* This data is then securely persisted in a cookie on the frontend for efficient access
**Frontend Permissions Parsing **- DC frontend will parse the `digital-central-authorized-businesses` cookie `digital-central-user-permissions`_cookie_ to retrieve the user’s permission data. Based on the permissions:
* The application dynamically renders the authorized parts of the interface that the user is permitted to access
* Unauthorized [💬](#comment-10)components are hidden or restricted by wrapping them in higher order components
**[💬](#comment-11)Tenant Application Rendering **- To manage tenant application cards:
* Each tenant application card will be wrapped in a Higher-Order Component (HOC)
* The HOC is responsible for checking the user’s permissions from the cookie
* The user can access the application if they have at-least read access to the corresponding tenant application
* If the user does not have permission, the soft-landing CX will be triggered so the user can get access to the corresponding bindle
If the cookie does not exist or permissions are invalid, the HOC will ensure that:
* The user is redirected to the _/access-control_ page so they see what permissions they have and request access accordingly to the respective application
​
### Access Control Flow in Digital Central Application
[image: AccessPersona2 (2).png]​
### Dynamo DB table -
* [💬](#comment-12)[💬](#comment-13)**TenantRegistry**_\- _Store all tenants’ bindles and resources so that we can check user permissions on the same. For eg: Regen and Regen_DigitalCentralAccess. If a user belongs to multiple teams, in other words if a user has permissions for both FRK and LA for instance, we will be able to capture that.
​
### User Profile Cookie - 
The value of each cookie will encapsulate user permissions in a structured format, such as JSON, for easy parsing and interpretation. The frontend parses this cookie to dynamically render only the authorized parts of the interface.

```
[💬](#comment-14)  
**Example**** ****Cookie**** ****Content****:**  
  
    [  
        {  
            "tenantId": "LaunchAcceleration",  
            "operation": ["View", "Edit"]  
        },  
          
        {  
            "tenantId": "FRK",  
            "operation": ["View", "Edit"]  
        }  
    ]
```
​
### **GetUserPermission API - **
This API retrieves tenants based on the user alias in the request. If the user alias belongs to any tenant, it returns the tenants that the user is part of. If user alias does not belong to any tenant, it lists all registered tenants with corresponding bindle IDs. We will leverage BRASS API to perform this check. The API functionality will be very similar to the existing GetBusinessGroups API
​

```
Request:  
  
{  
  "userAlias": "string" // Alias of the user visiting the console  
}  
  
Response:  
  
{  
  "tenantGroup1": [  
    {  
      "operation1": "string",   
      "operation2": "string"  
    }  
  ],  
  "tenantGroup2": [  
    {  
      "operation1": "string",   
      "operation2": "string"    
    }  
  ]  
}  

```
​
### CreateDCTenant API - 
[💬](#comment-15)For a new tenant, they will need to register themself on DC. This API will be called to create their account with their application name and bindle.
​

```
Request:  
{  
tenantName: Name of tenant eg: Regen  
bindle: Team Bindle in the format eg: Regen_DigitalCentralAccess  
}  
  
Response:  
status: StatusCode 
```
> Note: Bindles also supports using CLI to create resources\(just a single command\), I am open to use that option since we will not have as many tenants that we need to build an API. This would also depend on the way we are adding entries to DC Config Store​
## Managing permissions for Business Clients on DC Apps 
> Note: The reason to have separate cookies for tenant and business users is -
> 
> 
> Any non DA user will read permission for LA may not be allowed to view onboarding data whereas any client from a business might need to view the onboarding data.​
As of now, the user personas and their corresponding access requirements include, but are not limited to, the following -
• **Admin**: Responsible for creating, managing and submitting an onboarding.  
 •** Read only**: Limited access based on assigned permissions, can create an onboarding but cannot submit it
​
Client actions restricted only with Read permissions:
* TODO cards
* Submit an onboarding
* Edit an onboarding
We will wrap the TODO actions, submit and edit buttons in HOCs and only render these if the user has permissions. We will re-use the existing `digital-central-authorized-businesses` cookie for this use case
​
​
### Task Breakdown
|Task|LOE(in weeks)|SIM|Notes|​|
|---|---|---|---|---|
|Create cookie for user profile|0.5|​|​|​|
|Create DB for TenantRegistry|​|​|covered in service registry|​|
|Update GetBusinessGroups API|1|​|​|​|
|CreateDCTenant - backend|1.5|​|​|​|
|GetUserPermission- backend|1.5|​|​|​|
|GetUserPermission - frontend integration|1.5|​|​|​|
|Create HOC to wrap individual tenant app cards|0.5|​|​|​|
|Create HOC to wrap action buttons, TODOs|1.5|​|​|​|
|Restrict user View based on permissions for read only for LA|1.5|​|​|​|
|Buffer(Fixes/SOPs)|1|​|​|​|
|Total|10.5|​|​|​|

​
## Appendix
---
### Meeting with Caspian \(01/02/2025\) 
Authentication Requirements For Contracts [Quip doc dkKlAnvwm2Cz]
## Caspian-Requirements Specific 
### Digital Central Bindle and Permissions Structure
[image: no caption]​
​
​
* Along the lines of this structure, Caspian team will provide DC with a bindle which Caspian can use for managing permissions to their console.
* In that bindle, DC will create Caspian bindle resource, with Can View and Can Edit permissions which will enable the same actions for their console. Caspian team can grant these permissions to business clients, vendor managers, other users/team etc. and restrict actions on their console based on these permissions
* For requirements about specific operations, eg: User can modify a certain section of the contract, Caspian can add and own operations for their resource type, following the guidelines [wiki: Bindles / Bindles_Onboarding_Guidance / Definition] from b4A bindles.
* Digital Central will provide two cookies for permissions management, one(`digital-central-authorized-businesses`) will contain businesses to which the user belongs to and the other(`digital-central-user-permissions`) will contain permissions that user has for the Caspian console as well as other DC consoles.
* Using the above two cookies, Caspian can enforce any kind of access control for their users
* DC will provide certain generic higher order components which can be used across tenant applications to wrap individual components(eg: action buttons, etc), this will enable checking permissions for users through the cookies before enabling such actions for them
* [💬](#comment-16)[💬](#comment-17)DC will provide a business identifier and marketplace level mapping, based on this Caspian should be able to enforce access control for users belonging to different businesses.
​
​
---
### FAQs 
* What is the DC namespace?
 * Before we start defining resource types in Bindles, we need a namespace. For instance, the Apollo Environment resource type is defined in the "apollo" namespace. A namespace specifies who can modify resources, whether the resource types are visible to others, and who owns the definitions inside them.
 * We have our own namespace created as DigitalCentral [bindles page] owned by the DC team where we will define the resource types for each tenant.
* How we create resource types? Who should have permission to create resource types?
 * [wiki: Bindles / Bindles_Onboarding_Guidance / Definition] -
 * DC team will have permissions to create the resource types
* What are the granular permissions/operations we would be supporting by default? What would be the operation combinations? (We should ideally have operation combos, instead of having "Read" and "Read Only" operations for LA, for example)
 * By default we will support **_View_** and **_Edit_** and an operation combination **_ViewAndEdit_** which enables both view and edit for users
​
### Functional Requirements for LA
* As a business client, [💬](#comment-18)if I have edit permission I should be able to
 * Create a new launch
 * Submit TODO cards
 * Submit an onboarding
 * Edit an onboarding
* As a business client, if I have [💬](#comment-19)read permission I should be able to
 * [💬](#comment-20)Create a new launch
 * See all launches for the businesses that I have permissions to
* As a business client, if I have read permission I should not be able to
 * Submit TODO cards
 * [💬](#comment-21)Submit an onboarding
 * Edit an onboarding
### User Personas
As of now, the user personas and their corresponding access requirements include,[💬](#comment-22) but are not limited to, the following -
* As a FBI user, I should have access to dochub
* As a Eywa user, I should be able to access and review UAT execution
* As a Regen user, I should have access to the regen console
* [💬](#comment-23)As a FRK user, I should have access to the FRK console
* As a LA ReadOnly user, I should have read only access to the LA app
* As a business client, I should have view/edit/both access to the business specific launches


## Comments

### Comment Thread 1 {#comment-1}

> Functional Requirements

Rainy Jain: As a requirement, lets also identify/recommend at what steps personas should be created and how would their onboarding flows look like.

### Comment Thread 2 {#comment-2}

> business level access

Tahsin Kazi: What would this permission allow exactly?

Aditi Shukla: This would be business specific data, for eg: business launches in LA

### Comment Thread 3 {#comment-3}

> if I have edit permission

Nitish Sekar: "If I have edit permissions to LA". Keep the functional requirements generic enough to apply to any tenant application, and use the sub-points here as an example for how it might look in LA.

Aditi Shukla: Makes sense, I will modify this

### Comment Thread 4 {#comment-4}

> read permission

Phyllis Jin: curious: are we also exposing docs in DocHub to people with read access?

Nitish Sekar: My assumption is that DocHub would bee treated as its own sub-application from an access control point of view, and the only folks with access to it must be ClientX and FBI.
👍 1

Folks with read access to LA would have access to the docs via the dashboard
👍 2

Aditi Shukla: Yes, we will treat dochub as a separate tenant, they will have their own bindle through which they can control access to the DocHub console.

### Comment Thread 5 {#comment-5}

> not be able to view

Nitish Sekar: This is more of a CX question. But yes, the functional requirement should be that users can't see data from tenant apps that they don't have permission to, and should ideally see the soft-landing CX.

Aditi Shukla: Yes, will review the doc with Hesham separately and clarify this with him

Post discussion: All users should be able to see the tenant application cards on DC and the users who don't have permission to a certain app will be handled by soft-landing CX, then they can reach out to the tenant to get access to the corresponding bindle for access to the application

### Comment Thread 6 {#comment-6}

> As a Digital Central team member, I should have read permission for all applications in Digital Central

Tianyu Qi: and read permission to all launches/businesses?

Aditi Shukla: permission overrides/confidentiality?

### Comment Thread 7 {#comment-7}

> As a Digital Central team member, I should have read permission for all applications in Digital Central

Tianyu Qi: and read permission to all launches/businesses?

Aditi Shukla: permission overrides/confidentiality?

### Comment Thread 8 {#comment-8}

> Managing User Personas for Tenants on DC

Nitish Sekar: Before we document the "how" of it, we need to document our mental model. From what I've read, the mental model seems to be to have a bindle for each tenant team, create resource types within it for each tenant application for which they control access and let them grant permissions to said resource types. But does that address all our requirements? Adding some questions below.

1. This solution would make sense for teams with their own applications. What about FBI? They aren't a tenant, but they should have access to certain apps by default. Is the expectation that tenant teams who have FBI as their clients should grant them the relevant resource type permissions? 

Also, what about the "admin" persona? As the platform owners, our team should have at least read permissions to all tenant applications, unless prohibited by privacy and/or confidentiality requirements. Would we rely on tenants to enforce that with their bindles?

> Any tenant who wants to onboard with DC will provide us a bindle and their resource type. Then we will create resources under their bindle.

2. Is this the guardrail that we have to ensure tenants can't grant resource type permissions to apps they don't own?

I think we should have a section that documents the following explicitly, before this section that highlights how everything would be managed. Stuff that we should cover in that section: 

1. What is the DC namespace. 

2. How we create resource types? Who should have permission to create resource types?

3. What are the granular permissions/operations we would be supporting by default? What would be the operation combinations? (We should ideally have operation combos, instead of having "Read" and "Read Only" operations for LA, for example)

4. What does a Resource within the client's bindle mean within this solution? Who has permissions to create the resources? What should the naming convention be for the resources?
👍 2

Aditi Shukla: Sure Nitish I will add these details, this will surely help understand better

Yes, In my opinion, tenant teams who have FBI as their clients should grant them the relevant resource type permissions

> Is this the guardrail that we have to ensure tenants can't grant resource type permissions to apps they don't own?

Yes, for example if someone from FRK needs access to LA, we can add them to LA bindle with required permission

### Comment Thread 9 {#comment-9}

> DC team will create a resource type

Nitish Sekar: Curious: Can this part of the onboarding process be automated? 

One of the principles of federated development is to "remove unnecessary intermediaries. Design systems so that the person with requirements for a change can make the change, rather than ask somebody else to do it for them."

Making this entirely self-service might not be needed given how many tenants we might have to onboard, but I'm still curious.

### Comment Thread 10 {#comment-10}

> components

Phyllis Jin: I assume this means tenant app?

Aditi Shukla: This includes action buttons for clients in case they have read access. In case of tenant, yes

Phyllis Jin: NVM, found the section below. Then I guess these components are within the tenant app, like "Edit"/"Submit" buttons are disabled for read only access?
👍 1

Aditi Shukla: Yes, for read only business clients

### Comment Thread 11 {#comment-11}

> Tenant

Kyle Short: What are we going to do about discoverability when a user doesn't have access to a tool?

Aditi Shukla: Good point, will discuss with product

Nitish Sekar: +1. I think we shouldn't propose disabling tenant card without UX feedback. It's okay for users to see cards for applications they don't have access to, as long as the soft-landing is triggered.
👍 3

Aditi Shukla: Agreed

### Comment Thread 12 {#comment-12}

> TenantRegistry-Store all tenants’ bindles and resources so that we can check user permissions on the same. For eg: Regen and Regen_DigitalCentralAccess. If a user belongs to multiple teams, in other words if a user has permissions for both FRK and LA for instance, we will be able to capture that.

Apoorva Narla: Can you please add more details here on if a user has access to multiple businesses how is that fetched and ddb sample object etc

Are we going to iterate over each business resource and check the permissions or will brass give it out of the box?

Aditi Shukla: Digital Central will store information in two cookies - digital-central-business-identifiers and digital-central-user-permissions. The first will store a list of businesses to which the user has access. The second stores the mapping of tenant application and permission(View, edit , etc defined by tenants) the user has permissions for. Now tenant can parse these cookies to check what businesses the user belongs to and what kind of permission they have. DC API will check the permissions for users(to which business the user belong to and what permission they have for tenant apps)

### Comment Thread 13 {#comment-13}

> TenantRegistry-Store all tenants’ bindles and resources so that we can check user permissions on the same. For eg: Regen and Regen_DigitalCentralAccess. If a user belongs to multiple teams, in other words if a user has permissions for both FRK and LA for instance, we will be able to capture that.

Apoorva Narla: Can you please add more details here on if a user has access to multiple businesses how is that fetched and ddb sample object etc

Are we going to iterate over each business resource and check the permissions or will brass give it out of the box?

Aditi Shukla: Digital Central will store information in two cookies - digital-central-business-identifiers and digital-central-user-permissions. The first will store a list of businesses to which the user has access. The second stores the mapping of tenant application and permission(View, edit , etc defined by tenants) the user has permissions for. Now tenant can parse these cookies to check what businesses the user belongs to and what kind of permission they have. DC API will check the permissions for users(to which business the user belong to and what permission they have for tenant apps)

### Comment Thread 14 {#comment-14}

> ExampleCookieContent:    [        {            "tenantId": "LaunchAcceleration",            "operation": ["View", "Edit"]        },                {            "tenantId": "FRK",            "operation": ["View", "Edit"]        }    ]

Kyle Short: We might want to keep the naming convention here consistent between BRASS and the cookie, i.e. use `operation` instead of `accessLevel`. Access level is more intuitive though, I just worry that it might be difficult to understand the relationship between the cookie and the BRASS operation

Aditi Shukla: Sure, we can call it operation for consistency

Kyle Short: Just a thought, can discuss with the team
👍 1

### Comment Thread 15 {#comment-15}

> For a new tenant, they will need to register themself on DC.

Nitish Sekar: Callout: There's overlap between this requirement and the admin console that'll potentially be used for the planned service registry.

### Comment Thread 16 {#comment-16}

> DC will provide a business identifier and marketplace level mapping, based on this Caspian should be able to enforce access control for users belonging to different businesses.

Apoorva Narla: can u pls elaborate on how businessUnitId and marketplace level mapping will be provided?

Aditi Shukla: This will be stored in config store. DC will provide businesses id in cookie and then the corresponding info can be inferred from the config store

### Comment Thread 17 {#comment-17}

> DC will provide a business identifier and marketplace level mapping, based on this Caspian should be able to enforce access control for users belonging to different businesses.

Apoorva Narla: can u pls elaborate on how businessUnitId and marketplace level mapping will be provided?

Aditi Shukla: This will be stored in config store. DC will provide businesses id in cookie and then the corresponding info can be inferred from the config store

### Comment Thread 18 {#comment-18}

> if I have edit permission

Nitish Sekar: "If I have edit permissions to LA". Keep the functional requirements generic enough to apply to any tenant application, and use the sub-points here as an example for how it might look in LA.

"If I have edit permissions to LA". Keep the functional requirements generic enough to apply to any tenant application, and use the sub-points here as an example for how it might look in LA.

Aditi Shukla: Makes sense, I will modify this

Makes sense, I will modify this

### Comment Thread 19 {#comment-19}

> read permission

Phyllis Jin: curious: are we also exposing docs in DocHub to people with read access?

curious: are we also exposing docs in DocHub to people with read access?

Nitish Sekar: My assumption is that DocHub would bee treated as its own sub-application from an access control point of view, and the only folks with access to it must be ClientX and FBI.
👍 1

My assumption is that DocHub would bee treated as its own sub-application from an access control point of view, and the only folks with access to it must be ClientX and FBI.
👍 1

Folks with read access to LA would have access to the docs via the dashboard
👍 2

Folks with read access to LA would have access to the docs via the dashboard
👍 2

Aditi Shukla: Yes, we will treat dochub as a separate tenant, they will have their own bindle through which they can control access to the DocHub console.

Yes, we will treat dochub as a separate tenant, they will have their own bindle through which they can control access to the DocHub console.

### Comment Thread 20 {#comment-20}

> Create a new launch

Nitish Sekar: I don't think read permissions should lead to creation of launches in LA. But this maybe a question for product.
👍 3

I don't think read permissions should lead to creation of launches in LA. But this maybe a question for product.
👍 3

Aditi Shukla: I added this because we see the page of Get Started/Nevermind, after we hit on create a project. So users can explore the option but they cannot submit

I added this because we see the page of Get Started/Nevermind, after we hit on create a project. So users can explore the option but they cannot submit

### Comment Thread 21 {#comment-21}

> Submit an onboarding

Nitish Sekar: Contrary to the "create a launch" point above :P

Contrary to the "create a launch" point above :P

### Comment Thread 22 {#comment-22}

> but are not limited to

Rainy Jain: You can consider having entities as tenant consoles, data or resources within an integrated tenant console, granularity of permissions for different personas/user groups on tenant console and their resources. The granularity should also include business level segregation vs access to all businesses

You can consider having entities as tenant consoles, data or resources within an integrated tenant console, granularity of permissions for different personas/user groups on tenant console and their resources. The granularity should also include business level segregation vs access to all businesses

This mental model and terminology will help us carve out possible use cases and not refer tenant usecases directly which is not a scalable approach.
👍 1

This mental model and terminology will help us carve out possible use cases and not refer tenant usecases directly which is not a scalable approach.
👍 1

Aditi Shukla: Sure, I will update

Sure, I will update

### Comment Thread 23 {#comment-23}

> As a FRK user,

Aditi Shukla: Sure

Sure


### Other Comments

> Thread 1

Nitish Sekar: We should elaborate this part. Currently, we don't call the GetBusinessGroups API when we land on DC. We call it on the /access-control page, and have higher-order components handling the redirect from tenant apps if the cookies don't exist. Will we continue the same pattern? A sequence diagram can help, or some sort of component diagram, to should the actual user journey.

---

> Thread 2

Nitish Sekar: This isn't called out anywhere above. Is the expectation that there should be a self-service console to register tenants' bindles and apps with the TenantRegistry? Is this a CX requirement? Would it need to exist in both devo and prod?

We should provide more information under functional requirements. And specify if this is P0 or not.

Aditi Shukla: I am not too sure on this, I will discuss this with Hesham. For now, I think we could have just the backend API or even do it through bindlles cli to begin with and move to an API later on

---

> Thread 3

Nitish Sekar: SDE weeks?

---

> Thread 4

Nitish Sekar: Do we need 1 week for this?

---

> Thread 5

Nitish Sekar: I think we need to treat this in a generic manner. We can document how we envisage access control being enforced when the cookie is in place. i.e. Will we be creating generic higher-order components that conditionally render components (such as buttons) when certain user permissions are present? 

And we also need to update the existing access control guardrail components to potentially redirect to /access-control if the new cookie is absent.

Keeping this in mind, 1.5 weeks is underestimating the front-end work imo

---

> Thread 6

Nitish Sekar: I'd also allocate some effort to create our final access control documentation and SOPs, to help with the DC tenant onboarding guide and our oncall.

---

> Thread 7

Rainy Jain: You can consider having entities as tenant consoles, data or resources within an integrated tenant console, granularity of permissions for different personas/user groups on tenant console and their resources. The granularity should also include business level segregation vs access to all businesses

This mental model and terminology will help us carve out possible use cases and not refer tenant usecases directly which is not a scalable approach.
👍 1

Aditi Shukla: Sure, I will update

---

> Thread 8

Rainy Jain: I did not find this in design section in document. What is the rationale to build this component.

Nvm, got it!

---

> Thread 9

Rainy Jain: I am thinking about other areas this can be used and should we build it coupled or decoupled manner with DC authZ. Going forward, I see some other cross cutting components using this store, for example : tenant specific logging and notification configs. As of now, what is our plan to extend this, at what point we will be adding entry to this store. Manual or API? Beta->Prod or entries for beta and prod configs? are some aspects to highlight when we are introducing a new store.
👍 1

Aditi Shukla: I was thinking of creating and adding just the prod bindles in both beta and prod DB configs. Was thinking of creating an API to create tenant resources, but I am willing to do this manually as well because we will have a limited number of tenants.

---

> Thread 10

Aditi Shukla: Sure

---

> Thread 11

Aditi Shukla: Sure

---

> Thread 12

Nitish Sekar: I don't think read permissions should lead to creation of launches in LA. But this maybe a question for product.
👍 3

Aditi Shukla: I added this because we see the page of Get Started/Nevermind, after we hit on create a project. So users can explore the option but they cannot submit

---

> Thread 13

Nitish Sekar: Contrary to the "create a launch" point above :P

---

> Thread 14

Phyllis Jin: To clarify, is this the business profile config store? If yes, the tenant profile is kinda out of scope..

---

> Thread 15

Kyle Short: Looking at this model, it seems like it wouldn't be possible for a user to have different permissions based on business? Do we see a scenario where a user would have read access in LA for AlexaBanyan and write access for AlexaAEA

Aditi Shukla: Yes, in this case we can consider the edit permission for both. Will take input from Hesham on this. But if we are too strict on this requirement, then we can manage access based on the combination of business bindle and tenant app permission.

Nitish Sekar: As previously called out, I'd lean towards having separate cookies for biz permissions and tenant-level user permissions. Open to thoughts from the team.

---

> Thread 16

Nitish Sekar: Not sure we should commit to this. To support bespoke requirements, we should only support custom operations in the resource type, and persist that information in a single cookie.

Aditi Shukla: Makes sense, will stick to adding just operations

---

> Thread 17

Nitish Sekar: This doesn't need to be an OR check, right? My assumption is that we could check for both, and each one would result in information persist in two different cookies. So we'd have a user's permissions vis-a-vis tenant applications decoupled from biz group permissions.

Aditi Shukla: Yes we will check both the cookies. I meant to check this to differentiate between business clients and regular tenant users

---

> Thread 18

Nitish Sekar: Not sure we have requirements currently to render biz specific CX on the DC frontend. So this branching in logic seems needless. 

The biz identifier information would be more relevant to tenant applications, similar to LA currently.

---

> Thread 19

Nitish Sekar: NIT: instead of routing to /access-control, we should render the soft-landing CX when the user tries to go to an unauthorized tenant app. As highlighted above, we shouldn't gate the ingress cards without CX feedback.
👍 1

---

> Thread 20

Nitish Sekar: This part is unclear. Why would this be coupled to the config store? If anything, this might be coupled to the service registry. But the config store should be the source for business identifier information for the businesses a user is a part of. Tenant bindles won't be stored there.

Aditi Shukla: Ahh okay

---

> Thread 21

Nitish Sekar: This API response model doesn't contain the actual permissions the user has to a tenant.

Aditi Shukla: I think I missed it, added

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | dkKlAnvwm2Cz |
| Wiki page | Bindles/Bindles\_Onboarding\_Guidance/Definition |
| Wiki page | Bindles |
| Wiki page | Bindles/Bindles_Onboarding_Guidance/Definition |
