# DAIS - Package Development and Deployment

| Field | Value |
|---|---|
| Type | Quip document |
| ID | 9JlfA6RKZ6VI |
| Project | Federated KB / Dynamic BRD (linked) |
| Words | 2035 |
| Depth | 2 |
| Found from | linked from Vt7oAkaHoDll |

## Outline

- What is a DAIS Package?
- Who owns a DAIS Package?
- Creating a DAIS package
- Developing a DAIS Package
- Testing a DAIS Package
  - Unit Tests
  - Scenario Tests
  - End To End Tests
- Deploying a DAIS Package
- Appendix 1: DAIS Package Example
  - Adding Content to The Component
  - Creating additional components
  - Subscribing to and emitting events
- Comments
  - Comment Thread 1 {#comment-1}

## Content

The Digital Accelerations Application Integration System (DAIS) is a series of libraries and tools to accelerate the development of micro frontend and backend solutions. If you are unfamiliar with DAIS, start by reading the DAIS - Overview [Quip doc Vt7oAkaHoDll] document.
​
This document elaborates on how DAIS packages will be developed and deployed to the Package Hosting Service (PHS). This service is described in detail by this doc: DAIS - Package Hosting Service [Quip doc FfVuA6HWoBW1]
## What is a DAIS Package?
Components and Contributions can be grouped together by organizational boundaries or domains in one or more code repositories. These repositories are built with DAIS tools to create a “DAIS package”. A DAIS package is a directory containing a “dais.json” manifest file and any additional files required for the components and contributions to function. dais.json describes the components and contributions within the package. It also declares the packages name and version. The name and versioning semantics are the same as npm. The following is an example dais.json file.

```
{  
   // Name of the package, npm style naming conventions apply.  
  "name": "@amzn/dais-example",  
  // verison of the package, npm style semantic versioning rules apply  
  "version": "0.1.0",  
  // The contributions provided by the package.  
  "contributions": [  
    // First contribution is pure data providing some configuration values   
    // for the key: "dais.example.feature.data"  
    {  
      "key": "dais.example.feature.data",  
      "data": {  
        "prop1": "value",  
        "prop2": "value",  
        "prop3": "value"  
      }  
    },  
    // Second contribution also provides some configuration values, but also   
    // points to the ExampleComponent within this same package.  
    {  
      "key": "dais.example.feature.component",  
      "data": {  
        "component": "ExampleComponent",  
        "prop1": "value"  
      }  
    }  
  ],  
  // The components surfaced in this package  
  "components": [  
    {  
      // The name of the component, must be a unique value within this package  
      "name": "ExampleComponent",  
      // The location of the JavaScript module file containing the component   
      // relative to the root of the package.  
      // The default export of the module is the component.  
      "entryPoint": "exampleComponent.js"  
    }  
  ]  
}    
```
## Who owns a DAIS Package?
A DAIS application merges pieces owned by different teams into a single experience. DAIS packages are owned by teams wanting to contribute to DAIS Host Applications. The team contributing packages will own the following:
* Code repositories (a CDK repository, at least 1 DAIS Package repository, and at least 1 repository for scenario/e2e tests)
* A version set containing these packages
* A pipeline to for testing the DAIS package(s) deploying them to various DAIS Package hosting service environments.
## Creating a DAIS package
An all inclusive template will be provided to teams wanting to develop DAIS packages. This will be a Builder Hub Create template containing the entire pipeline and packages required to deploy to DAIS. After a package is created, the publish to prod and beta stages will be disabled until manually enabled by the team. This should only be enabled when the team is ready to publish their package.
​
The DAIS Package created by the template will be setup for development using React and Meridian out of the box. Additional templates and examples will be provided for a more basic package that does not have UX or wishes to use a different UX framework(s).
## Developing a DAIS Package
Development of the DAIS package itself will be similar to developing any other React application. The package will come with default commands for brazil-build and brazil-start. By default brazil-start will run the package on `https://localhost:8000`. If the team wants to test multiple packages locally at the same time, this will need to be adjusted on a per package basis.
​
Once the package is being served, the team will need to sideload it to a host application [Quip doc RpSXA0OY59W8: DAIS Sideloading Coming Soon] that their package contributes too. The isolated testing harness [Quip doc 6sSbA50vflrz: DAIS E2E and Isolated Testing for Packages Coming Soon] can also be used to load components that doesn't yet contribute to a host application. As the team makes changes to the package, the host application will be automatically reloaded by webpack.
## Testing a DAIS Package
A DAIS package should employ at least three types of tests before deploying their package to production.
### Unit Tests
By default unit testing for DAIS packages is provided using Jest and React Testing Library. These tests are cheap and straight forward. They should be used to provide the widest breadth of coverage and test each piece individually.
### Scenario Tests
Scenario tests are meant to test the DAIS package code at runtime. These tests are run as a gate in the pipeline against. Scenario tests use the isolated testing harness application and cypress to execute automated user scenarios against one or more packages. Scenario tests sideload all necessary packages from the changeset under test and the next environment stage. The list of packages to sideload is explicitly defined by the test before its executed.
### **End To End Tests**
End to end (E2E) tests are a collaboration between the host application and the package teams. These tests are meant to ensure that cross-team workflows continue to function with each change. E2E tests should be used as a gate for beta and prod deployments and potentially as production tests to monitor the functionality of a host application. However, a host application may have a large number of these tests, but only tests involving a given package should be run as a gate when that package has changes.
​
A deep dive on the framework the actually runs scenario and end to end tests can be found here: DAIS - E2E and Isolated Testing for Packages \(Coming Soon\) [Quip doc 6sSbA50vflrz]
​
## Deploying a DAIS Package
The DAIS Package hosting service maintains three environments [Quip doc FfVuA6HWoBW1: DAIS Package Hosting Service]:
* ALPHA - Contains packages tested by teams in isolation. These packages have not been tested to work together in this stage.
* BETA - Contains packages from ALPHA that have run E2E tests against other teams packages from BETA and Host Applications BETA endpoints.
* PROD - Contains packages from BETA that have run E2E tests against other teams packages from PROD and Host Applications PROD endpoints.
DAIS recommends the following CI process for automated testing and deployment of DAIS Packages. The Builder Hub Create template provided by DAIS will create a pipeline and packages that follow this process by default. Keep in mind that this is only a strong recommendation. Teams are completely free to customize this process to suit their own needs and capabilities.
​
**Default DAIS Package CI Process**
[image: DAIS-Package-Pipeline.drawio.png]* Code committed to the teams packages will require CR approval and Successful unit test runs before updating the teams version set. This will also be updated whenever changes from Live, such as DAIS Framework changes, occur, triggering unit tests.
* Changes to the version set will trigger automated testing in isolation. These are the scenario tests for the package(s) in the pipeline. Upon successful completion, the packages in the pipeline will be deployed to the Package hosting service in the ALPHA environment.
* Successful deployment to ALPHA will trigger E2E testing with the teams packages from ALPHA sideloaded against one or more BETA host applications. Upon successful completion, the packages in the pipeline will be deployed to the Package hosting service in the BETA environment.
* Successful deployment to BETA will trigger E2E testing with the teams packages from BETA sideloaded against one or more PROD host applications. Upon successful completion, the packages in the pipeline will be deployed to the Package hosting service in the PROD environment.
* Host applications can optionally choose to run E2E tests in production on a schedule. This gives the host application additional confidence that all scenarios are working and can trigger alarms when experiences are broken.
## Appendix 1: DAIS Package Example
A DAIS component package consists of a dais.json file at the root of the package and a series of entry points described by dais.json. The following example results in a component that does nothing, but fulfills the minimum requirements for a component. Note that if you use the DAIS Package builder hub create template, your code will be in typescript and the package directory and dais.json file will be generated for you by the DAIS Packager Webpack plugin.
#### package directory

```
/my-package/0.1.0  
    /components  
        /MyComponent.js  
    dais.json  
  
```
#### dais.json

```
{  
  "name": "@amzn/my-package",  
  "version": "0.1.0",  
  "components": [  
    {  
      "name": "MyComponent",  
      "entryPoint": "components/MyComponent.js"  
    }  
  ]  
}
```
#### components/MyComponent.js

```
export default class MyComponent { }
```
### Adding Content to The Component
The example above does nothing, but by implementing `onDaisComponentEvent` and listening for the initialization event, the component will gain access to the DAIS engine wrapper including context for the component. The engine provides some of this context by default, however the caller of the component may provide additional properties as we will see in later examples.

```
export default class MyComponent {   
    onDaisComponentEvent(event) {  
        if(event.type == InitalizationEvent.type) {  
            // The engine is our components view into the world of DAIS.  
            const engine = event.details.engine;  
            // CommonContextKeys are provided by the engine to the component.  
            // They tell the component about itself such as its id and type.  
            const id = await engine.fetchContext(CommonContextKeys.instanceId);  
            const type = await engine.fetchContext(CommonContextKeys.instanceType);  
            const location = await engine.fetchContext(CommonContextKeys.componentLocation);  
              
            // If the component was provided a container element at creation,   
            // then a ShadowRoot attached to that element will be provided.  
            // The component can render anything it wants into the shadow container.  
            const shadow = await engine.fetchContext(CommonContextKeys.shadowContainer;  
            const content= document.createElement("div");  
            content.append(`${id}::${type }::${location }`);  
            shadow?.appendChild(content);  
              
            if(!shadow) {  
                engine.logger.debug("No container provided to render into");  
            }  
        }  
    }  
}
```
### Creating additional components
A component can use its DAIS engine reference to resolve and load additional components as needed. The process of resolving a component package/version/name and then creating the component involves a bit of messy boilerplate code, so a wrapper called LazyComponent has been provided to make it easy to consume other components.

```
export default class MyComponent {  
    async onDaisComponentEvent(event) {  
        if(event.type == InitalizationEvent.type) {  
            const engine = event.details.engine;  
            // Create a LazyComponent for the ContributionResolver  
            this.contributionResolver = new LazyComponent(engine, engine.coreComponents.contributionResolver);  
            // The component is not actually resolved and loaded until get() is called  
            // subsequent calls to get() will return the loaded instance. reset() will clear   
            // the internal cache and the next call to get will make a fresh resolution of the component  
            const resolver = await this.contributionResolver.get();  
            // now that the component is ready, we can use its functions  
            const contributions = await resolver.resolve({ contributionKey: "myKey.items" });  
            // ... do something with contributions  
              
            // otherComponent is ready to use, but wont actually load until the first call to get()  
            this.otherComponent = new LazyComponent(engine, {  
                packageName: "@amzn/other-package",  
                packageVersion: "^0.1.0",  
                name: "OtherComponent",  
            });  
        }  
    }  
}
```
### Subscribing to and emitting events
The DAIS engine provides an eventing system to communicate between components and the host application. A full breakdown of this feature including additional event types is provided here: DAIS - Eventing \(Coming Soon\) [Quip doc YMQIA3wpMpUV]

```
export default class MyComponent {  
    async onDaisComponentEvent(event) {  
        // onDaisComponentEvent fires when the target of an event is this component  
        // It can be used to listen for events by filtering on the event.type property  
        if(event.type == InitalizationEvent.type) {  
            const engine = event.details.engine;  
            // Subscribe to system wide events  
            engine.subscribe("system.event.type", (data: T) => {  
                // do something with data...  
            });  
              
            // Subscribe to events from a single component  
            this.otherComponent = new LazyComponent(engine, {  
                packageName: "@amzn/other-package",  
                packageVersion: "^0.1.0",  
                name: "OtherComponent",  
            });  
            // get the reference info of the other component  
            const ref= await this.otherComponent.getRef();  
            // subscribe to the same event, but only when fired by other component  
            engine.subscribe(ref.id, "system.event.type", (data: T) => {  
                // do something with data...  
            });  
              
            // Emit global event to all subscribers  
            engine.emit(  
                "system.event.type",   
                {...data...},   
                LooseComponentEventRecipientType.SUBSCRIBERS  
            );  
              
            // Emit global event to a single component, if its subscribed to it  
            engine.emit(  
                "system.event.type",   
                {...data...},   
                LooseComponentEventRecipientType.SUBSCRIBERS  
                ref,// ref to other component from above.  
            );  
        }  
    }  
}
```


## Comments

### Comment Thread 1 {#comment-1}

> 

Tim Barber: should be "ALPHA" not "DEV". "DEV environment only applies to the Package Hosting Service and to Host Applications.

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | Vt7oAkaHoDll |
| Quip doc | FfVuA6HWoBW1 |
| Quip doc | RpSXA0OY59W8 |
| Quip doc | 6sSbA50vflrz |
| Quip doc | YMQIA3wpMpUV |
