# **DAIS - Overview

| Field | Value |
|---|---|
| Type | Quip document |
| ID | Vt7oAkaHoDll |
| Project | Federated KB / Dynamic BRD (linked) |
| Words | 4322 |
| Depth | 1 |
| Found from | isIkAotX8iBQ |

## Outline

- Components and Contributions
- DAIS Packages
- DAIS Package Hosting Service
- DAIS Host Applications
  - DAIS Shell
  - DAIS Engine
  - Eventing
- Core Components
  - Component Resolver
  - Contribution Resolver
  - Sideloader
- Diving Deeper
- Appendix 1 - Architecture Diagram with Multiple Applications using DAIS
- Comments
  - Comment Thread 1 {#comment-1}
  - Comment Thread 2 {#comment-2}
  - Other Comments

## Content

**
The Digital Accelerations Application Integration System (DAIS) is a series of libraries and tools to accelerate the development of micro frontend and backend solutions. DAIS is designed to avoid many of the pitfalls common to micro architecture. These problems are cataloged in DAIS and The Problems of Micro Architecture [Quip doc Wo0nAmQaaz5P].
​
This document provides technical overview of the architecture and design decisions that went into DAIS.
​
A quick reference to the terminology used by DAIS is available in this document: DAIS - Terminology [Quip doc uDKtAj6HWqJq]
​
The following video is a summary demonstration of DAIS.
[image: no caption]Video: DAIS Overview Demo.mp4 [image or file in Quip]## Who is DAIS for?
The first priority of DAIS is to accelerate the development of a [💬](#comment-1)unified DA frontend experience. [💬](#comment-2)DA consists of many engineering teams that historically have provided a wide variety of commands, API’s, consoles, and manual steps to work with the services that DA provides. Each experience has varying levels of support and quality that results in confusion and more work for DA customers. As an organization, DA customers should be presented with a high quality curated experience that clearly defines the expected user workflows.
​
Building such an experience is challenging. DA engineering teams cover many domains of knowledge with complex bespoke interactions between teams. Solutions involving forms of micro architecture allow teams to bring together their areas of domain expertise, but come with the cost a speed and flexibility to do whats right for customers in their space. A central team managing the experience becomes a bottleneck to productivity and innovation. Both the team managing the central experience and teams contributing to it must be able to move quickly and independently, yet maintain confidence that their integrations will function properly once deployed.
​
DAIS makes the development of such a console easy, providing tools and encouraging practices that allow each team to maintain autonomy within their domains and contribute to applications in a decoupled manor. DAIS alleviates the burden on the central team to micro-manage the infrastructure and process of contributing teams. This allows the central team to focus instead on guiding the overarching experience.
## Components and Contributions
DAIS is predicated on nearly every possible facet of the application being dynamic and replaceable with very little effort. If it is assumed that potentially every part of the application may be contributed by a different team with an independent deployment and development cycle, then a different way of thinking must be applied to the implementation of these pieces.
​
In DAIS these pieces are are refereed to as “components”. A component is a reusable piece of modular code. Components are not required to be visual in nature, but may instead offer only logic to the application. Components are self contained and may utilize additional layers of components to accomplish their intended functionality.
Often the developer of a component will want to provide a point where other teams implement functionality within a common domain or contract. In DAIS, these implementations are called “contributions“. The point in the application where the implementations are called or mounted is called a ”contribution point". Each contribution point is identified by a string called a "contribution key". The contribution key is used to declare that an implementation implements the contract required by the contribution point. This contribution is always a JSON object, but often will point to a component to be instantiated that implements the required interface.
## DAIS Packages
Components and Contributions can be grouped together by organizational boundaries or domains in one or more code repositories. These repositories are built with DAIS tools to create a “DAIS package”. A DAIS package is a directory containing a “dais.json” manifest file and any additional files required for the components and contributions to function. dais.json describes the components and contributions within the package. It also declares the packages name and version. The name and versioning semantics are the same as npm.
​
More specifics on DAIS packages design can be found in the document:DAIS - Package Deployment \(Coming Soon\) [Quip doc 9JlfA6RKZ6VI]
## DAIS Package Hosting Service
Packages are published to the DAIS package hosting service. The service consists of a CloudFront distribution protected by Midway. The distribution will be backed by an S3 bucket with directory listing enabled. Write access to the bucket will be controlled by a resources policy that grants engineering teams pipelines write only access to their own package directories within the bucket.
​
Any changes to the bucket will trigger an S3 Event notification to a Catalog Ingestion Lambda. This will examine the contributions produced by the package and update contribution key mappings in the package repository
​
[image: DAIS-DAIS Package Hosting Service.drawio.png]​
In depth design and alternatives to this service can be found in: DAIS - Package Hosting Service \(Coming Soon\) [Quip doc FfVuA6HWoBW1]
## DAIS Host Applications
Applications that use DAIS to consume components and contributions are called a “host application”. Host applications are responsible to initialize DAIS and mount the initial components. Since everything in a DAIS application is assumed to be componentized, there is not much else for the host application to do once the initial components are loaded. Keeping host applications simple decouples the hosting logic (domain setup, security policy, site authentication, etc..) separate from the application logic.
​
Any console hosting platform should be able to host a DAIS application provided that the CORS and CSP policies for that site may be configured to support loading JavaScript files from the DAIS Package Hosting Service and from localhost (for sideloading and testing). The recommended setup for the host application is a CloudFront distribution deployed via a CDK package. This is recommended as it is the most flexible solution and requires minimal code to deploy. It can easily be templatized into a builder hub create template. After initial deployment, it will be rare for an application host to require redeployment.
​
Some hosting solutions such as Harmony applications _may_ work with DAIS. However, these types are generally not recommended due to a lack of clear control mechanisms for CSP and CORS configuration.
​
More details and examples for host applications can be found in the document: DAIS - Host Applications \(Coming Soon\) [Quip doc VDayAqhucHQX]
### DAIS Shell
The host application will interact with DAIS by creating an instance of the DAIS Shell. The DAIS shell is a wrapper around the DAIS engine, providing pre-configured components such as the Sideloader, Browser CLI, and Resolver Components. This is also the place that the host application can make optional choices, such as how components should render when loading or when errors occur.
### DAIS Engine
The core of DAIS is the the DAIS engine. this package is responsible for managing the lifecycle of DAIS components, enabling communication between components, and providing context to components. The engine is instantiated by the host via the DAIS Shell. The host application will then call the engines load method with a component configuration, kicking off the component lifecycle. This configuration contains the location URL of the component to load, and an optional container element to render into.
#### Component Lifecycle
The lifecycle for components can be summarized into three stages. A deep dive on the interactions between components and the engine can be found in the document: DAIS - Component Lifecycle \(Coming Soon\) [Quip doc 3mFkAlPWCer0]
​
**Loading Stage**
During the “Loading“ stage, the components entry point is imported from the location URL in the component configuration. The default export of that file is constructed as a new instance of the component and the initialization event is fired on the component.
​
The engine wraps a portion of its own functionality into an object and passes it to the component during the initialization event. The component can use this wrapper to load additional components and subscribe/emit events.
​
**Active Stage**
The next “Active” stage is when the component is able to conduct its business. This includes subscribing to events, emitting events, loading additional components, and running business logic.
​
**Destruction Stage**
At some point, the component is no longer required. This could be because a higher order component was removed from the screen or because no component continues to reference the component. When this occurs, the engine will enter the “Destruction” Phase. During this phase, any active subscriptions from the component will be dereferenced, the engine will remove the component from the reference graph, and the component will be notified of its imminent destruction via the destruction event.
​
The component cannot stop destruction from occurring, however there are designs for a mechanism to ask components if they have potentially unsaved data. This is outside the scope of the engine and described in the doc DAIS - Scalable Unsaved Data Loss Prevention \(Coming Soon\) [Quip doc ouKMAscNCUxE]
​
At the end of the destruction phase, the component should no longer be referenced and be picked up by garbage collection.
### Eventing
The DAIS engine provides an event driven communications layer between components. This system allows for for both subscription based and relationship based events.
#### Subscription based events
The subscription model is a standard publisher/subscriber implementation. Components can call engine.subscribe to listen to events either globally or from a specific component. Similarly, components can call engine.emit to send events either globally or to a specific component.
#### Relationship based events
Alternatively, a component may emit events that will be received by other components based on their relationship to the publishing component. Relationships are established by a graph that is maintained as components are created and destroyed. Edges and reverse edges are established between components and the components that they load. This allows for “tunneling” and “bubbling” style events where the event works its way through the edges (tunneling) or reverse edges (bubbling) of the graph.
​
In depth guidance on event patterns and practices supported by DAIS can be found in DAIS - Eventing \(Coming Soon\) [Quip doc YMQIA3wpMpUV]
## Core Components
Core components have a special role in DAIS. Like other components, they are JavaScript modules that can be easily swapped with alternative implementations. However these components are selected by the host application and provided to every other component in the system using a well known name. This allows fundamental functionality to be componetized and shared throughout the application in a loosely coupled manner.
​
There are three core components built into DAIS called the Component Resolver, Contribution Resolver, and Sideloader.
### Component Resolver
The DAIS engine focuses on the logic to load a component from a given URL. It does not however provide any means to discover that URL. The Component Resolver implements a method to resolve the location of a component module from its package name, semantic version, and component name.
### Contribution Resolver
In many scenarios, the component doesn’t actually know what component should be loaded into a given experience. Dashboards, Dynamic forms, and navigation menus are some examples of this behavior. In these scenarios, the component should define a contribution point with a contribution key. The contribution resolver takes in the contribution key and returns a promise for the contributions matching that key. Contributions are always taken from the latest version of all packages.
### Sideloader
The Sideloader works together with the resolvers to allow engineers to inject packages from alternative locations into the client session. By default, the resolvers will prefer the sideloaded package version over the packages from the Package Hosting Service even if the package from the service is a better match for the requested version.
​
Sideloading is a key component to developing and testing DAIS packages. An analysis of the full benefits and design of sideloading can be found in the document: DAIS - Sideloading \(Coming Soon\) [Quip doc RpSXA0OY59W8]
## Diving Deeper
This document has explored DAIS from a 10K foot view. There are many subtopics with in depth details available from the following documents:
* DAIS and The Problems of Micro Architecture [Quip doc Wo0nAmQaaz5P]
* DAIS - Terminology [Quip doc uDKtAj6HWqJq]
* DAIS vs Alternate Solutions [Quip doc RB9FA6Rw5gax]
* DAIS - Package Deployment \(Coming Soon\) [Quip doc 9JlfA6RKZ6VI]
* DAIS - Package Hosting Service \(Coming Soon\) [Quip doc FfVuA6HWoBW1]
* DAIS - Host Applications \(Coming Soon\) [Quip doc VDayAqhucHQX]
* DAIS - Component Lifecycle \(Coming Soon\) [Quip doc 3mFkAlPWCer0]
* DAIS - Migrating Existing Tools to Digital Central [Quip doc EjtHANU0nwXE]
* DAIS - Scalable Unsaved Data Loss Prevention \(Coming Soon\) [Quip doc ouKMAscNCUxE]
* DAIS - Eventing \(Coming Soon\) [Quip doc YMQIA3wpMpUV]
* DAIS - Sideloading \(Coming Soon\) [Quip doc RpSXA0OY59W8]
* DAIS - Browser CLI (Coming Soon)
* DAIS - Metrics and Logging (Coming Soon)
* DAIS - Owner Identification and Issue Reporting
* DAIS - E2E and Isolated Testing for Packages \(Coming Soon\) [Quip doc 6sSbA50vflrz]
* DAIS - Integrating Legacy Applications (Coming Soon)
* DAIS - Routing (Coming Soon)
* DAIS - Notifications (Coming Soon)
* DAIS - Dialogs (Coming Soon)
* DAIS - Configuration and Theming (Coming Soon)
* DAIS - React Integration (Coming Soon)
* DAIS - Meridian Integration (Coming Soon)
* DAIS - Indexing Contributions (Coming Soon)
* DAIS - Contribution Based Search Bar (Coming Soon)
* DAIS - Playground and Documentation Solution \(Coming Soon\) [Quip doc VSTrArzRap49]
* DAIS - Form Builder (Coming Soon)
* DAIS - Builder Hub Templates (Coming Soon)
* DAIS - Security Considerations (Coming Soon)
* DAIS - Digital Central Example (Coming Soon)
* DAIS - Compendium Example (Coming Soon)
* DAIS - Component Level Access Control (Coming Soon)
* DAIS - Calling Services from DAIS components (Coming Soon)
* DAIS - Feature Flags (Coming Soon)
## Appendix 1 - Architecture Diagram with Multiple Applications using DAIS
[image: DAIS Architecture.drawio.png]​


## Comments

### Comment Thread 1 {#comment-1}

> unified DA frontend experience

Kim Stewart: https://quip.com/ZXf9EA7sToz - Outside Digital Central, what are the other intended applications of Dais?

Tim Barber: DAIS is a generalized solution for quickly developing composable applications. A single unified DA experience is still our north star and DC will be a great solution. However, the reality is that not every team will make the move to DC right away (even if its mandated from the top, even if it is "easy" to do). We have a componentized IFrame solution that satisfies the initial mandate of having an experience exist within Digital Central, but DC will need to earn the trust of each team before they agree to commit to supporting it beyond that. In the meantime, applications will continue to suffer from inconsistent experiences and poor reusability. DAIS addresses this and starts to builds trust by integrating directly with existing applications. This allows teams to re-architect on their own terms and surface components and contributions to other applications as needed to accomplish business goals (including providing new components to satisfy DC UX designs going forward). 

I know we are saying that every experience is in scope for DC, but as we go along, we will inevitably find that some experiences don't fit as well as we think they do now. New experiences will not be immediately clear how they fit in DC either, but both can still be rapidly developed using DAIS. Doing so makes integration easy when its more clear if and how the experience fits.

So, to answer the question, every application in DA is an intended target for DAIS, but each team owns the decision of how and when to use it.

Kim Stewart: Can you link to the tech design that helps demonstrate why the same concerns you list about DC earning trust do not also apply to DAIS and how the approach to build in DAIS (outside Digital Central) will move us more quickly to re-usability and consistency within the context of all DA offerings? I have some reservations on us recommending this approach. However, I want to ground next questions off the design.

Tim Barber: That's a fair question. I don't have a doc for this point in particular, I can write one if its needed, or maybe it will just be part of how legacy application migrate to DC. However, I do want to be clear that I am not saying DAIS doesn't have to earn trust. It absolutely does. :) 

 Its just easier to convince teams to use DAIS because it will make application development objectively simpler/cheaper. DC is a harder sell, because although its better for DA users in the long run (IMO), its more difficult to explain why a team should spend headcount to surface a component specifically for DC and this explanation has to be done for each feature DC wants to pull from legacy applications into a native experience. Even if teams do commit headcount, its not guaranteed to be fully funded. Its a political battle and not a technological one.

So its not a situation where they integrate to DAIS but don't integrate to DC. Instead DAIS integration into the legacy application is a crucial step to becoming a fully componentized part of DC. It allows teams to develop components that will show up in their legacy application and in DC. This earns trust for DC by making integration with DC a two way door decision. If for any reason DC fails to materialize or if business priorities change, they legacy application will still keep working and no investment is lost. Once their features are well established in DC as DAIS components, they should have the confidence and motivation to shutdown the legacy application and spend those operational costs on their actual business.

Kim Stewart: What I was hoping to see is the tech design for how an existing app would use DAIS and the relative cost to start using. My understanding from docs is that DAIS is the host application and that teams will need to do work within their existing app to host DAIS components (versus creating components that are attached to the DC DAIS app to include their work in DC). 

My concerns stem from potentially sending mixed messages such as 1. Our UX for DA is Digital Central but 2. If you don't yet like the idea of DC, here's some tools (that use the same tech) so that you can side-step the DA wide strategy. 

If the work you are proposing has a clear path to land in DC with minimal rework, I don't have the same concerns and would just want to work on the messaging to ensure teams are aligned with the intent of offering a way to get started locally as a path to DC.

Tim Barber: Agreed. This needs to be a clear message. To that end I have created this doc to explain my thought process here with diagrams: 

https://quip.com/EjtHANU0nwXE.

### Comment Thread 2 {#comment-2}

> DA consists of many engineering teams that historically have provided a wide variety of commands, API’s, consoles, and manual steps to work with the services that DA provides

George Lucchese: Is there a part of this document that explains that "iFrame wrapper" strategy you were talking about for creating components? That would make it clear how we cheaply get incremental value without needing to write entirely new components

Tim Barber: This doc is not specific to DigitalCentral, but an overiew of DAIS piece by piece. Look for "DAIS - Integrating Legacy Applications (Coming Soon)". I haven't written that doc yet., but this will be a link once I have.

Its not to complex though, basically we will create a package that contains one component. That component will consume a string in its context telling it which URL to load the IFrame. It will also translate the DAIS eventing system into the postmessage/onmessage format (as much as possible).

The doc will also explain the gradual migration strategy teams should use to expose smaller parts of their legacy application until they can be truly componetized.
👍 1

George Lucchese: Do you have any thoughts on componentizing static content (i.e. snippets of documentation, blog posts). I am not sure if that would even be possible with this strategy as we will need other non-display interactions such as search / indexing. It might be that we have a dedicated application for that which surfaces components which can be embedded

Tim Barber: (Sorry for the book...)

I do have some thoughts. I will be documenting them in detail here: https://quip.com/VSTrArzRap49

You can also checkout my comparison of DAIS to Evergreen which alludes to pieces of the solution: https://quip.com/RB9FA6Rw5gax#temp:C:NSK6a40d70feef14710b612bc220

Keep in mind that a contribution is just data matching the contract for a given key. It doesn't have to point to a component. It could easily describe the location and structure of documents in the package. Then these could be consumed to show the docs.

Interactive documents are an important element as well. (examples: [internal link removed: meridian], https://www.typescriptlang.org/play). This along with the static documents could easily be accomplished using contributions and components 

For searchability, It will need some deeper thought, but we can selectively index contributions without too much trouble. (The service already will have a hook to index contributions by their key when packages are updated.

From the search experience perspective, I am thinking about a contribution based search bar that would allow multiple sources to provide search answers for an "omni-bar" type experience. I have a placeholder for this document in diving deeper. (look for "Contribution Based Search Bar" and "Indexing Contributions") 

I think a separate a separate site for documentation makes sense to a point. It may make a good experience to have application specific documentation within the application. Using meridian patterns, this would be a separate top navigation link.

 DAIS itself will have its own extensible documentation site for all its features and the package catalog. Any package in the catalog will be able to publish documents (both static files and interactive components) about their package to the site. This is intended to be engineer facing and not for end users.

George Lucchese: Basically what I am looking for is what is a default solution that we can provide for doing documentation contributions. I dont want each team / service in DA to have to spin up their own unless they have a good reason to or they already have a very solid solution.

Tim Barber: Technology wise, DAIS can do this. You can standup an site that consumes static (and non-static) docs as contributions from as many teams as you want. This can be the same site as digital central or a separate one. The effort required by those teams is very little beyond writing the doc and committing it to their package. Everything else will be automated out of the box.

I think the bigger challenge here is going to be making the experience of the documentation site great. Its pretty easy to organize documentation at scale. The default approach is to have each domain at a top level and break it down from there. However, this runs into at least two issues. 

1. Its difficult to find the right knowledge on cross cutting concepts. Each domain is concerned about itself and each team has varying understandings of how their product fits in the big picture. AWS Docs is a great illustration of this issue.

2. Each persona comes to the site for different purposes, but most of the docs on the site will be irrelevant to that purpose. Relevant docs will be drowned out by irrelevant ones. Generally speaking, Engineers don't care about marketing docs, users don't care about the technical details of creating components, and the managers of users just want a summary of what the product can do for them, just to name a few cases. Yes, each persona may want to deep dive into the others, but generally are interested in totally different things. Meridian does an okay job here with there "for designers", "for developers" sections. 

I don't have great solutions to these issues yet. A lot of experience design work needs to be done. For the time being, I think a top level general docs, followed by a domain by domain breakdown is likely the most scalable approach despite the above issues.

George Lucchese: I agree with all that, I guess what I am trying to figure out is if we need a documentation focused tech solution which is embedded via DAIS. DAIS is not the *documentation solution* in and of itself

Tim Barber: Ah. Yes. I misunderstood the question. That is correct, It has special requirements that would need to be flushed out. Also I think we need to define the scope of what documentation includes. My definition is likely broader than others might be.


### Other Comments

> Thread 1

Kim Stewart: I think we are aligned on Meridian for the DA.com site (from a UX perspective) - Any chance to run the demo on that?

Tim Barber: I haven't done a deep dive on meridian, but on the surface that should be fine. The framework has no preference of control libraries

There may be details that get a little messy and need to be worked through such as meridians expectation that you import the ember fonts at the root component, which wont be happening in a loose application.

---

> Thread 2

Kim Stewart: Could Loose be hosted within Harmony?

Tim Barber: Yes and No. Harmony brings many limiting factors such as restrictions on CSP and CORS settings in the application. That impacts the ability to sideload packages, run tests, and load components from multiple sources. So while the framework would work (you could load additional components from entry points shipped with your own site), pretty much all the benefits of independant packaging and deployment are lost. 

IMO harmony is not a great solution for any website beyond a simple wiki or similar use case. Its just not flexible or scalable enough for any complex scenarios.

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | Wo0nAmQaaz5P |
| Quip doc | uDKtAj6HWqJq |
| Quip doc | 9JlfA6RKZ6VI |
| Quip doc | FfVuA6HWoBW1 |
| Quip doc | VDayAqhucHQX |
| Quip doc | 3mFkAlPWCer0 |
| Quip doc | ouKMAscNCUxE |
| Quip doc | YMQIA3wpMpUV |
| Quip doc | RpSXA0OY59W8 |
| Quip doc | RB9FA6Rw5gax |
| Quip doc | EjtHANU0nwXE |
| Quip doc | 6sSbA50vflrz |
| Quip doc | VSTrArzRap49 |
