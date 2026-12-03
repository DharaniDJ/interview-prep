# Digital Central Federated Documentation Website Tech Strategy

| Field | Value |
|---|---|
| Type | Quip document |
| ID | 8inRAaI20WiA |
| Project | Federated KB (linked) |
| Words | 6844 |
| Depth | 2 |
| Found from | linked from Ub69AXYIF9hK |

## Outline

- Objective
- [💬](#comment-2)Functional Requirements
- [💬](#comment-5)Non Functional Requirements
- [💬](#comment-9)Documentation Usecases and Personas
  - [💬](#comment-12)1. Non-Federated Site With Managed Documentation
  - 2. Non-Federated Site with Documentation in Code
  - [💬](#comment-15)3. Federated Documentation Website
- Risks
- Solution Approach
  - 1. Site Routing
  - 2. Data Ingestion and Processing
  - 3. Standalone Search
- Deep Dives
  - 1. Translating markdown to react usable format
  - 2. Markdown management/storage
  - 3. Server-Side Rendering
  - 4. [💬](#comment-30)Standalone Search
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
  - Comment Thread 28 {#comment-28}
  - Comment Thread 29 {#comment-29}
  - Comment Thread 30 {#comment-30}
  - Other Comments

## Content

## Objective
This document outlines the high-level technical strategy and implementation plan for the Digital Central Federated Documentation website. We focus on critical decisions, technology choices, and essential components for federated documentation delivery. The strategy addresses key dependencies on stakeholders and Digital Acceleration teams fo[💬](#comment-1)r data collection, specifically structured data, and identifies specific use cases targeted for 2025. By providing a clear roadmap, we aim to guide the development and deployment of a federated documentation solution aligned with Digital Central's S-team goals.
​
> This document is not a detailed technical high-level design. It serves as a strategic guide to inform subsequent phases of planning and development, including more detailed architectural and design documents. The decisions with respect to technology choices are two way doors as of now to visualize the in for the scope of work required for the documentation website in relation to the chatbot, would be to leverage the chatbot for search functionality in-lieu of building a standalone search capability for the documentation.Digital Acceleration (DA) provides products and services for business clients in the commerce space. DA serves the needs of client businesses across Amazon through the entire commerce lifecycle, from content ingestion through accounting solutions. DA tools help businesses create and streamline processes and tools to make commerce a seamless experience. With a steep learning curve and fragmented knowledge across multiple systems, business users and internal DA teams struggle to efficiently find and navigate documentation. The proposed federated documentation website will help centralize documentation for DA systems, improve search capabilities, and will serve as an additional source of information for the DC chatbot.
​
---
## [💬](#comment-2)Functional Requirements
* Support for markdown (mdx) file formats and the stored markdown must be translatable into meridian components that can be rendered on the website
* Documentation must be searchable/discoverable through the digital central chatbot as well as the built in documentation search functionality (depending on whether standalone search must be supported)
* Updates to documentation should be able to be done in-line on the website and changes should be reflected automatically without the need for additional deployments
* [💬](#comment-3)[💬](#comment-4)Users should be able to see the freshness of the documentation (last updated) as well as audits (last updated by)
* Support for embedding images and videos
* Link support
* Optional table of contents support
* Support for adding tags to help improve search, indexing, and discoverability
## [💬](#comment-5)Non Functional Requirements
* [💬](#comment-6)[💬](#comment-7)Documentation should be maintainable by non SDEs
* Prioritize data privacy and must maintain isolated systems to store the knowledge libraries. This ensures that sensitive information remains secure and accessible only to authorized users.
* Deliver high accuracy when [💬](#comment-8)searching for documentation, providing reliable and precise answers to user searches
* Be designed for speed, quickly retrieving information from assets with minimal latency enhancing user productivity
* Be frugal with resource utilization by optimizing its usage of AWS resources, minimizing cost spending while delivering optimal performance
---
## [💬](#comment-9)Documentation Usecases and Personas
The user story of the documentation website will greatly depend on the documentation website is hosted and the documentation is manged. This document explores the options in greater detail later in the document, but for simplification, the main strategies that were investigated are:
* A managed documentation store (managed by the DC team) where other DA teams would manage their documentation directly through the website.
1.1. **Managed S3 Storage: **In this approach, markdown documents are stored in S3 and creates/updates are done entirely through the website. Teams would not be required to own any of their own infrastructure.
​
1.2. **Documentation in Code: **In this approach, teams would own code packages that contain their documentation. Changes would be deployed through a shared infrastructure pipeline owned by the DC team. Teams would not be required to own any additional infrastructure.
* [💬](#comment-10)[💬](#comment-11)Federated documentation website, where teams would onboard to the application website in a similar manner to the DC website itself. Applications would be built and maintained entirely by tenant teams.
### [💬](#comment-12)1. Non-Federated Site With Managed Documentation
#### [💬](#comment-13)1.1 As a DA team user, I should be able to:
* Create a new documentation page
* Make changes to the documentation in-line, through the site:
 * Add headers
 * Add text content, with formatting (formatting will be limited to what is supported markdown)
 * Add links
 * Embed images
 * Embed videos
* Add tags to the page to improve search, indexing, and discoverability
#### 1.1 As a new or existing business user of DA, I should be able to:
* Search the documentation and get the most relevant results
* View documentation that I have adequate permissions to view
* See recommended documentation based on previous searches or see a curated view based on most commonly accessed documentation (on the documentation landing page)
### 2. Non-Federated Site with Documentation in Code
#### 2.1 As a DA team user, I should be able to:
* Create a new code package with markdown templates for my documentation
* Once my changes are built and deployed in a shared infrastructure pipeline, I should be able to view my changes on the documentation website.
* Create a new documentation page
* Make changes to the documentation in my code package:
 * Add headers
 * Add text content, with formatting (formatting will be limited to what is supported markdown)
 * Add links
 * Embed images
 * Embed videos
 * Add tags to the page to improve search, indexing, and discoverability
#### 2.1 As a new or existing business user of DA, I should be able to:
* Search the documentation and get the most relevant results
* View documentation that I have adequate permissions to view
* [💬](#comment-14)See recommended documentation based on previous searches or see a curated view based on most commonly accessed documentation (on the documentation landing page)
### [💬](#comment-15)3. Federated Documentation Website
#### 3.1 As a DA team user, I should be able to:
* [💬](#comment-16)Create a new mons route under the documentation website, i.e. `/docs/caspian`
* Build and deploy changes through my own pipeline
* Once my changes are released (feature gating) I should be able to view my documentation on the Federated documentation website
#### 2.1 As a new or existing business user of DA, I should be able to:
* [💬](#comment-17)[💬](#comment-18)Search the documentation and get the most relevant results
* View documentation that I have adequate permissions to view
* See recommended documentation based on previous searches or see a curated view based on most commonly accessed documentation (on the documentation landing page)
---
## Risks
* Documentation storage and implementation is a 1-way door decision. Documentation tools like evergreen for example support managing markdown through code deployments while a more robust system might support storing documentation directly in S3 and using a dynamic routing system to render documentation content, instead of explicitly defining routes in code.
* As the documentation store itself grows, especially within a single rendered page, the potential for increased render latency could be exacerbated. In order to improve render times and overall site performance,[💬](#comment-19) it might be necessary to implement server-side rendering, which will add a lot of additional technical complexity to the federated documentation website.
---
## Solution Approach
### 1. Site Routing
[💬](#comment-20)Inter-site routing will have to be configured in such a way that pathing can be dynamically determined at runtime. This will allow for adding new pages to the documentation store without requiring direct code changes in the documentation website itself. This can be determined based on S3 folder structure. When a new page is created, a correspoding folder will be created in the documentation store S3 bucket. Contents of the folder will include the documentation markdown file and any additional assets that will be required to render the page, such as images or videos.
#### 1.1 Client Side Routing
In a client side routing approach, when a user requests to view a sub-page in the documentation website (a page corresponding to specific documentation) the client side router would fetch the associated resources in the S3 bucket through an API, translate the markdown to a react-usable format (that will allow components to be rendered as Meridian components), and render the content all on the client side. While the API response can be cached client-side, the downside of this approach is that the content would have to be re-processed and re-rendered client side for every request. With pages that have a lot of content and embedded images or videos, there may be degradation in page load time.
#### 1.2 Server-Side Rendering/Routing
In a server side rendering approach, the routing and rendering would all happen service side. When a user requests to view a sub-page in the website, the service side router would fetch the S3 assets, translate the markdown into a react usable format, generate react Meridian components, and then translate the result into raw HTML which would then be served to the client. Given that the documentation will be mostly static, this approach would allow us to to cache the HTML output, which should result in less latency than with the client-side approach. The downside of this approach however, is that it will have additional technical complexity over the client-side approach, and would require the use of dedicated Fargate instance to manage the server side router and [💬](#comment-21)rendering logic.
### 2. Data Ingestion and Processing
[💬](#comment-22)Like with the chatbot, the first step is to identity the current documentation that exists for DA systems. The documentation then needs to be reformatted to makdown (mdx) where required and then stored in the correct S3 folder structure based on the corresponding page that will be rendered in the website.
​
Additional investigation and input from DA stakeholders will be required in order to align on the documentation format, how teams would want to manage their documentation, and what documentation should be moved to the documentation website. Regardless of the approach, markdown will likely have to be a hard requirement but we can investigate alternatives.
### 3. Standalone Search
[💬](#comment-23)Standalone search functionality, semantic search, would be search functionality specific for the documentation itself and would have a reduced scope of data as compared to the chatbot. We will need to determine if we want to maintain separate functionality for that purpose or whether the chatbot should serve as the search mechanism for the documentation. If we determine that we do want separate search functionality, Kendra can be used to search S3 documents.
## Deep Dives
### 1. Translating markdown to react usable format
#### 1.1 React Markdown
The [react-markdown](https://www.npmjs.com/package/react-markdown) library, is a react component library that can be given a string of markdown that will safely render as React Elements. The library supports passing in plugins to change how the markdown is transformed and pass components that will be used instead of normal HTML elements, which will support transforming the output to Meridian components. Example code using a custom component:
​

```
createRoot(document.body).render(  
  <Markdown  
    children={markdown}  
    components={{  
      code(props) {  
        const {children, className, node, ...rest} = props  
        const match = /language-(\w+)/.exec(className || '')  
        return match ? (  
          <SyntaxHighlighter  
            {...rest}  
            PreTag="div"  
            children={String(children).replace(/\n$/, '')}  
            language={match[1]}  
            style={dark}  
          />  
        ) : (  
          <code {...rest} className={className}>  
            {children}  
          </code>  
        )  
      }  
    }}  
  />  
)
```
​
**A major drawback of react-markdown is that it is limited to tags that can be configured in markdown. This means, that alternative display types like cards or other custom components can’t be used. Components are limited to what’s available in markdown formatting, like tables, links, images, etc. In order to support additional components, raw HTML would have to be added to the markdown, similar to how iframes are embedded.**
#### 1.2 Docusaurus
Docusaurus is a **static-site generator**. It builds a **single-page application** with fast client-side navigation, leveraging the full power of **React** to make your site interactive. It provides out-of-the-box **documentation features** but can be used to create **any kind of site** (personal website, product, blog, marketing landing pages, etc).
​
[💬](#comment-24)Strictly speaking, Docusaurus is a static site generator, because there's no server-side runtime, documents are statically rendered to HTML files that are deployed on a CDN, instead of dynamically pre-rendering on each request. This differs from the working model of [Next.js](https://nextjs.org/). More investigation is needed here to assess the feasibility of using fully pre-rendered pages given that the documentation will be able to be dynamically updated. The benefit of the Next.js approach over pre-rendering, is that we can check the freshness of the documentation at request time. If there is not an equivalent process in Docusaurus, we may have to build out additional infrastructure to update the pre-rendered HTML when updates the markdown occur.
​
**One drawback of docusaurus when compared to react-markdown, is that in order to use custom components, users have to wrap their MDX in the corresponding component ****tag** [package PSDochub, file docs/usecases/accept-payments/business-configuration/support.mdx L78]** \(example from paystation documentation which uses docussaurus\). While this is definitely a workable model, it will require Tenant developers to have a deeper understanding of Meridian and other custom components that are provided. In comparison to react-markdown, the component transpilation occurs as part of the markdown formatting and uses regular expression matching, so that users can write pure markdown without needing to expressly define the custom components that should be used.  
**
#### 1.3 Sphinx
[Sphinx](https://www.sphinx-doc.org/en/master/#) is a documentation generator written and used by the Python community. It is written in Python and is also used in other environments. Sphyis converts [reStructuredText](https://en.wikipedia.org/wiki/ReStructuredText) files into HTML websites and other formats, including PDXz, EPub, Texinfo and man.
​
**Sphinx is likely not a viable alternative for content management, because it does not have javascipt/typescript support, so it is not usable with React or Meridian Components.**
#### 1.4 Embedding videos in markdown
**1.4.1 Raw HTML**
​
Markdown supports adding raw HTML as part of the document. In order to support videos, the only way to embed a playable video in the page would be to use an iframe. While this requires a little more technical knowledge than standard markdown, with proper examples/instructions it’s something that a non-technical person could add without too much trouble. Example using the provided embedding HTML from broadcast:

```
<iframe   
  sandbox="allow-scripts allow-popups allow-presentation allow-same-origin"   
  src="[internal video]"   
  loading="lazy"   
  width="682"   
  height="384"   
  style="border:0"   
  allowfullscreen  
></iframe>
```
**1.4.2 Video Thumbnails**
​
If it’s determined that iframes are not the desired approach for embedding videos (either because product doesn’t view it as a hard requirement or embedding HTML in markdown is viewed as too high risk), it is also possible to use redirect links.
Instead of using an iframe, the video is embedded as a thumbnail and then when the user clicks the link it opens the video in a new tab. The thumbnail is embedded just like a standard image, using the markdown bracket syntax: `!\[\]`.
### 2. Markdown management/storage
The other examples of documentation websites we’ve looked at internally, specially evergreen [internal link removed: evergreen.corp] and paystation [internal link removed: docs.paystation], manage markdown documents in code packages. As part of the build process, the markdown is then likely translated into HTML (or some other static, bundled asset) and then the contents are rendered within the site. More investigation is required into what actually goes on under the hood for those products, but what actually happens as part of the build process was not immediately obvious as part of the initial investigations.
​
[💬](#comment-25)The biggest downside to documentation in code, in this context, is that it makes it much harder for PMs or other non-technical team members to manage the documentation.[💬](#comment-26)One of the non-functional requirements for the documentation website is that content should be managed by non-technical staff.
#### 2.1 Document Store in S3
**2.1.1 Managed S3 Store**
​
In this approach, the Digital Central team would own the S3 data store and infrastructure. Changes would most likely be managed entirely through the documentation website, but it would also be possible for tenant teams to setup code packages that would deploy to S3.
​
Benefits:
* Tenant teams would not have to own any infrastructure, which would hopefully help drive adoption
* Deployments would not be required in order for changes to be reflected on the site
* If needed, we could built other mechanisms for creating/editing documents in S3 if teams don’t want to manage create/edits through the site
* Document search should theoretically be easier to implement, since all the documentation would be isolated to a single S3 bucket
Drawbacks:
* If 2PR reviews for changes are required, we would have to build a custom solution for reviewing/approving changes which will add to project scope
* There is less flexibility for Tenant teams that may have custom requirements for their documentation
* The Digital Central team would have to own and maintain all of the infrastructure
**2.1.2 Federated S3 Store**
​
In this approach, Tenant teams would be responsible for building/maintaining their own S3 storage implementations. This would grant Tenant teams more flexibility in managing their documentation at the cost of some additional operational load for setting up and maintaining their document store.
​
Benefits:
* Tenants teams would have more flexibility in how they manage their document storage
Drawbacks:
* Semantic search would be more difficult to build, since it would rely on cross account calls. Latency could be a real issue with this approach
* Federated documentation would likely complicate the process of pre-rendering/pre-building the documentation when the application is compiled. This approach might make using frameworks like Docussaurus more difficult and might force us into using a client-side routing approach or would require Tenant teams to use some form of SSR within their tech stacks
#### [💬](#comment-27)2.2 Documentation in Code
**2.2.1 Shared Documentation Code Package  
**
​
In this approach, documentation would be managed in a single code repository. Tenant teams would be required to make changes directly to the code package and the Digital Central team would be responsible for reviews and maintaining the code package and it’s pipeline.
​
Benefits;
* Tenant teams would not have to own any infrastructure, which would hopefully help drive adoption
* This approach has a built in review process as part of release process and deltas can be easily viewed on [code browser page]
Drawbacks:
* [💬](#comment-28)[💬](#comment-29)If there is an issue with a deployment, it would potentially block other teams from merging their changes
* It might be difficult to manage the code package over time as more documentation is added
* The review burden would fall primarily on the Digital Central team
​
**2.2.2 Tenant Owned Code Packages**
​
In this approach, Tenant teams would setup their own code packages for their documentation. Packages would then be built into a single versionset and either pre-compiled into HTML as part of the build process in the infrastructure pipeline for the website or documentation would be deployed to S3 through the same pipeline.
​
Benefits:
* Teams would have more ownership over their documentation
* The review burden would fall to Tenant teams instead of the Digital Central team
* Managing team specific documentation in separate code packages should in theory be easier to manage than in a single, shared repository
Drawbacks:
* If there are build issues, it would potentially block other teams from merging their changes if the shared pipeline becomes blocked
* Tenant teams would have to own some infrastructure and some teams may not want to
* Building out the search capability will likely be much more difficult, especially if Tenant teams are not storing their documentation in S3
#### 2.3 Federated Documentation Websites
Another approach that we could take to managing the documentation website, would be to build it in a completely Federated manner. With the other strategies, the Digital Central team would own the infrastructure that hosts/renders the documentation website, but with a Federated approach, Tenant teams would own their own infrastructure. Routing would then be primarily handled through Mons and the only shared infrastructure that the Digital Central team would need to own would be the documentation website landing page and the search functionality.
​
Benefits:
* This is by far the most flexible/customizable solution, especially if Tenant teams have very bespoke requirements for their documentation
* The Digital Central team would not have to own as much infrastructure and Tenant teams would largely be responsible for their own operations
Drawbacks:
* This approach, at least in the short term, might have a lot of pushback if Tenant teams do not want to be responsible for hosting their documentation website
* Building out the search capability will likely be much more difficult, especially if Tenant teams are not storing their documentation in S3
* It will be much hard to enforce standard practices/UX for documentation websites, as the Digital Central team will have less oversight over federated applications and fewer enforcement mechanisms
### 3. Server-Side Rendering
React server [components](https://react.dev/reference/rsc/server-components#server-components-with-a-server) are rendered ahead of time, before bundling occurs, in an an environment separate from the client application. Server components can either be built once at build time or they can be run for each new incoming web request. When coupled with [Next.js](https://nextjs.org/), which has native support for server components, routing and component rendering can all be handled by the next.js server.
#### 3.1 Dynamic Routing
When segment names are not expressly known ahead of time and routes need to be constructed using dynamic data, Next.js provides support for Dynamic Segments that are filled in at request time or pre-rendered at build time. For example,
the documentation website could have the following route `features/documentation/\[slug\]/page.js` where `\[slug\]` is the Dynamic Segment for the documentation page.

```
export default async function Page({  
  params,  
}: {  
  params: Promise<{ slug: string }>  
}) {  
  const slug = (await params).slug  
  return <div>My Post: {slug}</div>  
}
```
When that is combined with the `generateStaticParams` function provided by Next.js, it is possible to scan the contents of the documentation S3 folder for all of the configured pages, and map those pages to routes, i.e.:
​

```
export async function generateStaticParams() {  
  const folders = await getS3DocumentFolders();  
    
  return folders.map((folder) => ({  
    slug: folder.slug,  
  }))  
}
```
#### 3.2 Caching
Next.js supports incremental static regeneration (ISR), which enables updating static content without rebuilding the entire site. An example of how a page request with ISR would work:
* During the next build, all the documentation pages are generated
* All the requests made to the pages are cached
* When a page is requested, if it’s the first time since server build, the fetch function checks the last time the S3 documents have been updated and records the time stamp
* For each subsequent request, the last updated timestamp is re-checked and if there is no delta, the cached resources returned
* If the S3 resources have been updated, the the cache is invalided and a new version of the page is generated in the background
* Once the page has been generated successfully, the new page will be displayed and the cache is updated
### 4. [💬](#comment-30)Standalone Search
Amazon Kendra  [internal link removed: aws](KB) is a fully managed service that uses natural language processing and advanced machine learning algorithms to provide semantic search capabilities based on indexed documents and search queries. It provides the Retrieval API that was specifically design to work with LLMs as part of RAG workflow. Kendra requires less integration effort and provides better infrastructure-as-code support than its alternatives. Kendra, under the hood, utilizes a different approach than vector embedding for document storage. Another primary benefit of Kendra, is that it will work out of the box with mdx and S3.


## Comments

### Comment Thread 1 {#comment-1}

> r data collection,

Rainy Jain: Can we call out here only unstructured data collection?

### Comment Thread 2 {#comment-2}

> Functional Requirements

Bhubaneswar Bisi: Lets move this up .. after objective

### Comment Thread 3 {#comment-3}

> Users should be able to see the freshness of the documentation (last updated) as well as audits (last updated by)

Rainy Jain: Lets also add audits on updates.

Kyle Short: Added

### Comment Thread 4 {#comment-4}

> Users should be able to see the freshness of the documentation (last updated) as well as audits (last updated by)

Rainy Jain: Lets also add audits on updates.

Kyle Short: Added

### Comment Thread 5 {#comment-5}

> Non Functional Requirements

Prashant Brahme: Something about blast radius in case of outages/deployment failures?

Rainy Jain: +1 also we can asses if we can find some solutions which build and deploy only the changes and not all folders/packages

### Comment Thread 6 {#comment-6}

> Documentation should be maintainable by non SDEs

Rainy Jain: For PMs, how confident we are with need for no deployments and reviews vs otherwise.

Kyle Short: If we fully adopt the amazon wiki model, then there wouldn't be a requirement for 2PR reviews. With that said though, if there is a concern with this approach, we could build our own with a preview mechanism. In that approach we would stage changes in a preview document, separate from the live document, and then in order to promote the preview, another authorized user would have to review/approve the preview at which point the preview would overwrite the live document

Rainy Jain: Agree. Lets have it a discussion with PMs because wiki audience and documentation website audience is different as accuracy is important in our case and no review would mean the admins who update are the documentations can be trusted for content by customers and the number of such admins is limited to avoid updates and churn.
👍 1

### Comment Thread 7 {#comment-7}

> Documentation should be maintainable by non SDEs

Rainy Jain: For PMs, how confident we are with need for no deployments and reviews vs otherwise.

Kyle Short: If we fully adopt the amazon wiki model, then there wouldn't be a requirement for 2PR reviews. With that said though, if there is a concern with this approach, we could build our own with a preview mechanism. In that approach we would stage changes in a preview document, separate from the live document, and then in order to promote the preview, another authorized user would have to review/approve the preview at which point the preview would overwrite the live document

Rainy Jain: Agree. Lets have it a discussion with PMs because wiki audience and documentation website audience is different as accuracy is important in our case and no review would mean the admins who update are the documentations can be trusted for content by customers and the number of such admins is limited to avoid updates and churn.
👍 1

### Comment Thread 8 {#comment-8}

> searching for documentation

Bhubaneswar Bisi: whats the medium of this search ? Or we are planning to use the chatbot for this

Kyle Short: Yeah, that's another thing we need from product. Standalone search was included in-case product determines they want separate search functionality just for the documentation (separate from chatbot)

### Comment Thread 9 {#comment-9}

> Documentation Usecases and Personas

Bhubaneswar Bisi: Hoping all these personas are options explored. Are we planning to support all ?

Kyle Short: These are options explored. The functional/non-functional requirements will end up dictating which approach we end up using. Since we didn't have requirements from product before writing the doc, we opted to explore multiple different solutions

Bhubaneswar Bisi: Got you thanks .. I hope we will also add the pros/cons for each options and add a recommendation .

Kyle Short: There are some more pro-cons later on in the Deep Dives section
👍 1

### Comment Thread 10 {#comment-10}

> Federated documentation website, where teams would onboard to the application website in a similar manner to the DC website itself. Applications would be built and maintained entirely by tenant teams.

Sriram Thirunagari Parthasarathi: In this option, would be the data be managed by the team seperately ?

Kyle Short: It would be a centralized document store that we would own, instead of Tenants

### Comment Thread 11 {#comment-11}

> Federated documentation website, where teams would onboard to the application website in a similar manner to the DC website itself. Applications would be built and maintained entirely by tenant teams.

Sriram Thirunagari Parthasarathi: In this option, would be the data be managed by the team seperately ?

Kyle Short: It would be a centralized document store that we would own, instead of Tenants

### Comment Thread 12 {#comment-12}

> 1. Non-Federated Site With Managed Documentation

Prashant Brahme: Just curious if we didn't get any functional/non-functional requirements from Hesham? That would help us make a decision. 

Here, we have to define 2 sets of requirements for our options
👍 1

Kyle Short: Yeah, so far we haven't received any functional requirements from Hesham so we're kind of winging it in this document

### Comment Thread 13 {#comment-13}

> 1.1 As a DA team user, I should be able to:

Rainy Jain: For product stakeholders, can we also carve a user story assuming the usecase 1/where admins update the code files similar to paystation website or 2/ manage their own website for documentation with federation with documentation.dc

### Comment Thread 14 {#comment-14}

> See recommended documentation based on previous searches or see a curated view based on most commonly accessed documentation (on the documentation landing page)

Nitish Sekar: This use case isn't actually addressed in the tech strategy, irrespective of whether the website is federated or not.

Kyle Short: Yeah, fair callout. This is tangentially related to the search functionality/metrics that would need to be implemented. I can add some more information in the deep dives

Nitish Sekar: Ya, and if this is an actual requirement, we'd need to explicitly account for this effort.

Kyle Short: Yeah agreed. I think the major takeaway so far is that we really need product feedback
👍 1

### Comment Thread 15 {#comment-15}

> 3. Federated Documentation Website

Prashant Brahme: If we know already, I would love to see which options are being used by the popular docs websites within Amazon

Rainy Jain: Builderhub uses federation, Paystation uses one single code package for all docs.

Nitish Sekar: AAPI contracts use a single contract package, though the APIs are technically federated

Rainy Jain: I see lot of overlap of our usecase and scale with Paystation and would like to explore if we can directly refer to their decisions if they fir our usecase. Although this would be a one way door decision to go with no federated websites, we would be able to deliver MLP and asses the usability metrics along with the impact.

Kyle Short: Yeah, the only downside to the in-code approach is that there may be more resistance from DA teams to adopt if they don't want to own any infrastructure. But I agree, I think the paystation model would likely fit our usecase the best (as far as what I've seen)

### Comment Thread 16 {#comment-16}

> Create a new mons route

Nitish Sekar: NIT: I wouldn't call out configuring a mons route for federated docs until we've looked into all potential solutions and identified Mons as the preferred way to federate. Otherwise this would be misleading.
👍 1

Kyle Short: Fair callout - since the initial scope of the document didn't include Federation, I wanted to include a possible solution, but I agree we need to investigate further how we would want to manage federation in this context.

### Comment Thread 17 {#comment-17}

> Search the documentation and get the most relevant results

Sriram Thirunagari Parthasarathi: I think in federated website the DA user would be only be able to search specific to that system correct this would not be a centralized documentation search across all DA systems onboarded under DC.

Kyle Short: That would be one approach, to have domain specific search that Tenant teams would have to implement. The problem with that though, is that if a user is searching for specific documentation and they don't know where to look, they may have more difficulty finding the correct Federated documentation
👍 1

### Comment Thread 18 {#comment-18}

> Search the documentation and get the most relevant results

Sriram Thirunagari Parthasarathi: I think in federated website the DA user would be only be able to search specific to that system correct this would not be a centralized documentation search across all DA systems onboarded under DC.

Kyle Short: That would be one approach, to have domain specific search that Tenant teams would have to implement. The problem with that though, is that if a user is searching for specific documentation and they don't know where to look, they may have more difficulty finding the correct Federated documentation
👍 1

### Comment Thread 19 {#comment-19}

> it might be necessary to implement server-side rendering, which will add a lot of additional technical complexity to the federated documentation website.

Rainy Jain: For PMs, this decision would also depend on the number of pages, for say 50 DA tools we anticipate in future based on the numbers we have it currently. An exercise to get current estimated number of service docs, UI tool onboarding docs, API docs in DA would help us make these estimations better.

### Comment Thread 20 {#comment-20}

> Inter-site routing will have to be configured in such a way that pathing can be dynamically determined at runtime. This will allow for adding new pages to the documentation store without requiring direct code changes in the documentation website itself. This can be determined based on S3 folder structure. When a new page is created, a correspoding folder will be created in the documentation store S3 bucket. Contents of the folder will include the documentation markdown file and any additional assets that will be required to render the page, such as images or videos.

Rainy Jain: To add a new route or page we would need DC onboarding? Also updated content must be present in S3 and hence the updates would depend on deployments. Is this understanding correct

Kyle Short: If we enable document creation directly through the website (along the lines of how amazon wiki works) then no deployment would be necessary. The create function would add a new folder in S3 and a templated markdown file to the folder. So no deployment necessary. Then routing would be dynamically generated.

Depending on how we setup the documentation landing page though, that may require deployments (or not) but we would own that work not other DA teams, at least for the short term to drive usership.
👍 1

### Comment Thread 21 {#comment-21}

> rendering logic

Rainy Jain: Also API GW has 10 MB response size limit.
👍 1

Kyle Short: That's also a very god point

### Comment Thread 22 {#comment-22}

> Like with the chatbot, the first step is to identity the current documentation that exists for DA systems. The documentation then needs to be reformatted to makdown (mdx) where required and then stored in the correct S3 folder structure based on the corresponding page that will be rendered in the website.

Rainy Jain: For PMs, a callout here is we might need additional help from current DA PMs, SDMs or Devs to create a documentation in format as per DA guidelines. We can also discuss if the guidelines similar to Builderhub or Paystation fit well for DA tools. Might need DA-wide consensus and study of existing docs to drill down on what documents should be a part of documentation website for new or existing DA users.

Kyle Short: Agreed, will add

### Comment Thread 23 {#comment-23}

> Standalone search functionality, semantic search,  would be search functionality specific for the documentation itself and would have a reduced scope of data as compared to the chatbot. We will need to determine if we want to maintain separate functionality for that purpose or whether the chatbot should serve as the search mechanism for the documentation. If we determine that we do want separate search functionality, Kendra can be used to search S3 documents.

Rainy Jain: Lets call out we are talking about semantic search here

### Comment Thread 24 {#comment-24}

> Strictly speaking, Docusaurus is a static site generator, because there's no server-side runtime, documents are statically rendered to HTML files that are deployed on a CDN, instead of dynamically pre-rendering on each request. This differs from the working model of Next.js. More investigation is needed here to assess the feasibility of using fully pre-rendered pages given that the documentation will be able to be dynamically updated. The benefit of the Next.js approach over pre-rendering, is that we can check the freshness of the documentation at request time. If there is not an equivalent process in Docusaurus, we may have to build out additional infrastructure to update the pre-rendered HTML when updates the markdown occur.

Rainy Jain: Audits might be tricky too.

### Comment Thread 25 {#comment-25}

> The biggest downside to documentation in code, in this context, is that it makes it much harder for PMs or other non-technical team members to manage the documentation.

Rainy Jain: Lets break this down to documentation update in code package vs editing the page on same or different documentation website.

### Comment Thread 26 {#comment-26}

> One of the non-functional requirements for the documentation website is that content should be managed by non-technical staff.

Prashant Brahme: Considering north star, would a hybrid model ever be feasible?

I'm guessing it would be tricky keeping things in sync. Code and S3

Rainy Jain: Yes, we might have to go with either and have some mechanism to update one store only by DC team.

Kyle Short: As long as we restrict direct writes to S3 and ensure that code is the source of truth, we'd likely be okay but it's definitely a fair callout

### Comment Thread 27 {#comment-27}

> 2.2 Documentation in Code

Sriram Thirunagari Parthasarathi: Also one thing to consider here is that the storage for this documentation should also be compatible for the chatbot integration as well ?

Kyle Short: yes, I think that's called out later in the doc in the deep dives for the storage options. We'd likely want documentation stored in S3 to work with Kendra/chatbot

Sriram Thirunagari Parthasarathi: Got it, have you explored options where you use code package for maintaining but this could be ingested to S3 via pipeline deployment etc.

Kyle Short: Yeah, I think that is a potential option. I haven't explored the feasibility, but we can investigate if that's something other teams have solved for.

### Comment Thread 28 {#comment-28}

> If there is an issue with a deployment, it would potentially block other teams from merging their changes

Prashant Brahme: I remember this being called out in some previous review

Kyle Short: I know it was part of the initial justification for DAIS (and Federation in general)

### Comment Thread 29 {#comment-29}

> If there is an issue with a deployment, it would potentially block other teams from merging their changes

Prashant Brahme: I remember this being called out in some previous review

Kyle Short: I know it was part of the initial justification for DAIS (and Federation in general)

### Comment Thread 30 {#comment-30}

> Standalone Search

Nitish Sekar: I think one data point missing that would help with the discussion with PMs is the feasibility of standalone search via Kendra for non-federated documentation vs federated. Because federation is the first requirement we need PMs to clarify.

Kyle Short: Yeah agreed. I think it's somewhat covered in the benefits/drawbacks analysis but it definitely requires more investigation


### Other Comments

> Thread 1

Rainy Jain: As a platform team we would still need to manage the additional infrastructure to handle federation. Teams might have to manage additional infra, however the update mechanisms I believe would still be the same.

## Links found

| Kind | ID or name |
|---|---|
| Package | PSDochub |
