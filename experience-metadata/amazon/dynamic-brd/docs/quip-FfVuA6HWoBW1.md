# DAIS - Package Hosting Service

| Field | Value |
|---|---|
| Type | Quip document |
| ID | FfVuA6HWoBW1 |
| Project | Federated KB / Dynamic BRD (linked) |
| Words | 1046 |
| Depth | 2 |
| Found from | linked from Vt7oAkaHoDll |

## Outline

- Overview
- Publishing to DAIS
- Exposing DAIS Package Files
- Exposing The Package Catalog
- Exposing Contributions by Key
- Service Diagram

## Content

The Digital Accelerations Application Integration System (DAIS) is a series of libraries and tools to accelerate the development of micro frontend and backend solutions. If you are unfamiliar with DAIS, start by reading the DAIS - Overview [Quip doc Vt7oAkaHoDll] document.
​
This document elaborates on the design of the DAIS Package Hosting Service
## Overview
DAIS is built on components and contributions. While the component and contribution resolvers are capable of loading these from anywhere, It doesn't make sense for engineering teams to own the operational burden of hosting their own packages. Having multiple endpoints to load packages from also makes searching and cataloging these packages difficult. Having a clear source of truth for DAIS applications to pull packages from alleviates these problems.
​
Such a service must provide at least four functionalities
* **Grant write access** — to package publisher pipelines, but only to modify their own packages, publish new versions, etc....
* **Serve package files** — Store DAIS Package files and expose them for HTTP access (with midway for security)
* **Expose package catalog** — such that an application looking for a component by its package name, semantic version, and component name can easily find its entry point.
* **Expose contributions** — by contribution keys containing data from the latest version of every package.
## Publishing to DAIS
Teams that want to publish packages to DAIS must first go through an onboarding process. The process grants the teams pipeline access to publish, modify, and remove their own DAIS packages. They will need to do this for each package their team wants to access.
​
The simplest approach to this will be editing a file in the PHS’s CDK package to add their pipeline and list of package names they need access to. This will then be reviewed by the DAIS team to approve these changes. The configuration will be used to generate the resource policy applied to the s3 bucket and grant access to specific directories [AWS docs: example-bucket-policies] (keys). Once the PHS pipeline is deployed, the teams pipeline will be granted appropriate write access to publish their packages.
​
Publishing a package consists of writing the packages files to the proper location in the package repository. The location of each package will always be `/packages/\[package name\]/\[package version\]` from their, the dais.json file will describe the package structure.
​
DAIS - Package Deployment \(Coming Soon\) [Quip doc 9JlfA6RKZ6VI] dives into the pipeline side of this deployment process.
## Exposing DAIS Package Files
Packages are published to an S3 bucket with the structure `/packages/\[package name\]/\[package version\]`. A CloudFront distribution in front of this bucket will enable the reading of these files from application hosts. A bindle will be used for midway authentication to the distribution. Users of **ANY **DAIS application must belong to this bindle.
## Exposing The Package Catalog
The catalog exposed by the service must expose the ability to list packages both by name and by version. This will allow the client to do the work of resolving a semantic version to the closest matching published version of a package. By enabling directory listings on the s3 bucket, we can get cheap versions of both these features.
* List packages by name: get the `/packages` directory listing
* List packages by version: get the `/package/\[package name\]` directory listing
This implementation will scale to support a few thousand packages, but will start to slow down with more. If this happens, the implementation can switch to an API gateway and lambda function that uses Athena to query and catch this information.
## Exposing Contributions by Key
It will be too expensive for every client to query the directory listings and read the dais.json file from each folder to glean its contribution data from it. Instead, any changes dais.json files in the bucket will trigger an S3 Event notification [AWS docs: EventNotifications] to a Catalog Ingestion Lambda. This lambda will examine the contents of any updated dais.json file and update files with the structure `/contributions/\[contribution key\].json` These files will contain an array of contributions along with metadata about which package provided each contribution.
​
## Service Diagram
[image: DAIS-DAIS Package Hosting Service.drawio.png]## Deployment Strategy
The DAIS PHS is deployed to four environments during its CI process. Each environment effects more teams than the last in order to have some confidence about changes before they impact production applications or packages.
* DEV - Contains only the PHS and packages owned by the DAIS team, the service is thoroughly tested in this environment before changes to the service are pushed to subsequent stages.
* ALPHA - Contains packages tested by teams in isolation. These packages have not been tested to work together in this stage, but are expected to at least pass there own tests.
* BETA - Contains packages from ALPHA that have run E2E tests against other teams packages from BETA and Host Applications BETA endpoints.
* PROD - Contains packages from BETA that have run E2E tests against other teams packages from PROD and Host Applications PROD endpoints.
Details about how packages should deploy to each environment can be found in DAIS - Package Deployment \(Coming Soon\) [Quip doc 9JlfA6RKZ6VI], while the testing framework itself is covered here: DAIS - E2E and Isolated Testing for Packages \(Coming Soon\) [Quip doc 6sSbA50vflrz]
​
The following diagram illustrates the complete deployment process
[image: DAIS-PHS-Pipeline.drawio.png]* Code committed to the PHS packages will require CR approval and Successful unit test runs before updating the PHS version set. This will also be updated whenever changes from Live occur, triggering unit tests.
* Changes to the version set will trigger automated deployment to the DEV environment and begin running scenario tests. These are the scenario tests for the service itself. Upon successful completion, the service will be deployed to the ALPHA environment.
* Successful deployment to ALPHA will trigger the ALPHA service tests. Upon successful completion, the service will be deployed to the BETA environment.
* Successful deployment to BETA will trigger the BETA service tests. Upon successful completion, the service will be deployed to the PROD environment.


## Links found

| Kind | ID or name |
|---|---|
| Quip doc | Vt7oAkaHoDll |
| Quip doc | 9JlfA6RKZ6VI |
| Quip doc | 6sSbA50vflrz |
