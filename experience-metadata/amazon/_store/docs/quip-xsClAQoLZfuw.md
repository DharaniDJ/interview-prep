# Digital Central: Tenets for Federated Development

| Field | Value |
|---|---|
| Type | Quip document |
| ID | xsClAQoLZfuw |
| Project | RAGAS gate (linked) |
| Words | 4244 |
| Depth | 1 |
| Found from | FXnSALyZD6X0 / BPe4Ay4coRg1 / EkKGAIhVeTYR |

## Outline

- Overview
- [💬](#comment-3)Tenets
- Appendix
  - Appendix 1: Glossary
  - Appendix 2: References
  - Appendix 3: Ownership Model and Technical Boundaries
  - Appendix 4: Reusability, and a Unified User Experience
  - Appendix 5: Feature and Application Granularity
  - Appendix 6: Framework Agnosticism
  - Previous Iterations of the Tenets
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
  - Other Comments

## Content

## Overview
**_What is Digital Central?_**
Digital Central is a unified hub that connects DA’s suite of digital commerce capabilities across 150+ services and 40+ consoles into integrated journeys that transforms how Amazon businesses launch and grow their digital products. Through its interface and automated workflows, teams can launch new products and adopt features in days instead of months, eliminating the need to coordinate manually across DA, Tax, Accounting, and Payments. Beyond simplifying discovery and launch, Digital Central serves as a knowledge hub that analyzes patterns across Amazon's digital businesses to provide actionable insights and recommendations. Digital Central represents a major step in DA's productization journey, bringing together our standardization efforts and realizing our vision of DA as a unified product rather than a collection of separate services.
​
In 2025, we (the ClientX team) built Digital Central as a federated portal that enables Digital Acceleration’s (DA) clients to launch and grow their digital products across the full e-commerce lifecycle in a self-service manner. The portal will enable discovery, and adoption of DA features through federated user interfaces, APIs, and plugins. To learn more about why this is important, refer to [💬](#comment-1)the [Digital Central PRFAQ. ](https://amazon.awsapps.com/workdocs-amazon/index.html#/document/1857df102703fc92ae4a75611b24f147aa06c73892d50ad580b4c9f37bfd264f)
​
To check the features currently available and under development, check out Digital Central Beta [Digital Central beta page /]. We currently have the Launch Acceleration console, Requirements Generator and Caspian Contract Management console live in production, with work underway to onboard new federated applications and extend existing capabilities.
​
_**What is the purpose of this document?**_
The purpose of this document is to succinctly describe the tenets for developing applications and features within Digital Central in a federated manner. The goal is to help engineers make good design decisions and resolve conflicts as we continue to add more features and applications.
​
All tenets are applicable to the platform team (i.e. ClientX), though some apply to Digital Central tenants as well. These [💬](#comment-2)tenets are built on top of Amazon’s principles of federated development [wiki: CEH / Federated_Development], but some are specific to Digital Central.
## [💬](#comment-3)Tenets
[💬](#comment-4)Digital Central’s tenets (unless you know better ones):
* **[💬](#comment-5)Federation 101: Have well-defined ownership [Quip doc xsClAQoLZfuw: Digital Central Tenets for Federated Development Work in Progress] of business logic and reduce duplication.** As the principles of federated development [wiki: CEH / Federated_Development] state, _“Each piece of business logic must live in exactly one place.” _
 * There should be clear technical boundaries between what’s owned by the **platform team** and what’s owned by individual **tenants**. For any given journey, a team must have ownership over the codebase, content, and business decisions, while retaining the ability to independently deploy and test changes to both the business logic and presentation layer.
* **[💬](#comment-6)There should be an emphasis on reusability [Quip doc xsClAQoLZfuw: Digital Central Tenets for Federated Development Work in Progress], such that teams can identify, use and iterate.**
 * The **platform team **should provide modular and versatile components empowering producers and developers to build interconnected experiences for customers.
 * Digital Central **tenants** should check existing components and features provided by the platform team before proceeding with implementing new features. If tenants feel that a new feature or component they plan on building can be used by others, they can work with the platform team to build them as a reusable “core” component.
* **[💬](#comment-7)New features and components must be extensible.** (Relevant for the platform team more than tenants. )
 * Design simple and extensible contracts, upon which other features can be built. As the principles of federated development state, [wiki: CEH / Federated_Development]_ “complexity can be added but not removed” _from contracts.
 * If a feature/component’s contract becomes too complex to extend to new requirements, refactor the component, and create newer and simpler contracts.
* **Reduce inter-team coupling.**_“Extend capabilities through hardened interfaces, as opposed to Away Team contributions.”_
* [💬](#comment-8)**Build granular features, components, and applications.**
 * Large components and applications can lead to increased inter-team coupling, as multiple teams can contribute to their development. They could also lead to monoliths, if the coupling is left unchecked.
 * Ownership can be fleeting. Having granular components makes it easier to transfer them, if and when required.
 * The recommendation for **tenants** is to restrict individual federated applications to a single logical responsibility. If the number of responsibilities an application has grows, consider splitting it into two (or more) federated applications.
* **Provide a ****unified user experience** [Quip doc xsClAQoLZfuw: Digital Central Tenets for Federated Development Work in Progress]**to users navigating through various services offered by DA. **
 * Digital Central always prioritizes UX from Internal Business Customer’s perspective over DC tenants and employs straightforward, and predictable design elements. It is mandated that **tenant** applications within Digital Central be built using the Meridian [internal link removed: meridian] framework. If you see that a proposed customer experience can’t be supported by Meridian out-of-the-box, or if the platform team doesn’t provide re-usable components for such a CX, reach out for UX guidance.
 * Digital Central keeps the inner workings of our organizational structure and product development processes opaque to the users.
* **Provide tenants with flexibility, balanced with platform-wide standards, while choosing hosting frameworks [Quip doc xsClAQoLZfuw: Digital Central Tenets for Federated Development Work in Progress]**, development patterns etc.
 * [💬](#comment-9)The **platform team** can provide guidance [Quip doc A9jmA0XTFQty: Digital Central Tenant Onboarding Guide]on the recommended solutions while onboarding new tenant applications, but tenants should be free to explore their own options during implementation.
* **Ease the onboarding process for tenants. Remove unnecessary intermediaries and promote self-service.**
 * While building new features, the **platform team** should try to avoid any manual intervention required to unblock tenants.
## Appendix
### Appendix 1: Glossary
* **DA:** Digital Acceleration org.
* **DC:** Digital Central
* **LA:** Launch Acceleration Console
* **Platform Team:** The ClientX team, who own and continue to develop Digital Central.
* **SPA:** Single-page Application
* **Tenant Team\(s\):** Any team in DA that owns a federated application within Digital Central.
### Appendix 2: References
* Amazon’s principles of federated development [wiki: CEH / Federated_Development]
 * Principles for Federated System Development \(unless you know better ones\) [Quip doc i93lAZALDDXD]
* Digital Central PRFAQ [internal link removed: share]
* Digital Central: UI Architecture and Federation [Quip doc isIkAotX8iBQ]
* Digital Central: Tenant Onboarding Guide [Quip doc A9jmA0XTFQty]
### Appendix 3: Ownership Model and Technical Boundaries
As a federated website, Digital Central gives complete ownership of tenant applications to the corresponding teams. Tenants would own their own codebases, resources, application infrastructures - CDN and asset buckets for front-end apps, backend stacks for APIs vended via API Gateway etc - and their associated pipelines. This gives them freedom to make their own business decisions, and independently deploy and test changes to their application.
Refer to DC’s architecture [Quip doc isIkAotX8iBQ: Digital Central UI Architecture and Federation].
​
But when new features are being built, whether by the platform team or tenant, we should ask the following questions:
* Is this business logic going to be relevant to one tenant application alone?
* Is there benefit in moving this business logic to a common location, to be used across tenant applications?
### Appendix 4: Reusability, and a Unified User Experience
To expand on _Appendix 3,_ business logic and/or components that can be used by multiple applications in DC should be built within DC’s shared components:
* `DigitalCentralAppCoreComponents` [package DigitalCentralAppCoreComponents]: The platform team has created this package containing generic UI components that can be used by any tenant application. The generic components are often higher-order components, built on top of standard Meridian [internal link removed: meridian] components. Reusing these components will save tenants time and enforce _Tenet 6._  
To view all the components currently available, set up the package locally and run **Storybook**: `npm run storybook`
* `DigitalCentralService` [package DigitalCentralService]: Digital Central’s backend service. This service vends APIs that influence the user’s experience throughout DC, and not linked to any one tenant.  
Currently, this service hosts APIs for access control _\(work in progress\)_, but APIs for other use cases can be added in the future.
If, as a tenant, you believe a component or feature could/should be shared across tenant applications, cut us a Feature Request SIM [SIM create]__so that we can decide if it can be picked up by the platform team, or the tenant team in an Away Team model.
#### Example: Core Components re-used across Launch Acceleration and Requirements Generator
[image: Screenshot 2025-01-24 at 4.09.10 PM.png]**_Fig 1:_**_ Async Loading Table Core Component in __`DigitalCentralAppCoreComponents`_ [package DigitalCentralAppCoreComponents] rendered via Storybook
[image: Screenshot 2025-01-24 at 4.11.33 PM.png]**_Fig 2:_**_ My Business Launches table in LA_
[image: Screenshot 2025-01-24 at 4.15.28 PM.png]**_Fig 3:_**_ Projects table in ReGen_
### Appendix 5: Feature and Application Granularity
Though we provide tenants the freedom to make their own decisions regarding their application, we do recommend that teams consider creating multiple federated applications instead of having several sub-applications within a single federated application. This applies to situations such as the ones below:
* When you’re building multiple sub-applications within the same federated application that serve requirements/use-cases that don’t overlap.
* When you have external teams building sub-applications within your application because there is some overlap in requirements/use-cases, resulting in shared ownership.
This might result in one team owning multiple federated applications, but it doesn’t necessarily result in more operational overhead as the applications would be SPAs. It also has the following benefits:
* We avoid building monoliths.
* We avoid building applications along the lines of org structure and current ownership, as that can be transient.
* We avoid away-team models unless absolutely necessary.
### Appendix 6: Framework Agnosticism 
As we’ve documented in Digital Central: Tenant Onboarding Guide [Quip doc A9jmA0XTFQty], Digital Central leverages **Mons** as the framework of choice to achieve application-level federation. Mons is framework-agnostic, when it comes to hosting the applications it routes to. Our recommendation is to leverage **Katal Build and Deploy** to host SPAs, but tenants have the freedom to leverage alternatives, _so long as they are compatible with Mons._
​
In Digital Central, we’re building all federated applications as SPAs, as it has the following benefits:
* It helps us build dynamic and interactive user experiences;
* When built in a federated manner, it can be easy to maintain; but most importantly
* It enables us to use different technologies and modern frameworks, making Digital Central framework agnostic.
As mentioned above, we recommend **Katal Build and Deploy** to host SPAs, but any framework that vends assets via S3 or Cloudfront CDNs can be used to configure frontend applications in Mons.
For backend integration, there are no explicit restrictions on the frameworks that can be used to host services. The only configuration that would change based on the choice of frameworks is permissions:
* IAM roles would be used to grant Mons permissions to access API Gateway endpoints.
* CloudAuth would be used for backend Coral services.
Below are examples from existing federated tenants of Digital Central, and how they’ve used different frameworks.
#### [💬](#comment-10)Example: Existing SPAs on DC, such as LaunchAcceleration 
Currently, all federated applications onboarded to Digital Central - such as Launch Acceleration and Caspian’s Contract Management Console - are SPAs hosted using Katal Build and Deploy. Let’s look at LA as an example:
[image: LAFrameworks.png][source]([internal link removed: design-inspector](Macintosh%3B%20Intel%20Mac%20OS%20X%2010_15_7)%20AppleWebKit%2F537.36%20(KHTML%2C%20like%20Gecko)%20Chrome%2F123.0.0.0%20Safari%2F537.36%22%20etag%3D%22iLmMa2WBTTnXgF8Eojat%22%3E%3Cdiagram%20id%3D%225jF3rPvPKpXbcERfnW7_N%22%20name%3D%22Page-1%22%3E7V1Zd6LM1v41vdb5LuzFaPRSxSR0C8YInejNWQhIcD4OQfj137MLMA5ohk46mtjn%2BBrKooY9PrV3UfwQK8Pl1dSaPGhjxx38EDhn%2BUNUfggCn5cK%2BKKSMCnh5WJc4k19Jyl7Kmj6kZsUcknpwnfc2UbF%2BXg8mPuTzUJ7PBq59nyjzJpOx8Fmte54sNnrxPLcnYKmbQ12S%2B98Z%2F4QlxZk7qn82vW9h7Rnnkt%2BGVpp5aRg9mA542CtSKz%2BECvT8Xge%2FzVcVtwBUS%2BlS3LfyF3O6RfV%2BWMNFumw8vyqiVt3Nl5MbVdxZ%2FbUn8zHU9w1TQrj6v%2F9IZbSYbhT3xr4kTX3x6Pcozud4Tuu9ZhUsRKaTTMaTvpsukNrNPdtxZpblfFobvkjd%2FqS1uO751N%2F5NX8uTu1BjHz5u5ovjHtyXQ8cafzRG4e5nNieOmHcIn%2Fo%2Fp4MPbCnzPXXkz9efjTGlrRePTTcR%2Fxc3e8GDlsBLhwfMubWsPcoz9brEaGcksQZLko53O26HRzki3YuY5UKOKSu%2BjmC1bHLl6wkVzGY1Zv1R2yvmpUEGPfG%2BX80WwCQSVaXtrj4WQ8wsxnuChIVoHryN2cnJeEnGTxF7miXJBzbqfrdPJyV%2Bq49vuSZhbO5u4wNyStBT9QwkmyWJSLFzlJKIg5qZuXcwWuyOUsN3%2FRLTqiW5SK60TBH9mSkP6aIZvpT4m8Z8v%2BSu2mm3LxGoHnT0Tg%2BbPAfzuBH3d65K0EbmB14DLZvBJxhWDY%2FsAIJwnN%2FSG5KPZbqh3LviZ5fS645v43%2BaNW5wOpEtzliitxW6nTbB6mjgzuh7UYNyeW2XeJsQalHEqs9KLrL130VIY0Y57WoEZjvBnP%2FHks253xfD4erlUoDcBo%2FDAfT1D6MB%2FSjPi0E%2FwNDljgWDKVy9kjaF9eoppQubnWhXZYljp3y4Udcb51fcvZyvixJjqiE8qiFsqP9tB%2B1HqlQKsUI2do%2B%2Br1w7xzJUf10cPMupOnN81fY%2Bf6Nqj7hUfcJdZGdlQbFsN2WFjWjb5cE%2BN6ql8WrbtbzlI4X4tKvnr1MLDunLGTXl%2B3J%2B17p9IRvaLaK3lapRTFH6hC%2BebqdtAeaewvfWbdlxut%2B9uxejXoo39f7UkFe%2Fin51QO91GLpEJNeLr%2Fphc8tq%2F%2BDG2Ugw6TNuq1mqrXEpYTu8IHrE7zF28Pg7EqqBPqB%2FU4e3i5sIU2aMMV1dFt2LqTo87VJdduenPdaLF6LWEQop2BeqVLN011qVO7Yh9zq%2FKgRZiWOde%2FHjojfdgRf83RV9L28sG5MsesLb88tO6WM9Tv1a8asiZcDlS%2FwChhH7wb1ONqPTPSwr5%2F01uO1Ot4pG1wp2NAoON7Z5jl4LdiSqqiLbSowf%2FGqNrDwawDaqhCe6hHatT2Vc8Wb8OOMB%2FU7paTDqjdui9h9r8enTu5j1FGaO%2FREkxIx2DRvps8WnfS0%2B%2FEIVDIqpSJY7qqVMNary%2FXjVag9bSlHnlLTSkJKJdrvVao9dQA10v61qNSpFY1r96UZF2xeU1Rl1qEOlGJ03t9TzP6C72nhkxK0S6%2BRU3RPD2UcO3h76qET4T2Al2h%2Bt5CNxpcXfHQnok6dqT1Gp5ekUR882hrqfcwnh7uiTzUb6G%2BJ%2BlRA%2F2WQrRBY%2FYaYQlzMDlNAVcUTaqzvtSo3iwtWVuGF%2BoR5tZTJR1jwNwWmlEKNaMR6L0W5oF7I3UZ06Iq6lE%2FRDscfpc1w4YGSIJuqBgDaNCzMd6%2BQOMEHdCnJ2A%2BmJe9RDnmUfWMCujlo1%2BlEbE503iVFqc3SwHGyetGn%2BiCjy3UDTZvmgO7p26UZEZDA2OIvLBeoXswjl6Vo7lpPTOsK1qgG1XQQ12gT%2FRhoj7uNzQev9N4OdCJxhXpNOYIvIU8YX5RjfGmxNPc6gqjo6wqpQXoL%2Bn0W2SHNC6av94sK%2FE9VeI97vG4uqExWuy%2FB%2BMIJVz3l6CFqEXVkM2neWgekPdeH2MnGtoRZAu0V2keoJXJ19k8bB6yifZMTq0GHu4nHQGvTPAVPFOIvyue0D0iPpCPflg3GH1DyIKEv2XGR0MVNDaPFc8jHbzRoj76LEFGVMy7wYM%2FGIuG%2BXjEJ5Id6DKNU8VcVNyjYR7VEPWXtZ4q6oaGcuh6T4OctKh9ATyHTBKN0I7RQvuqSHpE8g%2FLTHwj%2BYRMlUBDc69ekPwzXqMttEH6x5G87dM7Jh%2Bw%2FOARZKkKelTxe2tv%2Fbs12wLbsOgIcmrhrsuwZJ5HdtmIORzEWkwt2rAephBzuA%2BKocWohVk1MMKqDIrEGhHfA25AI3oNcBla4yf3KH1wzQRX%2BhLu49J7wBlIaQuc8qgv9KMuodXMMkGqIX1EHZOkcqn7TFoXZDEwU4FpBEkS2ki4LECjwOEWtQ%2FrYS%2BZpSWp7fXxsSFBWlBXTDnmckMiq4Dx0m%2FgsgkuQ%2BoU0hxIUwSJMEyygGLMZRX3QrPJskQmSQ7jMqwf%2BoI1AbeIA5A0jEtlXCarqDMJsGHlMC7SXqOE8pYAjVuSBDBtUWLrCo6%2BistZ9cnS6LDgmBssKXhheLxOYwO9oT1k6UPiLbtXsQMN9euwovCBkDaNLK5A9NUrrBxztonn8Byk6Q0BFiCE5oLv6CdSOeI1JJfTyBr7ZBlIqktkdUHHamJlVPJCsCwarGw%2FqrPfmPas%2BEDeD3yGhfRIO1GukRaSxROYJcD3Gp%2FxITkrCWQ14vrEr8aSWR2lAYuvoT7TBJG8ACyRjDlwxDtmYcgqER3ISpI1MWAZelUvnht4BjpoJBuYJ3gNz8it3QOrpPTJ20TEuxrjKVnbvkw6oJH3RHsYY2z5mcW00W4VvDAhQ4QWSnP0RXKPecPTKWTJTdaXFusgLBMsMO4BXTA38IF5C5KDBvGPLDLJV0obWDRTJl1i%2FIg06kciS47vkGQIvMQ8VcgS5LJZ1kA3HnSDnuGeXksk7oD%2BHNGNvAF5UNAY8%2FDwS2nJrFqP6Qjqgd8K6bmHb5Jrstgm8RJ0hj6Rd%2B2psTVitFXJW4JvJqw5ynul18n7nvqgL3SzQTwnS7sk3kEHhXosp1nyzmwSeRXoYqQbtgD5IJqtzcEkXsArEQ08j7VjxJ5AZ%2FapSrwXCIVohEyiPhfTk%2BSzEdRjPQpIZ2Azlgd4oMT3gM9M1jV4QehDL7kH7esMnZGHJz3EWNk41QVDMWgTv3M62T2UH5LDt8hutsd4wsntYXuYeJBKcQTsSyuQgXrtEeoGlUysNvoxAq88g8DRG%2Fw3qOWtIfFVjynmLaq%2Bjj5baFfH%2FcVpu8k%2FrUSa6uPWGPiNMYQSzdI%2FjM%2FJazSAVzxpHZ93hsVFu7lOjXT2T3jcEQZ9eFFaebAVEMPnzTK0AGMjbwDPhPqHVjUiNB%2BWTJXqFYzzqj3pXAVFdSg%2Fdobm05yNeL2wsVa4dybta1pFAecmqxZaPZieq1QxInNBayDXUGl0IuQX6PkZjrB7PmY0%2FfXRPEcTIA%2BJfy%2Be1AT7BSu6zfVgIoVbKyvo3kyLymX2TZ9KENSU6gxSTH5s9b32%2B5J%2BJ%2FsJ2ybUmO1tBbof0CpGrjFf2F%2B1k7RvGbD%2FNeUX%2BqG2tOT30gw%2BnlYlaA%2BUwWqiRvaffUpJHfKJVVnzA7LxgR4GtAKBf2jMYhuL%2FlZ1WR%2FWhqYlfCaqba0o%2BXiVoZHvhI2DvTMII5HG00rTZpgN9l7QlRYfI%2BES2XSyteT3U58Km96PbX0ErGk0hBQjEabC34SRgDnIJ9rwc0DIPSBnRZPZJ8JKwjDhU20voTVHPgNIm%2FwL7m15Ka3hLzEuwqst2PYW88k1whVsDuSX%2BuT%2Fl8xnYJWGNmgVCz9SksgfAgvBRgOl00oBGAJl8JW2VL8y57S6Y1gMq2r4EfRDGLclsfnRKjGqRmzlTTYXY6srDwPYXHEvHYleh%2B8j%2FwV8Z5KvXsar7pbAsDGt8qMS8z20EgKPgXVtaA7o0SOfVCU8F%2FOFNIpWRQpFBkDLqAFa28Le8gTrEl9odQ6eYlwJpoWGgs4R8x9YcerkS4z%2BGt81mflxwvm91tvoopDP02DBwS%2B2uqWxeVK7yUG2mR%2BV6T60L8R%2Btgoc2%2BcP37eX33vlA3qH8hbo02erN%2FjxSPfJTmJlGDUIE5BscISn4jWLKgETgFf0scXV2mHFF5uwF%2FlcWu1ye%2FXoie%2BEkQW2cjTY%2FPbV3y9fe%2FTuSY5VmY1XIdzd2qt3GP%2BCrhk%2BMbBmoPkxvc7WuwP6mPIBskaRDuD1COs10BtrEIav8KHfeYYlQ7aWIVyIsRMfNOAZyLWP%2Blj71FkEpgSs3UrXLLQmovUp8Zlj60YF65FwX%2F2yFeN9M8ZMRCesEfABbrNJ3mM9p%2FZ6WM8yXKXGWB%2B6AL2hcQG7qzEO9kmeiEcUZaC1KdYndI9fgmwAx8OzEU%2BTCAGHcQHLU7SHrilqR3xna7LYlhNGVLSIIjWMF%2F6%2BcpI%2FijZSVIFsQ5XkmK3XVAWIBOtsWoPCJrPfIQukf4tYf2jeFIFosHU9ykknaF2OOQFvQkagA%2BGB%2Bvvlbw%2F9WGSERT%2BSmAOTZ9iRUKI5BczGsN%2FiaBDsGek2rQMgj5AF1nfDS3wjR5ElNnemcyR%2Fsa9kaxSS84giVR7xLeEDRZP6FCegdTPpdYg1rUCyRTEBWo8Cu4v6Gp910kkWw2hRFCyEjaS5ySxqaNi0Bg%2FqB%2BQvuz6zZ2Q3RIo2sfWhAT2LaM52TG%2BjBFtO6yN7yeIHMS2Y7dPj9TraIl1sQedIj2mN54G2ffDQ3kuLAzTaRwvMm%2Bw5832wY7SuorXNflqQTmO9z8drDooiamT3xFhHaC3sLVk00KDo5SE7tocWBvlCtu6n38AjrNVobb%2BHFhgPRTFlsiXgI%2BxeNbFX2bTYJ1%2BNFS1giynSSPiO4miVvfq8ogWVkf8me0w02mMv9snRnvrlTEy3wvK%2BRpgGvnEDHbO1XPDYphJRF%2FD9Qyx3x6N5ZTygXJ%2FyQxALHP0P5XHWjrJk7nJvXjspmjpdc%2BJNLcfdTIFbs5k7p2zgn%2FXcsriW67tyx0N3Pg1ROeklJ4pJZjtJmUqSHF8Ha3tYpLjoYW37ysVWQtxbNf2UAn1h9v1AjvIEcvIHR3%2FO1J9Apv7DiSJ1Zb5Y5Lu5rmjnQRQJROlwXI7jRTnPWZ2i0JX2EWU1hiAIfgbiz%2FGUpojmijRTmgSUGBYhNwsh1svcCB2Kc9oS8J4z3KC4Rxv4crP5dGHPF1PK0nMdyXUtu5DjJFfOSS4YXsgXIYuOnO92itJF56LzoRM8qKFy71Kc3jze%2FJ7cd%2BzqbXd0d%2FFf%2Fd%2FoJyfbtizyds4RJD4nFW0RougQYcSLiwtbloR89yM2jdDw430jr91D4rnozrdz9oM1GtEWzed3k%2FDrLmZ3O4nreG4zuRxP5w9jbzyyBtWn0vKUSMmcGbe5KaTnzudhstPTWszHKHpqoTamPSSsHlg9De%2BT%2B9lFiy5%2Byumlslz%2FUQnTq6U%2Fv0%2FbwN9rd%2BHq6Sa6WL%2FnBiSCtyO%2BsLJ9Xh06Mu67a78U2b%2BVvyfSPOft13V2D%2F2TnbNza%2Bq5L%2FFKbwAQ8f5V1XlGo3ZxxtQdQBke3a2OdkFDcuvN2B%2FN1%2FCJlN%2FCJ4Utrx%2FTJ7ntSZN2W8rLz7QU02%2BnJaZaqxn9PbDhxZNGNunwjw3afBUXcIZoHwHRngEweZmXL%2FICl7uQOhjUBeeCP0Un1yl2unK%2Bk7c70scCmPLAGvV1EEhVXmNKCu%2FLqF3COHzX5vJ5NycW8iQsLpcriJyUy9tuVwJs5azEqv7VPN55tZTBX%2F6i48Ld5uwuxF2yOD5nXchOrsC7jgg8Lsii8Gk4LD%2BYE1aYWBh73pszdBCXddICx%2Ff8uTXI2YRfrMFPx9qYflJ7unP%2FquQ%2FpcX8waX5WHN4fYF79C3899J1YC7n7v%2FtbwNT6GSUbQ43E0rO3eX8RfhRPogfWTMbsBBiBfvaYRUIZk3IZTNXKZd%2FyAptUE62GRO9iGs7%2B4%2BHvuMw7Mk4UbbsvsdQaIrVRjCXbwnXJA8XJYP78fSMyhqwO%2BxX3zW6w%2F3kRTFt%2BI1ILK0y7nYxgg9FRvJpIyP5OJHROb5x8vGNMyjMAIUHVfSgx3zeG76GlwJHT3JecjCpl4yR9gNMD7gYe%2FkvuEb5BHjk%2BI970ZFRa%2BImw50O%2FVEyJe5mOl6Gz2CYjDYPdfOfymC8cC6nmO3%2FvablTHBkU1tdautFEKlwECJtAqAypLESfwCGhAqV%2FBTkjMKssovdQn63Gr74rB62C7PKLnYL%2Bd1qdJWOerMwq%2BxC3h3x9t18xt381t0MPY4Xc5gkt7J6UJwgH0EyH8qq%2BFMUxpBhRNFIgon%2BYLAGEx3ZLThSVvyvIHTEfJ7kzJo9rCKeb3x6bgfkrkFkAq5J4JQX0utEYDKf4Esf%2Bhsumfv7aQUzgfuZehzVpgER8I7%2F2qq2JsyvRNRbAdFPSIDuhAWl5Ho9AZoUrSdAt6OH754ATRf3p4qG3zk2cTJoWHS7BfeCIKKU5wnGSDlAYDfX4Yoi3%2BUvxIu8e2xQ6ssD6IMCvBc%2FbHr8MyY8Gkz4XqnLuK2TTF3S1b%2FMQz6fXUwt%2FimlFy%2B2tz%2BdfHpxpR6nCRvS4R8bbPgqZvocSTqnF48nvXgCeTkWylkDBfn%2FLegctjKlpXLJErxEt7rdJAiUVHhTWGiFYVKVegmKEQ%2Bf57OJUYIH2LDmxGLsD8CRTdzyzOp9K9BhuYWunQUw8nYBCv%2BJ63ph0xuLwu6qPs9lLOv5D9%2FYLB7RzuZzaujkV7Znh%2F7a1NAJobU3AGjxSB89%2BATXvcrM1KzFyH5ApZJtuwPK8cVBHgxiNoabFDgW43FHlAtszuH9svM7mS77pdtcpCez%2B27bXBbz8SyJ8q8lBBIokp01mMH1Q6YMFoHIZTyTFP87ItfN7bru1eNH665b%2BGjPnWYGvoXnPkWzf4YzJw9nvoXnfos%2F%2BoTsw2EreAYYB3eLVBT9wzaJzC%2F5pnjl8LJTMR9Kv41Fu9ZdHkQX5x0iH79DZB%2BOSneOrOdfJFm5FF63q0QuiVxZzgq2dNm%2F77yr5LOgagI%2FVlBV5H%2FuPj4vZ2BV%2Bf2w6l5j8E2A6inut%2FgqKOd7w1Hm4j8Blx3Q%2BDMoe0JgTZEQ9ow9tMKVF3af%2FnhxWGcmbmIu24m0ficy%2BuNCXy7O%2BMJ0yqtnzHU6mCvPlUTx4nWYS7i44Pn8N8JcM%2FFUsJbEXfx7rLXXCHwTrOW6ktQRi1bOljqdnMTBg3aKQF1CVyq4Nl8U3cI7RwfOWOuMtaiXTGf%2BCdjrgAU4Y6%2BDATHFnQzG4ZDtaeFu%2FAnps%2FvOT2j9xjwHTED8AcVOLRZBjXsmaJE%2B6VdRfh%2FqufMja8dPZ%2BURc3bsEmnfjz%2BCk0enWVt%2FXvWY2N7pvShUOFkRdB20dm6Kdb7KDwSh%2B1vq%2B2bxvxf%2FezgIWv8KZWXvEtoDopLKR4efGGx3p9VHN0bv%2FF5M5Y%2Fn%2F7VG1iDEkGb%2FXXHgOQC1mYGVPxFSiWksP41fyVnxqw9%2B%2BmmvjH4TTHXOKZ63SJ1h8cckWjMxx2tQwuc89nXAJH5rkJmJfN7w2JckHMRA%2F%2BCxr8N7rl57LuQBeVl%2FbOvA2uV4n9kqTadWuFYhiao%2Btbz1INbqffAppiny6%2FL6bH0pOS%2FpSb7jEXzIw1pSKtTfAeh8OS95mKfHZqm%2FisP%2F9g9r%2FQN0sEuV9z4I8h%2FE0U7qcbN4S%2BDmfsDtIxlLk8mAjqzCj3duZwZN3n9s45vjSJbd33mL%2FPR%2Fhpp%2FtH7fNIbDi9JveRzZ8vwghEoDJt3xwGERmfWwC78dBOEJRc2tzl0SdJCS6%2Bs04sBLccFaSCjZ5P7yR9eObJf76vnwFKfk%2BZ3ICy9mhF7y7xd62cvXb4JIzqGXc%2Bjl2EDlCSGxF%2BxxX3doWe7rE4IrB4zesUH20wyufPrrQN43uHJAXtaDKwdQ%2BfEGV3aiIdL2w3fFVUboH59jIx3RazLOXuydQiPnd4ecQyMfGRr5B77940MjnxLfOeLQyPtBE%2FnToclbj%2Fv73JP90jMlTgjI5ISt%2BMrqxaavPtmvuNkQfyG%2BCBC9NnG1d8R7B7Z9gyj%2Fw9SVfET47Oy%2FT8R%2Fn4H0%2BwBp%2BUiB9NvOGXzvI4tODN1sbWKmd5OMpykP2B7jrG3EZX%2FksKMiauP0eIg3H00kf8AbuD7iaKLPf126kL7kafUU0u5%2BWT6fkbX58MOJ5CN6edbZzJ8PJ%2FqK2ayvgjMPziPD%2F2T4mqM4iii1eccGgz4TPtyOF3N3P2ygKbsWKRSZjEFyENXfoYf8GT28ED1wm%2BhBvChkPG%2FDS5%2BCH%2FJn%2FHDGD2f8cMYPf4kfNhzQPmdzHPAhf4YPB594Jgeai%2F0wsZOXJsvM55y1MYn7u5%2BYnD%2FWE5Pf9tLw9SeRpU%2BFIVuP%2FUrpacrPHKTy4RgkDZwcAwZ5gz1Jh39s9uSMHE4eOZwR8WsTJ7FP%2BgSscUI47hOAxqHjW8wZ2ee%2FPDN5Yr8IWvAHocW%2BtxRnA4RnTy0ZbP2wOqfk0MEl2SexbB6tUmH%2FsvaB5AsFvnzgjBbvwCF4cWPpwzhCxvknI3cejKf92c%2BJ%2FSwc%2BjSYU9h%2Bt6OUEWvJegfUh78CKn3U51RxTsrA74ZzTtFJnsHfyYO%2FgyoaO80zzjkSnKP4nj%2B3BhXavgmcMJnsPqJbGU%2FhqZ806J88wvugXtevru%2Blxt1Er4%2FdmtC64o1coXAQBh3hU7xbL6CU3YIjZeGfgtAR8%2FlPhB%2F5i030IcpSVq5HyMAf7%2FiE7yG2nwD%2BOCEbcwYfZ%2FDx7cDHjrfb9m2fgEsOm7xjW7N8bghGg4nGTEb78EUWELGGFPMYdWb0lY5u9mEI5fC7rY8QoRzZOSOF7Sd6jwmHHNGrsM845IxDzjjkRHFI6sfW3NHxII%2FzC7n3wICDT%2FBmE7N4eEvIP3iC9z2euD2h52h34ENxq4mXPkZ7UXymoXc%2FV%2BSQBJ0A5jg8%2FGOzJmfY8YUP%2BvryzyV%2F1io8Y88l7WrMJfsCaNNlsv7c3XT5qhX3ytWmKrXpbHl%2BYUd8%2B38G98fv5G%2BvBmM38HK8cHHQ22760uABct7Ecpt%2BDcDjv4nrW26ha2fua7AL0Pgfa%2B%2BN4T9xcb3lHGV%2Bd2UtZD3NgVXBuy2tD%2FLuBPzcd7KDX9HJndfWX3tt%2FYx9OTYg%2BgmufLVRsZY84cJtnuPNYRCzMXuAlhygy143U7pR%2F%2B6ZiX18OZzSP5qnMT89ML7lu6Vihu%2B%2ByPDd7%2FgUxEEWnl33Sbnus5c6PwNxbCGG1%2FujT4iaP2MEvzW%2BeH3YfFz0g07DnD1KBYsr8A9W47bZy%2FHPPEr5F3Fzd%2BnPVwda4u%2B18yxx9XScJV2kp1muTsFcHYn5slMwXxqj%2F%2FHiSPy6LdkniEn%2BZv2YzD1V01X9u8CUFwfuXwE6FlOKKi1zO5ZQLD2CcCWIlu%2FAZf36pd3dXXDylSzfV6XybVkra7dX1WruoHidAGJ5ZvzHZmyeO0%2FvGZE9nTOPn1Go4zkZ8MuHws8o67Uoyxz1R%2BNgdLPa0XZsa58PgiwrIPFcRCKxRo%2FWYOFuIpudfXz%2BkKj49hfBb7%2FMnbVXSku5tAR%2Fg8oWuBJfQkYeIRflJWCNULm51oV2WJY6d0tMiPOt61vOVsaPNdERnVAWtVB%2BtIf2o9YrBVqlGDlD21evH%2BadKzmqjx5m1p08vWn%2BGjvXt0HdLzziLrE2sqPasBi2w8KybvTlmhjXU%2F2yaN3dcpbC%2BXWlHLgV1bOu%2FkzawgN301Ql7bosoY5g3f0RG8OihLJAVUpePf6g3%2FbAHumTjiAV1V51oTWhvuVfvi61jJmnVkrezfXtxLlaDm76gx5qzRv3v3rW1YBr3%2Bmcc%2F9rUItaXI27DFvCQ7fxxzFq5vKhc%2Fer3%2FpTEHQleHRQt3Nlbrd6ZXvWXaOovqVVzNEWb8OOMB%2BATouOIA8wx8i5%2FvVoCebcEQZ958qj%2BfjqVXvSuQqK6lB%2B7AzN9Hpuj%2F7M2gbnt%2B%2Fbg86w2G9XtufNPspypF4N%2BujlV0soLmomGxHo8afnXP8J202%2BchvSiIpKR%2BAD5%2F6WRjK07pYzULp3azZEzSgFak8aquLDQz0sPbUdtx%2FSjJM%2BmvR3604egV7gDM2AONRPvp1J%2B%2Fp2zLi6zeWK%2Bnjjt3ruVfVirf1CTbCzZxW07m%2FH6hXRnwvrFSnQFJvXIjOsKS1BrQZLvSnxdaMkaj2bS8rCelOKtJ7G1xWPrymaWOupsu6XNdy30I2GoCkqV28GvFaRlprS8gxFlWqQcT0yI91QZ3qv5d35ZV2LSgutV5VxLeqVINIrEq8bmteItAD1ec1QRb3nzbSogXolSVVUudazMUb00eujXFvUDU%2BOy7Ul2hd1xXwqT8dqNHi9ZwsYa1Tr9aV6s6xoPQ91VAnloRYGkRZKcr1ZIhrwemRLuuFFqM9hbkstLucwHk6PGkJcbvL1CuZsaAtN6Yt1o8Hog3KBtW%2BoaL8h69BR0ELQfUnSo74Xl9uB3mtIeojyUAp1RfNYO4bJg%2F6oy8rBhwZoUcWYtQj9ypgTaGcv6qCvqlB5i6e%2FtaiPcg9tgE5KKQR9ltQGGx%2Fmib5QBh7GZZh7H%2FVUmfG1SWUlRqe6UgWfNZoHeGqLesjKeV3xwMd%2BUt4IWbuRDV63MK4S6GGCX2bI2qbyXj9Cf0m5yuuVUoT5CKA3eAd5URrgVx9lrBw894SYflTeEvQmtZ8tGyQ3mA9o2Cf6yBqjbVmDXKFfEzRWqb4QyyNoDZ7Avsk10AljFNUqpMOXRE2pclrPjOJyNdT8EpVHmCvkF%2FNkNNaWGKeggV91ozrTeg2SZdDdk9C%2FpPXU9TKiZ6BFqGdQmUayuiReg65JmSnXGC%2FAHwU8M6Av4APGxBOd64oJOfKIbnxCfyqXtcijMUAnTUFVWqCpFuJetAF5MEi%2FYCN7fciaxtE4M8sSnQONiHbQK5vToaM6eKn3SigzSb4gC0mZAh%2FQM2WN9I9oa9hLjJPTmhJooWH%2BLdCuGjLahSUOug7dq0LHbZHKVaVB4wSPqqIesTaITiHRSY9aEqtT1cKY5maEvpP71CWrg3t10nHqW2mIq3ID5aTjTI%2F6TMcxJqmuwGpQ%2FVg2ZNb2RrmJ%2BbT4uB3YANBaA%2F2oXDeqZEMwtqoIWYGsa3F5VBJXY%2ByZHPoFD1SejQM2AeUC892RifmoQtyGB5vSwhgbaIP4QDKkhZB92A87KTNRVg0h37jfZDpNNqARUblKY%2BPwicthi1RWvwUaaajfYLpO8g4dxnWLXYPfPON31GI2kMoaEbNHsKOQ4aQMbcbtGiZoTXLewhzJ3oDvsFvsd9gRjB%2F9bt0PGc6Wn50yC95v0gYW2fTZReY97%2BHT73l96dwN%2Bhtest%2B%2Boo%2FqF7ZRQqU4Sv3aTYyUUGMzgHQUGzn4vPBz82xOrPsynpMoZCSECh%2BfEDqi5yQ%2BYn2YhDjfK%2F7szxS3i0k55Q0efPjK1so7XNEuujnbLXaxds93ch2uI%2BbygiheODxgsvvOcabzFsVvk%2F16Uw7liz968MJNGcOOY33EVgvx8OvEPm%2Brxad50YttL5pPd0us%2BdAPfj3GQWZ9XR968jHW8w6Nr%2B2jTghMPLOpIvYnx7NVIjVtX9XNvzHvkCYPN%2FIO2y%2FbuiGVvLLmbkAva9yPEc6ZiiPLVNzxUCEW0W80m%2Fx16%2F524AiXMsUobipFzrq%2FnbWNjah9AZRisY3mnf7Y8fmyPdTHqDdoibe8PTQf9V7jkfV5WSx37i7zbAx%2Fyr9qpvPgXP0RW%2FeDLupgJjpnD4tTyj90MIZ28ymfUbtfRfmXTzGSVY6DXdfuf%2FGdK7OoDv8I7Tv5sX3V8LOi%2F8%2BMd97o28mYy0HnatADDYi68%2BadDJo5YXL9lEPx9Us9qvI6p2b1l%2FDgF9pvxLmdAf19%2B9AZOjOao4uxUObCNeLvpzyNF2Bu4%2FbdYGRdN5Lr7VhQnLkIHtvRbi5lO5tkCn9CZzjotZssN%2FMMN27D1p0ctSGzHYzMuf710BnpM5KI3yzSCdlXSP4DFsVnf%2BPzGzNqDwezDmalcnEE69bPzCIl%2FLCvLjmrUqZMj671qKUWX1MaFM%2BnvIqgKyxWuq%2BMYoFL3VDlutJPYqolQW8GFJsVNMMM09yH5kuBTvFFRVvoPS3UINOaX7bUKhfqIeqHqB%2BpEeUHUD%2FCzLLLttpl92aVrd97OfYMo4rxUlxelXWltUxiwLM6xZAVNaA5sDi9H3Aog5XQOM3QwjjvFPBoj8ccBU2xcd9uWyyHRDFVw1xoUZ%2FiyIFG7aGM4td6r8prcb5Hg%2BXaU7ZBm%2BTejDKDxZWX6FvUKc%2FByqhfiuFWMf7SkuV4WJzUpHEGeoT6ISvHPBqsvK5UA4yVj3NErYVOksXi%2FRi%2F0eA1liNqUb5LjOP9VYF9VzXKxUl1o8Hi%2BzRnPUpzBZSL8Hhd6cflPS9tk9Mjk8dcQL9SWh7Uep6INjhqp8HyLJTbo3Kb8kwUx%2FXAd8rfUb4upNwDLDDo0gcNqjLmIegh6FIJpFqPxkz3VSOMMagpHuTZDlAXfatoRwoZrUJJ1AyPx9wkLSwFLH%2FWDER8c3WjJGmRxqf5Rt3oz%2BLcYSOoG2ZUV2icVYq7U35ijt8gOyW0S7F6L6GXxtcqHOUNoS8lzNkMNcVkv2EOUg3zJ3nFfRy1yegJfoF31FcEXqNNm%2BjrMZmqSALGIdYxXjYPKmtSfhS0U4ivsVywvF1kQ%2B49nulcJVhCbkGPFsZtkryDJjR2TdYi0IrpcVXcLovzoequ7EU7%2BpuUbckyuzerbEf3o9Qu7OhNtK9sY45r9%2B8r32gjsTf7%2BiztKduk69P9%2B8p3%2B9w7z71lW7zMnue%2BdqlPXq8EMmRQIhkEHyhfDlsZwEa3YCsbsJmU92JlW%2FbNTPKfVZKJJXiXlFGu1iNZxv1JDs9obeuiwsoMyHhkUl5J1HzoQBM614vL9UiD3NoC5RR1lhP3WHldsaErDZ7lUElHoqq0bTsaEeXy1KVOucGmBL%2BjSrBVcpzjqwa6j3KfcoD0TTngPvrrR7H9ojyoKdWTezE%2B2B1NjstZnprKJehyRDlIys%2BSL8C8tu1oRHsK4rG3oPuNuA2iUa8v41qA7Yrzrjt%2Bk%2FYoJD5yy7%2Bl8rOrO%2F3Msl1ZtRP%2Fva3jqz637AGNj%2BX0YWc1SU%2Fb3bQtCivbtkGgK2yOzGxZpFFOToT8cAktKb9P%2FMB4TbK%2FkK%2BUF61M28j4bWjL5DcaN%2BxpNahXWD6X05Xqjh02mGw0SH63bLfG5K2uaNu2HjJBfqIkoh34bvIlpkB%2BgvK%2BJJcYA7UrJPsCgANI7uzVHhHCBbU4%2FwteUS6e6tOejxLtlQi1GE%2FQXogYi5B%2FgNyzfSMG%2BVXa%2B8B0PGmL9m%2BAzuAJ%2BEc8CZj%2FrcS5ZMr%2Fa0o%2FijEM8RH%2BLAxoDwjo5oEXDZ7JaYVy4ZRDpj0ZVZJrmu9GOfgFncccm2yvA9plOWDy3SHtS9DZXgqN5ZprDMvZHOgMOlJOV6P8uqyFbE5L5psVJuM86RTNHW2SPwPuqMqJDYad0GaMbsAO%2BFuOZTftg7XJ4Xf4u2oipxnzY3NX0%2F5Zu%2FAlkFFzSX6a6rJ%2Beh7bmwM7wukM04AW8M2YC9r1liy3z%2Fa3rJdXIftVwgwop%2FvJVqgCxkE4JqizvRKrvsneirQvAzSTmP1d0ZH4a9OeHC72vbRHp8HoTvIPzLWMcd5q7gEbE%2FoDllvvY3N%2Bl2M%2F2Ym1d8XA1lIDrCoui4Z9j9Xri3denUwuW5SONpEtfvGXVH%2BRRLaTF7syJ3RzoiB3clKna%2BUK%2Ba6bk%2FOu5AhW1%2B4U3zmzeE5kn5ME1MtWPPaIYuxf%2FFXT7%2FX84T7yHT5J6B%2Bc27d65nD1WOHLnjnc9zbH9zgHcF3Hs1%2B18%2FJnD9PzOE7obMGcsPWOBEneOhbppYcL5jZ3HQicuNnOnrMFS9MpWZlVtWQ%2FxoEBFzYHLMuFLWWMm%2FzLkwsPKtFxoKezuz0%2Fz3e6e03ehACO9MCj5x6tPehYTv4J4fc%2BhurvnxD%2BoF0PL9rruPHu9azNDJfWxP%2Bx963sf7EV8kROnVrBtx%2BfFJzJCfxLnjPgP2mT5BGdPHV2XOdNkt8u%2FnFCyPngPDYc0WGncyTxnfNxU7ubIxfzh%2FE0HfteVFH2Rw47TKw2tvt%2FDSQOv%2B%2FpDCT2A4n8MQGJL%2F7E4hlInIHEGUj8AyCR4YMy%2FM2RYIgv%2FrjlizDE61NGe87kk%2FMHkcCnvuop89DLvUdeihfJ1Q2IAEdLlFeesMNrM0WHX3B6QvmfvPxO75ZaPWX6T94t9VGHaMYC%2F0Uw0zktcoKg8Fsgime079ic93N5kX%2Fzuuu%2Fz%2B%2BcKAg5nNf4ByBk32sz3nqGNrt6OxBZ34kyv%2BSb4pXDy07FfCj9NhbtWnd5cihElLbBw5aTfSkK4bmt3SzSx%2BxCQUeZA943rp368vbq4K83rXwYJDrno44bMXx5nPitIdGR5kSeg0QH%2FNKX3yZCga3xeL5uzGmoGqk4Cv8f%3C%2Fdiagram%3E%3C%2Fmxfile%3E)
​
Katal Build and Deploy would create an S3 asset bucket, a Cloudfront CDN and a deployment Lambda, all managed by a CDK pipeline. Any frontend code changes would be deployed to the S3 asset bucket. When the user lands on the LA console in DC, Mons would fetch HTML fragments from S3 and return it to the user, with `script` tags pointing at the Cloudfront CDN. Mons’ permission to access the S3 asset bucket would be managed by an IAM role created by the tenant. For more information on this frontend stack, refer to this document [Quip doc isIkAotX8iBQ: Digital Central UI Architecture and Federation].
​
Refer to the Mons frontend configuration  [internal link removed: monster.mons]for LaunchAcceleration as well. The frontend configuration for any new SPA onboarding to DC would look identical to that, irrespective of the framework of choice.
#### Example: Existing Backend Integrations on DC
Currently, we have had two types of backend APIs integrated with Digital Central:
* **Lambda CLEs exposed via API Gateway**, with permissions managed using IAM roles. An example for this would be LaunchAcceleration’s data management APIs. [package LaunchAccelerationDataManagementService] Refer to the Mons backend configuration [internal link removed: monster.mons].
* **Coral Services on Fargate**, with permissions managed using CloudAuth. An example for this would be `ArkTransactionAuthorityService [package ArkTransactionAuthorityService]` used by the FRK Console _\(under development\). _Refer to the Mons backend configuration [internal link removed: monster.mons].
### Previous Iterations of the Tenets
* **Consistency over complexity:** Provide a consistent mechanism for DA developers to deploy and integrate capabilities. We strive to maximize seamless end to end user experience and DA capability integration.
* **Do not reinvent the wheel:** A solution should be invented if and only if there is no other existing solution.
* **Reuse over rebuild:** DC platform should encourage reusability of features such that teams can identify, use and iterate. Moreover, if a solution already exist (within or outside DA) we should bias to reuse or extend it vs rebuilding it.
* **Provide teams independence: **Build to provide agency, self-service, and configurability for teams. If customization is required for DA capability team, it should be externalized outside the platform unless it is expected to be reused by other DA capabilities.
​
**Tenets: What are Digital Central framework’s Tenets**
* ****Consistent UX from customer’s point-of-view****: Digital Central always prioritizes UX from Internal Business Customer’s perspective over DA Tenants and employs straightforward, and predictable design elements.
* **Federated development driving rapid innovation**: For any given journey, a team must have ownership over the codebase, content, and business decisions, while retaining the ability to independently deploy changes to both the business logic and presentation layer.
* **Opaque Org Structure**: Digital Central keeps the inner workings of our organizational structure and product development processes opaque to the customers.
* **Building Blocks**: Digital Central provides modular and versatile components empowering producers and developers to build interconnected experiences for customers.
* **Do not create new UI frameworks : **Digital Central leverages existing frameworks and libraries wherever possible. We work with core Amazon framework teams to leverage, improve and extend patterns to serve our customers’ needs.
​
​
---
**NOTE:** This document has been exported to wiki. Please do not edit this file any longer. Make edits to the wiki directly, as Quip might just go away entirely at some point.
​
_--wiki-sync: "__DigitalAcceleration/ClientX/Tenets_ [wiki: DigitalAcceleration / ClientX / Tenets]_"--_
​


## Comments

### Comment Thread 1 {#comment-1}

> the Digital Central PRFAQ.

Shashank Agarwal: FYI: We are updating this PR/FAQ and can share the latest version by mid Feb.
👍 1

Shivangi Agarwal: I do not have access to it. Can you please add me to it

### Comment Thread 2 {#comment-2}

> tenets

Rainy Jain: Lets see if we also want to have Engineering tenets for the team as separate or section of this document. Added the tenets from Shashank's doc on tech strategy and DC strategy doc in Appendix.

Those are mostly product/engineering tenet style writings.

Nitish Sekar: The tenets linked in the appendix are essentially elaborating on the tenets I've currently included. I'll rephrase them and remove the duplicate ones from the appendix.

And as for having separate section, I think a single section should suffice to start with, because in my mind this doc should be a rubric for resolving conflicts and guiding recommendations during designs. So I don't think engineering specific tenets would need to be a separate section But open to thoughts on this.

### Comment Thread 3 {#comment-3}

> Tenets

Phyllis Jin: Some tenents I saw from other platform team, we could see these are fit into our scope:

1. Global by Default

2. Decoupled Feature Development

3. Success is Required and Measurable

4. Availability Over Completeness

5. Zero Rendering logic

For zero rendering logic: We do not host any rendering logic, like HTML, CSS classes or partner team widgets. We send platform agnostic data that can be interpreted and transformed into a rendering format for any client.

Nitish Sekar: DC primarily hosts SPAs, so I don't think "zero rendering logic" applies to us.

>Success is Required and Measurable

Perhaps this can be tied to the CSAT point brought up by Prashant. I'll give this some more thought.

>Availability Over Completeness

I'm curious how this would apply to DC. Could you share the corresponding reference?

>Decoupled Feature Development

I think federation and reduced inter-team coupling cover this.

### Comment Thread 4 {#comment-4}

> Digital Central’s tenets (unless you know better ones):

George Lucchese: Any tenets we want to take from Harmony

Is this for DC as a platform or for the applications surfaced through DC?

Are these in a prioritized list? I can see immediate conflict between reducing inter-team coupling and providing unified user experience

Nitish Sekar: I wanted to look at it from a level higher, and think of federated systems in general.

Since Harmony isn't truly federated, I didn't take a look at their tenets. But I can take a pass at them.

George Lucchese: I would maybe merge some of these into "Make it easy for tenent applications to do the right thing (architecture, permissions, UX component reuse), but dont force it"?

Any way we can have a tenent which will help us identify what is DC's responsibility and what is the Tenant Application responsibility

### Comment Thread 5 {#comment-5}

> Federation 101

Phil Segel: It really sounds like you're talking about isolation, is that right/>

### Comment Thread 6 {#comment-6}

> There

Shashank Agarwal: [I feel there is something implicit between 2 & 3 ] I wonder if we should also add something about cross cutting platform concetps AuthN/AuthZ, logging in as an identifier etc.

Shivangi Agarwal: I would extend this to re-usablity among clients also. Client's should be able to reuse already available features from other clients and not just reuse platform provided features.

### Comment Thread 7 {#comment-7}

> New features and components must be extensible

George Lucchese: Not sure what this means in practice.

Which aspects would be extensible?

Nitish Sekar: In my view, the contracts. Building features as a platform with simple enough contracts that can be used across tenant applications, and other features can be built on top of them. One example for such as scenario would be access control in DC, which we're currently building in a manner that works for tenant applications such as Caspian, ReGen etc.

### Comment Thread 8 {#comment-8}

> Build granular features, components, and applications.

Prashant Brahme: Should we combine 4 and 5?

Nitish Sekar: Perhaps. But I wanted to explicitly highlight the need to avoid coupling, irrespective of the granularity of the components being built. Keeping the lesson learnt from Regen console in mind.

### Comment Thread 9 {#comment-9}

> The platform team can provide guidance

George Lucchese: We might want to be a bit more forceful on this. For example, due to the fact that we are using MONS routing, that immediately requires some sort of proxy system in the middle which can handle the new routes rather than pushing it into the APIs we want to call

### Comment Thread 10 {#comment-10}

> Example: Existing SPAs on DC, such as LaunchAcceleration

George Lucchese: Do we have a guide / best practices for architectures for individual teams


### Other Comments

> Thread 1

Shashank Agarwal: :) This time we should lock down the tenets [I see we have done some in my doc and then Nitish's doc as well]

Rainy Jain: Noted, II'll consolidate from all places

some look repetitive

---

> Thread 2

Rainy Jain: There's a fine line between recommendation and mandates, lets rephrase. to - Provide tenants with flexibility, balanced with platform-wide standards.

---

> Thread 3

Kyle Short: I'm guessing we would add module federation as part of this at some point in the future, dependent on whether that's a feature we will actually support?
👍 1

Sriram Thirunagari Parthasarathi: The point b covers that I guess

---

> Thread 4

Prashant Brahme: Should we add something related to the CSAT functionality we plan to add?

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | A9jmA0XTFQty |
| Quip doc | i93lAZALDDXD |
| Quip doc | isIkAotX8iBQ |
| Package | DigitalCentralAppCoreComponents |
| Package | DigitalCentralService |
| Package | LaunchAccelerationDataManagementService |
| Package | ArkTransactionAuthorityService |
| Wiki page | CEH/Federated_Development/ |
| Wiki page | DigitalAcceleration/ClientX/Tenets |
| SIM | create |
