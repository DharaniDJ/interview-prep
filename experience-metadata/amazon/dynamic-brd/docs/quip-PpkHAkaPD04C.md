# Federation One \(F1\)

| Field | Value |
|---|---|
| Type | Quip document |
| ID | PpkHAkaPD04C |
| Project | Federated KB / Dynamic BRD (linked) |
| Words | 7354 |
| Depth | 2 |
| Found from | linked from 00UGAPIaaEmw, U271ABIEVclF |

## Outline

- Historic Code Velocity
- Registry as a Service \(Option 1\)
- Registry as a Package \(Option 2\)
- Static Run-Time Integration \(Option 1\)
- Dynamic Run-Time Integration \(Option 2\) - Recommended
  - Dynamically Loaded Federated Components
  - Type Checking Dynamically Loaded Federated Components
  - Loading Scripts at Run Time
- Service Worker with Manifest Registry
- Fixed URI / Mutable Assets \(Option 1\)
- Hash URI with a manifest / Immutable \(Option 2\) - Recommended
- Semantic Version URIs / Immutable? \(Option 3\)
- Latency
- Success
- CSS Modules \(Option 1\) - Recommended
  - Webpack’s css-loader hashing
- CSS selector prefixes \(Option 2\)
- Custom Elements \(Option 3\)
- Failing gracefully
- Error Types
- Recovering
- Alarming and Rollback
- Availability

## Content

Federation of the Marathon 1x1  [package MarathonWebsite]front end.
# Background
Within 1x1, Selling Partners have experiences for Image Management, Variations, Handmade, SPH, Seller University, and LOSG. There are additional teams that would like to have a 1x1 experience but don’t. The teams that drive experiences with 1x1 span many VPs and Directors. In 2021, 20+ developers contributed code to 1x1, leading to long times (~2 weeks) to get code from code review complete to launched in production. As the 1x1 needs support from more developers due to an increased feature list, the number of developers that can work in parallel needs to scale.
​
This architecture will separate features (i.e. Images) into their own distinct packages that can be independently deployed and tested. This will allow a team like Imaging to own their own experience, same with Handmade, etc. There will be a design review shortly on the architectural changes for Marathon.
​
The state of the MarathonWebsite code base is “Unconventional/Charming/Interesting/Quirky/ClapClap Code” at its best. It is challenging for developers to efficiently contribute or innovate and multiple developers on the SPSX team have expressed dissatisfaction working on this code base.
​
The MarathonWebsite front end code is also highly likely to be responsible for a large amount of the latency reported (intentionally vague—this is based on reporting in the Spectrometer Latency/Overview/Browser Performance tab and investigations documented in SPSXMedeaForm and MarathonWebsite Proposals [Quip doc uOJSAafqqKIC]).
​
The FederationOne design is intended to:
* Provide autonomy to teams owning features on the Marathon 1x1 experience.
* Allow the SPSX team to isolate portions of the Marathon 1x1 monolith in order to rebuild or refactor them.
​
# Requirements
* Independent Release Cycles - A feature team should control their own release cycles. They should not have to coordinate deployments with other teams.
* Styles - Federated Components should support CSS in development and production
* Translations - Federated Components should allow translations in an idiomatic method (following katal / sellercentral conventions)
* Communicate - Teams need a way to react to state changes in other frontends.
* Testing - We need to be able to test our frontends in isolation and integration.
* Measure
 * Latency - Measure latency of new teams
 * Success - We need to be able to measure success of Federated Components released
* Experiment
 * 50% 2 weeks
 * Time to list
* Encapsulated - Don’t share a runtime, even if all teams use the same framework. Build independent apps that are self contained. Don’t rely on shared state or global variables. On the flip side, features should not be able to affect parts of the page outside of their scope.
* Resilient - One feature does not cause the entire app to go down.
* Consistent UI - The frontend should have a consistent experience across features and pages.
* Performance - CTCI / Latency / Asset Size / Need to transfer their app artifacts over the network to a user's browser.
​
# Out-of-scope
* Backend API modifications to Marathon 1x1
* Development for specific Federated Components
# Code Velocity Goals
Improve code Velocity.
​
* Average CR Total Duration: -20%
* p50 CR Total Duration: -20%
* Average Pipelines Total Deploy: -20%
​
## Historic Code Velocity
* Average CR Total Duration: 3 days
* p50 CR Total Duration: 0.8 days
* Average Pipelines Deploy Time: 1336 minutes
​
**Craig Maas \(maasc\) Code Velocity**
Dates: 4/6/21-4/6/22
CR Count: 2,569  
Source: quicksight [internal link removed: us-east-1.quicksight.aws]
|p|Revisions per CR|Days Total Duration|Days to 1st Approval|Days to 1st Comment|
|---|---|---|---|---|
|p50|2|0.8|0.13|0.15|
|p90|4|7.2|4.3|2.5|
|p98|5|18.9|12|6.7|
|max|8|175|65.3|65.3|
|avg|2.6|3|1.5|0.9|

​
**MarathonWebsite \(pipeline\) Deployments**
Dates: 1/6/22-4/6/22
Source: pipelines [pipeline MarathonWebsite]
|​|Packaging|Beta|Gamma|Prod-FE|Prod-EU|Prod-NA|Totals (minutes)|
|---|---|---|---|---|---|---|---|
|Promotions|102|101|150|33|30|27|​|
|Avg Time Waiting (hours)|0|0|0|2|2|2|360|
|Avg Deploy Time (minutes)|1|3|3|3|3|3|16|
|Avg Time to Approve (hours)|2|6|8|0|0|0|960|
|Total Deploy (minutes)|121|363|483|123|123|123|1336|
|Testing Avg Runtime (hours)|​|3|9|​|​|​|720|
|Testing Avg Time to Fix (days)|​|4|2|​|​|​|8640|
|Total (minutes)|121|6303|3903|123|123|123|12486136|

|​|Versionset|
|---|---|
|Avg Time to Approve (hours)|1|
|Builds|25|
|Avg Build Waiting (days)|2|
|Avg Build Time (minutes)|11|

​
# Glossary
* **Micro Frontends**: The idea behind Micro Frontends is to think about a website or web app as a composition of features which are owned by independent teams. Each team has a distinct area of business or mission it cares about and specializes in. A team is cross functional and develops its features end-to-end, from database to user interface.
* **Module Federation**: Multiple separate builds should form a single application. These separate builds should not have dependencies between each other, so they can be developed and deployed individually. Module Federation aims to solve the sharing of modules in a distributed system, by shipping those critical shared pieces as macro or as micro as you would like. It does this by pulling them out of the the build pipeline and out of your apps.
* **Federated Component \[Provider\]**: A Federated Component is the federated front end that interacts with a backend api all owned, end-to-end, by a single team. Multiple Federated Components can be composed into a single application view. Federated Components consist of the required JavaScript, CSS and HTML needed to render a feature in isolation or within a host application. They are valid NPM packages that are packaged and deployed to S3 and consumed through Cloudfront.
* **Host Application \[Consumer\]**: A host is an artifact that can be loaded cold. Typically, the one that usually initializes from the window.onload event. A host app contains all the typical features from a Single Page Application (SPA), or Server Side Rendered (SSR) app, such as Horizonte. It loads all the initial chunks, boots the app and renders what the user will see first. _MarathonWebsite_ is the Host Application in the context of this document.
* **Consumer**: In the context of the front end, a consumer is either a host application (MarathonWebsite) or a Federated Component that interfaces with another Federated Component from within a single page view.
* **Provider**: Federated Components are the providers.
* **Chassis**: A container supplied to providers as a build dependency. Updates must be coordinated due to it being a build dependency but can be used to provided common utilities, such as access to a messaging hub or error handling.
* **Contract**: A contract is formed whenever a consumer couples to the interface of a component to make use of its behavior. For frontends, this contract consists of expectations of how the frontend is composed within a product experience, the structure of custom events published during user-initiated state changes, browser support, encapsulation, and performance.
* **Runtime**: In the context of this document, “runtime” specifically refers to code executed in the browser, from a customers device. It is often used to distinguish integrations done in the browser from integrations done at build time.
* **Build time**: A large amount of functionality described in this document will be executed during various build stages of Federated Components. JavaScript that is executed in a browser must be: transpiled, bundled, minified and obfuscated.
* **Registry**: Federated Components are discovered and published to a registry. The Federated Component registry allows consumers to preview Federated Components, cycle through versions, and read through documentation related to a Federated Component.
* **Manifest**: A map that points a Federated Component namespace to actual endpoints.
* **MarathonWebsite**: [wiki: SPSX / BUILT / SPIL / Ownership / Marathon]
* **Marathon1x1**: Horizonte Host for MarathonWebsite.
* **LOSG**: The goal of this project is to expand the capabilities of the regional experience. We will be revamping and expanding the UI, listing across onboarded marketplaces in multiple regions worldwide, and providing a seamless updating of prices globally.
* `@amzn/federation-one-consumer` - Utilities for Federated Component Consumers
* `@amzn/federation-one-provider` - Utilities for Federated Components
* `@amzn/federation-one-host` - Utilities for Host Application
* `@amzn/federation-one` - All of the above
​
​
​
# Overview
[image: federation-one-MFE-overview.drawio.png]​
​
​
[image: micro-frontends-collection-Frontend.drawio.png]​
​
Diagram depicting the deployments of LOSG as a Federated Component and Marathon as the Application Host. When LOSG is deployed to S3, a Lambda generates a Manifest Registry file that Marathon can use to load the latest assets.
​
​
# Discoverable
[image: federation-one-Federated-Concrete-LOSG.drawio.png]How are Federated Components discovered by consumers? How are events that are exposed by Federated Components discovered by other Federated Component consumers?
## Registry as a Service \(Option 1\)
A federated service would allow Federated Component providers to register a namespace, expose public APIs for consumers, and release new changes autonomously. Consumers can discover available Federated Components for consumption by browsing through the registry website.
[image: no caption]Video: registry-publish.mov [image or file in Quip]_This video demonstrates a prototype registry publish and discover. Note that “combee” refers to the federation service built for an IR2 hackathon submission \(full video available here [internal video]\)._
## Registry as a Package \(Option 2\)
This effort can be reduced by using a simple npm package in brazil that acts as the main registry. Since providers are not frequently onboarding in the immediate future, a simple peer review process should be sufficient.

```
module.exports = {  
  prod: {  
    "app1": "https://cloudfront.net/prod/app1/remoteEntry.js",  
    "app2": "https://cloudfront.net/prod/app2/remoteEntry.js",  
  },  
  beta: {  
    "app1": "https://cloudfront.net/beta/app1/remoteEntry.js",  
    "app2": "https://cloudfront.net/beta/app2/remoteEntry.js",  
  }  
};
```
This could be a build dependency or used at run-time depending on the integration method.
# Integrations
Two possibilities for integration are available:
* Static Run-Time Integration
* Dynamic Run-Time Integration
Both integrations affect two parts of the code / integration:
* Register: Federated Component endpoints must be registered in order to be loading into the browser for usage
* Usage: Federated Components are instantiated in the code base where they are invoked
Combinations of integration approaches at each point are possible.
​
## Static Run-Time Integration \(Option 1\)
This approach follows most of the webpack module-federation happy-path by declaring the registry values in the webpack config. This is fairly easy to implement will likely be more future proof. The downside is that it requires we use the registry at build time which makes it difficult to onboard new Federated Component providers.
​
It will be behind a webpack plugin that makes Federated Components discoverable and registers common shared libraries (react, etc) in addition to other common configurations.
​
app-consumer/webpack.config.js

```
new ModuleFederationPlugin({  
  name: "host",  
  remotes: {  
    // Used to provide additional common depenendencies  
    libs: "libs@http://localhost:8010/remoteEntry.js",  
    "app1": "app1@http://localhost:8011/remoteEntry.js",  
    "app2": "app2@http://localhost:8012/remoteEntry.js",  
  },  
  shared: {  
    react: {singleton: true, eager: true},  
    "react-dom": {singleton: true, eager: true},  
  },  
}),
```
app-consumer/src

```
  
// index.js  
  
import('./bootstrap')  
  
// bootstrap.js  
  
ReactDOM.render(...)  
  
// App.js  
import React from 'react';  
import App1 from 'app1/App';  
import App2 from 'app2/App';  
  
  
const App: React.FC = () => {  
  return (  
    <div>  
      <App1 foo={1} />  
      <App2 />  
    </div>  
  );  
};
```
Or can do this:

```
// This will work without bootstrapping  
const App1 = React.lazy(() => import("app1/App"));  
  
<React.Suspense loading={loading...}>  
  <App1 />  
</React.Suspense>  

```
_Basically, need to wrap your app in a promise to make these work._
​
## Dynamic Run-Time Integration \(Option 2\) - Recommended
This approach requires using low-level webpack apis and doing a little “magic” but the POC is working. It would allow for a registry to managed as a service and make onboarding new Federated Components faster than the static integration.
### Dynamically Loaded Federated Components
Using some of the lower-level webpack / module-federation apis we can dynamically import Federated Components using a single component. This component is owned by the consumer application and can be used provide utilities, such as error handling, around components without them having to take a dependency. This demonstration does not leverage the registry but could use it as a means for any additional context for components.

```
import React from 'react';  
  
function loadFederated Component(scope: string, moduleName = './App') {  
  return async () => {  
    // Initializes the share scope. This fills it with known provided modules from this build and all remotes  
    // @ts-expect-error  
    await __webpack_init_sharing__("default");  
    const container = (window as any)[scope]; // or get the container somewhere else  
    // Initialize the container, it may provide shared modules  
    // @ts-expect-error  
    await container.init(__webpack_share_scopes__.default);  
    // Might require all modules use a common module name  
    // or can get from registry  
    const factory = await (window as any)[scope].get(moduleName);  
    const Module = factory();  
    return Module;  
  };  
}  
  
const Federated Component: React.FC<{namespace: string, [prop: string]: any}> = ({namespace, ...props}) => {  
  const Component = React.lazy(  
    loadComponent(namespace, './App')  
  );  
  return (  
    <React.Suspense fallback="loading...">  
      <Component {...props} />  
    </React.Suspense>  
  )  
}
```
​
###  Type Checking Dynamically Loaded Federated Components
By using the Load Federated Component approach, we lose some of the type checking provided when we imported the Federated Components in the Chassis approach. This can be addressed by overloading the Federated Component props with props from each Federated Component. This would require a utility but the result would output to something such as:
​

```
const Federated Component: React.FC<  
  | {namespace: 'app1', foo: number}  
  | {namespace: 'app2'}  
  | {namespace: 'gituser', username: string}  
> = ({namespace, ...props}) => {  
  const Component = React.lazy(  
    loadComponent(namespace, './App')  
  );  
  return (  
    <React.Suspense fallback="loading...">  
      <Component {...props} />  
    </React.Suspense>  
  )  
}
```
​
[image: Screen Shot 2021-11-24 at 7.43.28 AM.png]​
### Loading Scripts at Run Time
Rather than declaring these in the webpack.config.js file, Federated Components can be dynamically imported by simply appending script tags to document.
​

```
const useDynamicScript = (args) => {  
  const [ready, setReady] = React.useState(false);  
  const [failed, setFailed] = React.useState(false);  
  
  React.useEffect(() => {  
    if (!args.url) {  
      return;  
    }  
  
    const element = document.createElement("script");  
  
    element.src = args.url;  
    element.type = "text/javascript";  
    element.async = true;  
  
    setReady(false);  
    setFailed(false);  
  
    element.onload = () => {  
      console.log(`Dynamic Script Loaded: ${args.url}`);  
      setReady(true);  
    };  
  
    element.onerror = () => {  
      console.error(`Dynamic Script Error: ${args.url}`);  
      setReady(false);  
      setFailed(true);  
    };  
  
    document.head.appendChild(element);  
  
    return () => {  
      console.log(`Dynamic Script Removed: ${args.url}`);  
      document.head.removeChild(element);  
    };  
  }, [args.url]);  
  
  return {  
    ready,  
    failed,  
  };  
};
```
​
​
# Manifest loading of Federated Components
[image: federated-1x1-sequence-initial-load.png]_Manifest loading of Federated Components: After the Consuming Host Application is loaded from the host server in the initial response, the manifest.json is requested and used to map requests for the Federated Component assets and data \(Diagram Source\) [internal link removed: wsd.aka]._
​
## Service Worker with Manifest Registry
Dynamically loading Federated Components at run-time adds latency to the loading of said components. This is because a registry manifest must be loaded before the assets of a Federated Component can be requested. To mitigate this, we can use a service worker for managing the manifest registry. A service worker acts as middleware between the browser and the network. It can intercept and modify any network traffic and operates on a separate thread. Service workers offer multiple latency benefits and are ideal for managing a manifest of assets:
* They allow for long-term caching of the “/” page (index.html) by moving ownership of the manifest logic to the service worker. Since the manifest is in charge of pointing to the latest version of an immutable asset, it can’t be cached and prevents the caching of its owner, the “/” page (normally in index.html in the form of `<script src=".../asset.13iskjhf.js" />`). By moving the manifest logic to a service worker, the service worker can tell the “index.html” page if it needs to change or if assets have been updated.
* It opens possibilities for much more control over caching. Several caching strategies become available with service works, for example, the “cache first then network” strategy always loads assets from the cache but checks in the background for the newer releases. If a new release exists, those assets are downloaded in the background and then loaded at the next session. Optionally a flashbar can be displayed prompting users to refresh this page.
[image: no caption]Video: service-worker-lifecycle.mov [image or file in Quip]_**Service Worker Lifecycle**: The service worker is 1. downloaded 2. installed 3. activated. Once activated, it remains activated during subsequent visits. When there is a new release a new service worker is downloaded and installed during the next visit but remains in “waiting” until the customer ends the session \(closes their browser\) and visits the page again. At this time the new service worker is activated without downloading._
​
​
# MarathonWebsite Integration
Integration with the **MarathonWebsite** package is as minimal as possible.
​
The `<FederationProvider>` component is imported and placed at the top of the React tree around the rest of the Marathon application.

```
import {FederationProvider} from '@amzn/federation-one';  
  
ReactDOM.render(  
  <FederationProvider>  
    <Provider store={store}>  
      <AppRouter />  
    </Provider>,  
  </FederationProvider>  
  mountNode  
);
```
_MarathonWebsite/src/index.tsx_
​
​
​
Federated components are integrated with the `<FederationComponent>`:
​

```
import {FederationComponent} from '@amzn/federation-one';  
  
export const DefaultPage: React.FC = () => {  
 // ...  
      {shouldRenderImagesForm &&  
        <FormLayout  
          formPrefix={"images"}  
          isActive={isImagesForm}  
          header={<MenuHeader {...formProps} />}  
         >  
          <div className="no-top-padding bottom-padding-30">  
            <ImagesForm />  
            <FederationComponent namespace="images" />  
          </div>  
        </FormLayout>  
  // ...     
```
_MarathonWebsite/src/components/pages/DefaultPage.tsx_
​
​
​
# Releases / Deployments
Ideally, Federated Components are independent deployed. This reduces the scope of any given deployment, which in turn reduces the associated risk. Regardless of how or where your frontend code is hosted, each Federated Component should have its own continuous delivery pipeline, which builds, tests and deploys it all the way to production. We should be able to deploy each Federated Component with very little thought given to the current state of other codebases or pipelines. It shouldn't matter if the Consuming Application Host is on a fixed, manual, quarterly release cycle, or if the team next door has pushed a half-finished or broken feature into their master branch. If a given micro frontend is ready to go to production, it should be able to do so, and that decision should be up to the team who build and maintain it.
​
However, the Consuming Host Application is constrained by org-wide metric goals, in particular the [SPS Latency Goal 2022][16]:
​
> _Maintain site wide Seller and Vendor Central tp50 Click-to-Content-Interactive (CtCI) latency at no more than 2,000ms. Reduce site wide Seller and Vendor Central tp90 Click-to-Content-Interactive (CtCI) latency from 5,500ms to 4,000ms, a reduction of 27.2%._​
This factor may require that the Consuming Host Application enforce certain requirements on Federated Components to release changes. This may be our only option if we are unable to attribute metrics properly to providers. This is an issue for things such as latency. If a Federated Component is adding latency to the initial loading of the application, that latency must be attributed to the Federated Component owning team. If this is not possible, the Consuming Host Application will need to enforce a **zero-additional-latency policy** with every release of the Federated Component. Releases will need to be done through weblab. If latency is added, the weblab is dialed down. Similarly, we may need to adopt a **success policy**—depending on how that is measured and if it can be attributed.
​
# Versioning
There are multiple solutions for handling new release versions.
## Fixed URI / Mutable Assets \(Option 1\)
This approach uses a fixed URI to pull resources for a given Federated Component. Each release publishes artifacts to the same endpoint (with the same file names). These endpoints have `Cache-Control: no-chache` cache headers.
​
“no-cache” is a bit misleading. The asset is still cached in the browser. When a resource is requested, a browser must wait for a response to determine if the resource has changed since it was last requested before loading the resource from the browser cache. This waterfall request, though small, can impact latency—especially if the request is coming from somewhere far away from a server or a customer’s network is slow. Another downside is that rollbacks require rebuilding and deploying a previous version.
​
A benefit of this approach is that it is the easiest to implement.
## Hash URI with a manifest / Immutable \(Option 2\) - Recommended
This approach leverages webpack’s bundle hashing to append a hash, derived from the source code, to the bundled asset file name. Each release publishes a different file name so historical releases are preserved in S3. These endpoints have `Cache-Control: max-age=31536000, immutable` cache headers.
​
Once the browser downloads and caches this resource, it won’t be downloaded again, at least until a user empties their cache or after one year. Instead, the browser can immediately load this asset from its cache for a latency improvement compared to the no-cache solution.
​
The downside to this approach is that the Consuming Application Host must be made aware of the latest release’s file name with it’s build hash. This can be done by generating a manifest file which maps resource aliases to the latest file path when the Federated Component is built using Webpack’s plugin system. When the Federated Component is deployed, it must provide the manifest file to the Consuming Application Host in order for it to download the latest resource.
## Semantic Version URIs / Immutable? \(Option 3\)
This approach allows the Consuming Application Host to declare a version of a Federated Component to consume. The Consumer can use fuzzy versioning in this approach to accept all minor and patch releases but not major release (eg `1.x.x` will accept minor and patch versions for all v1 releases).
​
Each release uses a semantic version bump in the file name rather than a build hash. Otherwise the functionality is identical to the Hash URI solution.
​
This approach is catered towards large applications that render several (more than 10) Federated Components on a single page.
​
# Communication
Communication between Federated Components or between a Federated Component and the consuming application should be avoided but is impossible to avoid altogether. Communication must be enforced with a contract between consumers and providers and providers will need to test against a mock to ensure this contract is not broken.
[image: no caption]Video: communication.mov [image or file in Quip]_Prototype of two Federated Components communicating._
​
​
Ownership of the communication method is left to the provider, though a common pub-sub utility is provided via the Chassis for convenience. This still requires providers set up some boilerplate in order to publish events for consumers.
​
​
**ChassisContext**

```
const ChassisContext = React.createContext({  
  register: (namespace: string) => ({  
    dispatch(action: any) {},  
    subscribe(namespace: string, action: any) {}  
  }),  
});
```
_The ChassisContext is a simple React.Context that defines the dispatch and subscribe methods of the pub-sub._
​
​
**ChassisProvider**
The ChassisProvider surrounds the consumer application and provides context for the Chassis and ChassisContext to hook into. Here the implementation of the pub-sub used for communication is shown:

```
const ChassisProvider: React.FC = ({children}) => {  
  
  const listeners = new Map<string, ((action: any) => {})[]>();  
  
  const register = (namespace: string) => {  
    const dispatch = (action: any) => {  
      if (listeners.has(namespace)) {  
        listeners.get(namespace)?.forEach(listener => {  
          listener(action);  
        })  
      }  
    };  
    const subscribe = (subNamespace: string, listener: (action: any) => void) => {  
      if (!listeners.has(subNamespace)) {  
        listeners.set(subNamespace, []);  
      }  
      (listeners.get(subNamespace) as ((action: any) => void)[]).push(listener);  
      return () => {  
        listeners.set(subNamespace, (listeners.get(subNamespace) as ((action: any) => {})[]).filter(l => l !== listener));  
      };  
    }  
    return {  
      dispatch,  
      subscribe,  
    }  
  }  
  
  return (  
    <ChassisContext.Provider value={{register}}>  
      {children}  
    </ChassisContext.Provider>  
  )  
}
```
​
​
**ProviderClient**
The provider defines a simple client for consumers to use. This allows the provider to use this in a contract test with their Federated Component and provides type hinting for consumers.

```
const useApp1 = ({namespace}: {namespace: string}) => {  
  const ChassisContext = React.useContext(ChassisContext).register(namespace);  
  return {  
    subscribe: (listener: (action: {count: number}) => void) =>  
      ChassisContext.subscribe('app1', listener),  
  }  
};  
  
const App1Client = {  
  useApp1,  
};
```
​
**Consumer**

```
import App1Client from 'app1/Client';  
  
const App2: React.FC = () => {  
  const [count, setCount] = React.useState(0);  
  const app1Client = App1Client.useApp1({namespace: 'app2'});  
  React.useEffect(() => {  
    app1Client.subscribe(action => {  
      setCount(action.count);  
    })  
  }, [app1Client]);  
  //...
```
# Attributed Metrics
Federated Components should measured independently—separate from the consuming application. Two categories of measurements are important. Latency and success as they relate to the individual Federated Component.
[image: no caption]Video: measure-latency.mov [image or file in Quip]_Prototype demonstrating how Federated Component initialization and LCP can be collected and attributed to their namespace._
​
## Latency
​
There are a few different ways to measure latency and the standard use is continually evolving within and outside seller central. Currently, a variation of the publicly used Time to Interactive (TTI), Click to Content Interactive \(CtCI\) [wiki: Spectrometer / clickToCI] is the standard internal measurement. We could also look at Largest Contentful Paint (LCP) and break down network requests by how long the request takes to send to the server, how long the server takes to process the request and how long the response takes to be delivered back to the browser.
​
The **Chassis** will be responsible for recording performance related metrics tied to individual Federated Components. This can naively be done leveraging the performance.mark api, built into browsers:
​

```
const Chassis: React.FC<{namespace: string, loading?: boolean}> = ({children, namespace, loading}) => {  
  
  React.useEffect(() => {  
    performance.mark(namespace);  
  }, [namespace, loading]);  
  
  return (  
    <>  
      {children}  
    </>  
  );  
};
```
_Demonstration of how the Chassis can measure latency metrics for each Federated Component_
​
​
## Success
It’s still unclear of how this can be measured but it will likely be a measure of how long a Selling Partner takes to post a new listing. This metric
​
​
​
# Translations
Federated Components should be able to render with translated strings. When a user specifies a different language preference, the Federated Component should be render with the new translation string.
​
This solution should be made to work with [i18next](https://www.i18next.com/) because it is the standard recommended in katal applications.
​
Fortunately, this seems possible using [i18next namespaces](https://www.i18next.com/principles/namespaces). The implementation would require teams prefix translations with their namespace though and will require slight changes with the i18next configuration in 1x1.
​
i18next is initially configured in the consumer (1x1):

```
i18next  
  .use(i18nextHttpBackend)  
  .use(i18nextBrowserLanguageDetector)  
  .init({  
    fallbackLng: 'en',  
    debug: true,  
    ns: ['1x1'],  
    defaultNS: '1x1',  
    backend: {  
      loadPath: '{{CloudFrontProtocol}}://{{CloudFrontDomain}}/abis/{{lng}}/{{ns}}.json',  
      crossDomain: true  
    }  
  }, function(err, t) {  
    // init set content  
    updateContent();  
  });
```
​
Providers need load their namespace. This can be done in the Chassis component automatically. In addition, webpack configuration should place this in the correct directory for hosting. Some investigation is required to determine how katal-localization-loader does this.
​

```
i18next.loadNamespaces('<namespace>', (err) => {  
    updateContent();  
})
```
​
Usage requires the team’s namespace prefix:

```
i18next.t('<namespace>:some_translation_key')  
i18next.t('some_translation_key')
```
​

```
module.exports = {  
  prod: {  
    "app1": {  
      entry: "https://cloudfront.net/prod/app1/remoteEntry.js",  
      i18n: "https://cloudfront.net/prod/app1/i18n/{{lang}}.json",  
    },  
    "app2": "https://cloudfront.net/prod/app2/remoteEntry.js",  
  },  
  beta: {  
    "app1": "https://cloudfront.net/beta/app1/remoteEntry.js",  
    "app2": "https://cloudfront.net/beta/app2/remoteEntry.js",  
  }  
};
```
​
# Style Encapsulation
It’s important that css styles from Federated Components do not leak out of the Federated Component to affect the consuming application or other Federated Components in the view. The opposite is true as well; css styles from a consuming application should not bleed into a Federated Component.
​
There are a few options that will enforce this:
​
## CSS Modules \(Option 1\) - Recommended
This approach enforces that Federated Components use [CSS Modules](https://github.com/css-modules/css-modules) for styling components. The CSS Module pattern converts a CSS file into an object where CSS selectors become properties of that object. The properties used as a value passed to an element’s class. The benefit of enforcing that all css only be provided through the CSS Module pattern is that because class names are obfuscated, there isn’t any concern about leaking CSS into the consumer application or other Federated Components. In addition, this clearly connects CSS and JS so it is much easier to maintain than using traditional CSS files that are loosely coupled to the elements they are affecting.
​
App1.css

```
.App1 {  
  color: blue;  
}
```
App1.js

```
import style from "./App.css";  
  
const App1 = () => (  
  <div className={style.App1} />  
);
```
Result

```
<style>  
  .App1 { color: blue; }  
</style>  
<div class="App1"></div>
```
_The actual result is an obfuscated class name generated by webpack._

```
<style>  
  .ej18ejfed8900sldf { color: blue; }  
</style>  
<div class="ej18ejfed8900sldf"></div>
```
### Webpack’s css-loader hashing
There is the possibility of naming collision if different federated components have a CSS module with the exact same file path / name and CSS selector name. This will need to be addressed by modifying the webpack css-loader [localIndentName](https://webpack.js.org/loaders/css-loader/#localidentname).
​
​
## CSS selector prefixes \(Option 2\)
Leveraging a tool such as [stylelint](https://stylelint.io/), we can enforce that Federated Components use predefined selectors before any CSS class name. This ensures that styles do not leak but can also make CSS more verbose to write and less clear to read.
​
package.json

```
  "stylelint": {  
    "rules": {  
      "selector-class-pattern": "App1-[a-z]+"  
    }  
  },
```
App1.css

```
.App1-container {  
  color: blue;  
}  
.App1-button {  
  padding: 5px;  
}
```
​
## Custom Elements \(Option 3\)
Custom Elements, part of the Web Components specification, are a built in browser api that allows for declaring custom element tags that can be used inside a document. They feature a shadowRoot that allows for encapsulating CSS and preventing a component from being queried using JavaScript query selectors. Unfortunately, there are several downsides of using Custom Elements that are detailed later in this document.
# JavaScript Globals
Globals, in the browser context, the “window” object, can not be tampered with by Federated Components. In general, it is a bad practice and almost always unnecessary with several alternative, idiomatic patterns available. To prevent Federated Components from modifying the window global, we will use a custom eslint rule. This will provide feedback in developer’s IDEs as well as cause builds to fail.
​
This can also be enfoced in an integration test. I have not prototyped this but something that compares the `window` object properties before the Federated Component is integrated and after it is integrated in a mock Consuming Host Application should catch this:

```
const before = Object.keys(window).length; // 283  
// integrate federated component that has the following line:  
window.foo = 'foo';  
const after = Object.keys(window).length; // 284  
assert(before === after); // false
```
However there is no way to list event listeners assigned using `window.addEventListener`. The only method is to catch this at build time with a tool such as eslint.
​
# Guardrails
Webpack plugins [EslintWebpackPlugin](https://webpack.js.org/plugins/eslint-webpack-plugin/) and [StylelintWebpackPlugin](https://webpack.js.org/plugins/stylelint-webpack-plugin/) can but be used to force linting during builds.
​
There is a plugin for stylelint preventing global selectors: [stylelint-css-modules-no-global-scoped-selector](https://github.com/lmichelin/stylelint-css-modules-no-global-scoped-selector)
​
# Resilient
Federated Components should fail gracefully. They must not bring down the rest of the applications. Failing Federated Components should attempt recovery. Failures should be attributed to the failing Federated Component for owners to act on. If failures reach a certain threshold, a Federated Component should be rolled back.
[image: no caption]Video: failure-recovery.mov [image or file in Quip]_When the counter reaches “10” an error is forcably thrown. This demonstrates how the Chassis can be used to catch this error then automatically attempt to recover from it be refetching the errored Federated Component and injecting it again into the application._
## Failing gracefully
The Chassis will be wrapped in a react ErrorBoundary component that acts as a try / catch for react components.. This will catch any errors in children of the Chassis (but not the component that invokes the Chassis). The error boundary will prevent the faulting Federated Component from impacting the Consuming Host Application (often resulting in a white screen for JS client side rendered applications). Since the Chassis is passed a namespace, errors can be attributed to the correct Federated Component and reported to owners.
​
## Error Types
* **JS Error Types**
 * Federated Component basic error: The component is not working correctly (this should be caught in unit tests)
 * Federated Component provider integration error: A change of state in the consuming host application causes an error in the Federated Component.
 * Federated Component consumer integration error: The component caused an error in the consuming application.
 * Federated Component consumer error: The component is thrown into an error state after receiving an event from another federated component.
 * Federated Component provider error: The component puts another consuming component into an error state after dispatching an event.
* **CSS Error Types**
 * Federated Component CSS affects consuming host application: CSS is not isolated to the Federated Component and leaks out affecting elements in the consuming host application.
 * Federated Component style is affected by consuming host application: The consuming host application overrides element styles within the Federated Component.
 * Federated Component affects consuming host application layout: This might be something caused at particular browser widths or when rendering a list from user input with an unexpected or unhandled quantity of data causing the component to overlay the consuming host application elements or break the flow of the page.
 * Federated Component rendering is affected by consuming host application: This might be something caused at particular browser widths or when rendering a list from user input with an unexpected or unhandled quantity of data from within the consuming host application causing the consuming host application to overlay the Federated Component or forcing the Federated Component into a width or height constraint that is not handled (text might leak out of the container).
* **Error Levels**
 * (5) A portion of the Federated Component functionality fails
 * (4) The Federated Component fails
 * (3) A portion of the consuming host application fails
 * (2) The consuming host application fails
​
## Recovering
When the error boundary catches an error, the Federated Component JavaScript will be unloaded and imported again then rendered. If this is a transient fault, the Federated Component will be rendered again (without a page refresh) and allow the customer to continue using the application. The Chassis will continue to retry recovery if the error is thrown again.
​
Multiple attempts will backoff exponentially. If the fault counter reaches a certain threshold, the Chasis will flip the Circuit Breaker into an “open” state.
​
When the Circuit Breaker is in an “open” state, the Chassis displays a error message in place of the Federated Component that advises the user on possible actions they can take. This will default to suggesting they can continue using the application if the component functionality is not required or to try refreshing the page if it is and if this fails, come back later. Federated Component Providers can specify their own error message or handling as well.
​
This is obviously a horrible user experience but should be considered a disaster scenario.
​
## Alarming and Rollback
It is unlikely a JavaScript fault is transient so the chasis will report on any errors collected, even if recovery is successful. Alarming will be in place to notify (Sev2) the Federated Component owning team when these errors reach a certain threshold so their oncall can respond and rollback their latest deployment.
​
The rollback procedure can be done through pipelines and should not be any different than rolling back a non-federated application.
## Availability
The recovering functionality is intended for handling client-side JavaScript errors. Network calls made to the backend services owned by the Federated Component do not rely on this and should have their own resilience tools, alarming, etc in the same way one would set up a traditional, non-federated, front end application.
​
# Testing
Several challenges arise when multiple, independently deployed, frontend experiences are composed together in a federated architecture to form a cohesive product experience.
To ensure that these autonomous frontends will not fail in production, it is essential that their integration is adequately tested. Any coupling between frontends is an integration that requires testing before deploying to production. The challenging part of this, and this is true with any federated deployment, is that a provider is unaware of its consumer in the context of its pipeline, making end-to-end testing that doesn’t compromise autonomy, complicated and burdensome. Unless the provider takes dependencies on each of its consumers or consumers require providers to release changes by first going through each of their respective pipelines, an end-to-end test is not possible. Both of these options are incredibly complex and compromise the autonomy of the micro frontend.
Fortunately, microservices have been managing this challenge for years now. A great approach to getting reliable integration test coverage while not compromising the autonomy of micro frontends is using a practice called contract testing.
​
A contract is formed whenever a consumer couples to the interface of a component to make use of its behavior. For frontends, this contract consists of expectations of how the frontend is composed within a product experience, the structure of custom events published during user-initiated state changes, browser support, encapsulation, and performance.
​
To interface with our provider, the consumer takes a dependency on a client. The consumer makes calls to the provider via this client.
​
[image: contracttest1.png]_The client defines the contract and that contract is input for contract tests._
​
[image: contracttest2.png]_The contract is defined by the Client and input to Mocks._
​
Testing these contracts requires mocking a consumer or provider. In a mock test (as opposed to end-to-end tests), we no longer set up a whole runtime environment, but run isolated tests between the consumer and a mock provider and between a mock consumer and the real provider.
​
[image: contracttest3.png]_Consumer Contract Test_
[image: contracttest4.png]_Provider Contract Test_
​
To help ensure our mocks are an accurate representation of a consumer or provider we can adopt a consumer-driven contract testing approach. In this design, consumers define contracts and provide mocks for a provider to test against in their pipeline. In doing this, we can be more confident that our changes will not break production. Like other “driven” practices, this adds additional benefits to our development. We now have a clear understanding of the interface our consumers are interested in so we can avoid exposing additional endpoints.
​
# E2E Testing
End-to-end testing needs to be done in both Federated Component and Host Application pipelines but should avoid taking dependencies on consumers or providers.
​
MONs Cookie Monster allows for overriding of the MONs configured endpoint mapping. Using Cypress, we can set this cookie inside of the test configuration then run integration tests with new code against the Seller Central beta host.
​
Consumers and providers can leverage this override functionality to define and own integration tests without taking a direct dependency on any of the other consumers or providers.
​
A Cypress plugin will be provided in the ``@amzn/federation-one` to assist Component Providers in doing this.
# Visual Regression Tests
A visual regression can be used to compare UI changes a developer has made to a screenshot of the last state the UI was in. This can be leveraged to ensure that a Federated Component does not change the Host Application UI unintentionally.
​
The npm plugins, [cypress-visual-regression](https://github.com/mjhea0/cypress-visual-regression) and [cypress-image-diff](https://github.com/uktrade/cypress-image-diff), provide support for Visual Regression tests and have the ability to [ignore certain elements](https://github.com/mjhea0/cypress-visual-regression#ignore-some-elements) ([other example](https://github.com/uktrade/cypress-image-diff#hiding-an-element-before-taking-a-screenshot)). This will allow us to assert the Host Application does not change while hiding the Federated Component, which intentionally changed.
​
Other plugin options can be found on the [Cypress Docs page](https://docs.cypress.io/plugins/directory#Visual%20Testing).
​
To allow the Host Application team too freely make changes to their application, the screenshots used will need to be updated by the Host Application team and shared with Federated Component teams. This can be managed by hosting screenshots in an S3 bucket that is referenced in a cypress plugin used by Federated Component teams.
​
Alternatively, [cypress-layout-inspector](https://github.com/msmps/cypress-layout-inspector) adds cypress commands for asserting layouts are unaffected.
​
# Dependencies
Ideally teams are able to make architecture decisions independently, similar to service oriented architecture in the back end. However, unlike micro services, micro frontends must be run in a shared environment: the customer’s browser. These forces us to consider trade offs and make compromises on some of these ideals. When it comes to dependencies, some of our dependencies will be shared. This is to avoid errors and to improve latency performance.  
  
Unexpected errors can surface when certain dependencies are packaged independently but run in a shared environment. A great example of this **react**. React will encounter errors when there are multiple instances running in the same browser.
​
The file size of a packaged artifact has a direct correlation with initial load latency since the artifact must downloaded before it is run. Sharing common dependencies, such as react and katal components, between Federated Components on a single Consuming Host can reduce this latency
​
# Types
Type declarations provided with TypeScript are a very nice to have requirement. They can be used to enforce contracts between consumers and providers and provide helpful hinting in IDEs. The dilemma with type declarations are that they are produced and consumed as build artifacts where we are targeting run-time integration between Federated Components. A solution for this is to provide some CLI mechanism that allows developers and build tools to download types from the registry.
​
[image: Screen Shot 2021-12-07 at 12.07.57 PM.png]_Type defined in provider Federated Component._
​
[image: Screen Shot 2021-12-07 at 12.06.16 PM.png]_Type hinting from a consumer application perspective._
​
​
# Potential Provider Boundaries
# LOSG
[image: LOSG.png]​
​
Form Header
[image: FormHeadComponent.png]​
​
​
​
Product Images
[image: Images.png]​
​
​
Category Picker Modal
[image: CategoryPickerModal.png]​
Category Picker Input / Button
[image: CategoryPickerButton.png]​
​
Brand Registry Warning
[image: BrandRegistryWarning.png]​
​
​
Variations Form
[image: Variations-1.png]​
​
Variations Table
[image: Variations-2.png]​
​
​
Offer
[image: Offer.png]​
​
Required Fields
[image: RequiredTabs.png]More Attributes Fields
[image: MoreAttributesTabs.png]​
​
# FAQs
* Multiple instances of a single Federated Component on the same view?
---
_--wiki-sync: "__SPSX/BUILT/SPIL/Projects/FederationOne_ [wiki: SPSX / BUILT / SPIL / Projects / FederationOne]_"--_
​


[16]: http:// [Kingpin goal 420047]


## Links found

| Kind | ID or name |
|---|---|
| Quip doc | uOJSAafqqKIC |
| Package | MarathonWebsite |
| Pipeline | MarathonWebsite |
| Wiki page | SPSX/BUILT/SPIL/Ownership/Marathon/ |
| Wiki page | Spectrometer/clickToCI |
| Wiki page | SPSX/BUILT/SPIL/Projects/FederationOne |
| Kingpin goal | 420047 |
