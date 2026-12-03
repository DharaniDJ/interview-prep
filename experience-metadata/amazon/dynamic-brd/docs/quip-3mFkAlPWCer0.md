# DAIS - Component Lifecycle

| Field | Value |
|---|---|
| Type | Quip document |
| ID | 3mFkAlPWCer0 |
| Project | Federated KB / Dynamic BRD (linked) |
| Words | 620 |
| Depth | 2 |
| Found from | linked from Vt7oAkaHoDll |

## Outline

  - Importing Phase
  - Construction Phase
  - Initialization Phase
- Active Stage
- Destruction Stage

## Content

The Digital Accelerations Application Integration System (DAIS) is a series of libraries and tools to accelerate the development of micro frontend and backend solutions. If you are unfamiliar with DAIS, start by reading the DAIS - Overview [Quip doc Vt7oAkaHoDll] document.
​
This document elaborates on the component lifecycle and addresses nuanced design issues and decisions.
​
The lifecycle for components can be summarized into three stages, Loading, Active, and Destruction. Each stage undergoes multiple phases. The following is a diagram of this lifecycle.
[image: DAIS-Component Lifecycle.drawio.png]## **Loading Stage**
The loading stage of the lifecycle consists of the importing, constructing, and initializing phases. Should any phase result in an error, the loading will be considered a failure, the exception will be logged, and an error component will be rendered instead. During this phase, the renderer is used to render the placeholder experience to the screen.
### **Importing Phase**
The importing phase uses a dynamic import to load the default export of the components entry point JavaScript file.

```
const { default: component } = await import(url);
```
If the a container is provided to load the component into, then this will be executed within a script under a shadow root appended to the container element. This is so that elements rendered by the component will be encapsulated into the shadow DOM. This encapsulation is a good starting point but it is not foolproof. DAIS also provides a webpack style-loader implementation that prefers injecting styles into the shadow DOM instead of the document head element.
### **Construction Phase**
During construction, the DAIS engine takes the default export retrieved in the importing step and creates a new instance of the component. This is the first opportunity for the components code to execute logic, but logic in constructors are generally an anti-pattern.

```
const componentInstance = new component();
```
### Initialization Phase
The initialization phase emits the `dais.system.component.initialized` event to the component. The engine wraps a portion of its own functionality into an object and emits this event with the wrapper in its event details. The component is not required to receive this event.
​
The component can listen to this event by implementing the `onDaisComponentEvent` method in their component. This method will be fired for any events that target this component.
​
The component can use the engine wrapper to load additional components and subscribe/emit events. The wrapper also contains information such as the components id, type, version, and the container element the component should render into. After this event is received, the component can proceed with its own business logic.
## **Active Stage**
The next “Active” stage is when the component is able to conduct its business. This includes subscribing to events, emitting events, loading additional components, and running business logic.
## **Destruction Stage**
At some point, the component is no longer required. This could be because a higher order component was removed from the screen or because no component continues to reference the component. When this occurs, the engine will enter the “Destruction” Phase. During this phase, any active subscriptions from the component will be dereferenced, the engine will remove the component from the reference graph, and the component will be notified of its imminent destruction via the `dais.system.component.destroying` event.
​
The component cannot stop destruction from occurring, however there are designs for a mechanism to ask components if they have potentially unsaved data. This is outside the scope of the engine and described in the doc DAIS - Scalable Unsaved Data Loss Prevention \(Coming Soon\) [Quip doc ouKMAscNCUxE]
​
At the end of the destruction phase, the component should no longer be referenced and be picked up by garbage collection.


## Links found

| Kind | ID or name |
|---|---|
| Quip doc | Vt7oAkaHoDll |
| Quip doc | ouKMAscNCUxE |
