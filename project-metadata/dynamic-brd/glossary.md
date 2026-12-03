# Glossary: Dynamic BRD

| Term | Meaning |
|---|---|
| BRD | Business requirements document. The first form a client fills: which features, prices, trials and so on |
| Launch workflow platform | The portal app that runs a new digital business launch as a workflow of tasks |
| Feature adoption portal | The portal app for adding one feature (for example a free trial or pause and resume) to a business that is already live |
| Feature configuration page | The feature adoption portal's BRD page, where the client answers that feature's questions |
| Launch data service | The Java service on Lambda behind API Gateway that owns launch inputs and the page-components API |
| Page-components API | A GET API that returns a list of UI components and metadata for a page id |
| UI component | One form element on the wire: component id (radio, checkbox, toggle, text, select, group, collection and more), launch input key, label, options, validation rules, children, dependent-on or visible-when, props |
| Page id | Which form to build: a fixed id for the launch BRD, the feature id for the feature adoption BRD, other ids for select systems and payments |
| Launch input key | The key an answer is saved under |
| Managed config store | A config service with a web editor, optional code-review approval, development and production stages and a generated offline Java client that reads a snapshot in memory |
| Registry table | The config-store table that describes each feature: name, group, active flag, workflow name, available configurations and the BRD version pointer |
| BRD table | The config-store table that holds the form for each feature, product type, country and BRD version |
| Query space | The set of lookups a config-store table pre-builds into its offline snapshot; capped at 100,000 |
| Country ANY | The single country value used for every lookup, so records are not multiplied per country |
| Workflow engine | The engine, built on AWS Step Functions, that runs each feature's workflow definition (DAG) |
| BRD intake task | The first node of every workflow: blocking, an event watcher, 14-day SLA. All other tasks depend on it |
| Launch record version | The version of the launch-input record; every edit draft bumps it |
| BRD version | The version of the form config; changes only when the form changes |
| Version pointer | The registry field that says which BRD version a feature uses |
| Approved-version registry | A registry that says which workflow and BRD version is approved for a workflow, dialed up behind feature-flag treatments |
| Provider | A back-end class that builds the component list for one or more page ids |
| Shared form engine | The front-end library that turns UI components into React Hook Form inputs and draws them |
| Marked for delete | A protected value saved for a hidden field so its old answer is removed |
| Required group | A rule that at least one checkbox in a group must be ticked |
| Select systems | The second page-components page, listing the systems to include |
| Compliance fields | Extra launch BRD components generated from a compliance-definition API |
| Draft version | A clone of the launch record created for an edit; activated on confirm |
| Launch website | The web front end of the launch workflow platform; it draws the launch BRD dashboard |
| Console authorizer | The API gateway Lambda authorizer that checks the signed session token before a console call reaches the launch data service |
| Update processor | The back-end step that validates the answers of an update call, merges them into the launch record and writes it back |
| User-interaction listener | The Lambda that reads the SNS-to-SQS message sent on submit and completes the BRD intake task |
| Dead-letter queue | A queue that keeps messages that failed processing after the allowed number of receives |
| Bundle product | A bundle product onboarded to the page-components registry in September and October 2026 |
| Feature flag | An A/B experiment switch that gates feature launches in the business launch list |

## Public references

| Title | Public link |
|---|---|
| React Hook Form | https://react-hook-form.com |
| TanStack Query | https://tanstack.com/query/latest |
| Smithy | https://smithy.io |
| AWS Lambda | https://docs.aws.amazon.com/lambda/ |
| Amazon API Gateway | https://docs.aws.amazon.com/apigateway/ |
| AWS Step Functions | https://docs.aws.amazon.com/step-functions/ |
| Amazon SNS | https://docs.aws.amazon.com/sns/ |
| Amazon DynamoDB | https://docs.aws.amazon.com/dynamodb/ |
| Amazon CloudWatch Logs Insights | https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/AnalyzingLogData.html |
| AWS SAM | https://docs.aws.amazon.com/serverless-application-model/ |
| Dagger | https://dagger.dev |
