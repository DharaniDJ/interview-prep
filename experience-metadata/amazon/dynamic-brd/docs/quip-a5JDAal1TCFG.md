# DAIS -Roadmap

| Field | Value |
|---|---|
| Type | Quip document |
| ID | a5JDAal1TCFG |
| Project | Federated KB / Dynamic BRD (linked) |
| Words | 6779 |
| Depth | 2 |
| Found from | linked from 00UGAPIaaEmw |

## Outline

- Requirements Key
- September 2023
  - ✅Federated UX POC \(COMPLETE\)
- October 2023
  - ✅Federated UX Framework \(COMPLETE\)
  - ✅Frontend Authentication \(COMPLETE\)
- November 2023
  - ✅Federated Navigation \(COMPLETE\)
  - ✅ Backplane API \(COMPLETE\)
- December 2023
  - 🔵 Federated User Settings \(In Progress\)
  - 🔵 Federated Feature Flags \(In Progress\)
  - 🔵Home Page \(In Progress\)
  - ✅Legacy App Integration \(In Progress\)
  - ❌Breakout Experiences \(Cut\)
  - 🔵Logging and Metrics \(In Progress\)
- January 2024
  - ✅Authorization \(In Progress\)
  - 🔵Federated Help \(In Progress\)
  - 🔵Federated User Feedback \(In Progress\)
  - 🔵Federated Search \(In Progress\)
  - 🔵Federated Notifications \(In Progress\)
- February 2024
  - 🔳 Federated Documentation \(Planned, Not Started\)
  - 🔳 Developer Documentation \(Planned, Not Started\)
- March 2024
  - 🔳 Personalization \(Planned, Not Started\)
  - 🔳 UX Scenario Testing \(Planned, Not Started\)
- Backlog
  - 🔳 Action Required Dashboard \(Planned, Not Started\)
  - 🔳 BuilderHub Templates \(Concept\)

## Content

This roadmap is a live document based on the current understanding of required features for the applications built on DAIS. If a feature is not spelled out here, it is not planned. Please reach out to the [Quip doc ZXf9EA7sToz]Timothy Barber [Quip doc ZXf9EA7sToz] if you require support for features not in this list.
# Notable Delivery Dates
**11/20/23** — Teams can start building on top of and contributing to the Digital Central and Commerce Console applications
​
**01/01/24** — Federated Settings/Flags, Home page support, legacy app integration, logging, metrics, and dialog/modal/breakout capabilities
**02/01/24** — All Digital Central MLP Requirements Met (Except for Developer Documentation, temporary documentation will be issued along with each feature release.)
**03/01/24** — Developer Documentation and DAIS Console release. (DAIS Console will house permanent documentation, component catalog, and operational tools). This includes support for in-app user facing documentation.
# Summary
|Deliverable|Status|**ETA**|Digital Central Requirment|DC Stack Rank|Notes|
|---|---|---|---|---|---|
|Federated UX POC|✅Complete|Sep 1, 2023|​|​|​|
|Federated UX Framework|✅Complete|Nov 1, 2023|Component library and federated UX framework|3|​|
|Frontend Authentication|✅Complete|Nov 1, 2023|Authentication and Authorization|1|​|
|Federated Navigation|✅Complete|Dec 1, 2023|Navigation|4|​|
|Backplane API|✅Complete|Jan 1, 2023|Authentication and Authorization|1|​|
|Authorization|✅Complete|Feb 1, 2024|User Accounts based on line of business ✅Completed|2|​|
|​|​|​|User Accounts based on roles ✅Completed|12|Below DC MLP Cut|
|Home Page|✅ MLP Complete|Jan 1, 2024|Basic User home page ✅Complete|5|​|
|​|​|​|Federated modules for home page ✅Complete|13|Below DC MLP Cut|
|​|​|​|Non-logged in home page|16|Below DC MLP Cut|
|​|​|​|"What's new"|18|Below DC MLP Cut|
|​|​|​|Bookmarking feature|19|Below DC MLP Cut|
|Federated Help|❎Alternate Available|Mar 1, 2024|Help menu|6|Teams may implement contextual help using the meridian Sheet. component.|
|Logging and Metrics|❎Alternate Available|Mar 1, 2024|Logging and Metrics|7|Teams will use their own logging and metrics backends for the time being.|
|Federated User Feedback|❎Alternate Available|Mar 1, 2024|User Feedback|8|Teams can easily implement their own feedback area as appropriete for their sections of the site. A common implmentation of feedback is not nessecary at this time.|
|Federated Search|❌Cut|Mar 1, 2024|Search framework|9|While a design for federated search has been completed: Search in Digital Central [Quip doc uaBgAe27EiQo], The use cases for this feature are unclear at this time. This design can be revisited in the future when clear use cases exist.|
|Federated Notifications|❌Cut|Backlog|Notifications|11|Similar to search, federated notifications would follow a similar design pattern, but use cases for such implementation are unclear.|
|Legacy App Integration|✅Complete|Mar 1, 2024|​|​|​|
|Breakout Experiences|❎Alternate Available|Cut|​|​|Meridian Sheets and modals work fine as is. No need at this time to offer a replacement|
|Operational Readiness|​|​|​|​|​|
|App Security Review|​|​|​|​|​|
|Federated Documentation|📝Concept|Backlog|​|​|​|
|Federated User Settings|📝Concept|Backlog|​|​|​|
|Federated Feature Flags|📝Concept|Backlog|​|​|​|
|Developer Documentation|📝Concept|Backlog|Developer Documentation|10|​|
|Personalization|📝Concept|Backlog|Personalizationed experience|22|Below DC MLP Cut|
|​|​|​|Optimized views based on personas|15|Below DC MLP Cut|
|UX Scenario Testing|📝Concept|Backlog|​|​|​|
|Action Required Dashboard|📝Concept|Backlog|"Action required"|14|Below DC MLP Cut|
|Application Discoverability|📝Concept|Backlog|Portal discoverable on Internal Search|17|Below DC MLP Cut|
|Change Logs Menu|📝Concept|Backlog|Change Logs Menu|20|Below DC MLP Cut|
|Account Activity|📝Concept|Backlog|Account Activity feature|21|Below DC MLP Cut|
|Theming|📝Concept|Backlog|​|​|​|
|Form Builder|📝Concept|Backlog|​|​|​|
|Localization|📝Concept|Backlog|​|​|​|
|BuilderHub Templates|📝Concept|Backlog|​|​|​|

# Plan Details
**Everything Below this point has valid descriptions, but status and dates may be not be accurate  
**
## Requirements Key
* **Digital Central** — Requirement comes from Digital Central Portal’s Functional Capabilities V2 [Quip doc Guq1AZilNeP1]
* **Commerce Console** — Requirement comes the Commerce Console project
* **General Features **— Requirement comes from DAIS team. These are features we believe are important for the longevity of the project and applications built on it.
## September 2023
### ✅Federated UX POC \(COMPLETE\)
Initial implementation and POC of DAIS pieces (Temporary name was “Loose”): [pipeline Loose]
## October 2023
### ✅Federated UX Framework \(COMPLETE\)
#### Requirements
> **Digital Central
> 
> 
> Stack Rank: 3
> 
> 
> Component library and federated UX framework: **
> DA teams are able to create new features, pages, widgets, or modules independently by leveraging common and reusable components libraries, templates, and federated UX frameworks.​
> **General Features
> ,
> Commerce Console
> 
> 
> Federated UX framework: **
> DA teams need a system to seamlessly integrate independently developed visual and logical frontend components with loose or no coupling.#### Solution
Two applications have been onboarded. See the following documents to begin contributing:
* Getting Started with Digital Central [Quip doc 96icAMzJ8bBw]
* Getting Started with Commerce Console [Quip doc sjyWACYJin7r]
​
**Federated UX Framework**
As of 11/6/2023, Teams can use the DAIS to:
* Write component packages and contribute them to applications
* Define extension points where other teams can contribute components
* Sideload development components against production applications
* Publish DAIS packages using common CDK constructs
* Request a new managed application from the DAIS team
​
**Component Library**
* _Library Components/Controls_  
These are _code_ packages that are integrated and shipped with you modules code. We strongly recommend teams use React and Meridian [internal link removed: meridian] components to compose their UX.   
  
DAIS team will take requests for new controls, but will delegate those requests to the Meridian team before building custom controls.  
  
In some cases, DAIS team will provide a _federated wrapper_ around a Meridian component to make it easy to use by DAIS package engineers.  
  
As of 11/6/2023, DAIS Team provides the following libraries intended for use by package owners.
 * DAIS-PackageDefinitions [package DAIS-PackageDefinitions] — Provides the contract for the dais.json manifest file.
 * DAIS-Packager [package DAIS-Packager] — Webpack plugin that constructs a packages manifest and properly defines webpack entry points.
 * DAIS-React [package DAIS-React] — React hooks for DAIS features and a base components for simple implementation
 * DAIS-Build [package DAIS-Build] — Build tools implementing best practice build patterns
 * DAIS-BuildWebpack [package DAIS-BuildWebpack] — Build tools implementing best practice build patterns for webpack
 * DAIS-BuildReact [package DAIS-BuildReact] — Build tools implementing best practice build patterns for react
* _DAIS Components_  
These are _runtime_ packages that are not shipped with your modules code. Instead, they are resolved at runtime using the DAIS component and contribution systems. Most teams will use these components without realizing it.  
  
Currently, the following components are provided by the DAIS team.
 * DAIS-Meridian [package DAIS-Meridian] — provides _federated wrappers_ around meridian components like the AppLayout and SideMenu
 * DAIS-ComponentResolver [package DAIS-ComponentResolver] — Implements component resolution using the provider pattern
 * DAIS-ContributionResolver [package DAIS-ContributionResolver] — Implements contribution resolution using the provider pattern
 * DAIS-Sideloader [package DAIS-Sideloader] — Sideloading implemntation, includes sideloading CLI and sideloaded component/contribution providers for the above resolver implementations, and sideloaded decorator implementations for the component/contribution decorators below
 * DAIS-BrowserCLI [package DAIS-BrowserCLI] — Extendable in browser console cli. Mounted at window.dais.dev in all dais applications.
 * DAIS-PHSProvider [package DAIS-PHSProvider] — Component/contribution provider implementations that provide data from the DAIS Package Hosting Service
 * DAIS-ComponentDecorator [package DAIS-ComponentDecorator] — Provides an extendable mechanism to decorate the component host elements upon rendering
 * DAIS-ComponentRenderer [package DAIS-ComponentRenderer] — Common loading and error experience implementations using Meridian Loader and Error components.
 * DAIS-ContributionDecorator [package DAIS-ContributionDecorator] — Provides an extendable mechanism to decorate the contributed content upon rendering
### **✅Frontend Authentication \(COMPLETE\)**
#### Requirements
> **Digital Central
> 
> 
> Stack Rank: 1
> 
> 
> Authentication: **
> Handles centralized authentication via Midway, since that's what widely used across Amazon internal tools.
> 
> 
> 
> 
> 
> Note: Midway is also what's used for Harmony, Mons/Katal, which is leveraged by existing DA tools. By using Midway, Digital Central will be able to support better integrations with existing DA tools.​
> **Commerce Console**
> **
> 
> Authentication:**
> Users for the Commerce Console must be authenticated through a well defined standard mechanism.#### Solution
DAIS Applications are onboarded to Midway Authentication. Access is controlled by a bindle. As of 11/14/2023, the following applications have authorization Bindles setup:
* **Digital Central **— [bindles page]
* **Commerce Console** — [bindles page]
NOTE: This effort does not include _authorization_ to any particular service, just _authentication_ to the applications themselves. See 🔵Authorization \(In Progress\) [Quip doc a5JDAal1TCFG]
## November 2023
### **✅**Federated Navigation \(COMPLETE\)
#### Requirements
> **Digital Central
> 
> 
> Stack Rank: 4
> 
> 
> Navigation: **
> Top level navigation, as defined by UX mocks, is implemented which includes appropriate left menu bars, header, and footer. These are visible on all screens. Context in nav bars are available by child modules so that programmatic redirects can be implemented across modules \(e.g., a business setup screen redirects users to accounting setup\).
> 
> 
> 
> 
> 
> Multi-tier navigation is supported. E.g., user first navigates to a page from left menu bar. On that page, user can then navigate through various sequential modules. \(See UX mocks for more\).​
> **General Features
> ,
> Commerce Console
> 
> 
> Routing: **
> Components should be able to manipulate and interpret the pages URL in a hierarchical manner reflective of the component hierarchy visible in the application. \(aka Component Routing, Deep Linking\)​
> **General Features
> ,
> Commerce Console
> 
> 
> Standard Layouts: **
> DAIS Applications should be able to trivialy implement standardized navigation layouts compatible with Meridian patterns and practices such as the AppLayout and SideMenu.​
> **General Features
> 
> 
> Custom Layouts: **
> DAIS Applications should be able to specify a custom component to be loaded instead of a standardized layout#### Key Assumptions
* Finalized UX Mocks for Digital Central are not prepared as of 11/16/2023. For now, it is assumed that a standardized version of the Meridian App Layout  [internal link removed: meridian]will suffice for most needs. Additional requirements from the UX mocks will be added to this roadmap as needed.
#### Solution
**Caveat:** “As defined by UX Mocks” in the Digital Central requirements is difficult to interpret before the mocks have been created. DAIS team will evaluate and plan any additional changes once these mocks are available. Otherwise the following will be considered in completing these requirements.
​
**Standard Layouts** — DAIS will provide federated wrappers around the Meridian AppLayout and SideMenu components.
​
**Custom Layouts** — Upon request, DAIS team will mount a custom component for the applications layout instead of the standard AppLayout. DAIS team will not own custom layouts unless they are required by multiple applications (making them into standard layouts). Teams can always contribute components with custom layouts anywhere else in the application.  
  
A “layout” is just a fancy way to say “component” with the generalized purpose of application layout.  
  
**Routing** — Due to the federated nature of DAIS applications, a custom single page routing scheme is required to enable site navigation and deep linking to specific experiences.
​
To this end, DAIS will provide the following:
* A top level route management component that
 * Monitors for changes in the URL and emits events down the component hierarchy
 * Listens for navigation change events and updates the URL accordingly
* Mechanisms for components to subscribe to and emit changes to their own route segments
* Machanisms for preventing naviagtion when user entered data might be lost due to the navigation (ie not submitted form)
### ✅ Backplane API \(COMPLETE\)
#### Requirements
> **Commerce Console**
> **
> 
> Exposing Existing Services: **
> There are dozens of services that will need to expose data and methods to the experiences that make up commerce console. Engineers need a simple, unified system to identify the user and expose a web endpoint without significant modification to the service code.​
> **General Features**
> **
> 
> Backplane API: **
> Service owners should not have separately configure CORS and other settings for each DAIS application. Instead, a single web service gateway will enable the DAIS team to manage these settings and proxy web calls to the services with the calling users context.​
> **General Features
> 
> 
> Backplane API Onboarding: **
> Service should be able to onboard to a unified API layer that any DA frontend or customer can call to interact with the service.#### Solution
* More details about the CORS support in backplane API in DAIS backplane API CORS support [Quip doc XIitAEtOUo8z]
* More details about the noboarding configuration in DAIS backplane API service integration [Quip doc GSXeAvvWbUG0]
## December 2023
### 🔵 Federated User Settings \(In Progress\)
#### Requirements
> **General Features
> 
> 
> User Settings: **
> Components should be able to get and set per user settings in a federated manner.​
User settings is a precursor to having a customizable homepage.
​
**User Settings Storage + “Service”  
**
* Each DAIS application will deploy with its own instance of a user settings storage mechanism. Each settings object is a mapping between a key and a JSON value
**User Settings Component**
* A core component will provide interaction with user settings. This component will expose get, set, and remove methods. It will also emit a global event when user setting values are set or removed.
**User Settings CLI**
* A CLI Contribution that allows engineers to manipulate user settings in the browser console. This will be useful for development and automated testing.
### 🔵 Federated Feature Flags \(In Progress\)
#### Requirements
> **General Features
> 
> 
> Feature Flags: **
> Components should be able to use system wide constants to enable/disable features per user, application, and system.​
This is a generic way for package owners to toggle features per user, per application, and system wide.
* Feature flags are a key mapping to 3 values: true, false, and undefined.
* Feature flag stores hold feature flags for a given scope. These scopes have an order of priority. If a store has an undefined value for a given key, the value will come from the next store.
 * Session - Highest priority. Overrides any other values. Set via CLI and is gone upon reload.
 * Local - Set via CLI. Maintains value across browser sessions.
 * User - Stored in the User Settings using the format `dais.flags.\[flag key\]`.
 * Application - Applies to all users of the application.
 * System - Applies to all applications hosted with DAIS.
**Feature Flags Component**
* A core component will provide interaction with feature flags. It will expose a single method that gets a boolean value given a feature flag key. This value will be the first defined value given the prioritized scopes listed above.
* Application and System feature flags will come from contributions to one or more contribution key(s)
**Feature Flags CLI**
* A CLI Contribution that allows engineers to manipulate feature flags in the browser console. This will be useful for development and automated testing. This will set the flags in the ‘session’ and ‘local’ stores.
### 🔵Home Page \(In Progress\)
#### Requirements
> **Digital Central
> 
> 
> Stack Rank: 5
> 
> 
> Basic User home page: **
> Implement a user homepage or landing page for the overall Digital Central application, with content to be defined by UX mocks​
> **Digital Central
> 
> 
> Stack Rank: 13 \(Below MLP Cut Line\)
> 
> 
> Federated modules for home page: **
> Ability for any module to register some portion of their module to be displayed on the portal's homepage as a widget or card. Frameworks has cards.​
> **Digital Central
> 
> 
> Stack Rank: 16 \(Below MLP Cut Line\)
> 
> 
> Non-logged in home page: **
> Implement a non-logged to User Account landing page, with content to be defined by UX​
> **Digital Central
> 
> 
> Stack Rank: 18 \(Below MLP Cut Line\)
> 
> 
> "What's new": **
> Digital Central builders can register new updates and they appear in "What's new" module on the homepage and/or as notifications​
> **Digital Central
> 
> 
> Stack Rank: 19 \(Below MLP Cut Line\)
> 
> 
> Bookmarking feature:**
> Ability for user to favorite some portion of the digital central app and have it be displayed by default on their home page​
> **General Features**
> **,
> Commerce Console
> 
> 
> Homepage Support in Standard Application Layout:**
> The standard application layout component should support having contributing a custom homepage component​
> **General Features
> ,
> Commerce Console
> 
> 
> Standardized “Dashboard” Layout:**
> Often, components will need to display an area of the application that is populated by components from other teams in a grid like layout.#### Key Assumptions
* Finalized UX Mocks for Digital Central are not prepared as of 11/16/2023. For now, it is assumed that a customizable dashboard like home page will suffice with dashboard item implementations for “whats new”.
#### Solution
**General Homepage Support**
* Applications will be able to load a contributed component as the homepage experience for the application.
* Applications should be able to load a custom 403 (Unauthorized) homepage.
**Standardized “Dashboard” Layout Component**
* This will be a DAIS standard layout based on meridian cards.
* The layout will be responsive and offer grid sizes for items based on meridians grid system.
* This component may be used as or embedded into the homepage (or other) components.
**Dashboard customization  
**
* Dashboards should be customizable and remembered on a per-user basis. There are 2 parts to this experience
 * Customized Layout — Users should be able to resize, reorder, and remove any dashboard tiles.
 * Customized Tiles — Users have many different needs in an application and teams contributing to the application should provide dashboard tiles that cater to different user personas and tasks. This will surface to the user in two ways.
  * All dashboards within an application will have an “edit” button. Clicking it will display an experience that categorizes all tiles that a user can put on that dashboard.
  * Dashboard-able components in the UI will be able to identify that they should be decorated with a “Add to dashboard” UX.
**Digital Central Homepage**
* Implement skeleton of home page based on UX Mocks using Dashboard layout from above
 * Homepage modules must be contributed by various DA teams.
* Implement “Whats new” contribution point in home page
**Commerce Console Homepage**
* Implement new homepage derived from the original version: [internal link removed: commerce-console.da]
### **✅**Legacy App Integration \(In Progress\)
#### Requirements
> **General Features
> , Commerce Console
> 
> 
> Legacy App Integration : **
> Legacy applications should be able to quickly be integration into DAIS applications using an IFrame based component.#### Solution
**Isolation Component**
* DAIS Component that loads a given URL into an IFrame
* Enables communication with the content in the IFrame via a postmessage/onmessage translation of DAIS’s eventing system.
* LIMITATION: Isolated components will only receive events that are ‘[transferable](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Transferable_objects)’. Events with method callbacks will not be sent to the framed component.
**DAIS Isolated Event Broker**
* Library to be consumed in the legacy application to participate in the DAIS eventing system
### ❌Breakout Experiences \(Cut\)
#### Requirements
> **General Features
> 
> 
> Breakout component experiences: **
> Components should be able to be rendered in a dialog like experience that does not loose the applications context and allows for complex ux with more real estate than the component might otherwise have available.#### Solution
DAIS will provide a core implementation that allows components to create child components inside of a modular overlay within the application. The consumer will be able to specify the type of experience from a number of ‘dialog providers’.   
Dais will provide a default implementation of 2 providers following meridians patterns for Modal [internal link removed: meridian] and Sheet [internal link removed: meridian] components. Other experience types may be added in the future by any team implementing a ‘dialog provider’ contribution.
### 🔵Logging and Metrics \(In Progress\)
#### Requirements
> **Digital Central
> 
> 
> Stack Rank: 7
> 
> 
> Logging and Metrics: **
> Capture client onboarding metrics and provide tracking to users of the portal. Capture client adoption metrics of the service functions and features discoverable to users. Capture user engagement metrics across all pages, modules, nav, widets, search, etc. made available in the portal.​
> **General Features**
> **
> 
> Metrics and Logs should be routed to application, package, and system specific endpoints: **
> Teams contributing to DAIS, Application Owners, and the DAIS team require different, overlapping sets of metrics and logs to be sent to endpoints that they own for alarming and reporting purposes.​
> **General Features**
> **
> 
> Standardized Logging/Metrics: **
> Component code should be free from log management logic. The DAIS framework must provide standard mechanisms that abstract the log management code from the components.​
> **General Features**
> **
> 
> Logging CLI: **
> By default, all logs and metrics are printed in the browser console. The logging cli will allow engineers to customize and filter the logging experience according to their debugging requirements.
> 
> 
> This will include:
> 
> 
> - Filtering log based on log level
> 
> 
> - Turning off logs and metrics logging for the current browser session
> 
> 
> -​
> **General Features
> 
> 
> Compliance: **
> Metrics and log reporting should be filtered based on privacy and legal compliance as needed.​
> **General Features**
> **
> 
> Standardized Component Metrics : **
> DAIS should automatically collect performance metrics for every component grouped by application. These metrics should be alarmed and automatically issue tickets to the appropriate CTI’s when performance falls out of an acceptable range.​
> **General Features
> 
> 
> Standardized Application Metrics : **
> DAIS should automatically collect performance metrics for every application. These metrics should be alarmed and automatically issue tickets to the appropriate CTI’s when performance falls out of an acceptable range.#### Solution
**Standardized log/metric collection**
* The DAIS engine will expose a standard collection mechanism for logs and metrics.
* Note: by default, only error logs, warning logs, and metrics will be sent to log collection services. Info, debug, and verbose logs will only be sent if configured using the Logging CLI.
**Default Metrics**
* The following metrics will be collected by default
 * _Time to ..._ for applications and components
  * Time to Load — How long did the application/component take to load on average?
  * Time to Interactive — How long did the application/component take to be usable by the user on average?
  * Time to Error - How long does it take my component to fail on average?
 * _Time on Task_ for components.
  * Time Focused — how long is my component the focus of the users interaction?
  * Time to Interacted - how long is my component loaded before the user interacts with it?
  * Time Visible — how long is my component rendered on the screen?
 * Task Sequence -
  * Collected as a collection of user interactions (hover, click, key press, etc...). Components can use special attributes on elements to identify “key interactions”.
  * Count - How often is an order of interactions occurring withing a workflow?
  * Time - How long does it take a user to complete a sequence of interactions within a workflow?
 * Error
  * Count - How often does a particular error message occur?
**Logging CLI**
* A new CLI component will be provided to configure the logging behavior on a per-local-session basis.
**Logging/Metrics infrastructure**
* Logging service that splits logs into application/package/system specific CloudWatch endpoints.
* A new field in the package owner configuration will optionally allow a team to specify that a copy of logs/metrics for their packages should be sent to another endpoint
* A new configuration for each application that specifies an endpoint to send application specific logs/metrics.
* DAIS internal CloudWatch implementation and alarms
**Viewing Metrics/Logs**
* CloudWatch will serve as the default manipulation and viewing mechanism.
* In the future, specialized metrics views will be made available for all applications and components in the DAIS Console [Quip doc a5JDAal1TCFG]
## January 2024
### **✅**Authorization \(In Progress\)
#### Requirements
> **Digital Central
> 
> 
> Stack Rank: 2
> 
> 
> User Accounts based on line of business: **
> Access control and permissions to start new onboardings \(and view prior ones\) based on line of digital business.
> 
> 
> 
> 
> 
> E.g., Amazon employees that roll up under Blink line of business should the same access control and permissions.​
> **Digital Central
> 
> 
> Stack Rank: 12 \(Below MLP Cut Line\)
> 
> 
> User Accounts based on roles: **
> Access control and permissions to start new onboardings \(and view prior ones\) based roles \(e.g., LDAP groups, Amazon levels\) instead of only based on line of business.
> ** **​
> **General Features
> ,
> Commerce Console
> 
> 
> Role based layout: **
> DAIS Components returned to the application should be filtered based on the current users inclusion in a given bindle as configured by the component package owner.#### Solution
**Identity Component**
* DAIS Core component implementation to provide the current users identity.
**Authorization Component**
* DAIS Core component that will provide methods to determine if the current user is authorized to perform a given action. Initially, this will allow a component to understand if a user has a given permission in a given bindle.
* IMPORTANT: THIS IS NOT A SECURITY FEATURE. Each service is responsible to secure appropriate access to resources
**Role Based Layout**
* Each contribution should be able to declare an associated bindle lock. If defined, only users with the unlock permission will be able to see contributions from the package.
* If a component is loaded directly \(not via contributions\), then an access denied experience will be shown instead.
* The access denied experience will also be able to be triggered from any component, unloading the component replacing it with the access denied experience.
### 🔵Federated Help \(In Progress\)
#### Requirements
> **Digital Central
> 
> 
> Stack Rank: 6
> 
> 
> Help menu: **
> Persistent help menu with info on documentation and contact information for clients or users of the portal​
> **General Features**
> **
> 
> General Help: **
> Users of DAIS applications should be able to quickly contact owners of different experiences within DAIS.​
> **General Features**
> **
> 
> Custom Help: **
> Component and application owners should be able to provide users with more precise help for their experiences.#### Solution
**Help Action**
* Consists of a help icon in the action tray of the application (upper right area).
* When clicked, the help icon will gather information about the components that compose the experience and generate the help experience on the fly in a “Sheet” experience (fly out side menu from the right side of the application)
**Automatic Help**
* The help content will include automatically discovered content including
 * A list of components visible in the application. hovering over each component will highlight the component in the application
 * Under each component, the on call contact and CTI information will be listed
**Custom Help**
* When rendering the help experience, an event will be emitted, any component on the screen can respond to provide contextual help. The contract of this help is TBD, but will likely include a title and some markdown content. Multiple components on the screen may respond to this request
* The help experience will also allow “help provider” contributions to load help from external sources.
**Specialized Help**
* In some cases, an experience may have indicators for help built into the experience with highly curated help. These experiences can expand into the general help experience using an event as needed.
### 🔵Federated User Feedback \(In Progress\)
#### Requirements
> **Digital Central
> 
> 
> Stack Rank: 8
> 
> 
> User Feedback: **
> Ability to users to provide customer satisfaction ratings and anecdotes/feedback through an omnipresent widget.​
> **General Features**
> **
> 
> User Feedback: **
> The user of a DAIS application should at anytime be able to provide feedback about their experience.​
> **General Features**
> **
> 
> Feedback Routing: **
> User feedback needs to be made available in a centralized location per application. This feedback should be filterable by which components were active before and during the time of feedback. Ideally this would be able to paint a picture of what the users experience actually was at the moment of feedback.#### Solution
#### Key Assumptions
* Finalized UX Mocks for Digital Central are not prepared as of 11/16/2023. For now, a UX will be created using best practices from Meridian to craft the experience. This will be re-evaluated as needed once mocks are completed.
**Feedback Experience**
* The feedback experience will be based on the Digital Central mocks, but will be implemented in a way any application can reuse the experience.
**Feedback Viewing  
**
* **_Needs Design_**
* **_Needs Privacy Review_**
### 🔵Federated Search \(In Progress\)
#### Requirements
> **Digital Central
> 
> 
> Stack Rank: 9
> 
> 
> Search framework:**
> Ability for users to search for DA features, DA service functions, and DA domains. Search results should be sorted in a way that will help users identifying most-useful information based on given search terms.
> 
> 
> 
> 
> 
> \(DA developers should be able to tag DA features, DA service functions, and DA domains in a manner that can be used for filtering and/or narrowing down Search results.\)​
> **General Features**
> **
> 
> Search Experience: **
> Users of DAIS applications should be able to search for terms in a global context. Results of this search should contain relevant links to content throughout the application and external to the application​
> **General Features**
> **
> 
> Search Providers: **
> Any team should be able to provide specialized search results according to their business area. These providers will be able to respond to both quick and full searches. Quick searches show in the results popup, full searches show results in the search page only and may take longer to query.​
> **General Features**
> **
> 
> Page Search: **
> In some cases, components on the screen may contain quick search results. In these cases, components can respond to a ‘search’ event emitted from the search component to collect contextual results.​
**Search Design**
* A design document is needed in advance of this deliverable to elaborate on the various alternative search implementations. This document needs to be reviewed by broadly before work can begin on the implementation.
**Search Experience   
**
* The search action in the application layout will be implemented using Meridians Search Field Control [internal link removed: meridian].
* upon searching, the control will show quick results in a visual overlay.
* “more results” and “advanced” options or submitting the search will result in the search component being loaded onto the main content area.
 * The applications URL will change to /search with an appropriate query string
 * The component will contain a search bar at the top with search results listed on the page
* Search results can link to internal or external URLs.
**Search Implementation  
**
* By default, each DAIS application will start with no search results. Search results will begin to form as teams contribute content to the application
* Teams from different domains must implement search providers once experience exist within the application to route search results to.
* External links to legacy applications that are migrating to the DAIS application should be avoided. Wait until the legacy applications features exist and are route-able within the DAIS application.
**Page Search**
* DAIS will create the PageSearchProvider. This provider will use the event system to build results relevant to the context of the current page by querying all components on the page for applicable content. This will only provide results in the “quick results” overlay and not the full page results.
* DAIS will provide User Documentation searchability in a future deliverable: 🔵 User Documentation \(In Progress\) [Quip doc a5JDAal1TCFG]
#### Solution
### 🔵Federated Notifications \(In Progress\)
#### Requirements
> **Digital Central
> 
> 
> Stack Rank: 11
> 
> 
> Notifications: **
> Supports notifications within the portal that can be triggered via events \(e.g., alerts client of onboarding issue that requires their attention/action, hand-offs to/from SIM tickets\), or by DA teams \(e.g., check out this new capability we released, here is an ongoing LSE\)​
> **General Features
> 
> 
> Notification Experience: **
> Users of DAIS applications should be able to receive timely notifications of system state requiring their action. These notifications may cover any number of topics related to that applications domain.​
> **General Features**
> **
> 
> Critical Alerts: **
> Notifications above a certain severity threshold should result in a dismissable banner so that the user does not easily miss them.​
> **General Features
> 
> 
> Notification Providers: **
> Any team should be able to provide notifications according to their business area. These providers will be loaded by the notification action and will be able to emit events to trigger the notification experience.#### Solution
**Notification Center**
This generalized solution will be implemented following meridians patterns for notification centers [internal link removed: meridian]
* The notification action in the applications action area (top right) will contain a ‘bell’ icon and an indicator of unread notifications
* clicking the notification action will open the notification summary overlay. This overlay will display at-a-glance information about the last few notifications, ordered by severity.
* clicking a notification will open a a URL specific for that notification within the application
* clicking “Notification Center” will open the full notification experience. This is a full page component that shows all the historical notifications for the current user
**Providers**
* By default, each DAIS application will start with no notifications. These will begin to show up as teams contribute content to the application.
* Teams from different domains must implement notification providers according to their own domains
## February 2024
### 🔳 Federated Documentation \(Planned, Not Started\)
#### Requirements
> **General Features**
> **
> 
> Federated Documentation:**
> Users of DAIS applications should be able to easily and consistently find user facing documentation.​
**Solution**
​
**Wiki Layout Component\(s\)  
**
* A series of components that help construct a standard layout suitable for any documentation. At a minimum, this must support for contributing to:
 * _Table of Contents_: This is a tree structure that takes the place of a standard side menu.
  * Each item in the tree must point to a markdown document or component
 * _Related Documents_: Section at the bottom of the layout that links to related subjects
 * Main content area that renders the document/component
 * Custom markdown renderer to support:
  * Automatic outlining (drawn to the right of the document)
  * Support for rendering DAIS components within the document. This allows for widgets such as:
   * phone tool links
   * CTI links
   * editable code samples and live previews
* Every facet of the layout will be driven by contributions.
**Document Searchability**
* Builds on top of 🔵Federated Search \(In Progress\) [Quip doc a5JDAal1TCFG] deliverables.
* Common `SearchProvider` will be provided that searches contributed documentation
* Contribution indexing feature will be built into PHS to power document searching.
 * Feature will allow packages to define sets of contribution keys that should be indexed for later searches
 * contributions to these keys should support raw strings and markdown files.
 * **_Needs Design Work  
_**
  * localization ramifications
### 🔳 Developer Documentation \(Planned, Not Started\)
#### Requirements
> **Digital Central
> 
> 
> Stack Rank: 10
> 
> 
> Developer Documentation: **
> Documentation for both DA and Partner teams for best practices to develop in the framework. This should include guides to integrate with APIs, code review process, etc.​
> **General Features
> 
> 
> DAIS SOP Documents: **
> A collection of clear, concise docs for teams on call engineers to refer to if and when things go wrong in a DAIS application. At a minimum, this must include:
> 
> 
> 1. List of All DAIS resources, organized by application
> 
> 
> 2. SOP for regenerating a packages metadata
> 
> 
> 3. SOP for deleting a package version from DAIS PHS​
> **General Features
> 
> 
> DAIS Console:**
> A one stop shop to understand DAIS’s feature set and how to use it. Developer facing console.
> ** **
> Must include:
> 
> 
> 1. Documentation on DAIS \(enough to self service teams interested in contributing to DAIS applications\)
> 
> 
> 2. DAIS Catalog UX to browse through DAIS Components
> 
> 
> 3. DAIS Application and Package dashboards
> 
> 
> 4. \(Stretch Goal\) DAIS Playground experience​
> **General Features
> 
> 
> DA UX Best Practices and Guidance:**
> Teams need concrete guidance on how and when to build products in DA. This document establishes a standard for the Caspian team:
> Caspian UX Standards Document [Quip doc P1GmAAnuauVO]
> . A similar document that provides default stack infrastructure and reasoning for general use across DA would go a long way to simplifying and maintaining our products long term.#### Solution
**Digital Central**
* DAIS team will provide “Documentation” top level navigation that loads a wiki layout from above and provide the contribution keys for other teams to contribute documentation. This is for user facing documentation
* DAIS team will provide “Contributing” top level navigation that loads a wiki layout from above and provide the contribution keys for other teams to contribute documentation. This is for developer/partner facing documentation
 * DAIS team will provide a documentation for general contribution to Digital Central,
 * Other teams will need to provide their own documentation if they expose ways to contribute to their experiences.
* DAIS team will provide markdown support comperable to Evegreens markdown widget support [internal link removed: evergreen.corp]
 * Note: this may not have to include all widgets at start. This list will be prioritized before implementing
 * This will also include the ability to load any DAIS component inside of markdown documents.
**DAIS Console**
* This is an independent console built by the DAIS team. It will provide:
 * Operational support to understand the state of all DAIS applications and components
 * Documentation on contributing to DAIS, linking to documentation to contributing to each of its applications
 * A Catalog feature to browse and manage DAIS packages and applications.
* This site will also house the documentation for DA Best practices. These will need to be heavily reviewed DA wide before this task is complete.
## March 2024
### 🔳 Personalization \(Planned, Not Started\)
#### Requirements
> **Digital Central
> 
> 
> Stack Rank: 22 \(Below MLP Cut Line\)
> 
> 
> Personalizationed experiences: **
> Here's something you can learn from another user account that's similar to yours.
> 
> 
> 
> 
> 
> Needs Design. Not clear on what this means.​
> **Digital Central
> 
> 
> Stack Rank: 15 \(Below MLP Cut Line\)**
> 
> 
> **Optimized views based on personas: **
> A use can select their personas \(e.g., product manager, developer, marketer\) and then we optimize the portal information hierarchy and UX modules/layouts for that persona. Note: These aren’t permissions, just view based\).
> 
> 
> 
> 
> 
> This may already be accomplished with
> Role Based Layouts [Quip doc a5JDAal1TCFG: DAIS Roadmap]
> . The difference is that the “role” is selected by the user. In practice, this would be an experience where the action of a user selecting a role will result in adding/removing them from various bindles. These bindles would not control access to services, but would change the UI layout due to the role based layout feature.
> 
> 
> 
> 
> 
> Note, Even after selecting a role, a user may not see every part of the experience for that role unless they belong to the bindles that actually control access to the underlying services. In the worst case, this may result in the user seeing very little until they change their role back
> 
> 
> 
> 
> 
> Needs Design.
> 
> ​
### 🔳 UX Scenario Testing \(Planned, Not Started\)
#### Requirements
> **Commerce Console
> 
> 
> Isolated Testing: **
> Components should be able to perform UX testing on just their components during their pipeline​
> **Commerce Console
> 
> 
> Integrated Testing: **
> Components should be able to perform UX testing on just their components, sideloaded against an application, during their pipeline​
> **Commerce Console
> 
> 
> End to EndTesting: **
> Teams should be able to contribute to end to end UX testing that tests user stories in the application.#### Solution
**Isolated Testing Console**
* An independent console with special CLI commands to load a given set of components for UX testing without requiring the rest of the application.
**UX Testing Library**
* A collection of tools to help test code navigate and manipulate DAIS applications..
**UX Testing Examples**
* Example testing to be added to the DAIS Example application.
## Backlog
### 🔳 Action Required Dashboard \(Planned, Not Started\)
#### Requirements
> **Digital Central
> 
> 
> Stack Rank: 14 \(Below MLP Cut Line\)
> 
> 
> "Action required": **
> Various modules can register that a user needs to take an action, with a global dashboard where users can see a task list of the actions they need to complete.> ​### 🔳 Application Discoverability \(Planned, Not Started\)
#### Requirements
> **Digital Central
> 
> 
> Stack Rank: 17 \(Below MLP Cut Line\)
> 
> 
> Portal discoverable on Internal Search: **
> Digital Central should appear on Amazon internal search \(
> [internal link removed: is]
> \)### 🔳 Change Logs Menu\(Planned, Not Started\)
#### Requirements
> **Digital Central
> 
> 
> Stack Rank: 20 \(Below MLP Cut Line\)
> 
> 
> Change Logs menu:**
> Persistent information menu, with info on version, change logs is implemented### 🔳 Account Activity \(Planned, Not Started\)
#### Requirements
> **Digital Central
> 
> 
> Stack Rank: 21 \(Below MLP Cut Line\)
> 
> 
> Account Activity feature: **
> Includes both UX and a framework that modules use to log their user actions as "account activity". E.g., actions user last took, updates,\). Potential notifications on new activities.> ​### 🔳 Theming Support \(Concept\)
#### Requirements
> **General Features**
> **
> 
> Theming: **
> Users should be able to choose between light and dark themes in all DAIS Applications###  🔳 Form Builder \(Concept\)
#### Requirements
> **General Features**
> **
> 
> Form Builder: **
> Components should be able to create an extendable form using the DAIS contribution system### 🔳 Localization Support \(Concept\)
#### Requirements
> **General Features**
> **
> 
> Localization: **
> Strings in DAIS applications should be able to be localized​
### 🔳 BuilderHub Templates \(Concept\)
#### Requirements
> **General Features**
> **
> 
> BuilderHub DAIS Package Application: **
> Should be able to create a new package containing a DAIS Package, CDK, and Pipeline from BuilderHub​
> **General Features
> 
> 
> BuilderHub DAIS Package Template: **
> Should be able to create a new DAIS Package from BuilderHub### 🔳 Standard Feature Template \(Concept\)
#### Requirements
> **Digital Central
> 
> 
> BuilderHub DAIS Package Application: **
> Should be able to a standard template to compose a page in Digital Central


## Links found

| Kind | ID or name |
|---|---|
| Quip doc | ZXf9EA7sToz |
| Quip doc | uaBgAe27EiQo |
| Quip doc | Guq1AZilNeP1 |
| Quip doc | 96icAMzJ8bBw |
| Quip doc | sjyWACYJin7r |
| Quip doc | XIitAEtOUo8z |
| Quip doc | GSXeAvvWbUG0 |
| Quip doc | P1GmAAnuauVO |
| Package | DAIS-PackageDefinitions |
| Package | DAIS-Packager |
| Package | DAIS-React |
| Package | DAIS-Build |
| Package | DAIS-BuildWebpack |
| Package | DAIS-BuildReact |
| Package | DAIS-Meridian |
| Package | DAIS-ComponentResolver |
| Package | DAIS-ContributionResolver |
| Package | DAIS-Sideloader |
| Package | DAIS-BrowserCLI |
| Package | DAIS-PHSProvider |
| Package | DAIS-ComponentDecorator |
| Package | DAIS-ComponentRenderer |
| Package | DAIS-ContributionDecorator |
| Pipeline | Loose |
