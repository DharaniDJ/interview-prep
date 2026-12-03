# Federated KB’s POC

| Field | Value |
|---|---|
| Type | Quip document |
| ID | JXN6ARMbfKbF |
| Project | Federated KB |
| Words | 584 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- Overview
- Can we connect Quick Suite Spaces with Parker KB?
- Can we connect n number of Data Sources \(S3\) buckets with Parker KB\(S3\)?
- Open Questions
- Appendix

## Content

## Overview
This POC explores federating multiple knowledge bases with Parker KB, evaluating two primary approaches: direct S3 bucket federation and Quick Suite Spaces integration.
## Can we connect Quick Suite Spaces with Parker KB?
Quick Suite Spaces doesn’t provide any programatic way to connect quick suite space externally. So, we cant programmatically export or transfer files that were **manually uploaded to Spaces** to an S3 bucket to federate the KB’s.
​
However, Quick Automate supports S3 action connectors (Download File, Upload File, Copy Object) for S3-to-S3 operations. So, if the KB of quick suite spaces is only s3 buckets then we will be able to connect it to parker KB.
​
**What S3 Action Connectors Can Do**
​
While S3 action connectors exist, they have important constraints. Available S3 Operations:
* Download File - Downloads a file from S3
* Upload File - Uploads a file object handle to S3
* Copy Object - Copies objects within S3
* Delete Object - Deletes objects from S3
* List Objects - Lists objects in S3 buckets
**Critical Limitation:** These S3 action connectors can **only be used with Amazon Quick Automate** (not with Spaces directly), and they require IAM role configuration through the admin console.
​
MCP integration in Amazon Quick Suite supports **data access integration**, which allows to access data sources through MCP servers to create knowledge bases and retrieve information. However,
* Quick Suite can connect TO external MCP servers (as a client)
* Quick Suite cannot BE an MCP server that external systems query
* When we set up an MCP integration in Quick Suite, it creates a knowledge base FROM the external MCP server's data, not exposing Quick Suite's data outward
**Conclusion:** If teams are using Quick Suite Spaces with manually uploaded files, there is currently no supported path to federate this data with Parker KB.
## Can we connect n number of Data Sources \(S3\) buckets with Parker KB\(S3\)?
Yes, Did a POC for this and we will be able to connect n number of S3 buckets as data source for Parker KB. We can even add basic required metadata while ingesting data from these data sources.
## Open Questions
* Should we ask teams to build knowledge bases in S3 buckets only?
* Pros: Enables federation, single source of truth, programmatic access
* Cons: Teams lose Quick Suite Spaces UI benefits.
* Should we make a self service portal so that once KB’s are federated then teams can integrate their KB’s/data sources with Parker using the portal.
* Portal would allow teams to register their S3-backed knowledge bases with Parker
* Automate IAM policy configuration and metadata requirements
* For manual uploaded documents to quick suite spaces teams can upload documents to the self service portal as well. However, duplication of work is required in this case. As teams must have uploaded same documents already to quick suite spaces.
## Appendix
References:
[AWS docs: actions-integrations]
[AWS docs: working-with-spaces]
I have opened a community post with the quick suite community for any workarounds for the quick suites limitation:https://community.amazonquicksight.com/t/how-to-export-transfer-files-uploaded-to-quick-suite-spaces-to-an-s3-bucket/51375?u=vibhuvt
https://amzn-media.slack.com/archives/C096XMQCXS5/p1770053798535659
https://community.amazonquicksight.com/t/connect-amazon-quick-suite-to-enterprise-apps-and-agents-with-mcp/50139
[AWS docs: managing-spaces]
[AWS docs: data-access-integrations]
​
​
​
​
​

## Links found

_No links found._
