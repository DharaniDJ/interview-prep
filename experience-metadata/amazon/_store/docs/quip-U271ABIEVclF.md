# Digital Central UI Architecture

| Field | Value |
|---|---|
| Type | Quip document |
| ID | U271ABIEVclF |
| Project | Federated KB / Dynamic BRD (linked) |
| Words | 7925 |
| Depth | 1 |
| Found from | isIkAotX8iBQ |

## Outline

- 1. Scope
- 2. Requirements
- 3. Architecture
  - 3.1 Types of federation:
  - 3.2 Ownership model
- 4. Server side rendering Vs Client side rendering
- 5. Framework choice
  - 5.1 Website Hosting framework
  - 5.2 UI Federation
- 6. Communication between federated applications
  - 6.1 Communication in the case of federated applications
  - 6.2 Communication in the case of federation components
- 7. Open Questions:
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
  - Comment Thread 24 {#comment-24}
  - Comment Thread 25 {#comment-25}
  - Comment Thread 26 {#comment-26}
  - Comment Thread 27 {#comment-27}
  - Other Comments

## Content

## 1. Scope
The scope of the document is to decide the UI framework choice and architecture of how the UI layer of Digital central will be developed. The document also talks about ownership model of the various components that will exist within Digital Central and how the federated development of components will be happen.
## 2. Requirements
||Persona|Requirement|Reason|Notes|
|---|---|---|---|---|
|1|As a DA PMT|I should be able to easily register my feature configuration with Digital Central without any code changes as long as it falls under standard form based UI without any customizations.|so that simple feature configuration UI like standard form based UI can be declaratively defined using a Domain Specific Language (DSL)|​|
|2|As a business support team|I should be able to add UI for business setup.|so that|​|
|3|As a DA Service Owner|I should be able to build my feature configuration that requires customizations on top of the standard form based UI and be able to have independent development and deployments|so that DA service teams can develop complex feature configurations UI that cannot be modelled using DSL|​|
|4|As a DA Service owner|I shoudl be able to allow other teams to contribute to the feature configuration UI owned by me with my approval.|so that there is one owner of a feature and when other teams need to add configuration to it they have single POC.|​|
|5|As a DA Service owner|I should be able to register my existing tools, APIs within the domain view of Digital Central.|so that clients can get an understanding of my domain within DA and the capabilities it offers.|​|
|6|As a DA Service owner|I should be able to easily add/update the documentation of my service using markdown using the some standard templates offered by Digital Central.|so that I can update my documentation when new features are added.|​|
|7|As ClientX team|I should provide a framework, common widgets, style guides to build any new tools that DA service owner needs and register them with Digital Central.|so that all the new tooling built within DA will have the same look and feel.|​|

More detailed and complete set of requirements are in Feature definition: Requirements: Digital Central - Feature Registry POC [Quip doc RDlDA1iYghVk].
​
## 3. Architecture
Due to the complexity in the feature configuration UX and the fact that some of the UX in digital central requires customizations by domain teams, we will need a federated development model where the UX components that require customizations will be built and independently deployed by DA service owner teams. Therefore, some of the parts of the digital central application will utilize micro front-end architecture to solve for the federated development use-cases.
​
In the next sections, we talk about different types of federation that Digital Central will support and ownership model of various components of Digital Central app and how these components are federated using Micro-Frontend architecture.
### 3.1 Types of federation: 
Digital central will support the following types of federation and micro front-ends.
​
**Federation at application level: **This type of federation is when the entire micro-front-end application is mounted retaining the header and footer of Digital Central application. Typically happens when specific application routes are navigated, this usually involves passing minimal context to the micro front-end that is mounted. Examples: Customized domain view of DA service team. The mounting type can be either iFrame based approach or just the [💬](#comment-1)entire application using micro front-end frameworks.
​
**Federation at [💬](#comment-2)component level:** This type of federation is where a UI context is passed between the parent component and the child component. The mounting type in this case will be using the micro-front end frameworks. Typically, this will be customized view owned by a team other than Digital Central core team. Examples: Feature configuration UI that has preview. Here the entire feature configuration UI widget will be federated and will be a micro front-end.
**Federation based on[💬](#comment-3) external link navigation**: This type of federation is based on an link to external website. Examples: Existing tools like that cannot be integrated with Digital central.
​
### 3.2 Ownership model
[image: Screenshot 2023-08-24 at 4.03.06 PM.png]​
​
**Authentication: **Handles the centralized authentication, we will be using Midway as an authentication mechanism. Most of the available tools to build internal websites like Harmony, Mons / Katal have support for this authentication mechanism.
​
**Business Configuration UX: **These are set of UX flows involving setting up a business account. This will be owned by Digital Central team as this is common to all components and features and does not have [💬](#comment-4)domain specific configuration.
​
**Centralized UI State Store**: Manages the UI state of application, we can use popular state management frameworks like [Redux](https://redux.js.org/) / [MobX](https://mobx.js.org/README.html). [💬](#comment-5)This state store will manage a global UI state of various UI components of the Digital Central application.
​
**Shared Themes and Style guides:** Manages the common themes and styling attributes that should be followed by various micro front-end applications of Digital Central so that the look and feel of digital central remains consistent even though parts of it are micro front-ends. Even though we are recommending a standard design system like Meridian [internal link removed: meridian], these design systems offer options to theme components. In this module we will define how the theme that should be used by DigitalCentral. Some of the standard styling patterns like spacing between widgets are defined here so that all the components look consistent.
​
**Standard Domain View**: Domain view that does not require any further customizations and can be declaratively defined and registered with DigitalCentral. Domain specific teams will register their Domain View by providing the structured template. The structured data will be stored in DigitalCentral database (Please see open questions below).
​
**Knowledge Base UX**: Standard knowledge base UX, built using the predefined markdown templates hosted in existing websites documentation websites like evergreen [internal link removed: evergreen.corp]. (Please see open questions below)
​
**Standard Feature Config Widget: **Standard configuration widget refers to any form based widget that can have a standard UI without previews, defined using the DSL described in Sample DSL Code: Digital Central - Feature Registry POC [Quip doc RDlDA1iYghVk]. The feature definition will be owned by PMT of DA service who is the owner of the product definition.
​
**Standard widget Registration:** An Admin only UI that helps easily register adding new feature configuration widgets given the feature specification DSL or registering domain views.
​
**Navigation and Routing: **Handles the overall navigation of the Digital central application including nav bar and also details with mounting and un-mounting the various route based micro front-end applications.
​
**Custom Feature Config Widget **: Extends the standard form-based widget with some[💬](#comment-6) customizations like previews that are specific to the feature which cannot be implemented in the standard form based feature configuration widget. This widget as a component will be a micro front-end to facilitate independent deployment of the widget and ownership.
​
**Custom Domain UX**: Extends the standard domain view and deployed as micro front-end at an application level. Where the domain view deviates from the standard structure.
​
#### 3.2.1 Guidelines to decide when to Federate UI and use micro front-ends \(We will keep it updated when we get more clarity\)
If any of the below criteria matches then the recommendation is to go for the micro front-end approach to render the components. We will update this list as and when we discover more use-cases.
* Feature configuration widget contains anything other than standard form based UI configuration, for example the Free trials feature that contains remote rendered checkout and YMS preview. In this case, the type of federation will be at a component level.
* Any feature configuration widget that contains custom validation logic that cannot be supported by standard widget validations.
* Domain View that requires customized view that are not rendered by the standard structured domain view. The type of federation in this case with be at an application level.
* [💬](#comment-7)[💬](#comment-8)Any custom page / tool that we need to add to Digital Central that needs to be natively built in Digital Central. The type of federation in this case will be at an application level.
* Any Business configuration UI or new journey other than feature configuration will be a separate micro front-end application.
​
## 4. Server side rendering Vs Client side rendering
Digital central will be client side rendered application because we don’t have requirements on external SEO optimization and the [💬](#comment-9)performance gain seen with initial load of the application in server side rendered apps is not worth the level of effort for internal websites.
​
## 5. Framework choice
The [💬](#comment-10)two decision points that we need make in order to choose the UI framework to use for Digital Central are 1) Website hosting and 2) a framework to handle UI federation. Note that most of the website hosting frameworks allow some UI federation capabilities as well. In those cases it is explicitly called out in those frameworks.
### 5.1 Website Hosting framework
#### 5.1.1 Harmony
Harmony is platform that allows amazon teams to quickly and easily setup amazon internal only websites within minutes without the teams owning any infrastructure. Developers can create apps based on templates for React, VueJS, Angular or Vanilla HTML/JS/CSS and deploy them within minutes using the Harmony CLI. Apps integrate out of the box with internal services such as Midway, BRASS/Bindles and SIM among others.
​
Harmony also allows UI federation using a feature called Harmony Actions that allows opening another Harmony app by passing some parameters and returning a response when the UX flow is completed. The federated applications can either be invoked in a separate modal or opening within a html element in the main application. In both the cases, the federated application is rendered using **iframe** within the main application.
​
[image: image.png]​
Pros:
* Good for quickly getting an internal website and hosted and deployed.
* Zero infrastructure owned by the teams to host the website, teams may only need to host back-end gateways for APIs.
* Supports component level federation using harmony actions.
* Support sending in app (within harmony) notifications and emails.
Cons:
* Does not support custom domains, all the domains hosted within harmony are in the url format format [internal link removed: console.harmony]<your-application-name>. This was one of the biggest concerns with swayam, where multiple L8+ leaders had brought up the fact domain name starts with [internal link removed: console.harmony].
* Harmony by default includes its side navigation bars which is used to kind of advertise various other harmony apps. This can be removed upon getting an approval from the harmony team.
* Does not support brazil NpmPrettyMuch packages and pipelines. Relies on using NAWS CodeCommit, CodePipeline and CodeBuild. If there an already existing brazil package that needs to be used in Harmony App, you’ll need to mirror in the package using PicaPica. These means all the dependencies of the packages that needs to be used in Harmony also need to mirrored in CodeCommit.
#### 5.1.2 Katal 
The Katal Product Suite (KPS) originally built for seller central apps, contains a set of libraries the support building and deploying react applications, metrics, logging, weblabs and design system. It also supports Midway authentication, and has out of the box templates in [internal link removed: create.hub] to create new applications.
​
[image: image.png]​
​
Pros:
* Supports internal and external customer. Though external customer is not an benefit from Digital Central perspective.
* Has Katal’s own design system which contains standard UI widgets. This is also not benefit for Digital Central as we plan to use Meridian design system.
* Supports any custom domain for the website.
* Supports setting custom caching policy for JS and CSS assets.
* Supports octane templates to build federated applications with Mons host with the same domain but different relative paths.
* Supports deployments via common pipelines and brazil NPMPrettyMuch packages out of the box.
Cons:
* Only supports React applications not a deal breaker for Digital Central.
* Infrastructure owned by tenant teams. If we plan to use this for federated components, the service teams will end up [💬](#comment-11)owning infrastructure which will mean added cost to own and maintain the infrastructure. Note that the cost of owning the infra is not very high. Its just going to owning the cloudfront, s3 and a few lambdas which should be fairly cheap.
#### 5.1.3 Vanilla NAWS
Based on the builderhub guide [internal link removed: builderhub.corp] to create React’s single page application. Supports creating internal websites based on Midway authentication and authorization access via bindles. This is a Nebula supported framework.
​
Pros:
* No dependency on other frameworks. Ideal for creating applications where the teams do not want to take un-wanted dependencies.
Cons:
* Does not support application level federation out of box like other two hosting frameworks.
* Missing out of the box support for metrics, logging and feature flags / weblabs.
* Infrastructure owned by tenant teams. If we plan to use this for federated components, the service teams will end up owning infrastructure.
#### 5.1.4 [💬](#comment-12)Comparison
|Feature|Harmony|Katal|Vanilla NAWS|
|---|---|---|---|
|Support for Custom domains|No|Yes|Yes|
|Authentication|Midway|Midway|Midway|
|Metrics|PMET and cloudwatch|PMET and cloudwatch|Not available out of the box|
|Logging|Kibana and cloudwatch logs|Cloudwatch logs via katal logger, not out of the box|Not available out of the box|
|CI / CD Support|AWS Code Pipeline. Requries mirroring brazil packages using PicaPica in AWS CodeCommit|Pipelines|Pipelines|
|Infra ownership|Front-end infra owned by Harmony|Front-end infra owned by onboarding teams. But this cost is not that high. Just S3 and cloudfront which should be cheap|Front-end infra owned by onboarding teams. But this cost is not that high. Just S3 and cloudfront which should be cheap|
|Application level federation support|Using Harmony's own Actions API but forces all federated teams to use Harmony|Available when deployed with Mons|Not available. Will require integrating with other frameworks|
|Component level federation|Using Harmony's own Actions API but forces all federated teams to use Harmony|Not available. Will require integrating with other external frameworks or Katal own Federation One or Mons|Not available. Will require integrating with other external frameworks|
|Ease of integration and productionalizing with other Component level federation frameworks|Difficult to productionalize, as we have less control over the deployments|Medium, as there are some examples and tools built by Katal team that can be forked and leveraged.|Difficult. We have more control but will require significant work to get full CI / CD for micro front-ends.|
|Solution Maturity|Since 2018, link [package Harmony-docs]|Since 2018. [package KatalWebsiteCloudFormation] (Might be even older)|Reatively new (2022, Docs relatively new [package BTDocs-BONES])|
|Supporting team size|20 dev (on call list [internal link removed: cti] supporting it, not dedicated)|Dedicated on-call support [internal link removed: cti] (15 devs)|No active eng team [wiki: Nebula / ContactUs]|
|Roadmap Vector|Shrinking \(Only 9 items, 2 planned. No major updates\) [internal link removed: console.harmony]|Active roadmap with fairly big items [internal link removed: katal]|No active roadmap|
|​|​|​|​|
|Who is the developer|Amazon (Harmony team)|Amazon (Platform from seller central team)|Amazon (Nebula team)|
|Link to the project.|project link [internal link removed: console.harmony]|project link [internal link removed: katal]|project link [internal link removed: builderhub.corp]|

Red - Major drawback either not possible or requires significant work to build
Yellow - Slight inconvenience but achievable with a little bit of work.
Green - Advantage or easy integration.
​
​
#### 5.1.5 Recommendation
The [💬](#comment-13)major concern with Harmony is the fact that it does not support custom domains and based on leadership feedback on Swayam it was sticking point that Swayam does not have it own domain name. It was fine for Swayam, because they wanted to prioritize speed to launch. Because of the domain name issue again, other teams in DA might have some concerns. Another issue with Harmony is that fact its federation support requires all the federated components be developed in harmony and cannot be exported and used in other applications. Additionally, with harmony, since the infrastructure is completely owned by the platform, we cannot configure things like cache control policy of JS assets, invalidate them.
​
Though Vanilla NAWS gives good flexibility in terms of configurability, it lacks some of the pre-built tools like metrics and logging and will require good amount of work to productionlize.
​
Therefore, the recommendation is Katal as it does not have any Major drawbacks and some of the features may be difficult to implement but there are existing examples that we can use compensate.
### 5.2 UI Federation 
#### 5.2.1 Harmony Actions
Only supported in applications that are built using Harmony frameworks. In order to use this approach, all the micro front-ends need to be implemented and deployed using Harmony Framework.
​
Pros:
* Ease of development and lowest development cost to support both application level federation and component level federation. No additional framework needs to be implemented.
* Supports strict contract based on data types and given input/output schema.
* Supports event based pub/sub communication again based on strict input/output schema.
Cons:
* One way door in terms of technology choice. All the federated teams are required to use Harmony.
* The micro front-ends are full blown applications rendered within IFrames, which means these applications will have independent navigations within the IFrames. There may need to be some guidelines added so that the navigation within the micro front-end appear seamless within the main application.
* None of the micro front-ends and the host applications can use custom domains and may need to get approval to remove the harmony nav bar.
* Individual micro front-ends will be exposed to other un-intended harmony applications. We can reduce the exposure by un-listing actions so that they are not discoverable and adding user authorization. This however, does not stop other applications can triggering the applications.
* There may be performance implications when multiple such iframe are loaded within a page of the host applications as each application will likely load its own instance of react and other common JS assets.
​
#### 5.2.2 Single SPA
One of the popular open source frameworks to implement micro front-end architecture. It works on the basis of using a manifest file using import-maps which is supported by all modern browsers (There is a polyfill called SystemJS which supports this feature in browsers which do not supports import-maps natively). Major advantage of Single SPA vs other micro front-end frame works is that it allow various micro front-ends to completely technology agnostic. Like you can have React, Vue and Angular based applications within the main application.
​
It supports application based federation based on the navigation route like /app1 where the framework will automatically mount/unmount micro front-end applications when particular routes are visited.
​
It supports component level federation using a concept called parcels though the purpose of parcels is actually created to support framework agnostic components.
​
A micro front-end from single-spa is just a js bundle that can be remotely rendered.
​
[image: image.png]​
​
Pros:
* Allows micro front-ends to be technology agnostic using React, Vue and angular. Not really beneficial for Digital Central as most of amazon is inclined to using React.
* Supports dev tools for side-loading micro front-ends where a developer can override the local instance of micro front-end with actually deployed application for quick application development.
* Supports automatic mount and unmount of applications based on current navigation state of the user.
* Quite popular [open source project ](https://github.com/single-spa/single-spa)with 12.5k stars, battle tested.
* Has CLIs to create starter templates and projects.
* Can be implement in any above hosting choices but might require some work to make it fully CI/CD with our pipelines.
[💬](#comment-14)Cons:
* Implementing in production will take some effort especially for different stages like beta, gamma and prod with different endpoints and updating the manifest file when micro front-end deployments happen. There are open source services and docker containers available to manage the manifest but we will need to do some work to integrate with pipelines.
* Cannot render the micro front-ends without the application shell. Will require a dummy shell application to render the micro front-end.
* Bit of steep learning curve with respect to framework level concepts which is true for most of the applications.
#### 5.2.3 Mons
Mons (Mon) is a UI federation framework that allow teams within amazon to host applications that are technology independent. Mons is similar to shopping portal but for non-retail website and can be used for internal website.
​
Supports only application level federation where different apps can be federated under the same domain name but with different routes.
​
Mainly build for seller central use-case but widely used for federation of internal applications including the DPMC tool within DA.
​
Pros:
* Red certified App to handle critical data. Mons does not require teams to use a specific web server technology or programming language. Any web server that supports CloudAuth or IAM for authentication and authorization can be used.
* Different Mons applications can be hosted on completely separate backend web servers by completely separate teams.
* Provides many options for authentication (Federate, AuthPortal, or your own custom Identity Provider) and authorization to various account structures, both external (merchants, vendor groups, partner accounts) and internal (Bindle locks).
* No steep learning curve for developers.
Cons:
* Only supports application level federation we will need component level federation for Digital Central use-cases.
​
#### 5.2.4 Mons + Webpack module federation 
The idea of this approach is to use Mons to use application level federation and use the Webpack module federation to achieve component level federation.
​
Webpack is one of the most popular ways to bundle javascript based applications in a set of javascript files that can be vended to the browser. Traditionally, there was no way to share / expose modules between different applications. However, with Webpack Module Federation (WMF) which is a feature of Webpack 5, allows the sharing of code and components between different applications. By using WMF, one can build applications as federated architectures, with different parts of an application loaded on-demand, on the client side. We use this concept to load federated UI components that have their own deployment and CI/CD into the main application.
​
[image: image.png]​
There are some issues with approach though, first of all the JavaScript modules that needs to be remotely vended should be statically defined within the webpack configuration during build time. This is problematic because the webpack configuration is not possible to have separate configuration for beta and prod environment. There are ways to solve this problem. One such approach can be as mentioned [here](https://github.com/module-federation/module-federation-examples/issues/102#issuecomment-695162211). However, Katal team have already built a similar feature which can directly integrated within our internal pipelines for CI/CD for their Federation One [Quip doc PpkHAkaPD04C: Federation One F1] project. At a high level it works similar to single-spa of maintaining a manifest file that contains location of the remotely vended federated components, this manifest is updated based by a Lambda that listens to pipeline deployment notifications. The idea would be[💬](#comment-15) fork those packages and create pipelines that will serve our needs. It will be around 3-4 weeks of LOE to onboard with Federation One and Fork those packages.
​
[image: Federation-Federated-Concrete-MYE.png]​
Pros:
* Provides all the benefits of Mons and in addition supports component level federation.
* Already integrated with pipelines and our internal CI/CD tools.
* Existing process to create/update and federated components.
* No Framework terminologies.
[💬](#comment-16)Cons:
* We will take a dependency on Federation One team. This is not a problem as we can [💬](#comment-17)fork the packages and pipelines so that we independently iterate.
* We will need to own infrastructure to support deployment of various micro front-ends. This should be fine as there isn’t [💬](#comment-18)much cost to own it.
* Webpack module federation might not be possible with harmony as the hosting platform. Harmony hosted apps are required to be fully functional apps any other component level micro-frontend may be rejected by Harmony team in production. Additionally, setting up stage (dev, gamma and prod) specific variants of micro-frontend will be very difficult or next to impossible as the platform does not provide control over deployments.
#### 5.2.5 [💬](#comment-19)DAIS
DAIS [Quip doc Vt7oAkaHoDll: DAIS Overview] is framework that is being to proposed accelerate the development of micro front-ends. This is not specifically built for Digital Central but can be used.
​
Pros:
* Supports a package hosting Service to keep track for different versions of a given package.
* Supports Runtime discovery of components that fulfill specific contract identified by a given key.
Cons:
* Steep learning curve for developers in terms of some of the terminologies of the framework.
* [💬](#comment-20)[💬](#comment-21)High cost to build and maintain the proposed solution. The framework is not yet built, we have POC code. We need to build the package hosting solution, productionalize the current POC. There is also maintenance cost associated the service and the framework.
* Need to build a solution for authentication though this should not be significant amount of work.
* We might not have the framework ready to meet [💬](#comment-22)Digital Central timelines.
#### 5.2.6 Comparison
|Criteria|Harmony Actions|Single Spa|Mons + Webpack module Federation / Federation One|DAIS|Wieght of the Criteria|
|---|---|---|---|---|---|
|Developer learning curve|Low|High|Low|High - Because of idealogy of contributions and contribution points. Different ideology than what developers are used to.|4 out of 5|
|Side loading|No specific tools present that help with developer experience.|Supports side loading based on plugins|Supports overriding dev instance using cookie monster. Side loading can be supporting using chrome extension - https://einaregilsson.com/redirector/|Supports side loading as first level construct|3 out of 5|
|Cost to build / integrate with existing CI / CD|None|High to integrate with exsisting CI/CD infra|Medium as we need to fork some code and service|High - As we are building the framework from scratch.|4 out of 5|
|Cost to own the framework|None|None|Low - Katal team will own but since are forking might involve some overhead|High|2 out of 5|
|Support of multiple UI frameworks like React, Vue and Angular within the same application|Yes|Yes|No|No|0 (not required) out of 5|
|Infrastructure ownership cost for federated teams a.k.a other DA service owners|None|Owned by federation teams|Owned by federation teams|None - Package hosting owned by DAIS|1 out of 5|
|Locked with framework, cannot use in other places. (One way door)|Yes|No|No|No|5 out of 5|
|Typescript support for Federated / Remote Components|No|No|Need some work to build. Katal team has some ideas but not fully built|No|3 out of 5|
|Run time discovery of federated components|No|No|No|Yes|0 (is not required) out of 5|
|Solution Maturity|Since 2018, link [package Harmony-docs]|​|​|​|3 out of 5|
|Supporting team size|20 dev (on call list [internal link removed: cti] supporting it, not dedicated)|45 open [source devs](https://github.com/single-spa/single-spa), with 3 core members (12.6k stars)|​|​|3 out of 5|
|Roadmap Vector|Shrinking \(Only 9 items, 2 planned. No major updates\) [internal link removed: console.harmony]|​|​|​|3 out of 5|
|​|​|​|​|​|​|
|Who is the developer|Amazon (Harmony team)|Open source project ()|​|​|​|
|Link to the project.|project link [internal link removed: console.harmony]|[project link](https://single-spa.js.org/docs/getting-started-overview)|​|​|​|

Red - Major drawback either not possible or requires significant work to build
Yellow - Slight inconvenience but achievable with a little bit of work.
Green - Advantage or easy integration.
#### 5.2.7 [💬](#comment-23)Recommendation
Harmony seems like the best choice [💬](#comment-24)but it requires technology lock, is against the recommended hosting choice and requires all teams to build federated components within Harmony. Once built, the federated UI is hard to port and re-use else where. Additionally, it has problems with not supporting custom domains which was called out earlier.
​
Single Spa has steep learning curve but generally optimized for multiple UI frameworks like React, Vue and Angular. This is not important for Digital central within Amazon only React is popular and used.
​
DAIS is very well thought out framework with its own ideology of runtime discovery of components that implement a specific contract. However, there is cost to build and own the framework and the framework will not be ready for Digital Central timelines.
​
[💬](#comment-25)Mons for application level federation and Webpack module federation by using Federation One offers required features with medium level of effort and cost. Therefore, is the recommended choice for the UI federation framework. This fits nicely with Katal as the recommendation in 5.1.
​
## 6. Communication between federated applications
Communication between federated applications or micro front-ends should be reduced as much as possible as this will avoid tight coupling between the applications so that they can function and evolve independently.
​
We will however need to pass some context in case of both federated application and as well federated components. The level of information passed is different based on type of federation.
​
### 6.1 Communication in the case of federated applications
In the case of federated applications, we will only need to pass basic context like selected business account etc, this information can be passed using query parameters or URL path parameters.
​
### 6.2 Communication in the case of federation components
In the case of federated components, the level of information that needs to passed down depends on the kind of flow and will be specific to the [💬](#comment-26)parent component that is rendering the child component. Below are some of the approaches to handle communication between federated components. Note that even though the components are federated, only their source is remotely fetched and not bundled within the host application. The components are rendered by the host application. Therefore, we will not need any extra communication pattern for federated components use-case and traditional react communication between parent and child components will suffice. We can use redux and mobx to update the global store if the changes in the federated child component needs to update the global state of the application or needs other components to update. Or just use standard pub/sub pattern to send events to/from child components.
​
​
## 7. Open Questions:
* Is Digital central the authoritative system to store feature configuration?
* Can the standard domain view and [💬](#comment-27)Knowledge base be just a wiki page?
* Can the standard feature registration UI ?
* How many of the feature configuration will require previews etc?
* Do we need business process setup UX and will Digital central team own it?
​
​


## Comments

### Comment Thread 1 {#comment-1}

> entire application

Shrikant Nigam: Digital Central is a good example of this pattern, there could be another if required but unlikely.

Satish Erappa: My thinking here was that any new tools that needs to added to Digital Central either in domain view can be federated this way.

### Comment Thread 2 {#comment-2}

> component level

Shrikant Nigam: could you help define the granularity of the component here? I would suggest also adding another option for federation at journey level which is to enable different journeys for a digital product. example of journeys are business setup, feature configuration, marketing, royalties etc.

Satish Erappa: We can discuss more but even journeys can be considered as component as well. But I see you point, I can add the details so that it is more clear.

### Comment Thread 3 {#comment-3}

> external link

Shrikant Nigam: how is this different than iframe approach in first federation option?

Satish Erappa: In this case it technically not a federation, we just have punch out experience from Digital Central by navigating to another website.

### Comment Thread 4 {#comment-4}

> domain specific configuration

Kim Stewart: Not sure I follow here. If we are calling business setup as the setup that is done once per GL or once per GL/MP combination, or some other granularity that isn't once per product, then don't we have multiple domains within business setup as well (e.g. finance, tax, payments, accounting, etc.)

Satish Erappa: You are right that even business setup UX flows will involve multiple domains finance, tax, payments. I was under the impress that these teams will not have tech resources to build the UX there was put the ownership in DigitalCentral. Please let me know if that makes sense. I will rephrase this sentence accordingly.

Kim Stewart: Some of these teams do have tech teams (for example payments). Our solution should enable those tech teams to own business confirmation. It is critical that DC doesn't become either a blocker for those teams or take on ownership of the business logic for complicated domain expertise.

Satish Erappa: Makes sense. I will update accordingly.

### Comment Thread 5 {#comment-5}

> This state store will manage a global UI state of various UI components of the Digital Central application.

Shrikant Nigam: looks like incomplete sentence.

Satish Erappa: Fixed it.

### Comment Thread 6 {#comment-6}

> customizations like previews

Shrikant Nigam: is previews the only usecase for customization or there are others as well? for instance, custom validations etc.

Satish Erappa: I have added more details on when to go federated UI in the next sections. I wanted to just briefly describe here.

### Comment Thread 7 {#comment-7}

> Any custom page / tool that we need to add to Digital Central that needs to be natively built in Digital Central. The type of federation in this case will be at an application level.

Shrikant Nigam: 4 and 5 here are examples of different journeys either required or supporting a product launch. Digital Central would own feature configuration journey for all digital products, business support teams would own business setup journey, marketing team in DA would own marketing journey and so on.

Satish Erappa: Agreed. I think each journey other than feature configuration should be a separate micro front-end at an application level.

### Comment Thread 8 {#comment-8}

> Any custom page / tool that we need to add to Digital Central that needs to be natively built in Digital Central. The type of federation in this case will be at an application level.

Shrikant Nigam: 4 and 5 here are examples of different journeys either required or supporting a product launch. Digital Central would own feature configuration journey for all digital products, business support teams would own business setup journey, marketing team in DA would own marketing journey and so on.

Satish Erappa: Agreed. I think each journey other than feature configuration should be a separate micro front-end at an application level.

### Comment Thread 9 {#comment-9}

> performance gain

Kim Stewart: We should build with both an application load and page load SLA in mind. Putting a rough target. App first load should be < 3 seconds.

Satish Erappa: The performance gain for Server side rendered will matter when end users have mobile slower device which results in taking longer for javascript process to run in the browser. 

First load SLA of 3 secs should be do-able with client side rendered app.

### Comment Thread 10 {#comment-10}

> two decision points

Kim Stewart: For each of the options can you include the following info:

1. Developer (Amazon or other)

2. Link to main project page for the solution (somewhere a reader should start with to learn more about the solution)

Satish Erappa: Will do.

### Comment Thread 11 {#comment-11}

> owning infrastructure which will mean added cost to own and maintain the infrastructure. Note that the cost of owning the infra is not very high. Its just going to owning the cloudfront, s3 and a few lambdas which should be fairly cheap.

Kim Stewart: Why is this a con?

Satish Erappa: Because of associated cost in owning and maintaining the infra though its is not very much. I can add more details.

### Comment Thread 12 {#comment-12}

> Comparison

Kim Stewart: Can we add DAIS to the comparison?

A few more items to add to the comparison.

Solution maturity items - E.g. how long has solution existed, how many existing users (or teams using), how good is the documentation, what is the size of the team supporting, what is their roadmap vector (growing, steady state, shrinking)

Can you add the solution maturity items to the UI Federation comparison chart too?

Satish Erappa: I hadn't added DAIS because DAIS is technically is not a website hosting.

### Comment Thread 13 {#comment-13}

> major concern with Harmony

Kim Stewart: We should re-validate this. I would be hesitant to say we discarded Harmony solely because of the limitation of naming our top-level domain and want to see stronger reasons from a tech perspective in this doc that it doesn't meet other requirements.
👍 1

### Comment Thread 14 {#comment-14}

> Cons:

Shrikant Nigam: is Single SPA already available internally? if not, there would be cost to importing and then managing it (like version upgrades, security fixes etc) which can be a potential con.

Satish Erappa: Yes, it is available internally all open source npm packages are available internally.

### Comment Thread 15 {#comment-15}

> fork those packages

Shrikant Nigam: have you already talked to Katal team about supporting our requirements natively rather than forking ?

Satish Erappa: Yes, I talked to Katal. They recommeded forking. But we can reach out again.

### Comment Thread 16 {#comment-16}

> Cons:

Kim Stewart: Is this option possible with Harmony? If not, call out as another con (even if Harmony isn't the recommendation) as it's a restriction
👍 1

### Comment Thread 17 {#comment-17}

> fork the packages and pipelines

Shrikant Nigam: how do we maintain the forked packages? like bug fixes, security patches and new features.

Satish Erappa: Hmm.. Good point. We start that conversation with Katal team one we start the engagement SIM with them. We can probably influence them to support with out forking their package.

### Comment Thread 18 {#comment-18}

> much cost to own it.

Shrikant Nigam: could you quantify the cost of owning the infrastructure? you can describe what will the infra look like (s3 bucket, pipelines, lambdas etc) and what will be involvement from Digital Central and DA service owners to manage and use the infra.

### Comment Thread 19 {#comment-19}

> DAIS

Kim Stewart: DAIS description could use a bit more detail in the summary / overview.

### Comment Thread 20 {#comment-20}

> High cost to build and maintain the proposed solution. The framework is not yet built, we have POC code. We need to build the package hosting solution, productionalize the current POC. There is also maintenance cost associated the service and the framework.

Shrikant Nigam: please add more details about the cost.
👍 1

Tim Barber: This is not a con for DC because the development and maintenance burden is not on DC, but on the DAIS framework team (currently me, but will be expanded soon)

However It is fair to say that the con here is that its not fully developed yet. It does not yet have the same level of trust that more mature solutions have.
👍 1

### Comment Thread 21 {#comment-21}

> High cost to build and maintain the proposed solution. The framework is not yet built, we have POC code. We need to build the package hosting solution, productionalize the current POC. There is also maintenance cost associated the service and the framework.

Shrikant Nigam: please add more details about the cost.
👍 1

Tim Barber: This is not a con for DC because the development and maintenance burden is not on DC, but on the DAIS framework team (currently me, but will be expanded soon)

However It is fair to say that the con here is that its not fully developed yet. It does not yet have the same level of trust that more mature solutions have.
👍 1

### Comment Thread 22 {#comment-22}

> Digital Central timelines.

Tim Barber: Are these timelines documented somewhere?

Satish Erappa: I think the current timelines are to deliver the digital central application by end of Q1 so that other teams can consume in Q2.

### Comment Thread 23 {#comment-23}

> Recommendation

Shrikant Nigam: could you add a high level diagram which shows how different federation types can be supported using Katal and Mons? it will bring more clarity and help drive consensus for tech choices next section.

additionally you should also add sequence diagrams for most common use-cases like 1) DA service owner registering a new journey 2) DA service owner adding custom component 3) Digital Central team adding new feature configuration etc. these should match roughly with your requirements.

Satish Erappa: Sounds good will update it.

### Comment Thread 24 {#comment-24}

> but

Kim Stewart: Also worth noting, it conflicts with the recommended hosting choice of Katal.

Satish Erappa: That is correct

### Comment Thread 25 {#comment-25}

> Mons for application level federation and Webpack module federation by using Federation One offers required features with medium level of effort and cost. Therefore, is the recommended choice for the UI federation framework. This fits nicely with Katal as the recommendation in 5.1.

George Lucchese: Can also mention that this is not a 1-way door if we incrementally go with Mons for application level federation, then do component federation as well
👍 1

### Comment Thread 26 {#comment-26}

> parent component that is rendering the child component

Shrikant Nigam: could you take an example to demonstrate the parent child relationship between components? for rendering preview of landing/checkout page, it seemed more like siblings than parent-child relationship. it may not be consequential but want to understand this in more detail.

Satish Erappa: Will update it.

### Comment Thread 27 {#comment-27}

> Knowledge base be just a wiki page

George Lucchese: Main downside here is we cannot have native search (though potentially some hook into [internal link removed: is] to get wiki search)


### Other Comments

> Thread 1

Tim Barber: This is a yes. Dais is framework agnostic.

Satish Erappa: My previous explanation was missing the detail about using different frameworks within in a single host application.

Tim Barber: I dont understand. This is possible with just about any framework (although difficult in many cases) All these solutions should be able to do it significantly easier than normal applications.

---

> Thread 2

Tim Barber: This is also a yes. As long as the package you want strong typing for actually exports its types, they can be imported into your package.

Satish Erappa: We can discuss more. I'm curious how types can be imported in other package with hard dependancy

Perhaps can be applied to other approaches as well.

Tim Barber: Yes. All these solutions can import typings at build time from packages without including the runtime bloat that comes with it. see type only imports https://www.typescriptlang.org/docs/handbook/release-notes/typescript-3-8.html#type-only-imports-and-export

Now, this does not mean that those types will perfectly match what is resolved at runtime, but it should be good enough for typing contracts between components that shouldn't make breaking changes without changing versions anyway.

---

> Thread 3

Shrikant Nigam: independent development and deployment
👍 1

---

> Thread 4

Shrikant Nigam: did you mean to say DA service owners instead of business teams? business teams would be our clients like Ring, Prime etc

Satish Erappa: Updated. Thanks!

---

> Thread 5

Shrikant Nigam: rephrase to align with language elsewhere, I should allow other teams to contribute to the ...

what is the usecase for this , do you have an example?

we discussed that product manager would own the feature if there are no customizations, would this apply only to custom features then?

Satish Erappa: Yes, this applies to custom feature. If you take example of the Free trial feature, it has YMS previews and Checkout preview. Now YMS will own the preview and checkout team will own its preview. Just an example there may be other instance where this may be required as well.

---

> Thread 6

Shrikant Nigam: features are one part of DC, the other being business setup. you can add another row for it or add it here itself. As a DA service owner/business support team, I should be able to add UI for feature configuration/business setup ...
👍 1

---

> Thread 7

Shrikant Nigam: are there any requirements for DA PM

---

> Thread 8

Shrikant Nigam: this should have an arrow from standard feature config too right?

---

> Thread 9

Shrikant Nigam: please define what n represents here

Satish Erappa: I will remove it. I meant to 1 to n. But looks like it is causing confusion.

---

> Thread 10

Shrikant Nigam: lets get more details about this overhead, preferably talk to Katal and Mons team to understand if they can support our requirements natively than us having to fork their packages and pipelines.

Satish Erappa: Already talked to them. But we can start with a SIM with them if/when we decide to go with this option

---

> Thread 11

Kim Stewart: Can you call out who "everyone" is here and the specific impacts to requirements? I assume this is something like, we can't host either applications or components unless they are also in Harmony but please confirm.

---

> Thread 12

Kim Stewart: This description sounds red in that it describes a lack of tools, which you'd want for a good dev. experience, but is marked as green. Can you help reconcile?

---

> Thread 13

Kim Stewart: Everything mentioned on this line is about side-loading. Should this just be a side-loading row?

Satish Erappa: Updated

---

> Thread 14

Kim Stewart: Is this solely IMR?

Satish Erappa: IMR + any maintenance cost SAS risk and shepherd risk. Both these should be fairly minimal.

---

> Thread 15

Kim Stewart: This needs a bit of a definition

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | RDlDA1iYghVk |
| Quip doc | PpkHAkaPD04C |
| Quip doc | Vt7oAkaHoDll |
| Package | Harmony-docs |
| Package | KatalWebsiteCloudFormation |
| Package | BTDocs-BONES |
| Wiki page | Nebula/ContactUs |
