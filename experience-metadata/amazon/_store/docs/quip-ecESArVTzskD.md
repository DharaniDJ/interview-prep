# Integrating ACS FeatureRegistryConfig with Digital Central Data Ingestion Pipeline

| Field | Value |
|---|---|
| Type | Quip document |
| ID | ecESArVTzskD |
| Project | Dynamic BRD |
| Words | 737 |
| Depth | 0 |
| Found from | seed: projects.md index |

**Doc details as stated in the doc:**

- Updated Architecture

## Outline

- Overview
- Approach
- Why Online List Client
- Architecture
  - Rationality for the change
- Implementation Steps
  - 1. Dependencies \(DigitalCentralDataIngestionJavaLambda\)
  - 2. AAA Permissions
  - 3. New Components \(DigitalCentralDataIngestionJavaLambda\)
  - 4. ACS Client Usage
  - 5. CDK Changes \(DigitalCentralDataIngestionJavaLambdaCDK\)
  - 6. Document Serialization
  - 7. Registration
- Timeline Estimate
- References
- Appendix

## Content

## Overview
This document describes how to integrate the `FeatureRegistryConfig` ACS (Amazon Config Store) table with the existing Digital Central Data Ingestion pipeline to propagate feature registry configuration data into the Bedrock Knowledge Base for AI-powered search and retrieval.
​
## Approach
Use the **ACS Java Online List Client** to enumerate all `FeatureRegistryConfig` records and ingest them as searchable documents into the Knowledge Base. The ingestion is triggered periodically via the existing DataRefresh Lambda (EventBridge weekly schedule) or a dedicated EventBridge rule.
​
## Why Online List Client
* The List Client supports wildcard queries to enumerate all records across contextual parameters (`feature\_id`, `product\_type`) — required for bulk ingestion
* The offline client does not support wildcard queries (returns empty lists)
* Latency is not a concern since this is a background pipeline, not a user-facing API
* The feature is expected to have fewer than 20k records (within ACS List Client's supported range)
## Architecture

```
EventBridge (schedule) → DataRefresh Lambda → ACS Online List Client (G2S2)  
                                                        ↓  
                                              Serialize records as text  
                                                        ↓  
                                              S3 (Raw Asset Data Store)  
                                                        ↓  
                                              IngestionManager → Step Functions  
                                                        ↓  
                                              DataPreprocessor → DataSynchronizer → Bedrock KB
```
Updated Architecture

```
EventBridge (schedule) → DataRefresh Lambda → DataConnector Lambda -> ACS Offline List Client (G2S2)  
                                                                                ↓  
                                                                      Serialize records as text  
                                                                                ↓  
                                                                      S3 (Raw Asset Data Store)  
                                                                                 ↓  
                                                                      IngestionManager → Step Functions  
                                                                                 ↓  
                                                                      DataPreprocessor → DataSynchronizer → Bedrock KB
```
​
### Rationality for the change 

```
DataRefresh is only a scheduler / fan-out step:  
  
   1. Validates the weekly EventBridge event.  
   2. Loops over SUPPORTED_INGESTION_TYPES, queries DynamoDB for  
   assets of each type.  
   3. Batches them (size 10) and invokes the DataConnector Lambda per  
   batch.  
  
   It never fetches from a source, never serializes documents, never  
   writes to the raw S3 bucket.  
     
but per the code those belong to the DataConnector Lambda via the new AcsFeatureRegistryFetcher.  
The diagram should have DataRefresh → DataConnector → (fetcher) → S3 Raw
```
## Implementation Steps
### 1. Dependencies \(DigitalCentralDataIngestionJavaLambda\)
Add to `Config`:
​

```
FeatureRegistryConfigClient = 1.0;  
AmazonConfigStoreG2S2Adapter = 3.0;
```
​
### 2. AAA Permissions
Request `GET` and `POST` access from the G2S2 AAA application [internal link removed: aaa] for the DataRefresh Lambda's IAA identity.
​
### 3. New Components \(DigitalCentralDataIngestionJavaLambda\)
* **AssetType.FEATURE\_REGISTRY** — New enum value in `AssetType.java`
* **AcsFeatureRegistryFetcher** — New `SourceFetcher` implementation that uses the ACS List Client to enumerate all records, serializes each as a text document, and uploads to the raw S3 bucket
* **FeatureRegistryProcessingStrategy** — New `AssetProcessingStrategy` that formats config records into KB-friendly text with metadata
* **AcsModule \(Dagger\)** — Provides the ACS `G2S2ConfigManager` and `FeatureRegistryConfigListClient` as singletons
### 4. ACS Client Usage

```
G2S2ConfigManager configManager = new G2S2ConfigManager();  
FeatureRegistryConfigListClient listClient = configManager.createClient(  
    FeatureRegistryConfigListClientImpl.class, g2s2Settings);  
  
// Enumerate all records for each attribute  
List<FeatureRegistryConfigRecord<String>> allNames = listClient.listName();  
List<FeatureRegistryConfigRecord<String>> allStatuses = listClient.listStatus();  
// ... enumerate other attributes as needed
```
​
### 5. CDK Changes \(DigitalCentralDataIngestionJavaLambdaCDK\)
* Add IAM permissions for the DataRefresh Lambda to call G2S2 endpoints
* Add environment variable for ACS feature name / G2S2 endpoint configuration
### 6. Document Serialization
Each `FeatureRegistryConfig` record (keyed by `feature\_id` + `product\_type`) is serialized as a single text document with metadata:
​
**Document content** (searchable text):
​

```
Feature: Pause & Resume  
Product Type: SUBSCRIPTION_1P  
Group: RETENTION  
Status: ACTIVE  
Description: Allows subscribers to pause their subscription instead of cancelling.  
Configuration Groups: Pause Types, Eligibility Rules, Duration Settings  
Marketplace Readiness: US (Standard, ~2 weeks), DE (Non-Standard, Varies)
```
​
**Metadata** (for KB filtering):
​

```
{  
  "feature_id": "PAUSE_AND_RESUME",  
  "product_type": "SUBSCRIPTION_1P",  
  "feature_group": "RETENTION",  
  "documentType": "FEATURE_REGISTRY_CONFIG",  
  "sourceType": "acs"  
}
```
​
### 7. Registration
Add `"acs\_feature\_registry"` → `AssetType.FEATURE\_REGISTRY` to `SUPPORTED\_INGESTION\_TYPES` in `IngestionConstants.java` so DataRefresh picks it up on its weekly schedule.
​
## Timeline Estimate
* ACS client integration + Dagger module: 1 day
* AcsFeatureRegistryFetcher implementation: 1–2 days
* FeatureRegistryProcessingStrategy: 1 day
* CDK (IAM, env vars): 0.5 day
* AAA permissions request: 0.5 day (approval wait)
* Unit + integration tests: 1–2 days
* **Total: ~5–7 days**
## References
* ACS Developer Guide [wiki: INTech / AmazonConfigStore / DeveloperGuide]
* ACS List/Wildcard Client [wiki: INTech / AmazonConfigStore / Announcements / ListingClient]
* ACS Online Client Tutorial [wiki: INTech / AmazonConfigStore / OnBoarding / Tutorials / CreateConfigs]
* G2S2 AAA Application [internal link removed: aaa]
* Pipeline [pipeline DigitalCentralDataIngestionJavaLambda]
## Appendix
* DigitalCentralDataIngestionJavaLambda is a part of [internal link removed: rome]
* Added Lambda arn `arn:aws:iam::148761638044:role/DigitalCentralDataConnect-DataConnectorServiceRole5-rf4Kjg263PDr` to [internal link removed: servicelens.jumpstart]
* Added G2S2 dependency [internal link removed: servicelens.jumpstart]
* [internal link removed: rome] only prod account is being shown not the beta one


## Links found

| Kind | ID or name |
|---|---|
| Pipeline | DigitalCentralDataIngestionJavaLambda |
| Wiki page | INTech/AmazonConfigStore/DeveloperGuide/ |
| Wiki page | INTech/AmazonConfigStore/Announcements/ListingClient |
| Wiki page | INTech/AmazonConfigStore/OnBoarding/Tutorials/CreateConfigs/ |
