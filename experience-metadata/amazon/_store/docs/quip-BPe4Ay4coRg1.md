# DC Access Control - Server Side Authorization LLD

| Field | Value |
|---|---|
| Type | Quip document |
| ID | BPe4Ay4coRg1 |
| Project | Federated KB |
| Words | 5745 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- 1. Overview
  - 1.1 Problem Statement
  - 1.2 Glossary
  - 1.3 Functional Requirements
  - 1.4 Non-Functional Requirements
- 2. Architecture Overview
  - 2.1 Key Design Decisions
  - 2.2 Proposed Approach - Stateless Authorization \(Section 3\)
  - [💬](#comment-2)2.3 Architecture Diagram
- 3. Stateless Authorization Overview
  - 3.1 JWT Use-cases
  - 3.2 JWT Signing
  - 3.3 Digital Central Auth JWT Structure
- 4. Dependencies
- 5. JWT Transportation
  - 5.1 JWT as HTTP Only Cookie \(Preferred\)
  - 5.2 JWT as Authentication Header \(Not Preferred\)
- 4. useBusinessAccess React Hook Implementation
  - 4.1 Hook Implementation
  - 4.2 Component Hierarchy
- 5. Authorization \(P0\) - Application Level Token Validation
  - 5.1 Features
- [💬](#comment-14)6. Authorization (P1) - DC Managed Lambda Authorizer
- [💬](#comment-15)7. Task Breakdown
- 7. Change Log
- 8. Meeting Notes
  - 06/18/2025
  - 05/19/2025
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
  - Other Comments

## Content

_This scope of this document is to cover the technical implementation of Digital Central’s authorization model to access control backend APIs. T__his document does not cover the levels of permissions that Digital Central supports. _
_Details on Digital Central permissions and use cases can be found here - Access Management For Digital Central Tenants [Quip doc 4YEPAbRF4tJS]._
---
## 1. Overview
### 1.1 Problem Statement
Digital Central website uses business and tenant level permissions data from **DigitalCentralService** API responses to create cookies for state management on the frontend. However, these cookies are tamper-able/accessible from JavaScript. A user is able to edit the permissions in the cookie context to grant themselves access if they know the correct permissions to render a component. To prevent misuse of access, network requests should be protected via an authorization mechanism.
​
### 1.2 Glossary
* **JWT** - JSON Web Tokens.
* **DC **- Digital Central, a unified platform for services across Digital Acceleration.
* **BPCS** - Business Profile Config Store
​
### 1.3 Functional Requirements
* As a Digital Central tenant app developer, I can utilize Digital Central’s **business** level permissions to authorize my backend APIs.
* As a Digital Central tenant app developer, I can utilize Digital Central’s **tenant** level permissions to authorize my backend APIs.
* As a Digital Central tenant app developer, I can utilize Digital Central’s app layout component to transport authorization data in network calls between Digital Central and the backend server out of the box.
​
### 1.4 Non-Functional Requirements
* Authorization data must be transported **securely **_\(Signed and Encoded_) through the network.
* Authorization checks can be cached and introduce **minimal**_\(average is <100ms\)_ latency.
---
## 2. Architecture Overview
### 2.1 Key Design Decisions
Digital Central as a platform should provide the necessary business and user permissions and infrastructure to support tenant application authorization. For extensibility, tenant applications should still be able to securely use business and user permissions data for their backend servers. With this mental model, DC as a platform should be able to **package** authorization data and **manage** authorization.
​
### 2.2 Proposed Approach - Stateless Authorization \(Section 3\)
Digital Central website makes API requests to **Digital Central Service** to get permissions [💬](#comment-1)every 5 minutes via react hooks. Digital Central Service makes a request to **BRASS** to retrieve operations that a user has. Since authorization data is fetched at this time, this data can be packaged into a signed token to be transported securely through the network. The responsibility of validating the signed authorization token is delegated to an authorization middleware or at the application layer itself. Therefore, there is no need to maintain a user session.
​
### [💬](#comment-2)2.3 Architecture Diagram
[image: ss_auth_revised2.drawio.png]​
---
## 3. Stateless Authorization Overview
### 3.1 JWT Use-cases
A JWT (JSON web token) is a signed token used to transmit information across entities such as UI to backend APIs.
* **Signed Token** - The signature of the JWT determines the validity of the token.
* **Access control** - JWTs are structured with claims such as **sub**, **roles**, **scope**, and other custom fields.
* **Statelessness** - By definition of a stateless token, information pertaining to the signature and context of token is not stored anywhere. The signature and context of the JWT is self contained.
### 3.2 JWT Signing 
To validate a JWT’s signature, a JWK (JSON Web key) is required. A JWK is a JSON object representing a cryptographic key. The JWKs can be hosted in Digital Central via the URL **{stage}.digital-central.da.amazon.dev/.well-known/jwks.json**. Each key in the set has properties like kid (Key ID) and alg (Algorithm).
​
**3.2.1 How is a JWT Signed?**
* When a JWT is created, it's signed using a **private key**.
 * This private key is known only to DigitalCentralService as it is responsible for generating the JWT.
 * The private key itself is to be stored in securely. A suitable choice for a managed key store for signing tokens is **AWS KMS** (Key Management Service).
* The JWT header includes a kid (Key ID) that identifies which key was used for signing
* The header also specifies the alg (Algorithm) used for signing
​
**3.2.2 Symmetric vs Asymmetric Signing Key**
Both symmetric and asymmetric signing keys can be used to securely transport authorization data across the network. However, Digital Central as a multi tenant platform, must support multiple tenant owned backend systems. Therefore, the key design decision is how well we can distribute a validation mechanism.
​
For a **symmetric key** such as HS256 algorithm, a singular private key is used to sign and verify signatures. In a multi tenant environment, each tenant must be able to access the private key from KMS. However, this is a security risk as now all tenant applications can also become signing authorities. If a tenant application is compromised, the blast radius is the entire Digital Central authorization system.
​
For **asymmetric keys** such as RS256 algorithm, there exists a private key and a public key. DigitalCentralService is the only signing authority which has access the private key from KMS. Each tenant application can only access a public key which can only be use to verify the signature without sharing any secrets (private key). In case a tenant application is compromised, the blast radius is isolated to the comprised application.
​
Therefore, the scalable approach for DC’s use case is to use **asymmetric keys** (RSA256 private and public key). DC Tenant applications will have access to a public key in the form of a JWK (JSON Web Key).
​
[💬](#comment-4)**3.2.3 JWT Validation**
* The [💬](#comment-5)validator retrieves the JWKs from a trusted endpoint
 * The trusted endpoint is **{stage}.digital-central.da.amazon.dev/.well-known/jwks.json**
* It extracts the kid from the JWT header
* It finds the matching public key in the JWKS using the kid
* It verifies the signature using the public key and the algorithm specified in the header
* The signature verification proves the JWT hasn't been tampered with
* The payload's claims (like expiration, issuer, audience, permissions) are also validated.
​
### 3.3 Digital Central Auth JWT Structure
A JWT is constructed in 3 parts.
#### **3.3.1 Header**
Provides metadata on which signing algorithm and key was used to create the token.

```
{  
    "alg": "RS256", // Signing algorithm  
    "typ": "JWT",  
    "kid": "keyIdDigitalCentral1" // JWK Key ID  
}
```
#### **3.3.2 Payload**
Contains claims such as the user’s alias, issue time, expiration time, and business permissions queried from BPCS.

```
{  
    "sub": "sawdan",  
    "iss": "[Digital Central beta page /access-control]",  
    "iat": 1698133683, // The timestamp when the token was issued  
    "exp": 1698133689, // Timestamp of when the token expires  
    "businessPermissions": [ // The context of this field is queried from BPCS  
        {  
            "businessId": "amzn.dc.businessprofile.video.music",  
            "businessName": "Music",  
            "permissions": [ // Fallback global permissions  
                "Can view",  
                "Can edit"  
            ],  
            "marketplacePermissions": [  
                {  
                    "marketplaceId": "US",  
                    "permissions": [  
                        "Can view",  
                        "Can edit"  
                    ]  
                },  
                {  
                    "marketplaceId": "SG",  
                    "permissions": [  
                        "Can view"  
                    ]  
                }  
            ]  
        }  
    ]  
}
```
#### **3.3.3 Signature**
This is used to verify that the contents of the JWT was not modified. This signature is created with an encryption algorithm. For Digital Central’s use case, the signature will be created using RSA256 algorithm.
​
The signature is created using the base64 encoded header, base64 encoded payload, and secret key.

```
RSA256(base64Encode(header) + "." + base64Encode(payload), privateKey)
```
#### **3.3.4 Base64 Encoded JWT**
> eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCIsImtpZCI6ImtleUlkRGlnaXRhbENlbnRyYWwxIn0
> .
> eyJzdWIiOiJzYXdkYW4iLCJpc3MiOiJodHRwczovL2JldGEuZGlnaXRhbC1jZW50cmFsLmRhLmFtYXpvbi5kZXYvYWNjZXNzLWNvbnRyb2wiLCJpYXQiOjE2OTgxMzM2ODMsImV4cCI6MTY5ODEzMzY4OSwiYnVzaW5lc3NQZXJtaXNzaW9ucyI6W3siYnVzaW5lc3NJZCI6ImFtem4uZGMuYnVzaW5lc3Nwcm9maWxlLnZpZGVvLm11c2ljIiwiYnVzaW5lc3NOYW1lIjoiTXVzaWMiLCJiaW5kbGVJZCI6ImFtem4xLmJpbmRsZS5yZXNvdXJjZS55aHlyamU3c25seXBuZTRhNGM2eCIsInBlcm1pc3Npb25zIjpbIkNhbiB2aWV3IiwiQ2FuIGVkaXQiXSwibWFya2V0cGxhY2VQZXJtaXNzaW9ucyI6W3siYmluZGxlSWQiOiJhbXpuMS5iaW5kbGUucmVzb3VyY2UueWh5cmplN3NubHlwbmU0YTRjNmEiLCJtYXJrZXRwbGFjZUlkIjoiVVMiLCJwZXJtaXNzaW9ucyI6WyJDYW4gdmlldyIsIkNhbiBlZGl0Il19LHsiYmluZGxlSWQiOiJhbXpuMS5iaW5kbGUucmVzb3VyY2UueWh5cmplN3NubHlwbmU0YTRjNmMiLCJtYXJrZXRwbGFjZUlkIjoiU0ciLCJwZXJtaXNzaW9ucyI6WyJDYW4gdmlldyJdfV19XX0
> **.**
> signature_value_here​
The header and the payload of the JWT is base64 encoded to ensure that it is transmittable through HTTP. This prevents the need to escape characters. The signature does not need to be base64 encoded as it is already signed by some cryptographic operation such as RSA256.
#### **3.3.5 What if the JWT Contents are Modified?**
Since the contents of the JWT is encoded with base64, it can also be decoded. However, any modifications to the decoded contents will result in changing the signature. Signature validation will fail if the signature changes therefore preventing unauthorized access.
---
## 4. Dependencies
Digital Central business level permissions are supported up to the marketplace level because Business Profile Config Store (BPCS) supports attributes up to the marketplace level of a business.
#### **4.1.1 Digital Central Service**
This service is owned by DC team and acts as a proxy for DC applications and BRASS.
#### **4.1.2 Business Profile Config Store**
BPCS [Quip doc CyuuAFTNzB0z: PE Review OH Business Profile Config Store with Business Identifier] stores bindle IDs for each business. BPCS can also store bindle IDs for each marketplace in a business with a fallback key which is the main business.
|​|Keys|​|​|​|Fields|​|
|---|---|---|---|---|---|---|
|Name|BusinessId|MarketplaceId|AttributeName|StageVersion|AttributeType|AttributeValue|
|Type|String/Hierarchy Fallback|String/Exact|String|String|Enum|String|
|Global Record Example|amzn.dc.businessprofile.video.music|ANY|bindleId|DigitalBusinessProfileProd-1|String|amzn1.bindle.resource.yhyrje7snlypne4a4c6x|
|RegionalRecordExample|amzn.dc.businessprofile.video.music|US|bindleId|DigitalBusinessProfileProd-1|String|amzn1.bindle.resource.yhyrje7snlypne4a4c6a|
|​|amzn.dc.businessprofile.video.music|EU|bindleId|DigitalBusinessProfileProd-1|String|amzn1.bindle.resource.yhyrje7snlypne4a4c6b|
|​|amzn.dc.businessprofile.video.music|SG|bindleId|DigitalBusinessProfileProd-1|String|amzn1.bindle.resource.yhyrje7snlypne4a4c6c|

---
## 5. JWT Transportation
JWTs can be sent in each API request via a **cookie** or as an **authorization header**.
Currently, Digital Central uses two cookies to render front end components. However these cookies do not provide protection for APIs as these frontend cookies are mainly used for conditionally rendering UI components.
|Cookie Name|Purpose|Where is it Generated?|Cookie Domain|Cookie Attributes|
|---|---|---|---|---|
|**digital-central-business-permissions**|Component Rendering|DC Access Control Frontend Component|{stage}.digital-central.da.amazon.dev|Secure|
|digital-central-user-permissions|Component Rendering|DC Access Control Frontend Component|{stage}.digital-central.da.amazon.dev|Secure|

The cookies, **digital-central-business-permissions** and **digital-central-user-permissions**, are generated in the frontend from the response of the permission APIs hosted on **DigitalCentralService**. These cookies are used in the frontend rendering logic to render access controlled components such as an access denied layout, disabled button, view-only text input, and etc...
​
### **5.1 JWT as HTTP Only Cookie \(Preferred\)**
**Pros**
* Automatically included in requests to the same domain.
* Can be set as HTTP-only to prevent JavaScript access
* Browser handles cookie management for expiration and deletion.
* Can be set with Secure flag to ensure HTTPS-only transmission
**Cons**
* Limited to 4KB in size
* Cannot be used cross domain as tenant backend APIs is tenant owned and configured.
|Cookie Name|Purpose|Where is it Generated?|Cookie Domain|Cookie Attributes|
|---|---|---|---|---|
|dc-auth-token|API Protection|DigitalCentralService|{stage}.digital-central.da.amazon.dev|Secure, HTTP Only,   
Max-Age=900,   
Domain=.da.amazon.dev|

The cookie,** digital-auth-token**, is a server side generated cookie which is in the form of a JWT. This cookie is to be passed back to the frontend in the response headers of the permission API request. By setting the cookie as HTTP only, the context of the cookie can not be tampered.
​
This cookie must be allowed in the Site Configurations for Digital Central via Mons.
[image: Screenshot 2025-05-17 at 6.03.06 PM.png]​
By setting **digital-auth**, in the cookie list, this allows for bidirectional cookie usage. Cookies can be received from the response of the DC permissions API and passed along in each request.
​
#### **5.1.1 Business Permissions Server Generated Cookie Example**
[image: Screenshot 2025-06-18 at 10.53.54 AM.png]#### **5.1.2 Base64 Encoded JWT Cookie Value Example**
The cookie value is in the form of a JWT which is split into 3 parts; **header**, **payload**, and **signature**.

```
eyJraWQiOiI2Y2JlNDQ3Yy04YWEyLTQwMWMtOGU1OS00YzM3YmVmYWQxZTgiLCJ0eXAiOiJKV  
1QiLCJhbGciOiJSU0FTU0FfUEtDUzFfVjFfNV9TSEFfMjU2In0.eyJzdWIiOiJzYXdkYW4iLC  
JidXNpbmVzc1Blcm1pc3Npb25zIjp7Ik11c2ljIjp7ImJ1c2luZXNzSWQiOiJNdXNpYyIsImJ  
1c2luZXNzTmFtZSI6Ik11c2ljIiwib3BlcmF0aW9ucyI6W119LCJBbGV4YUJhbnlhbiI6eyJi  
dXNpbmVzc0lkIjoiQWxleGFCYW55YW4iLCJidXNpbmVzc05hbWUiOiJBbGV4YUJhbnlhbiIsI  
wZXJhdGlvbnMiOlsiQ2FuIFZpZXciLCJDYW4gRWRpdCJdfSwiV29uZGVyeSI6eyJidXNpbmVz  
c0lkIjoiV29uZGVyeSIsImJ1c2luZXNzTmFtZSI6IldvbmRlcnkiLCJvcGVyYXRpb25zIjpbI  
kNhbiBWaWV3IiwiQ2FuIEVkaXQiXX19LCJleHAiOjE3NTAyNjk4ODksImlhdCI6MTc1MDI2OD  
k4OX0.UehGNKPILbxuaIjwev9lSOmE5wizXXXiURvgzpGLJw2Up1jjXWiyYzdU4GkFNRxqOnx  
k4dWL7AwlKzHKn2upPw-zJ8DpMuBrRbooubNZHVNb57yqPsY9ZLlx-J7ywcJB4lOSv9c0tlzq  
gzoKCLtYYRLc-bBgEGoUW2p2wlBNs2KNPOwgka2bi6UH2ArR55gBMhR-kl7E2N_Oihcs7mCcA  
k4xiWkF2zipjJpgCLNU5fsdcacm2xECwtl68IFpnepsaMuPRYKxan6bmGXuS8b2vIcRbWZJJF  
H11lAu3CGoHWehkN5Bfve_nN_egxsTxkRQL1KhJb9raH8MtnOA-8Gxlw
```
#### **5.1.2 Parsed JWT Header and Payload Example**
Note - The _kid_ represents the Asymmetric key pair id. This identifier can be used to determine the public key associated with the private key (which was used when the token was signed).

```
{  
  "kid": "6cbe447c-8aa2-401c-8e59-4c37befad1e8",  
  "typ": "JWT",  
  "alg": "RSASSA_PKCS1_V1_5_SHA_256"  
}
```

```
{  
  "sub": "sawdan",  
  "businessPermissions": {  
    "Music": {  
      "businessId": "Music",  
      "businessName": "Music",  
      "operations": []  
    },  
    "AlexaBanyan": {  
      "businessId": "AlexaBanyan",  
      "businessName": "AlexaBanyan",  
      "operations": [  
        "Can View",  
        "Can Edit"  
      ]  
    },  
    "Wondery": {  
      "businessId": "Wondery",  
      "businessName": "Wondery",  
      "operations": [  
        "Can View",  
        "Can Edit"  
      ]  
    }  
  },  
  "exp": 1750269586,  
  "iat": 1750268686  
}
```
​
### **5.2 JWT as Authentication Header \(Not Preferred\)**
**Pros**
* Can be used cross domain. Beneficial for DC because tenants own their server backends.
* Can be configured by the tenant team to only send to endpoints that need authentication.
* No size limitation.
**Cons**
* Must be manually set in the header of each request (although debatable if this is actually a con).
* [💬](#comment-6)Will be stored in local/session storage which is accessible by JavaScript.
* [💬](#comment-7)Token management (expiration and renewal) must be implemented.
By sending the JWT in the authentication header of each request, the cross domain issue can be mitigated. Since tenant teams own their backend configurations, the tenant owned backend servers can directly parse the authentication header from each request. If needed, the expected domain can be set in the context of the JWT itself.

```
{  
    "sub": "sawdan",  
    "iss": "[Digital Central beta page /access-control]",  
    "iat": 1698133683,  
    "exp": 1698133689,   
    "domain": "[internal link removed: not-dc.api]" // Example  
}
```
​
Onboarded Tenant applications must set **dc-auth-token** as a custom request header in their Mons Frontend configurations. From the UI, **dc-auth-token** is accessible through the **AccessControlContext** component (**section 4.1**).
[image: Screenshot 2025-05-19 at 12.08.05 PM.png]---
## 4. useBusinessAccess React Hook Implementation
The **useBusinessAccess** hook provides a way for the frontend to...
* Request for a JWT via DigitalCentralService
* Memoize the response and cache the JWT into session storage while setting the TTL based on the JWT’s expiration time.
* Re-trigger the API when the JWT token is about to expire.
### 4.1 Hook Implementation

```
useBusinessAccess(businessId, marketplaceIds?)
```
**useBusinessAccess** hook takes in two params, **businessId** and an optional **marketplaceIds list. **
​
The value of **businessId** is extracted from the cookie, **digital.central.selected.business**. The value of this cookie is the currently selected business selection from Digital Central Nav Bar.
​
**marketplaceIDs** is optional because not all tenant applications may require marketplace level access control. However, if needed, tenant teams can provide the marketplaceId for a specific businessId. If the marketplace for that business does not exist, BPCS will fallback to the global business bindle’s permissions.
​
#### **4.1.1 Digital Central Nav Bar with Business Selected**
[image: Screenshot 2025-05-19 at 9.10.32 AM.png]Upon receiving a JWT from the response of DigitalCentralService, the response is cached within session storage with a TTL that is slightly shorter than the expiry of the JWT. This gives a buffer to refresh the JWT so that the client does not experience unauthorized requests.
​
#### **4.1.2 Example Sequence Diagram with Launch Acceleration**
[image: access_control_context_UML.png]​
​
### 4.2 Component Hierarchy
[image: access_control_appLayout.drawio.png]​
The **DigitalCentralAccessControlProvider** (to be renamed from DigitalCentralCookieProvider) is an existing provider component that checks for business and/or user permissions when conditionally rendering frontend components.
​
Tenant team built components can reference the AccessControlContext which allows clients to conditionally render components based on bindle permissions. Since useBusinessAccess caches the JWT into session storage, clients can pick and choose when to pass JWTs by API endpoints.
---
## 5. Authorization \(P0\) - Application Level Token Validation
The purpose of this library is to provide a collection of java classes to validate Digital Central JWT tokens. As mentioned in section 3.0, the contents of a Digital Central JWT token contains a custom claim which is business level permissions.
​
Tenant teams that use this library can also reduce the amount of dev effort required to build JWT authenticated endpoints.
​
### 5.1 Features
* Common classes to validate a JWT based on default JWT fields (**iss**, **aud**, **exp**) and business/marketplace level permissions.
* [💬](#comment-9)[💬](#comment-10)Caches JWKs. **This is important to reduce latency as JWKs are infrequently changed/rotated. **
 * [💬](#comment-11)[💬](#comment-12)In memory (As part of the library)
 * Distributed cache (client built and owned)
* Annotation based security for APIs.
* JWT Testing Utilities
The library also introduces a declarative, annotation-based security model that simplifies authorization in Java applications. Developers can secure methods or classes using intuitive annotations that directly map to Digital Central JWT permissions.
​
#### **5.1.1 Business Level Permissions Required**
**Use-Case** - An API requires business level permissions.

```
@[💬](#comment-13)RequiresBusinessPermission(permission = "Can view")  
public GetLaunchInputResponse getLaunchInput(final GetLaunchInputRequest input) {  
   // Rest of the code  
}
```
#### **5.1.2 Business and Marketplace Level Permissions Required**
**Use-Case** - An API requires business level and marketplace level permissions.

```
@RequiresBusinessPermission(permission = "Can edit", marketplaceId = "US") // Optional  
public GetUSContractsResponse getUSContracts(final GetUSContractsInput) {  
   // Rest of the code  
}
```
#### **5.1.3 Optional Enhancements**
* Redacting the object values based on marketplace level permissions requires writing a utility class to validate against the JWT.
#### **5.1.4 Alternative - Other Libraries**
If tenant applications require more authorization control, they can also enforce authorization at the application level by validating the JWT via alternative libraries.
​
**Sample Smithy Auth Model**

```
@authDefinition  
@trait(selector: "operation")  
structure dcJwtCookieAuth {  
    cookieName: String  
}
```

```
@dcJwtCookieAuth  
operation GetLaunchInput {  
    input: GetLaunchInputRequest  
    output: GetLaunchInputResponse  
    errors: [UnknownOnboardingIDException, InvalidInputException, DependencyFailureException]  
}
```
---
## [💬](#comment-14)6. Authorization (P1) - DC Managed Lambda Authorizer
This is an existing lambda authorizer used as an authorization middle. The current implementation extracts the user alias from the request and makes an **isAuthorized **which makes a call to BRASS to get the user permissions.
​
The changes required to this lambda is to create a new strategy implementation for JWT verification. Upon passing the auth cookies in each request, this lambda authorizer uses the public key generated from KMS **\(Section 3.3.2\)** and verifies the token contents.
[image: managedAuthFlow.png]---
## [💬](#comment-15)7. Task Breakdown
**Total Estimated Effort in Days for 1 Developer: ** 19.5 Days
**Parent SIM: **
||
||
||
||
||
||
||
||
||
||
|Task Description|Code Package|Priority|Estimate In Days (Grooming)|Effort In Days|SIM Link|Status|Type|Comments|
|From CDK, create an asymmetric key in KMS (Key Management Service)|N/A|0|​|1|SIM [SIM CLIENTX-215]|DONE|Infra|As a start we can just generate a JWK via a script.|
|Host the public key of the key pair from KMS onto S3 + Cloudfront|N/A|0|​|1|SIM [SIM CLIENTX-216]|DONE|Infra|Can be done through console but eventually through CDK.|
|Add Set-Cookie header to accepted headers in Mons DigitalCentralTrimBackendConfig|N/A|0|​|1|N/A|DONE|Infra|​|
|GetBusinessGroup API - Generate server side JWT as a Cookie|DC Service [package DigitalCentralService]|0|​|2|SIM [SIM CLIENTX-217]|DONE|Backend|Need to determine if a new API is needed or reuse getBusinessesPermissions()|
|GetUserPermissions API - Generate server side JWT as a Cookie|DC Service [package DigitalCentralService]|0|​|2|SIM [SIM CLIENTX-218]|DONE|Backend|​|
|Red Certification Security Review|N/A|0|​|60|​|TODO|Review|​|
|DC Auth Library - Implement Business operations authorization|DC Java Commons [package DigitalCentralJavaCommons]|0|5|​|​|DONE|Backend|Depends on JWT to be present|
|DC Auth Library - Implement Tenant operations authorization|DC Java Commons [package DigitalCentralJavaCommons]|0|same as above|​|​|DONE|Backend|Depends on JWT to be present|
|DC Auth Library - Implement JWT metadata validation|DC Java Commons [package DigitalCentralJavaCommons]|0|3|​|SIM [SIM CLIENTX-288]|IN PROGRESS|Backend|Depends on JWT to be present|
|(P0) Production Readiness|N/A|0|5|5|​|IN PROGRESS|Review|Added buffer for bug fixes and review with team.|
|DC Auth Lambda - Implement JWT validation strategy|DC Auth Lambda [package DigitalCentralConsoleAuthorizerLambda]|1|​|3|SIM [SIM CLIENTX-219]|DONE|Backend|​|
|DC Auth Lambda - Configure LA API Gateway with DC Auth Lambda|DC Auth Lambda [package DigitalCentralConsoleAuthorizerLambda]|1|​|2|SIM [SIM CLIENTX-281]|IN PROGRESS|Infra|​|
|(P1) Production Readiness|N/A|1|​|5|​|IN PROGRESS|Review|Run book link [Quip doc GIubAhF3W95F: DC Managed Authorizer Lambda Runbook]|

---
## 7. Change Log
|Date|Changes|
|---|---|
|06/18/2025|Review #2|
|05/19/2025|First draft published.|

---
## 8. Meeting Notes
### 06/18/2025
* Need to update task breakdown for both P0 and P1 for an estimated timeline.
* Aligned on overall approach.
---
Rainy - Adding high level thoughts here
JWT is a standard OAuth mechanism to facilitate authentication. Since Mons already supports authentication, is there a need to re-build/add additional layer for authentication to the application.
What are the use cases driving this requirement, implementation for any such use cases driven from tenant requirement, as a platform team we must consult with PMs and SDMs to assess the benefit of this feature at platform level. Are we appending this to our existing solution or modifying the way majority tenants use this offering.
We are engineering a lot of solutions here which are already solved for example, JWT verifier library : https://github.com/awslabs/aws-jwt-verify
Let’s not rebuild any of the existing solutions and also not deviate from standard architecture practices. The implementation might be simple from scratch but it comes with cost of maintenance, security and evolvability which we would want to avoid if possible.
A standard architecture pattern of Authorizer should be sufficient for handling Authorization for backend APIs, please explore and add your deep dive for that.
Example : [package ProcessAutomationAuthorizer]
[package DigitalCentralConsoleAuthorizerLambda] was built with same mental model what are the use cases which are not supported by this approach.
For JWT creation, you could use managed service like AWS Cognito to handle authentication. Becoming an authority to sign and create the tokens is not something which we as DC platform team should own if we have option to offload that to managed services.
This will automatically add lot of security handling responsibilities on DC and will make the application RED which adds to maintenance cost.
We will also need a token revocation strategy in case user permissions are compromised.
​
Dan - Notes  
Aligned on Lambda Authorizer as a scalable approach. However, based on the timeline, need to see what is possible to implement in a month. We could call BRASS from the authorizor as a Phase 0 approach however we have a dependency on BRASS now and will add latency for a first time request until the response is cached. But since we already call brass when generating the frontend cookies, we could package that context into a JWT. The lambda authorizer only needs to know public key and won’t have to make additional calls to BRASS. This reduces our dependency and overall latency at the same time, this can be done as Phase 1.
### 05/19/2025
* TBD
#### Potentially useful libraries we could use:
[AWS endpoint apg-library]
[internal link removed: aws] - example 2 with user group pools
[wiki: AWS / AwsJwtVerify]
[AWS docs: http-api-jwt-authorizer]
[AWS docs: cognito-user-pools-define-resource-servers]


## Comments

### Comment Thread 1 {#comment-1}

> every 5 minutes

Prashant Brahme: how did we come up with this number?

Nitish Sekar: arbitrary

Daniel Saw: 5 minutes the sweet spot for refreshing permissions data from BRASS. Although I want to explore bumping it to 15minutes and implementing a manual refresh component (in a form of a button on the access control page), which is out of scope for this document.

### Comment Thread 2 {#comment-2}

> 2.3 Architecture Diagram

Rainy Jain: Good work on simplifying this and making it all clear!
👍 2

Daniel Saw: Thanks!

### Comment Thread 3 {#comment-3}

> 

Phyllis Jin: Are we going to see any exceptions while tenant app running integration test in hydra environment?

Daniel Saw: That's a good callout. As a pre-req to executing the test, a token needs to be generated before executing the APIs.

### Comment Thread 4 {#comment-4}

> 3.2.3 JWT Validation

Kyle Short: Is there a safe way to include the JWKS in the request (in addition to the JWT) so that an additional call is not required? The only real concern here, is that if the JWKS is only exposed through an endpoint in digital central, services would have to perform cross region calls unless we make the ./well-known endpoint regional as well

Daniel Saw: On paper it works, but I need to deep dive security vulnerabilities if we do include JWK per API request as that doesn't seem to be a standard practice.

### Comment Thread 5 {#comment-5}

> validator

Phyllis Jin: Does it mean every tenant backend server need access to DC JWKS endpoint? Do we need authentication mechanism on this JWKS endpoint?

Daniel Saw: Yea every client would have to access this. It's industry standard to have these keys publicly available. And in our case, would be available through the internal amazon network. Which means any client that has access to DigitalCentral website should have access to this public key so no additional auth mechanism is required. 

Also a compromised public key is not a security concern as you need the private key to create a signature.

### Comment Thread 6 {#comment-6}

> Will be stored in local/session storage which is accessible by JavaScript.

Prashant Brahme: Mitigation for this would be?

Daniel Saw: The token will be signed so any tampering with the values here will still be fine. It's a debatable con.
👍 1

Kyle Short: With that said though, since the JWK would be available through a non-protected endpoint, a bad actor could in theory sign their own token and replace the session value

Rainy Jain: Could create vulnerability to XSS attacks that could steal the token.

Daniel Saw: The tradeoff here is that if we use HTTP-only cookie instead (which will prevents Javascript access), then we will have to build a proxy layer and route all requests through that proxy because it needs the same domain. 

As an internal platform, if we are willing to accept this vulnerability, then we won't require the proxy

Rainy Jain: We would need a risk acceptance workflow possibly to acknowledge and accept this risk which is intentional tech debt

### Comment Thread 7 {#comment-7}

> Token management (expiration and renewal) must be implemented.

Prashant Brahme: Why can't we use an existing solution for token management?

Daniel Saw: Yea, I meant to say we'll be to build it but its actually already built. We can reuse/slightly refactor the genericHookWithTTL implementation.
👍 1

### Comment Thread 8 {#comment-8}

> 

Sachin Kariyattin: FMI, how does this get handled in frontend? Basically, how does the auto refresh work if JWT is expired?

Daniel Saw: The contents of the JWT will include an expiry time. That expiry time determines a TTL for when it expires from the browser's session storage. Upon expiration, the API call will trigger again from the useBusinessAccess react hook to generate a new token. 

This all happens behind the scenes if tenant applications use DigitalCentralAppLayout component.

Also I realized useAccessControlContext should have been pointing from DC_AppLayout and not DigitalCentralService. Will fix this.

### Comment Thread 9 {#comment-9}

> Caches JWKs. This is important to reduce latency as JWKs are infrequently changed/rotated.

Kyle Short: How will fetching JWKs be managed here? Can this come from the same request/be included in the auth headers safely?

Rainy Jain: How are validators notified when keys are rotated. Who handles key rotation

Daniel Saw: For JWK rotations

1. Periodic refresh to cache new keys. 

2. Or cache miss will attempt to fetch for the JWK based in the KID (key identifier). If found, we'll refresh to cache. If not, the JWT was signed with an invalid key.

Rainy Jain: I meant key rotation at the cache. We will need to rotate the keys as a security requirement to ensure the keys are rotated if compromised at regular intervals.

### Comment Thread 10 {#comment-10}

> Caches JWKs. This is important to reduce latency as JWKs are infrequently changed/rotated.

Kyle Short: How will fetching JWKs be managed here? Can this come from the same request/be included in the auth headers safely?

Rainy Jain: How are validators notified when keys are rotated. Who handles key rotation

Daniel Saw: For JWK rotations

1. Periodic refresh to cache new keys. 

2. Or cache miss will attempt to fetch for the JWK based in the KID (key identifier). If found, we'll refresh to cache. If not, the JWT was signed with an invalid key.

Rainy Jain: I meant key rotation at the cache. We will need to rotate the keys as a security requirement to ensure the keys are rotated if compromised at regular intervals.

### Comment Thread 11 {#comment-11}

> In memory (As part of the library)

Rainy Jain: What would be pros and cons for both

### Comment Thread 12 {#comment-12}

> In memory (As part of the library)

Rainy Jain: What would be pros and cons for both

### Comment Thread 13 {#comment-13}

> RequiresBusinessPermission

Phyllis Jin: Do we want to distinguish business permission and tenant app permission?

Daniel Saw: I am thinking of delegating that to the tenant team. At the DC level, it might not be feasible to support for each specific tenant defined operation. But also yes, we can change it to RequiresBusinessPermission

Phyllis Jin: Right, separate them into RequireBusinessPermisson and RequireTenantPermission would be better for scaling

### Comment Thread 14 {#comment-14}

> 6. Authorization (P1) - DC Managed Lambda Authorizer

Rainy Jain: Can we have timelines for this if planned, for teams building their solutions in parallel like DPMC and DCI what should be our guidance and when do we plan to complete

Daniel Saw: Yes i'll add a timeline for the managed. As a first step, we can provide the user allowed operations (in the form of JWT claims) and public key for tenant apps to validate themselves.

### Comment Thread 15 {#comment-15}

> 7. Task Breakdown

Rainy Jain: Lets also track the security review required for this application as we distribute to DC tenants.

Daniel Saw: Sure, will update the task breakdown


### Other Comments

> Thread 1

Rainy Jain: Rainy - Adding high level thoughts here

JWT is a standard OAuth mechanism to facilitate authentication. Since Mons already supports authentication, is there a need to re-build/add additional layer for authentication to the application.

What are the use cases driving this requirement, implementation for any such use cases driven from tenant requirement, as a platform team we must consult with PMs and SDMs to assess the benefit of this feature at platform level. Are we appending this to our existing solution or modifying the way majority tenants use this offering.

We are engineering a lot of solutions here which are already solved for example, JWT verifier library : https://github.com/awslabs/aws-jwt-verify 

Let’s not rebuild any of the existing solutions and also not deviate from standard architecture practices. The implementation might be simple from scratch but it comes with cost of maintenance, security and evolvability which we would want to avoid if possible.

A standard architecture pattern of Authorizer should be sufficient for handling Authorization for backend APIs, please explore and add your deep dive for that.

Example : [package ProcessAutomationAuthorizer] 

[package DigitalCentralConsoleAuthorizerLambda] was built with same mental model what are the use cases which are not supported by this approach.

For JWT creation, you could use managed service like AWS Cognito to handle authentication. Becoming an authority to sign and create the tokens is not something which we as DC platform team should own if we have option to offload that to managed services.

This will automatically add lot of security handling responsibilities on DC and will make the application RED which adds to maintenance cost.

---

> Thread 2

Phyllis Jin: Does it need server side authorization as well?

Daniel Saw: ah i missed adding that in the requirement. let me add it

---

> Thread 3

Derrick Loke: nit: authentication is to determine the identity of the user, authorization is to determine what the user can do
👍 2

Daniel Saw: yea you're right. I confused the definition of authentication and authorization throughout this doc but just assume everything is authorization. Will update the doc

---

> Thread 4

Rainy Jain: We would need this to be highly available, what is the fallback in case of failures as this will effectively make the applications unavailble

Daniel Saw: 1. At the CDN Layer, Multi CDN approach where we host in multiple distributions (i.e. Primary and secondary distribution). We can build the failover mechanism the Auth library.

2. At the S3 layer, if the fetch from S3 fails, Cloudfront origin failover feature can be configured to fetch a backup origin (in our case, a different S3 path).

3. Last resort fallback - as part of the authorization header, we could also send the alias along with the JWT and could do direct authorization by calling DigitalCentralService from the intercepted request via the auth library. 

I can add more specific details in this doc.

---

> Thread 5

Daniel Saw: This already come out the box with mons when tenants register their backend in site configurations. If that's the case, then this might actually be the preferred approach. Will re-evaluate and update this section.

---

> Thread 6

Rainy Jain: Do we have any examples or effort estimated for the long term solve

---

> Thread 7

Rainy Jain: Extensibility for other identifiers possible? If not we can update our guidance but lets call this out

Daniel Saw: Yes, this should be possible as BPCS contains other identifiers. Might require a one pager on how we want to model this later on after implementing business level permissions first.

---

> Thread 8

Prashant Brahme: Can we also add the P1 items like Lambda Authorizer and the effort

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | 4YEPAbRF4tJS |
| Quip doc | CyuuAFTNzB0z |
| Quip doc | GIubAhF3W95F |
| Package | ProcessAutomationAuthorizer |
| Package | DigitalCentralConsoleAuthorizerLambda |
| Package | DigitalCentralService |
| Package | DigitalCentralJavaCommons |
| Wiki page | AWS/AwsJwtVerify/ |
| SIM | CLIENTX-215 |
| SIM | CLIENTX-216 |
| SIM | CLIENTX-217 |
| SIM | CLIENTX-218 |
| SIM | CLIENTX-288 |
| SIM | CLIENTX-219 |
| SIM | CLIENTX-281 |
