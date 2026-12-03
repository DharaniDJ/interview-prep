# DAIS - Migrating Existing Tools to Digital Central

| Field | Value |
|---|---|
| Type | Quip document |
| ID | EjtHANU0nwXE |
| Project | Federated KB / Dynamic BRD (linked) |
| Words | 499 |
| Depth | 2 |
| Found from | linked from Vt7oAkaHoDll |

## Outline

- Phase 1 - Digital Central is ready for components
- Phase 2 - Basic integration

## Content

The Digital Accelerations Application Integration System (DAIS) is a series of libraries and tools to accelerate the development of micro frontend and backend solutions. If you are unfamiliar with DAIS, start by reading the DAIS - Overview [Quip doc Vt7oAkaHoDll] document.
​
This document details the path that DAIS enables for teams to incrementally migrate their experiences to Digital Central. Note that this is specific to existing experiences that have a web UX. Any other experiences (Manual processes, CLI tools, etc.) would skip straight to phase 3, option 3
## Phase 1 - Digital Central is ready for components
Digital Central would be setup as a DAIS host application and define contribution points for teams to contribute to. It will use the Package hosting service to resolve these contributions into components.
​
​
[image: DAIS-Migration to DC via DAIS - Overview.drawio.png]​
## Phase 2 - Basic integration
At first, teams owning existing consoles will create a new DAIS package that exposes a single contribution to the DC Tools contribution point. The Contribution will point to a component in the same package. This component will configure the DAIS Isolated Component to point to their existing web page.
[image: DAIS-Migration to DC via DAIS - Phase 1.drawio.png]## Phase 3 - Migration
DC Team will refine the experience and design pages with contribution points that other teams can target.
​
Teams will then have a choice for additional contributions.
​
* **Option 1:** Surface more components in IFrames pointing to existing experiences, using an postMessage/onMessage hook to communicate with DC
* **Option 2**: Onboard their own site as a DAIS host application, surfacing components that both DC and the tool site can use. This is a gradual approach that allows teams to continue to develop their own sites while the DC experience is worked out without wasting effort.
* **Option 3 \(Ideal Path\)**: Refactor their code into DAIS components completely, only showing up in DC and deprecating the old site. (ultimately, this is the goal post for DC)
* **Option 4**: Do nothing. DC contributions will evolve and the tools functionality will be replaced. At this point the tools would be deprecated and its contributions deleted from DAIS PHS.
​
Teams are expected to naturally follow a incremental path from Option 1 to Option 2 followed by Option 3. This path provides the most features to end users quickly and allows for time to establish what integration to DC means for each team.
[image: DAIS-Migration to DC via DAIS Phase 2.drawio.png]## Phase 4 - Long Term Goal
In the long run, the goal remains to have a single experience for DA composed from contributions from our many teams  
Following the Option 1, Option 2, Option 3 path will result in the following diagram:
​
[image: DAIS-Migration to DC via DAIS - Phase 3.drawio.png]​


## Links found

| Kind | ID or name |
|---|---|
| Quip doc | Vt7oAkaHoDll |
