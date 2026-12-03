# DAIS vs Alternate Solutions

| Field | Value |
|---|---|
| Type | Quip document |
| ID | RB9FA6Rw5gax |
| Project | Federated KB / Dynamic BRD (linked) |
| Words | 3316 |
| Depth | 2 |
| Found from | linked from Vt7oAkaHoDll |

## Outline

- Features Unique to DAIS
- Federation Variations
- Harmony
  - Comparables
  - Disadvantages
  - Advantages
- MONS
  - Comparables
  - Disadvantages
  - Advantages
- Evergreen
  - Comparables
  - Disadvantages
  - Advantages
- Webpack Module Federation \(WMF\)
  - Comparables
  - Disadvantages
  - Advantages
- AWS Web Toolkit
  - Comparables
  - Disadvantages
  - Advantages
- Honorable Mentions
  - Digital Product Management Console\(DPMC\)
  - AWS Amplify
  - AWS Elastic Beanstalk
  - AWS App Runner
- Comments
  - Comment Thread 1 {#comment-1}
  - Comment Thread 2 {#comment-2}
  - Comment Thread 3 {#comment-3}
  - Comment Thread 4 {#comment-4}
  - Comment Thread 5 {#comment-5}
  - Comment Thread 6 {#comment-6}

## Content

DAIS utilizes a different way of thinking about composable micro frontends. In some ways, comparing DAIS to the following solutions is comparing apples and oranges. They solve different problems. DAIS is designed to rapidly create a single website with independently developed facets from multiple engineering teams. The majority of alternative solutions focus on creating multiple websites and integrating them after the fact.
​
For more information on the types of problems DAIS solves, see this document: DAIS and The Problems of Micro Architecture [Quip doc Wo0nAmQaaz5P]
## Features Unique to DAIS
DAIS has some unique features that simply don’t exist anywhere else.
* DAIS is the only solution (outside of AWS) that provides discovering new contributions at _runtime_. Every other solution requires configuration or code changes to be deployed in the hosting site to extend an application.
* [💬](#comment-1)Sideloading is a concept unique to DAIS that makes development easy. An engineer does not need to host the entire application, just their own components for development and testing.
* DAIS focuses on the engineering experience _at runtime. _The browser CLI extends the debugging and development capabilities of engineers by giving them access to built in, high quality tooling.
## Federation Variations
Not all federation is the same. The term “Federation” is grossly overused to describe very different solutions. There are three categories that alternative solutions fall into.
​
* **Federated Experiences** — A federated experience is a UX where individual components on the same screen are owned by different teams.
* **Federated Hosting** — Federated hosting is where individual screens are owned by different teams and are hosted within the platform, but the entire content of each screen is owned by a single team.
* **Federated DNS Routing**— Neither the front end or backend is actually federated. Instead the website presented to the user injects elements that dynamically link to independent web pages. The entire frontend/backend stack is owned by independent teams. [💬](#comment-2)In this type of federation applications are not deeply integrated with each other. Pages owned by different teams can be linked to each other, but that is it. They are not designed to interact with each other at runtime apart from query string parameters.
## Harmony
**Documentation:**
[internal link removed: console.harmony]
**Federation Type:**
Federated Hosting
Federated Experiences
Harmony is a application hosting platform bolstering managed deployments and embed-ability. Harmony allows applications to expose actions (essentially a HTML page), which can be embedded into other applications via an IFrame. Applications can communicate with actions through a communications layer built on postmessage/onmessage.
### Comparables
* Harmony actions are similar to components.
 * The invocation mode on actions is similar to logical/visual components in DAIS.
 * Both are embedded into a DOM element. (for interactive actions and visual components
 * Both implement an event based communication layer between actions/components
* Both use Midway authentication to access components, and support the same standard authentication scheme’s backend API’s want to use (Midway, IAM, CloudAuth). In both case Midway is the preferred approach.
### Disadvantages
* Harmony has no comparable concept to contributions, no way to discover actions programmatically at runtime.
* Harmony embeds **all** actions in Iframes. This is fine for a couple of elements, but breaks down at scale. While it can vary depending on page contents, IFrames are generally more resource intense than the dynamic imports that DAIS uses. Every IFrame spins up a completely separate window context in the browser instead of just a new execution scope. The communication layer is also more intense as every message must be de-serialized and re-serialized between the host and the IFrame via postmessage/onmessage.
DAIS supports IFrame based components through the `IsolationComponent`, but strongly recommends proper JavaScript modules. IFrames should only be used when isolation is truly required to load from an untrusted source or to isolate the styles of an application not designed to work as a web component..
* Harmony does not allow custom domains. Applications live in subdirectories. Every DAIS application owns its own domain.
* Action inputs/outputs are defined in JSON, they are not not strongly typed (as of this writing, FAQ says coming someday [internal link removed: console.harmony]). Components and Contributions in DAIS are defined in TypeScript and strongly typed by default..
* Every harmony app is required to display the worlds ugliest header bar, the Harmony Navbar. There are exceptions with the approval of the harmony team. DAIS application and components have full control of their design decisions.
* Every Harmony application, even if it only exposes actions, requires a full frontend application stack. Every library needed in the client is duplicated for each instance of the application within a page.
* The Harmony infrastructure is required for a harmony application. There is no “Breaking out” of harmony once you've committed to it. DAIS has no such restrictions. Since everything in DAIS is a component and components are replaceable, an application can freely provide custom replacements if a need ever arises.
### Advantages
* Fast for prototyping simple applications, can be created and deployed in moments from the Harmony CLI.
* Harmony owns the infrastructure of the application. DAIS owns the hosting infrastructure for components, but host applications own the pipeline and infrastructure. This is not a huge advantage though, host applications should contain bare minimum code to configure DAIS. The infrastructure is a one time setup of a CloudFront distribution using trivial code and should be rarely updated.
## MONS
**Documentation:**
[wiki: Mons]
**[💬](#comment-3)Federation Type:**
Federated DNS Routing
MONS is a federated DNS routing platform that sits between the business application and the CDN allowing them to inject navigation menus and link together of multiple independent sites.
### Comparables
* [💬](#comment-4)MONS Provides authentication, authorization, account selection, localization, and the header and footer out of the box. MONS also provides testing frameworks to for testing local code against the frontend or backend without needing to run the other locally . DAIS provides similar features, but they are independent components and not directly tied to the DAIS architecture.
### Disadvantages
* Requires each engineering team to own their own web server infrastructure. DAIS requires this for the hosting sites only. Component packages are served from the DAIS Package Hosting Service.
* Each team still owns a complete independent website. With DAIS each team owns just the components pertinent to their domain.
* MONS maintains a reliability of over 99.999% while handling over 35,000 TPS across all its sites [wiki: Mons]. [💬](#comment-5)DAIS use CloudFront for hosting with a reliability of 99.9% [internal link removed: aws] and up to 250,000 TPS [AWS docs: cloudfront-limits].
* [💬](#comment-6)There is no way to discover other pages at runtime. The links must be configured at build time.
### Advantages
* MONS is Red certified to handle Critical data. Although this is not currently a requirement, DAIS would need to go through a lengthy process to be certified for this data type.
* Useful for developing one or more websites owned by individual teams that need to be linked, but do not need to be integrated.
## Evergreen
**Documentation:**
[internal link removed: evergreen.corp]
**Federation Type:**
Federated Hosting
Evergreen is a centralized documentation platform. It enables documentation generated from code and manually written docs.
​
Note that specifically we are comparing Evergreens solution the the DAIS powered alternative DAIS - Playground and Documentation Solution \(Coming Soon\) [Quip doc VSTrArzRap49]. The DAIS solution consists a DAIS host application that exposes contribution points for documentation components and markdown files.
### Comparables
* Both DAIS and Evergreen share the tenant: “Code is truth, we favor documentation coming from source code over hand written documentation.”
* Both DAIS and Evergreen allow documentation from markdown files.
* Both DAIS and Evergreen will apply a common documentation style. In DAIS, this comes from the typography recommendations from Meridian. In Evergreen, this comes from a custom styles package that you must import.
### Disadvantages
* Evergreen does not allow for “Interactive” documentation. All documentation is statically deployed. DAIS powered documentation will utilize both static markdown and components. Allowing for deeply interactive documentation experiences.
* Evergreen now is powered by Harmony. All the disadvantages of harmony also apply to evergreen. However, Evergreen does not appear to support Harmony actions in markdown. Only links between applications are supported.
* Each evergreen documentation site is independent. They may link to each other, but this is done statically at build time.
### Advantages
* Supports out of the box guardrails for broken documentation checks. This sounds great, but its literally just running cypress testing and scanning for broken links. It can easily be done using DAIS testing tools.
* Provides a rich feature set of markdown widgets for things like phone tool, SIM tickets, and code reviews. However, these can easily be designed as components in DAIS. DAIS will provide a markdown implementation that allows using components and contributions from markdown.
* Evergreen documents are searchable out of the box. A DAIS powered documentation site can provide searchability through contributions, but its plumbing is more complex and will require additional infrastructure and implementation.
## Webpack Module Federation \(WMF\)
**Documentation:**
https://webpack.js.org/concepts/module-federation/
**Federation Type:**
Federated Experiences
Webpack module federation is the only industry standard solution in this list. Its a design system built into webpack for exposing and consuming remote JavaScript modules.
### Comparables
* DAIS packages utilize webpack in a similar fashion to create entry points for components.
* Enables applications to break apart domains into separate independent units of code.
### Disadvantages
* WMF is complex. It requires a deep understanding of webpack in both the hosting and component side.
* Must know of remote modules at build-time including precise location. This is hard coded while compiling the application.
* Suffers from module name collisions as modules have no package or versioning concept like DAIS.
### Advantages
* There are no advantages to using MWF over DAIS.
​
## AWS Web Toolkit
**Documentation:**
[wiki: AWS / DeveloperResources / Console / Widgets / Toolkit]
**Federation Type:**
Federated Hosting
Federated Experiences
AWS Web Toolkit (AWT) is a set of front-end developer tools that can be used to deliver reusable experiences across different AWS consoles. It consists of AWT Lotus, AWT Widgets, and AWT Modules.
​
The toolkit is specifically geared toward the AWS Console. So its not a viable option for use outside of AWS. It is mentioned here because there are many parallels between the problems of the AWS console and DA are similar in nature. Their design decisions can be adequately compared with those of DAIS.
### Comparables
* AWS Lotus is comparable to the DAIS Package Hosting Service. It manages packages containing widgets and exposes them through a CDN.
* AWS Widgets and Modules are comparable to components.
* AWS provides a contribution system to support runtime discovery of widgets.
* Both systems have strong support for independent deployment and deep integration of components.
* both systems lazy load components by default
* both systems encourage decoupled, maintainable code
* both systems allow components/widgets to be build with any framework, independent of the hosting application.
### Disadvantages
* AWT is not designed for hosting internal components. All packages are publicly exposed. DAIS sits behind midway, but could easily deploy a separate endpoint that is publicly accessible if needed in the future.
* AWT Contributions are limited to Modules. In DAIS, a contribution is pure JSON. It can point to a component to load, but also can provide for numerous other scenarios to build a dynamic experience.
* Teams must go through a complex launch approval process (although part of this is due to the scale of AWS Console and potential customer impact)
* Both host applications and widgets must consume a common library. DAIS components have no required dependencies.
* AWT Widgets must be hosted on Lotus. DAIS allows packages to be hosted anywhere.
### Advantages
* Even if it was possible to use AWT over DAIS, there is no advantages to doing so.
## Honorable Mentions
The following “solutions” don’t compare to DAIS or the other frameworks mentioned above. They address completely separate problem spaces. However, they have all been mentioned as potential solutions to build DA consoles and therefore are addressed as “alternatives” here.
### Digital Product Management Console\(DPMC\)
**Documentation:**
[wiki: AmazonCatalog / DigitalProductManagementConsole]
**Federation Type:**
[Federation Type]
DPMC is an application built on MONS. Their vision is to be the single UX for all digital catalog needs like Catalog creation, lifecycle management, eligibility and promotions for all digital products. Like all MONS applications, DPMC surface federated DNS routing, but not the deep integration that DA needs to surface to its customers. DPMC maintains that each domain will have a highly customized experience [wiki: AmazonCatalog / DigitalProductManagementConsole / Artifacts / HLD] and therefore needs a separate UI. However, This approach will not solve the disjointed experience that customers have today. Teams need to be able to contribute to cross-domain experiences and not expose organizational boundaries to the end user.
### AWS Amplify
**Documentation:**
[internal link removed: aws]
**Federation Type:**
None
AWS Amplify is a full stack web application development and deployment tool. It offers a “What you see is what you get” editor to build a frontend application. It allows developers to build “Amplify UI Components” that can be consumed by other teams. Amplify offers a way to build websites quickly, but is not a solution for integrating independent components.
### AWS Elastic Beanstalk
**Documentation:**
[internal link removed: aws]
**Federation Type:**
None
Elastic Beanstalk is an AWS service that takes care of the hosting and deployment of websites at scale. It is not a suitable solution for federation.
### AWS App Runner
**Documentation:**
[internal link removed: aws]
**Federation Type:**
[Federation Type]
AWS App Runner is a solution to build and deploy containerized web applications. Its focus is on abstracting how services are accessed. It does not provide any solution for front end federation.


## Comments

### Comment Thread 1 {#comment-1}

> Sideloading is a concept unique

Ajith Prasanth: Not sure how this is different from Cookie Monster support from MONS. There is support to checkout and use individual packages [wiki: Mons / Onboarding / Testing_Guide]

Tim Barber: It is true that Cookie Monster allows you to inject a page from your local environment instead of the production one. Its using a cookie to manage the redirect of your pages route to the one you specify in the cookie (presumably localhost). You can do this multiple times for each application you want to load from another endpoint. In that way its similar to sideloading.

There are significant differences in the technology used between DAIS and MONS. Aside from that, their are 3 big functional difference. 

1. Cookie Monster doesn't allow you to load an application that doesn't already exist. In order to change the endpoint in cookie monster, you must have already onboarded your application to MONS. DAIS Sideloading is capable of loading packages that only exists in the local machine and is not configured or known anywhere else. This accelerates prototyping of components with no onboarding required. 

2. A sideloaded package in DAIS can effect any number of types of functionality within the site, only limited by the number of contribution points the site has. A MONS application supports the equivalent of 1 contribution point: pages. Your local endpoint will only able to modify the site by providing the content of entire single pages.

3. in DAIS, local development and testing use the same near-zero configuration to specify where components should be loaded from. This configuration is client side and works the same for any environment (beta, production, etc...) without any configuration from host applications, package owners, or the DAIS PHS. MONS has a different process and caveats for developing and testing against each environment for each application. It requires onboarding, configuration, internal knowledge, and a heavier operations cost from each team to keep the CI/CD working. 

Cookie Monster does allow you to configure a few things that DAIS does not out of the box. It allows configuration of language, marketplace, identity, and rights to be overridden at runtime for MONS applications. They can do this because MONS is closely tied with the Seller Central domain of use cases, which has a finite number of options. DAIS is domain agnostic, so it cannot provide this kind of configuration management on its own, but allows for tools to be contributed to do this for a given applications domain.

### Comment Thread 2 {#comment-2}

> In this type of federation applications are not deeply integrated with each other. Pages owned by different teams can be linked to each other, but that is it

George Lucchese: I would not call this a disadvantage for Federated Routing

Tim Barber: I suppose its not directly a disadvantage of MONS, but the whole concept of this type of federation. I will move this to a different section so it applies to federated routing as a whole. 

Also might change this to "Federated Linking". That term feels like it makes more sense and MONS is the only one doing it this way.

George Lucchese: Federated DNS routing, rather than SPA routing

Tim Barber: That sounds reasonable.

### Comment Thread 3 {#comment-3}

> Federation Type

Ajith Prasanth: DPMC (mentioned below) which is using MONS is essentially allowing different pages of the website to be contributed from different pipelines. That is essentially "Federated Hosting" from the description above?

Hosting website: [pipeline DigitalProductManagementWebsite]

Couple of pipelines wrt independent pages inside DPMC:

[pipeline DigitalProductManagementBundleWebsite]

[pipeline DigitalProductManagementValidationWebsite]

Tim Barber: The term here is not the greatest, it exists to specifically to separate what MONS does from what other solutions do. Its difficult to categorize as MONS doesn't actually federate applications at all. Its a proxy that injects header content onto each page of the application. That header content is configured to link to pages in different applications. So you can make the argument that there is federation in there, but its a stretch to call that a federated application. 

I updated the definition of Federated hosting for some clarity as well. A key aspect to that is that the platform owns the responsibility of hosting the contributions as well, further differentiating it from how MONS works..
👍 1

### Comment Thread 4 {#comment-4}

> MONS Provides  authentication, authorization, account selection, localization, and the header and footer out of the box. MONS also provides testing frameworks to for testing local code against the frontend or backend without needing to run the other locally

George Lucchese: Mons also provides testing frameworks to simplify testing local frontend changes vs beta backend, and vice versa

Tim Barber: Good point. Added this.

### Comment Thread 5 {#comment-5}

> DAIS use CloudFront for hosting

George Lucchese: But does CloudFront do authentication / authorization? The static assets used for individual applications in Mons are hosted on CloudFront as well I believe

Tim Barber: I thought about removing this, but MONS makes a big deal about it as a selling point. 

Since MONS doesn't actually host the content, the teams behind could be using CloudFront if they want. But the reduction in TPS lies within their proxy implementation as they sit between your site and the client.

### Comment Thread 6 {#comment-6}

> There is no way to discover other pages at runtime

George Lucchese: Again not a disadvantage for Federated Routing

Tim Barber: I think this is a disadvantage. Pages are comparable to actions in harmony and components in DAIS, but DAIS is the only one that offers runtime discovery and a contribution model.

You cant dynamically build your links in MONS at runtime. A code/configuration change is required by the team that owns the MONS application.

George Lucchese: Sure, but again not a disadvantage for Federated DNS Routing

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | Wo0nAmQaaz5P |
| Quip doc | VSTrArzRap49 |
| Pipeline | DigitalProductManagementWebsite |
| Pipeline | DigitalProductManagementBundleWebsite |
| Pipeline | DigitalProductManagementValidationWebsite |
| Wiki page | Mons |
| Wiki page | AWS/DeveloperResources/Console/Widgets/Toolkit |
| Wiki page | AmazonCatalog/DigitalProductManagementConsole |
| Wiki page | AmazonCatalog/DigitalProductManagementConsole/Artifacts/HLD/ |
| Wiki page | Mons/Onboarding/Testing_Guide/ |
