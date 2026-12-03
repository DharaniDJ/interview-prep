# DAIS - Terminology

| Field | Value |
|---|---|
| Type | Quip document |
| ID | uDKtAj6HWqJq |
| Project | Federated KB / Dynamic BRD (linked) |
| Words | 462 |
| Depth | 2 |
| Found from | linked from 00UGAPIaaEmw, Vt7oAkaHoDll |

## Content

Micro architecture is plagued with overlapping terminology from decades of various implementations. DAIS will use the following definitions:
​
**Component — **A component is a reusable, consumable unit of code that is generally intended to be called by separate independently deployed code. Plugins, extensions, web-components, widgets, and any similar terms are intended to fit into this definition. Components can be “Logical” or “Visual” in nature. The former being a component that provides methods, but doesn't render content to the screen. In backend environments, all components would be Logical Components
​
**Contribution — **A contribution is an an implementation of a well defined interface called a contribution point identified by a contribution key. This implementation is provided as a JSON object and will often contain a pointer to a component that implements the expected interface.
​
**Contribution Point — **The target of a contribution is a contribution point. The contribution point owns the interface definition that a contribution targeting it should adhere to.
​
**Contribution Key — **This is an identifier (a string) that identifies a contribution point. The contribution key is what allows the implementation of a contribution point to identify all relevant implementations of its intended functionality.
​
**Package — **A package is a grouping of components and contributions under a given unique name. Packages also contain a version that distinguishes each release of the contents of the package.
​
**Sideloading — **Sideloading is the practice of being able to dynamically replace runtime elements within a system. For the purpose of this document, sideloading refers to the ability of a developer to load a production endpoint, but replace individual components with development or pre-release versions.
​
**Resolver— **Resolvers are special components that take well known identifiers and systematically resolve them to implementations. Each resolver may use different sources to pull from such as sideloading, directory listings, or DAIS Package Hosting Service Endpoints.
* Component Resolvers take in the package name, component name, and a semantic version such as “latest”, “^1.2.0”, or “3.0.0”. The resolver will take this information and return the location of the component matching the inputs.
* Contribution Resolvers take in a contribution key and return a list of objects containing the contributions in the system matching that contribution key.
​
**Browser CLI — **Only relevant to frontend web implementations, a Browser CLI provides commands that users can run from the browsers built in console to manipulate the application at runtime.
​
**Render Container — **Only relevant to frontend web implementations, This refers to the element that one component can provide another component to render its content into. This existence of this container is the primary difference between “Logical” and “Visual” components.
​
**Host Application — **An application or service built on the DAIS Framework.
​
**DAIS Package Host — **A service that provides at least the DAIS minimum API for resolving components and contributions

## Links found

_No links found._
