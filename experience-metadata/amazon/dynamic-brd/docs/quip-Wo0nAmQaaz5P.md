# [💬](#comment-1) DAIS and The Problems of Micro Architecture

| Field | Value |
|---|---|
| Type | Quip document |
| ID | Wo0nAmQaaz5P |
| Project | Federated KB / Dynamic BRD (linked) |
| Words | 2833 |
| Depth | 2 |
| Found from | linked from 00UGAPIaaEmw, Vt7oAkaHoDll |

## Outline

- Terminology
- The Promise of Micro Architecture
- Common [💬](#comment-2)Problems
  - 1. Component Complexity and Required interfaces
  - 2. Lack of Component Discovery Capabilities
  - 3. Dependency Bloating
  - 4. Complex Development Cycle
  - 5. Tight Inter-Component Coupling
  - 6. Routing in Micro Frontend
  - 7. Legacy Application Migration
- Conclusion
- Comments
  - Comment Thread 1 {#comment-1}
  - Comment Thread 2 {#comment-2}
  - Comment Thread 3 {#comment-3}
  - Comment Thread 4 {#comment-4}
  - Comment Thread 5 {#comment-5}
  - Other Comments

## Content

This document examines the problems micro architectures tend to encounter at scale and introduces a new solution called “DAIS” that focuses on eliminating traditional micro architecture pitfalls.
​
DAIS stands for DA Application Integration System. A "dais" is a platform for multiple speakers or presentations at an event. Similar to how multiple teams will present solutions to DA customers from a single platform.
​
Note: While this document focuses on web-centric frontend implementations, DAIS itself can be applied to any environment where JavaScript can run and the principals behind it may be applied to any frontend or backend in any language.
## Terminology
Micro architecture is plagued with overlapping terminology from decades of various implementations. For the purposes of this document, we will use the following definitions:
​
**Component — **A component is a reusable, consumable unit of code that is generally intended to be called by separate independently deployed code. Plugins, extensions, web-components, widgets, and any similar terms are intended to fit into this definition. Components can be “Logical” or “Visual” in nature. The former being a component that provides methods, but doesn't render content to the screen. In backend environments, all components would be Logical Components
​
**Contribution — **A contribution is mapping to an implementation of a well defined functionality. This can be data such as a JSON object or some sort of pointer to a component that implements the defined functionality.
​
**Contribution Point — **The target of a contribution is a contribution point. The contribution point owns the interface definition that a contribution targeting it should adhere to.
​
**Contribution Key — **This is an identifier (typically a string) that identifies a contribution point. The contribution key is what allows the implementation of a contribution point to identify all relevant implementations of its intended functionality.
​
**Package — **A package is a grouping of components and contributions under a given unique name. Packages also contain a version that distinguishes each release of the contents of the package.
​
**Sideloading — **Sideloading is the practice of being able to dynamically replace runtime elements within a system. For the purpose of this document, sideloading refers to the ability of a developer to load a production endpoint, but replace individual components with development or pre-release versions.
​
**Browser CLI — **Only relevant to frontend web implementations, a Browser CLI provides commands that users can run from the browsers built in console to manipulate the application at runtime.
​
**Render Container — **Only relevant to frontend web implementations, This refers to the element that one component can provide another component to render its content into. This existence of this container is the primary difference between “Logical” and “Visual” components.
​
**Host Application — **An application or service built on the DAIS Framework.
​
**DAIS Package Host — **A service that provides at least the DAIS minimum API for resolving components and contributions
## The Promise of Micro Architecture
Micro architecture is based on an ideal that a system comprised of discreet functionality from multiple domains should be able to independently develop and maintain the functionality from each domain. Loosely connected projects should be able to contribute functionality to a system without any significant dependence on other teams also contributing to that system. Simultaneously, these projects should be able to seamlessly integrate with each other to create a unified product. This juxtaposition between flexibility and control in a micro architecture implementation is the primary source of problems pitfalls.
## Common [💬](#comment-2)Problems
Micro architecture is easy to understand in theory, Many applications start with a simple extensibility model and expect to evolve into a micro architecture, but there are many pitfalls that will hinder an application at scale and more often than not prove to be unmaintainable unless these issues are addressed at the start.
​
### 1. Component Complexity and Required interfaces
Most Micro architecture frameworks require components to implement a specific interface for basic functionality. Usually this means shipping some sort of library or base class that interacts with an API running on the hosting application. This interface is painful to update at scale. Engineers will often find it difficult to remove or even deprecate a method in the API as it is difficult to validate if those changes will have an impact on component behaviors.
​
**The “DAIS” Solution**
DAIS does not require packages to implement any specific interface or to be hosted in any particular location.
​
Each DAIS component has a single requirement to export a constructable ESM class module from their location. No other interface is required. Components are expected to implement the interface of any contribution points they contribute to, but that is between the contribution point owner and the component owner.
​
There are optional interfaces the component can implement such as OnComponentInit, OnComponentDestroy, and OnComponentEvent. These provide a wrapper around DAIS engine functionality, but are not required to be used.
​
### 2. Lack of Component Discovery Capabilities
Micro architecture segregates the development and deployment of components. However, almost all implementation load components from a hard coded URI that is shipped with the callers code. This is a major drawback to using popular tools like [WebPack Module Federation](https://webpack.js.org/concepts/module-federation/). It works fine if you know in advance exactly what components will make up your application, but requires manual code changes and a choreographed process to add new components to the application.  
  
Some frameworks partially solve this by allowing resolution of a components location via a name and version, but still require components be explicitly aware of the location of a common hosting service.
​
Even fewer frameworks, such as the AWS Web Toolkit [wiki: AWS / DeveloperResources / Console / Widgets / Toolkit] have a contribution model, but it requires all packages to be hosted from the same underlying service. and it requires each component to ship with a small library that is used to resolve components from a hard coded endpoint.
​
**The “DAIS” Solution**
DAIS delegates the task of contribution and component resolution to be implemented as components themselves. While default implementation of these is provided when creating a DAIS application, and that default implementation pulls components from single, configurable hosting endpoint, no component is actually required to use it. DAIS is decoupled from the implementations of component and contribution resolvers allowing components to bring their own resolvers and even multiple resolvers to handle discovery and resolution if they don't like the default ones.
​
In practice, this means an application must provide a the location of the contribution and component resolvers at startup. These implementations will be provided to all components that load in the application. However, any component can spin-up a different resolver that pulls components from some other location and use that resolver instead.
### 3. Dependency Bloating
A common paradigm in micro architecture is to have each component run in an isolated container. This may have come from security recommendations based on loading components from untrusted sources (generally an anti-pattern) or from technology limitations such as the use of Iframes to load a component. It also can come from a desire to simplify a system by requiring each component to package its own dependency versions. In any case, this becomes an issue when an application starts consuming large amounts of memory. This is because as the application grows, each component pulls duplicate copies of libraries like React and Angular into its own scope. Often these are even the same versions of the libraries due to campaigns that aim to keep dependencies up to date with the latest versions.
​
A common mistake is to treat this as a consistency problem (which it also is) and solve it by loading frameworks from a common location such as a CDN that can be injected into the component and then loaded. This solves a portion of the problem by eliminating the _download_ of the common code, but each component will still create a separate runtime object each time the code is imported into a component.
​
This also creates a new problem with the hosting application reducing the flexibility of components to bring their own frameworks. They must use the blessed version of approved frameworks in order to reap the performance benefits.
​
**The “DAIS” Solution**
DAIS provides a balanced solution to this problem by:
* Allowing any code (including framework libraries like React and Angular) to be packaged as a component
* Requiring all packages to implement versioning
* Providing version resolution at runtime (allowing components to request versions of other components that match a variable semantic version number.)
* Allowing components to be reused by multiple other components and turning this behavior on by default when a component is not provided a render container.
This enables any team (in practice, probably a framework team) or automated process to wrap popular framework libraries into DAIS Components that can be instantiated once and reused by any number of other components.
​
### 4. Complex Development Cycle
Micro architecture becomes unreasonably expensive when a team has to host and load the entire application stack to develop and test a single component. The barrier for entry is often high enough that teams will opt to built a separate one-off experience rather than integrate. A successful micro architecture must provide the flexibility to test their components in isolation and against various stages (prod, beta, gamma, etc...) of the real application without being tightly coupled to the infrastructure of the application.
​
**The “DAIS” Solution**
DAIS decouples teams from the application infrastructure and gives teams full control of their development process by:
* Providing an isolated test harness that loads their component on its own in a web page for testing
* Providing an integrated test harness that provides test automation for a component loading into the real application environment
* Providing a “Sideloading” feature that allows engineers to replace the real production components with development versions client side at runtime. This opens up a few scenarios
 * An engineer can run a local server hosting their packages components and code these components against live infrastructure. For example, they can load the beta endpoint of a website and sideload just their 1 component from their local server.
 * After code is committed to a pipeline, automated tests can setup a temporary local server and sideload the component under test as a stage in the pipeline, or even as a CR gate.
* Providing an extensible in browser CLI of tools to manipulate the application for development. Teams can use the tools provided by default such as the Sideloading CLI, or develop their own tools that they can load dynamically at runtime from their own DAIS Package Host.
### 5. Tight Inter-Component Coupling
### 6. Routing in Micro Frontend
The lack of a discovery model (as discussed above [Quip doc Wo0nAmQaaz5P: Loose Micro Architecture Done Right]), poorly defined interfaces between components, and the lack of a formal communications layer between components contributes to tight coupling patterns between components. Generally, these are the same coupling issues that normal (non-micro) application development would encounter. However the issues are exasperated due to the independent development cycles of components, Some examples of behavior that leads to tight coupling:
* A component needing to have a reference to its calling component in order to call methods on that component. Usually as a form of callback.
* A component hard coding the exact name, version, and location of each component in a series (such as a dashboard).
**The “DAIS” Solution**
DAIS discourages tight coupling by providing mechanisms to discover and communicate with other components without needing details about the components implementation.
* DAIS provides an eventing and subscription system that allows components to communicate with each other. With this system, a component can [💬](#comment-3)trigger events on other components based on their relationship with those components. For example:
 * A component could trigger an event with the name “refresh” as a "tunneling" event type that could reach all components that were created by the current component.
 * Similarly, a child component could trigger an event with the name "update" as a "bubbling" type event that is received by every ancestor in the component hierarchy.
 * A component that is reused by many components can trigger an event that only triggers on components that subscribe to event.
* The contribution model allows components to discover components in the system that meet a certain contract, without needing to know what those components are at build time.
Micro frontends have a unique challenge using the browsers URL to dictate some of the application state. There are many frameworks to deal with URL state management, but they generally assume full control of the location within the application. Micro frontends break these systems as no single component has full control over the URL. In reality no component should be directly modifying the URL.
​
**The “DAIS” Solution**
DAISRouter is an independent subsystem built as its own component that provides route segmentation to each component in order. It also provides a event mechanism to trigger routing updates to the segment owned by each component.
### 7. Legacy Application Migration
Often micro architecture is introduced as a way to consolidate a growing number of disparate experiences within an organization. This usually requires each experience to be redesigned to fit withing the new micro applications restrictions.
​
**The “DAIS” Solution**
With DAIS , components can be loaded from anywhere. A legacy solution can initially expose its experience by providing a single JavaScript file that exports a class as an ESM style module. That class can then load any part of their existing experience. However, there are 2 important caveats to this solution:
* Legacy applications must not use global assets such as window.location. This means that there may need to still be some light refactoring around routing and browser storage mechanisms, but the DAIS engine wrapper provided in OnComponentInit should make it easy to fetch DAIS compatible components to replace or augment the existing functionality.
* CORS and CSP settings must be properly set on both the hosting application and the legacy application. This can be a tricky task and should not be underestimated when planning a transition to a DAIS system. Legacy applications may use hosting platforms such as Harmony which may not provide direct access to these settings. In some of these cases, repackaging the source application as full DAIS components and publishing to a DAIS Package Host may be the better option.
Assuming the caveats above are handled, The legacy application can then be hosted withing the DAIS application. Ideally the legacy application would migrate [💬](#comment-4)fully to the DAIS paradigm at some point, but its not required for basic integration.
## Conclusion
This document has described the major pitfalls that micro architectures will encounter. DAIS is designed to counter these pitfalls and provide a fully formed micro architecture implementation. If you would like to learn more about the Design and implementation of DAIS , please see Loose - Deep Dive [Quip doc Vt7oAkaHoDll]. Future documents will explore how DAIS will impact the Digital Acceleration org and assist in building a [💬](#comment-5)unified DA experience.


## Comments

### Comment Thread 1 {#comment-1}

> DAIS

Rayman Aeron: Not liking the name

### Comment Thread 2 {#comment-2}

> Problems

Kim Stewart: Would like to see some thoughts on deployment here as well, and the areas in which Loose enables independent deployment. Specifically, what is the deployment experience for a component author to define that their component should be rendered in either 1) the Loose application host or 2) another Loose component

How does Loose handle authorization?

### Comment Thread 3 {#comment-3}

> trigger events

Steven Ketchum: This seems like a useful suggestion trigger for engineers, but would we expect other roles to be curious about DAIS capabilities (i.e… Product)?

### Comment Thread 4 {#comment-4}

> fully to the DAIS paradigm

Kim Stewart: Perhaps for the deep dive, but what would be the method by which data passing from the host application (Loose) to the embedded application (legacy) would be achieved? For example, pass inputs collected from a shared client settings UX to legacy applications to avoid duplicate entry.

Also authentication - Prior to full adoption, how could we avoid a user having to login with their Amazon credentials multiple times (assuming that each legacy app has its own concept of permissions)

### Comment Thread 5 {#comment-5}

> unified DA experience

Kim Stewart: An interesting use case (north star vision) to explore will be to build data driven editable widgets (like a CMS) for non-engineering users to have a WYSIWGY editor on the CX that is hosted on retail. For example, we seek to build editors that enable users to modify their CARDS, DPX, Monera, Horizonte, or MARS widgets.

As part of the decision on whether to adopt Loose for our DA federation strategy, it would be good to compare and contrast to existing Micro Architecture solutions already available within Amazon (essentially completing a "build vs. buy" comparison)


### Other Comments

> Thread 1

Kim Stewart: Nit - Problem list starts at 2

Tim Barber: Thanks. Fixed the numbering.

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | Vt7oAkaHoDll |
| Wiki page | AWS/DeveloperResources/Console/Widgets/Toolkit |
