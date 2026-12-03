# Amplify AI Integration with Digital Central

| Field | Value |
|---|---|
| Type | Quip document |
| ID | BfQDAcmIPrDz |
| Project | Federated KB (linked) |
| Words | 4943 |
| Depth | 1 |
| Found from | zUq6A37Plsyc |

## Outline

- Overview
- Background
- Integration with Parker
- Limitations
- Next Steps
- Open Questions/Hotly Debated Topics
- Appendix
  - Appendix 1: References
  - Appendix 2: Parker CX Proof-of-concept
  - Appendix 3: Sample Amplify DDB Record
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

## Content

## Overview
As a part of the Digital Central chatbot implementation, we want to explore integration with data sources other than our own application registry knowledge base [Quip doc FXnSALyZD6X0: Digital Central Knowledge Base and Ingestion]. One such candidate is Amplify AI [Quip doc Zh8VAK1b7QoP: Amplify AI Product Review 116], which was envisaged as a platform that helps developer productivity by building capabilities on top of DA’s knowledge repositories. Amplify AI’s aim was to resolve customer queries without SDE intervention, via integrations with SIM and Slack. This is similar to what we want to achieve with Parker and our various other GenAI based use cases.
​
This document summarizes Amplify AI’s current capabilities, features that could theoretically be leveraged by Parker, Amplify AI’s current limitations, and potential next steps for our team.
## Background
Amplify AI was envisaged as Q&A platform that can be leveraged to create ops solutions - [💬](#comment-1)such as auto-bots used in SIM, TT or Slack - that help reduce the number of queries to developers, and reduce the average resolution time for tickets and SIMs. Since several DA teams were working on applications aimed at building GenAI-based dev tools, it made sense to build a centralized platform that could be used by DA as a whole.
​
To achieve this, Amplify AI was built as a RAG [internal link removed: aws]-based platform where clients could create their own knowledge bases and integrate with their own conversational ingresses (SIM or Slack). Refer to the overall architecture as documented here [Quip doc Zh8VAK1b7QoP: Amplify AI Product Review 116]:
[image: image.png]_**Fig 1:** Amplify AI architecture, as documented here. [Quip doc Zh8VAK1b7QoP: Amplify AI Product Review 116]_
​
To create the knowledge bases, clients could ingest data three sources:
* SIM folders
* Wikis
* [💬](#comment-2)[💬](#comment-3)S3 buckets.
The ingested data is then stored in two types of knowledge bases:
* Data ingested from Wikis and S3 buckets are parsed and stored in Bedrock Knowledge Bases, similar to what we do for Parker [Quip doc FXnSALyZD6X0: Digital Central Knowledge Base and Ingestion]. This data can then be retrieved using Bedrock’s `Retrieve` API, and fed as `context` to the [💬](#comment-4)FM for response generation.
* Data ingested from SIM folders are not directly stored in KBs. This is because Maxis has restrictions on how it’s data can be used or stored [wiki: IssueManagement / SIMTicketing / ProgrammaticThreatModel]. Only SIM metadata (such as IDs, statuses, severity and dates) can be logged or persisted in a data store for LLM use-cases. Actual SIM content - such as title, description, comments, custom fields and tags - cannot be stored. This is because these fields can contain free text and should be considered sensitive and treated as Critical (Red) data.  
[💬](#comment-5)As a mitigation, Amplify AI stores SIM metadata in a DynamoDB table. They first extract relevant keywords from the SIM data - using a FM and feeding it this prompt [package AmplifyAI, file src/amplify_ai/const/prompt.py L30-L60] - encrypt [package AmplifyAI, file src/amplify_ai/utils/kms_string_encryptor.py] the keyword, and store it in the DDB table along with the SIM ID, KB name (i.e. the team name) and the relevance score provided by the FM.  
_\(Note that the extracted keywords are single words. This will be relevant when we discuss the limitations [Quip doc BfQDAcmIPrDz: Amplify AI Integration with Digital Central].\)_
For response generation, an application registered with Amplify can retrieve `context` from multiple KBs, feed it to the FM along with a customizable `prompt`, and return the generated response to the registered integration point. But as mentioned above, this approach can’t directly be applied for SIM-based KBs. For such applications:
* [💬](#comment-6)If the integration point is a SIM folder (i.e. an auto-bot that needs to respond to a newly created SIM), Amplify will retrieve the SIM metadata from DDB, query Maxis to get the SIM content, and feed it to the FM as `context`. This response can then be returned, as it is displayed within Maxis’ ecosystem. _For more information, refer to this section. [Quip doc 0CCtAtq2DZY3: Amplify v0 High Level Design Document]_
* If the integration point is Slack, then Amplify can’t query Maxis to get the SIM’s content. Amplify would simply rely on Bedrock KBs, as SIM data can’t be fetched from Maxis.
For additional details on Amplify’s design, refer to Amplify v0 | High Level Design Document [Quip doc 0CCtAtq2DZY3].
## Integration with Parker
Given the two main types of knowledge bases supported by Amplify, the only integration we would be interested in for Parker is the SIM data knowledge base. This is because:
* We already have invested in building a data ingestion pipeline [Quip doc MvvxAf7PooY4: Digital Central Data Ingestion Pipeline LLD] for Parker, that let’s us ingest [💬](#comment-7)Wiki data for UI applications via the Admin Console.
* For remaining use cases (i.e. documentation for teams that own backend services), we’re currently working on a data collection strategy  [Quip doc ucebAONFNXVU: Digital Central Service Data Collection Strategy]that can feed data into another Bedrock knowledge base that we’d own. Also, we could always resort to the aforementioned data ingestion pipeline. This means we don’t require Amplify AI’s Wiki ingestion capabilities, or their Bedrock KBs.  
_\(Note that the data collection strategy  [Quip doc ucebAONFNXVU: Digital Central Service Data Collection Strategy]for backend services is still a work in progress, subject to change\)_
* [💬](#comment-8)[💬](#comment-9)The backend data collection that we will do would realistically provide us more information than would be available in Amplify’s KBs.
* We currently do not have use cases for data ingestion from S3.
To integrate with Amplify AI to retrieve relevant SIM metadata, we would need to implement the following solution:
* A new Lambda/API would need to be built in Amplify to return the most relevant SIM IDs for a given `query`.
 * The API would need to extract relevant keywords from the `query` by feeding a prompt similar to the one mentioned above  [package AmplifyAI, file src/amplify_ai/const/prompt.py L30-L60]to an FM.
 * With the extracted keywords, we would query the `amplify-ai-knowledge\_base-db-\*` DDB table, after the keywords have been encrypted.
 * The API would need to rank and filter the results to ensure there is appropriate representation of relevant SIMs for all extracted keywords.   
The API could have a request-response model like:

```
Request:  
{  
    "query": string  
    "knowledgeBases": List (optional)  
    "maxKeywords": int (optional) // Max num of keywords to be extracted from the query using an FM  
    "topNResults": int (optional) // Top N results to be returned for each keyword  
}  
  
Response:  
{  
    "retrievalResults": [{  
        "[💬](#comment-10)id": string  
        "knowledgeBaseId": string  
        "score": float  
    }, ...]  
}
```
* The chatbot handler logic would need to be updated:
 * It should handle multiple types of knowledge bases - i.e. Bedrock knowledge bases that can be queried to obtain `context`, and other data sources that might only provide metadata - and decide when to retrieve data from them. Since Amplify as a “knowledge base” doesn’t provide content that can be fed to the FM, we need to treat it [💬](#comment-11)differently from Bedrock KBs.
 * If applicable, the handler should generate the response using the `context` retrieved, or simply return the transformed information as `metadata`.
 * The handler should be able to support feature gating and experimentation, as we might want to easily disable Amplify AI integration if the feedback from users is negative.
Here’s an overview of how the SIM data ingestion and metadata retrieval would work for Parker’s Amplify integration:
[image: AmplifyIntegration.png]**_Fig 2:_**_ Amplify AI integration with Parker. \(_[_source_]([internal link removed: design-inspector](Macintosh%3B%20Intel%20Mac%20OS%20X%2010_15_7)%20AppleWebKit%2F537.36%20(KHTML%2C%20like%20Gecko)%20Chrome%2F133.0.0.0%20Safari%2F537.36%22%20etag%3D%22c00Sa4MNZ7GC-4DtjuFk%22%3E%3Cdiagram%20id%3D%22utMq2h2pFgd4H7FCkD3TF%22%20name%3D%22Page-1%22%3E7X1Zd6LctvavqTG%2B78IatDaXRkxC3oAxaqXMzRmISLDNsYnCrz%2FPXAsU0JhUKg2m2HtnlyxWM9dsn9XyQ65NNhdz6%2FHBmPWd8Q9J6G9%2ByNoPSRKL5RL%2BoRQ%2FTBHVCk9x514%2FTNsltLzACROFMHXl9Z1FIuNyNhsvvcdkoj2bTh17mUiz5vPZOpltMBsnW320XGcvoWVb4%2F3UO6%2B%2FfOCpZVXYpV86nvsQtSwK4ZuJFWUOExYPVn%2B2jiXJ9R9ybT6bLfmvyabmjIl7EV%2FCclNns6Q3ev%2BXNV6FZBUr2xpuncVsNbcdzVnYc%2B9xOZuj0DxM5LlX8%2BkPubopgJOeOy1408UjeIWMcvVJxP%2B5ztTrFwTxylTVclGTJfPspiteNbWz%2B7u6JhmFqAvO3LPGXmAtvdm08OTMF%2FiXN%2FEUZrFCfs8PUBUS3HIm1nTp2Zq1tGqz6dLyps78NbXz0su5N3WvvaUzt8Zc8Etnukyw7HE%2Be3Tmy1DnHpZLUpbqD%2Bkc%2F0P22Xjm%2Bj8Xjr2ae0v%2FpzWxgtn0Z995wuvBbDXtMwrw0Pcsd25NCk%2FeYrWlDOmWJKlqRS0WbLk%2FKCi2ZBd6SrmCR6E0KJatnl3hen%2FOadZv9T2Z%2FBFVe4KTzu3Z5HE2Rc8XeCgrVlnoqYOCWlSkgmKJpUJFLasFpzfo94rqQOk59vuyZuEvls6kMCGLhzyQIiiqXFErpYIileWCMiiqhbJQEQqWUywNKn3ZqSiVOFPw47AmRG8PKHb0KrSVw3azNdl5Ui8%2BzVrEE7EWMbeWf85aZr0hhUlJGFs9xGrWrx9ScQyVOOt7ILzo0s8oiYk1lsr0Ghpke%2BO2%2FxgKBwYBZbQLWybzfJE9%2Fs%2F45n%2Bsp7pWEM56lt7xvP54vC6ouwi2teDF0o%2Fi7pzY51ANAhpeP0CDW48WU4c1oAbSHpYToh8WeTYAN2oQxpyVlSvsP5TujccNlPKYBCk0R32AvSydzbP%2BIkya9wedR%2Bg0JyQGLBYLZ0n9%2FxU3OznWoQtnNnGWcx%2BZw1YKUoQMQm0qRdFqvcMVailMe4hhCkVIeQt3W%2FlOP97Tr7UvS3W5ddcW7%2BRfVbVU7JZvLktn1cIxQWbD3X2461AGqlipiIPCQLaLcB0KXEdPEMA1WS0KVq8iDZTnXMeWhvV6%2FXMt%2F5zNyRGIpKrwByRKaAlUrrDw0e9NYYoG5SVZ2Xs6x4Rfcgm1FxbL%2BcperuYO0dFTHMeyywVBcdSC4sAtlosVeOy%2BWhz0KkqpV%2Bplu4Pf0fsfDeOrpfG%2F0oP0eO72lcvSeW2kye3zzwntgmrbqizahb6kiAWlYsvoR5%2B0RS6VSraqSMXBq%2Ftx3L1kDaW8V0Am8nlMzlh8Lv1b8VkVXw7P8imG51IenvPwnJ0O5uH5e4XnUh6ew1jci8KwNpugLWT6bzpbj52%2B62yzzKM8%2F6%2BlG8hxPhv3nfn%2F338fC%2FC9dNoH4YD%2FKnWnaN8ogi8bhf98u94PBL9AWf4lHFAsJ3FAUd7HAaJ0AAeonwwDnpt9PCbGHAbkMCAbHcxhwInCgOPuJWsw4GhX9uN0Oir%2FiQVJAg0EzwXEnnNmPvYDvCRsh0OFjGCTKIFCMeNHFI2L%2F7ua8QxRXI4l8bJG9bfeiiEOXseX4ZXDgFR6x3WFr8MgagKDiIJwAIQIB0BIMdNzEVKGlgreMNaRMjoVmQfjA8E4B5knDzKPmmgYjD4mQn8XJPepSON4DH%2BwptOQyS9EcHnnpA9FcMJprfBxNl8%2BzNzZ1BrXd6lnyRgfi%2BfOxlv%2BpuSfavjUjb3RNmEJ9uDHHm7QBYRR4htPmyKkxiqix2783a4q9hTVNXSWSz%2Fc42itljMk7XpwPZs9htTACmcj59BMCecfm1J6AY%2FEvcIz4azMcy6tueu8KvC9AePwLZJ6%2FwXT2YdCc2cMrX9yUg3tw5qw6M3MY4h2Ey3VlH4mQVSlkoIWnENhuZ3N7FVVFKRUVeV0VZyFe1UxK9r26YvBVzSPlQXw9dGhq6iK4IckFEpKD4ihJDhwkZV%2BoVfpDdRir2j3lHx%2BJJ8f%2Bbxlksj4TmHo8MGDv%2FdiwQGrF0s9B8GxYA9gDooliAWrpPYLZdHpy8DnkipLX9X58kd3vi8ObKFYdApyuUgOwREKZVlQCkXbGSgYighWuEBx0tBQ%2FHhoWIpjQ%2BEoNvx7PBdDkmU1iSXjCc%2FgSfaUBqfvChErr4aI5ZODiKVicqWvrLwRIJYqqYqk18HD6nxu%2BbFsj5RhcYRgtZhoZzstuDNpXmUGwWeGzkTk4DMHn%2F8W%2BDyhgz4nCz7%2FFH99K%2FD5p8j7g8Dn3lHAZ%2BwhRKRPu%2FO0e%2BukZ05%2FPrNHPyiUp%2FdmnW%2BZwSwwPPX8ITu4ttB28WAx3OxN2IHlM1qU9GygTILZN7OFt%2BShrjdbLmeTWIbqGKqEF0tCo2cW0yg8DrwNIbQzVl81ShWiFPxGDy2oB3%2BEB36C1z3bADBLtZtLU7r3z5Te3WZlB4JnXd4KtjZ7upb7ct9XZcNXn%2ByJ%2FWQMq2ujVgn6E9vTLx%2BWvQs1aEwfFtadOr9pXc36l7frhld%2BQin5emoH15OKf%2B%2BXN432SL2WeT7dO5Otu1vB0gSvoZ2tnZruWhe%2FHu%2BlB%2BGmpSvG5ZmCPJJ190tuTioK0ta6VnUb%2FA%2Ft3o%2FtqfnYk5SKPqyvjBbs7uzKM5Vue%2BHqtap7c3n72L%2FYjG9G4yFyLZu%2Fr4bWxVi4vzOF%2Fu%2Br8XXQFa6Fc78rPQyad%2BKDM6msrjtX4%2FvLq6eutByYw2b5Wg7r8LpD56Jeonp1bTPVL8Yj9PSqK1EZVgfy%2FRr2L3%2F5962yZNYqZ%2FbEnP0Wzpfd349PPU%2Bs3d%2Fd%2Bj3JnP9Gu%2BhZ0Ec7ltSp6BP1qTfpoEemYE8q8%2FuWuOUMeuXeT8aLHn73QN999FwT%2Ff4d6GpdjfuTX6uedDvSh8pElx8eGn6V9Z%2Fx4MJ2rbtmRX%2BOB52rS84H8YH6ADqW7YtfD%2FZExW9I9%2BL%2BsXexruiesTY6daVRb3oJXsT%2Bbi6vxl25ydsb0%2B%2Fbh96kvyCaHeoLJOy0%2Bb99aTzqX7iQnLsGL2b3d%2BOpddkMn8spSXKur5%2Fug5d72JF%2B%2Bf3JeBhJoXd3XmQ9n%2FwagbtDS6R0UHB59dCbmpOefLUEF8H585UtbR76F52Z0dZXhgYdx991rboxPGUdPj%2BC2ol1t1lAH4e3o%2FsL%2BjvE%2BVBT1t3ftzP9gugTRMNb%2B6anqLADpdGuK3rdEI2agt%2F2whh2V2QfDW20adSqSGd5N4am87xaZ32t6cL1EHnarmq0XbcZsLTgeuiq5pCnme3qCnXISPfjec22jjb0WBtnmtk2Vka7GuznbSKvQfVIET0m0VNL0m7u0wha6mvDT%2FVT6%2FhoQ4q30T6QduedmfAtoKkOmqiu0doMovx15HUls7UWmTzaRkjH2jd8RUSbgukriqnZu3RPQRrSQaOJtDB9Q%2F1A%2BQXnlS2E%2FDAaLVaHYAw7UV71WjOU62EnMLUtHZBBRwQdAepRjGBXL%2BgQTK2zMALia1eO6kWdqtkeIR0yhgyjdOhDQGWMLU%2FXxBNqT97xyV2ZkAOXPfq%2F5Ye9Av0Cl389MLb5daZLxtCWYu0QL0Qz2LajXGt1FeXEXbm6wPUg3jZLA9%2BbgbFtdwR6XBHpVB682uZdo%2ByG%2BEI6bba7O3631n6jBhns%2BLpptBTwgXhFMujsaIX8IatD9Uv7tLA0PykffRPKB%2FXF5WP4RouejQXyreDdxVC3wRuWF%2FWGOkV1anU5qa8sbZ1KWz%2BThrJNKakzIxH65RNvjGEzpl8s72ZXfrQALZAVp8VogSewR7OlSGbbTqRBh%2BP2jLTuwTToqdBoV3dltzZGfg752F%2BdaIdeNFdmoK%2BTaUaQ4js9K%2BCxYJBtRfbPbQs61VmYmpGSqwtZd1B3V4ynQdakq0pc%2Fofsn3wD9B112CkfRmkj8mN%2BKE8BugWfZLD0mE8VGrV1gHdxH0a%2BgfvfVF7TY3ljvq0JXTPkpP9laVLC%2F2rd0P8aYsKnarz%2FCdq1Ueh%2FU3lZn7oJ%2F4t4EJAf2dG%2B3k87n7ntdhP610zTSWkq880hnSHPAp6%2BywsZL4iuOJ0hLfJ%2B3u4i7EPE%2BwB8E5J0GjyN8Tn0CRHPyDfH5UG%2BVmuKSdoNNYwpqbysTyneV0FPQj%2BMA2mWXhcg23WcRxuiE2nx%2BjagRw3pFBN5teYG%2BrmrE3YCHvshnem84HFMlsgL21jEeQSb1Cgtrm9Gq8psy%2BDpsbxIb63Vfdq5HqfyUp%2Ficud9ivOD2fh%2BGrc3iiXVtL1B3tR%2FfZ3Sb%2FhtV%2BX%2BWJfj6cjv8zgV95PG%2BnBaXUmmUVvJNPCa%2BXjwmvx2XCd8nrezjWsmxcN2WicorU7%2BSd7ZokF%2Bj6Wb8OlbP8D454qhHyJ5imlegR6R9AHxNYjJGH6tSv4hkRd1L4yU7GFzVFZI54WvI78PXhpbeUIX9%2FQWaSkaCbOQ365vKLYY2s4%2BUv02eFo3wR%2FE5MNpe3SzNBH2EtHnQ%2F9k4CdKRx%2FseHrA4pOvrM10LAoojuNfYNyw7xsWr2vIC1ldk85BR%2BFnFJKrzrCLLQB%2FLikPxTD0keLY2gReZ9iC2gLmgM%2FlbbXrHDMxLGVDJw1xJz96dhWWHtSFrawYr7tCGMfBVzttt8B2iHlJDEc4aE3Y2CB73uEPpNdVhsWIF1qks%2BAhxq%2FAI5HOkV1skjZQZZgy4ZNrDH8GsLmoHvRhBP03gDXIz4Y%2BmuKxBqwQNCH3OCZFfKslMKG8HzfQX7LfoBNi1ireoz%2B1NWKpAn8W4pgtX5sKYdQYToCcmir8P%2FAYMOEwwuwGyYhhefLpZoTlWX7Xj9J3dk2YqpOKC%2BR%2F6uuw7mTeob4hP8zSt%2FGb0o1NlB%2F92mLuSDfh78DjprLl8XBEPoFsGz7N3RjbuFdleWHjkcyAeRGPE9iCcHAab1C8PpgGXSYctdWVADT6xGfCU42IVpIti3nAxVtamun4prE0splhVdzGZeZHmgxvxXAOdCBNtyFAZ3xD66bzIh4R5qB3nZi%2F3cMafppG%2BBjmW03ClqSvUdutdL%2BJN0wvE%2FghTBO2Yzs%2BJiP%2Fn8Q%2FDD8Y8n5MOZjmp%2BIMjSNgJ3oqVoDmIasX%2BucKsX7CznRGm0njzMjOtabA29PXO1zS3MetGsktISNhKyMtyXfSg5SMxK2MknlpjkFIyojG2WncytLQH1uNbDXUF4lj%2FTRuNVK026HPTuftgldu6IPqSoTdKR3%2BV%2BXpTXU35mzS3AXqxxggiNePWDxE7NKMDenRrh6D%2Bedrkl%2BiXYOPI9Px6lDasJOS7xafpPwL%2BTLwEGM26Jhs7OYy1ky3%2BZg2PceRwikdgemBt5eXxq1cR7aYH%2FFq2ExhrS6bs9niCjYPw%2BWexGVM7hQvk%2BODdNr5zAtnLi9oDuu6XfeuD82p1SrT5IxnbO4tWD%2FZ8v30xn3dGeAfX3TWRknd%2B1E5cN63eHInbaIljm%2Bx3n5gOTrcTLT4s3X0Zw8AeAvNGaBT%2FbOE%2FD58IV2yKrIklAaFgajaBUUVBwWr5AwKzkAe9ASl36%2BUnz1Dki%2Bk%2F91C%2Br99fGa3vnl4NfMLztUc92RZ27zwXkvYH7xhMh78PmTDZPSb71mUos2Tzxym2W13FJU%2F3u74TtstP3LDZKSt33LDpJLa51hJX3ny6g2TYuo8TbqikzhPI38jiJVvacy3NJ7Ulkb5c7qS4S2N7w2M8i2NWdzS%2BMHwUPkoePiOR2PEJE58CSW%2BHs69DNIiGzshkLa9tzbCVvIbQZoqJyvaXULz3sda5MMUP4seU%2FkrxZM5BaPkkDGHjDlk%2FBrI%2BM4zqTlkPDXU9MxVeB976e7YmvT61v8MVlObc%2B1lVMbB7bOobLZawvqBmaIv3hHq6VuLhy0Oe%2BvhkPDJhiWRCOJ4Ljp%2FMtkwof%2B01gv5Z7pv%2FCbfGJg7hz%2BE3clnhJ08Z7fyN4UX%2FcJFv5KQnIAqlb%2FDol80KMoCvHjL9XrvPKY7mev1nKIkirIoFvqWLNFKUblg9SSxIAh9sVgUelLReefrQzJwvd5Jr56dEFL6yggr%2FkQGfqWurh0OrgdjJqLBq%2B56ldWjgZJVk4hi0FdwsscyUKAMh6bIrZ79UDWKgasl4iWbthBjIXHsDJbPxs0FXV0%2FddtsUqOgZHCTS%2FpS%2B0ppP94d%2BrZN%2BiKLbMU7WT2ReHdC7iK%2FNvXkI1c%2B8fGnEx%2BpOPUnsvnYvS9qNhHxV2IKaScravvHoQsarGkf6YaztNglBh8APIo58HjdQLuY3jJS3gMelQPAI71okTHgUcyBRw48cuCRA4%2B%2FBB77wSwdurKDRYo5FkljEfkAFkGoFW7m0NrlR%2BCO4x%2FlzXHHdvOCkt4joO7hDlE5vRmPDH3MNwceOfDIgceJAo%2BXIld2YEf%2BfeE92KGQ8Oqb5dyylw7Bxf8cfz2b9xeRGNPzIbfO2HmypjANCN2ewVBeu%2Ffh79DK8X0MOVp5Fq0IlX20op7eNMmp7EfI0UqOVnK0kl208kLAOxTesgNgMrqr6VMBzEEY8ZbzKsc%2F7vse339JHGcuHT%2FO%2FPeHXJ5DIlk4%2FCIV34x0vurwi5o%2B%2FCKm8MUzR1b2z5ikNojuVfTMKZofmTpukqHPLedB7xufxvj2Z4neEvdP6GPhH7Uf%2FZ2XjE77uIn6cwdct%2FNt%2B%2FMwfFJutwD4bMY91PspczrK8Y8z53M6z83plA7sfBHFA3M66a%2FQZWtOJ6IuxxQZxRT5BNHJTxB9F1h4tB8Hw%2BEzwe9AqMvM%2FE7kELOG874A6nziEVlFOgpD8iOyf41ftutN3%2BqIrBJNRmYAvrzF2UjZdDb5Edn8iOzp4pSvnBWIEmj4ylgYBYbi%2F65mPEM0lo0l8bI31nxE%2FmYbanklH3mXxSOFwdfE5%2BMXiyFU9mfrQ3E5Hk8TqyZhOByn4vU2EL9XQN%2BL4gGs7WfY873oXdLov18Ypgtiep6hIu7F6UMnbDIepzN0U9Z3cXP5dEk%2BXfLPwZDj7iVrOPpoV6Jw%2FzFTH58Kgg6iizfsB1GOn8N9j%2F0gPytSYkvICxfc4yF9v%2Fwn7BLZbgR53S6Rv7wG%2F%2BWtI9E49YS2johSKYGjyoL6U01W8trNI4XUoecDVT2zfeRPr07da0k8latQlQwdof722xdy5PeNN9%2B8Bf5k9CzvJ%2B5Nee%2BZ1BPbm%2FJuAOz4EZ8cgOXbdA99SGhvm670NqQliWmkVf4QnLXXzungrAydwcpxVo6z%2Fi2cldGzP%2Fke4JPDWR928OnjwNHrQc4JQRcpQhgREkhX8Vrokv7u9F5F7wVd1MMEPwupjufPMtTJjzvlSOAkFlKzjmPfAnUyetzpg6L9Ngi%2F8CWXEP08WeOVE2GCd9wBVJ08jr0BhYMqqSTfPv3f2Qtbgt75gzfxXT0M4ngTi2L%2Bm7fkMJeHx4G3IUBwxuqrRqlClILfbJe4XOWPcFFPUPazDbCNVLu5NKV7%2F0zp3W1WdiB41uWtYGuzp2u5L%2Fd9VTZ89cme2E%2FGsLo2apWgP7E9%2FfJh2btQg8b0YWHdqfOb1tWsf3m7bnjlJ5SSr6d2cD2p%2BPd%2BedNoj9RrmefTvTPZursVLE3wGtrZ2qnprnXx6%2FFeehBuWrpiXJ4pyCNZd7%2Fk5qSiIG2ta1W3wf%2FQ7v3YnpqPPUmp6MP6ymhBmmdXnql02wtXr1Xdm8vbx%2F7FZnwzGg%2BRa9n8fTW0LsbC%2FZ0p9H9fja%2BDrnAtnPtd6WHQvBMfnElldd25VXuT82VPuK39xvubWkWwft8u7tvKRJcfHhp%2Bleoug0uP96C8dWc%2B9TzxzJ6YM%2BQbd%2BVb0Z50nsxh84m1d145692dF6n928vxqnsnPt3WrwZ4jx6Ygj2pzO%2FbgtdD2%2Fct3bXlW78nLcfXv%2FuP95e3M%2FR6Ay5MrLvNApxd9SR1HD1f%2F74Sexedij75Jd3fqU%2F3F03vxusOnYt6ifof%2Fr1E67I5shm9txfnQvfu6sGWOp5%2Bcf%2FYu1hXdM%2FUGm1dvNXqh%2BoO%2BXyFupquddes6GP6ffvQm%2FQX1B8H7RqQrNPm%2F%2Fal8ah%2F4UJi7hr9mN3fjafWZTN8LqckyP609dN9kOB%2B2OrZA2pyqWftdse%2FHlYVsz0SjWFnYbabq4bWWeP32vTONFNzV2bQlBvtjtRorUXTV0RTG62NwFB0rbm5HtoCniVzWEdZd9Vo26hn5Jt%2BNTBbytrUDBXl1Wuto1wPR7LZ1lVjaLvNQMezIRjtkWIEbrqsb7SUwAi6aqNt4J29Al2KoTV9XavLqEcle0C9Ib1N1NlRGrUzw0Beeoc%2F2aytJaOm%2BHgvGu2O29bqaBP2p4Vlh9WVMXQFs10X9bqxadQUvKuirC1ca12f2gG9SNNdY9hM1Gt6yNvuBqBX1TVDRL2CEeCdNkK93ZWh1SUj0NVGi3jYwbONst2N6afLMv5TOc7%2Foc7awXvZ9KqigbyQB9Ehgqb19RD805qo48xAGup1RcjGN0k2NQVyrPr4k%2FTzmbuV7TCsW2uCj7oP%2Fvt6neVH3V0VbUM%2BTeF62NkYbUMy2i541RHCsgLoSZU10mXRfzswNMM3g7prto0V9AY%2BCzrkrwX0F3S5pAsS768B%2FSGadNQLeUGfIMeA8YrKBgYra6Bso6VskIf8n0uyRn%2BlRrupki5CtgH82Zpo0NP0tuHXhh25oenCPr0d6K0O%2Bdiy2aqG7zqJdw3NDkzIPWxT3LbZUtDHJt53YjyMyjL5KJD3xmyRfBL0JnSxGaToHUJHmJy6YqNWFVAvtaNCHxTUq%2BzrmEs2hDQXdI4U8J2lQW%2FQZpPZB7Vpkh2Bf%2BbQRh11iem%2Fz2gJYHs%2B2RvpPtNJzeA2EdQFslHUFT5XVaStG60q8oVltWYAHsvgAaVxvsBGIXeR1xelgR%2FD5q7tKB00Q%2B7BfnoXug%2FfsqWJfBLRwNJV8IbSA9BFfYRNwLcMQW9bF8xg5JL9mwHxHHzyoHu%2BgnZsEbwRwjpRdhSVRdtd9MOVoSsh78BH2Kup1SEXPYANhnTUQxtoCvAfvsl8DeWv%2BqHtwA%2BCT8Mm5LLtE8kR%2FrK6CesP6zBkAzphcn6yPAbpvKb7IT%2FJdwoN2Av1idXH5E8%2B0IbtRLRS2yxdNgPbD3lD%2FmqBPOgDfHNAvuFMC%2FOjzwbRCr0awTaavJ6gy%2FAFfEhg%2BIw%2FZCsS97U2dIv8ZRd1wt9A5tDBNXytFpZVt2XJ%2F4AW6NEmlOvmWtMhny7pk2QMjYhuSocvtmXSP%2FyRb454hn4o6A%2FFCV3d6QH6NKRY1FXgG0QulzDvEPquuT5rk9cLH4YYooX1anXQYJMM1g1me9s0eg7MON%2FaI7RRlcx2R%2BHySaSTrgRbmmC3kOOK9An8h%2F7C97YUxSDbg82hDT9tt9BTtN8kP0FxFH6kztJYjBh21yxGtNYb%2BH0F%2FSWdgI00Ga8gB%2Bgxb5P8MPgmGORnEKOhnz76IsPmibYN7Ab975DOk34Rn8mXQF%2FqkD%2FsIYAPBi%2Bgm0yP0K6CuLaB%2FFWud9XNPu0GYhP8DfhmkE5tY6KrQG6psslYS3aJdshGmQ0nYy2XD%2FerhA1SZRET4Yth%2F03yjbA9hfs3yBzyJv0XISNgC%2BhzQLEWsQT1ghckD4HFxIDxImD%2BkGwPbW3Lwo%2BSrjCbaduMJtLDRFnGC5foJ%2F0HTWRfTbJFmWRAZYFVYEd20KihrK9A53WKeWLYLuJNh9olmmFXTeCbEervcpoDg7VrtsKyeIZOSHsyGMK%2FaQb61xQJn5FNGEFzQ3LZtrstqyOWGczfwef7XJe7LB4x%2BUC3KBajT4j7NsdH3H7g4%2Boq2WsaM3EbbK5Z7PDJB5LuVdchLgrtEboF37rFVO1IzuQLXPCM5EM%2BbES4SCZf3OD%2BA36xDj2tijrTCfCafIvmwvdQPHdBE2Im0z3oxJD5LdgK81vUJuiow14Yf8kOFcazAPYCbAl5kU0HBsMjXbJZhftD8A8%2BHLaI%2Fho%2B%2BQ%2BT%2BkNyDrrgN%2Frfhh0xfkOPAx3tuLB3%2BGnYGvw5xVcZ7aJshzAs6eqC6yJiiNYlnLFpcJ8OXiD2Q4YMy7Vhx0En1HnbZ752SGUNwuHwpV0WJ5L2QjR3fZSFTpBPTcggjB0u9M3193GtgXYI0xpEt5uyYYFisIF4Cl7t41qNZKADj4FXJIOAfLmukM6b%2B2Vl0huKM9AjXhZtmIQtaGwAX2GSrIM6%2FCSNI%2Bo%2Bs8NAJxmQzgHnoixr10BZ8KCNOEIyCGx6Rn%2FBO2rXhwwC0KlVCSdJIZ6GnXZ5WeiTQRh%2Frz%2Bxd3WDdBeyqpMPg140ST7ApXX449R4BH2B7iB%2BdgWT%2BbI1sKtCdoS4Wd9QDEcaj%2BvQR4yNFJ4Wl0MSb4c%2Bb7Mdm2jMFwmEc7gtVGWmGwyLk066PuEkg%2BsV8RH1Nolu4rsE%2BcosRg8N8odkYwyLE51IQ9kR%2BQe0iXoCGoPVOc4if9jurtGv9PiNYhaNlVB3k2TE8QjjZTNVlvtD0Mj8MHSSxjHQDehYANuur9N1w250YGMXuLITjg1thhGhDws2zgEOhlzWTBYexRnqb1XheB0YHn1vkC%2BlOK0xTAJszvsLLKGQHEJbgE9hYzGBY0fgP%2BABk%2FmjhB3x8QXyGvs2FmJbWwnxXnJcyeIk7BY6yzBBIl51pGvmH2C%2FhAmT8Qo%2BnfKCx8AHLHZzvYJPABZLleXjP5QLx38Uf9E%2B6Ywfjitj43qyXehrAP9f2x87JvH7OjXuZGMi2KYL%2FNGlsQurm4%2FhInw%2BojEbtUsxR2LvmB5DHkNjw%2FwCxlrgqcT4BBzN%2BQ%2BsNXRJX6neNfMDJLt2nZWlWAHMhVhTJVmCXlclbBbKDvZiUB9dllerUlyRyBchL9I7FPsIUwuQO%2FTcRlkbcZ%2FwFPRoSHiCz3FAXtuy8E3ks8BniqHUTkel%2FoAONl4lPE%2Fxw%2FBYfzYU39DWZmt71P8249OG2TSN64LIbhFbh1XCnCGPuyGPaQwNXKsRJjZC2dI4hsmH%2BxLYiMn845FxPRv30zi0KzJ82KaxQJXNR9AYiOHFNtM5hfwFjTUMFqOhF%2FDD4ViZ2QiPnfGybKwsGHwcHcVzGt%2BAt3U%2BVkZ8IHwBX%2BMzeSEmQh%2BDaAxu0JiWjZWpLPRCIyzWcbnNjKi%2FDGMwXx9gLMHbBI9dKhfik67I4m9AmKUDnncobsI3GSgLeskvalWu58Qb%2BF%2FYFxtbMHkFLuEg8snATIrE6g7YWMpn8UEjzNdF3SQTZteUh49%2FCPMR1vTCeR3md4HZEQNIngwrAD%2ForCzDJxLhBLzD7zp8OMah7J0L2eOdxus1aU6HjenpHfPzEo192buA5nQQY1tVmktBTKoSRgoxBPCM5lKcZGMIGs80yAdzTISYZdAciUQ2QPMPhG%2FRzib0m%2BCLDvwEPoFvJvgI2XE8FdcJrlMB%2BWTYJvwljcVoPMRsFXGF%2FD3hQvhw4jP5sRaNaWEzAdkBxXMmI5nNMUD%2FTIZ3dYnmCck2TRqTBlXycRxnk%2FwYno%2F8Lo2nku9Qr0zxi8X6Nq%2BXcBzTzxrDGBLsiWKjyMuS34c%2FoXmSgOzYpVhMc3JEr8zGTG2djxN8sk3y5zRmorIYmwAngH8u4R7EHonwRzjvRn1BfoPVy%2BMteOWzd%2BTLUDeNGxlWkRg%2Bh4%2FgOI5sh7AozblxzMRwD8OATY4faaxe43gLfKJY4RPmYPaEevAc4h6D5hRlipkcPzaht%2FBdhLcIp7L%2BGCLXG%2BDUoBPOL1AsH0l8bGOzsnwsChzsMRygMp0jfjMbIR%2BM2Ez4kTAg50Vgcj2HzcM2GR85NmPywHjnmo0loB%2BEOZj8GMaSSddNNg6msUwXsdglmjmvhvWQV1QW%2FNdoPNN1ya65XnQD6BvF9Q3NIVJ5il8M5wBrmcTjVFn4ZZXxqg3%2F6KfKap1wvgLv4Fs5TXWZxR34bIorsG%2FUq4f96dD8EsNEzYD8bpX4jLK8P%2FDvGza%2FzOYGq9wnY6zcIKyMsRh4GrY5gh1TuXCuoU22xee0EWvIv5NflZhfZX6Uxu%2BGir5KDA%2FRnHHghvMq8AkYgxtMtmS3ZGtkt13mW2GDaKsOzIpY5dN4DeOQwA7L6rClKo2VXPAdek7%2BzaC5f5%2F5SvSR7A02IpH%2BmTQvF3Rl7s%2FJ91WZffGyI4WVrbFYQPyELVTh%2F477EiqLdPTXkNl8ENkm639V5r6I8HBTZPrc7iy470JcDdAfNkarrhp8zjhg85U0jg%2FQr8AQ%2BBitCzoIR%2Blsvt2gOT3CkD7DajLFdtJhvgZAMqLYQ7GG5gt0gc%2B3urxdwidBNDY0CK%2BIhLXDOVaf5pLQv4CPxbsKa5dhJsJFbB6CY1rEVZrjgIz9cK1EYPPnNLfAMG1HYJiWzyNL1C70J4z3Op%2FTGdKcaofjDGB6xMOAlWdzyxiztV05HJeAfsJGHYrLPpvzgw6CvwEfl9D4nubA6xgfYqwzJJw4YjiE9AXxJKB4iz5Bp4l3NEbX%2BXhKQ2ylufzaHt2sXRbvOcZHWZeN7%2Fk4DTGB6S2N6RjGhx%2Bgeey6z%2Bdp4Sc08v1dNmYF%2FRKNWVm9niJzPEBzLeuUDKks%2FL7WCWicfeedmSm6SK9BQ0eksTmVT8qC5hIQIzXC%2BmzdiskRtsXkSPMBoBHv6wqjm%2FGyGfKS7KlDdk0%2BwE3Jwec%2BqkvzFpt9ug3wZ%2BQTZiA82Ay43vK5BY7pTJpPo7o9pj8Kn9cmX0m2aDMf0CAffby%2FbF6C8xpxjtEMu4HvIf9x5%2Bl8dXJ0vuz%2BfqRV0Lpzpz707ir15rhy1ZUqK1rt%2FS2am%2F7deLRbcdWHt6P7C%2FrbX528qVWm0ZroDV8Np6vXEjsFw60Mn37FRXqn3Pe4iUr6TgcgD%2BxWC3e9vtenGLyF5gzQqf5ZQn4fvs%2BuKElOWS6XC9LAEgqKYvcKZVEqF8R%2BX3YGoiJZ773J%2B4P32X3ONu3MXCx20pdXPLu9611M6s9uvzyh%2FZnvtefvY7f0q8dv0n6Xo5PRWclu7M3rz00%2Bd7pReul4YxbOFMQ9xvEjwC8fsQwPkJzSOQVRToKmiqC86njBXkWymvwSiihEX4J%2B4cRDps4GRJeZfgu0lfXt4%2Fnhh298%2BOEN4DIyvlMAlx%2F1KSbpfVnw98cgv9VdG31xYAvFolOQy0VyCI5QKMuCUijazkCRBopgqekD%2B6d3BlQVPxww%2FsFFG6eB8U4QuaWnuyrl0tuQm1hKnTBNf1nmGeD2pydM0%2B1UisKb6Mr%2BCVM10rscReYoMkeRn4wixc%2Fpyj%2BNIjMNpGLnUmPAJzoTS5%2BeK4TXuVdJpaIb3fePzcbO4B6oqGfZI5dhpUJ4GJeq86beEm75aH1vOcKb%2FuTRH1%2Fm%2FyN1KPeZ48XfjG23wAOe8%2FSmzx8c5tiP9%2FtIoiodRepf95HEH1%2B0hCvKyct1S9EF3C98pEDO9BKuGg3uMgAH3xJQ3zmaZGbNL7%2BS%2F6tXNXPs%2FqfYPQkDYtEtX%2BrN6qebZPqCZX2znFv2EjFy%2BzVL6Cf%2FbuWLX2xefMonm9V4bM4SGsnaJ5slMbnUGU1kJT7ZrJ4eTJFPBKackN%2FJMUqOUf45jPJCwDsU3r4AvRx3glkb7HwlgJFIns2Vw2Ig%2F9L2zRwavPwIEHL8g5A5CHkWhEj7UyWidACESNkGIfkHHXMQkoOQHIT8LQg5ErSyAzYy%2BnnJrwQbyvPg8TPmQNQcfrwOfkhJ%2BFEqF%2Ffhh3J68EPN4UcOP3L4kcOPv4QfR8JYduCHmsOPNPxQSW58kU3Xtis0wusWaZ7N3HasCV6Y1sT5CNBy%2FOvWOWjZgZbUt5ujHdxx0CIfAC3pHdEZAy0ZuiIgBy05aMlBy4mClmeC35FQlwhs2QE2Gb2l4hOBjcY2CQv61HUWnNo%2F294758HvyG7cHwc%2F8vNWCHP8%2B9A5hIkgTCna%2Fro9Zl%2FZ33xyaItsxuddvtPnh79j3Mjx0Mnjoe8CzY%2F2Yz%2FuZQeVZPQrz5%2BPSsJty8S4TKOS4vGrl3JUEqGSgvg9YUm0sTeHJTksyWFJDkv%2BFpbEAl9mYEnk4%2F5hWPIMTHjD3TvFD7t75%2BPu0dld3%2FizIv1I3OD40gWO7Cl9HSTn02vu5Xn5RsXo%2FO8J3cuzvcZsu8hEfExU8syFOvs34ERHb5%2Bv6plLfp6%2FmydmXtm5MKf4nS7M%2BY4467sE6W9%2FG9JbAEB%2BYY7yzhtxDyjGH167%2BKnoJ7UHRoxtnf6EPbdFKZ9leeUsS%2BoDFxVxb47l0AcuMj7HEsHvDMT%2BPMzl0yIZmRbJYeifwtB42MrO7IqUTXD1lfiiSIK6taYjtjHamtL%2Fn3tjcJUS9jfabufMBBC1Gi8%2F5yhQMb8O5W2w5OCu2kNHgbJ9HUoxvw4lxyU5Lslxyd%2FikmPh7mBwyw54yS9DeQZEvGVpqHQUT%2FzNZxl2CzjbBZtuYr3moz6%2FdXD95y2fFfvx6jWjuN%2F5r1J3ivaNIviyUfjPt%2Bv9QPALkdBeXl2Sym9GQ1%2B1ulSSk%2Beui5UUBnntVx9KUuVnsqqyXE5W9U7ffUiTXBKOf%2Ffhhfw%2Fsvvdh2IpO5Dx26905EDkG6%2FTvQWslLIJVj5xGUt65x3Gf7%2BM9VedN1W1XNRkyTy76YpXTe3s%2Fq6uSYj0R8P%2BP%2F3Ri7d8ImFvfi62ef7AWfZLjGDGie8pHPpwwqFvLLzjpyV%2BvOs276wePvvxRTN6pVJ6oTFEZLEZvdLpTejlZ8yyDV7y2cGTnx38J%2FBnPD5uo2F2Ju3%2BrWNmxMLZbBmfDSCzMMgNIfH%2FAA%3D%3D%3C%2Fdiagram%3E%3C%2Fmxfile%3E)_\)_
## Limitations
With the solution documented above, we have several limitations as things stand.
* Amplify AI is an unfunded project, which has been developed by 3 developers primarily. We would not receive the required level of operational support if we were to integrate it into Digital Central ecosystem. We would also potentially need to do quite a bit of away team work, whether during integration or to make further improvements to our experience.
* The Amplify AI infrastructure [pipeline AmplifyAI] is also currently set up in Beta alone. [💬](#comment-13)They don’t have a Prod stack.
* [💬](#comment-14)[💬](#comment-15)Amplify AI currently has knowledge bases for the following clients: Caspian, DiCE, Subs-CI, Subs-EC, Subs-LM, Subs-LX. We would need more teams’ SIM folders to be onboarded to the platform.
* In addition to adding more teams’ SIMs, we might also need to review the types of SIMs already ingested. This is because Amplify AI’s main objective was to answer ops-related queries. So their knowledge base might only contain metadata for operational SIMs, which would not be enough for Digital Central’s use cases.
* **Insufficient data for ranking and filtering:**
 * As mentioned above, each SIM ID is associated with a relevance score generated by the FM. But, all it says is if a SIM’s content contains a particular keyword. [💬](#comment-16)It doesn’t really say if the SIM’s content is relevant to the subject of our query in its entirety. For example, if a user queries _**“how can I launch a digital product using launch acceleration?”**, _keyword extraction could result in the following keywords: **_\[“launch”, “acceleration”, “digital” “product”\]_**. The resulting SIM IDs would be results that contain those terms individually, but not necessarily SIMs that contain information relevant to the user’s query.  
[💬](#comment-17)To address this, the keyword extraction logic during ingestion, as well as retrieval, would need to be updated.
 * Amplify AI ingests data from entire SIM folders. Given the nature of teams within DA, these folders can contain SIMs that are[💬](#comment-18) 5+ years old. The Amplify SIM knowledge base doesn’t contain metadata around SIM creation or resolution dates, and[💬](#comment-19) does not incorporate it as a factor in generating the relevance score. As a result, we would often get very old and irrelevant SIM IDs in the response.
Refer to Appendix 2: Parker CX Proof-of-concept [Quip doc BfQDAcmIPrDz] for a better view of the CX limitations.
## Next Steps
* Discuss the CX limitations with @heshamid.
* Assuming we want to proceed with Amplify AI integration for SIM data:
 * [💬](#comment-20)[💬](#comment-21)Discuss ongoing operational support and away team model with @ryyaduva.
 * Discuss the current SIM ingestion logic with @ryyaduva, and align on a solution that satisfies our requirements. i.e. come up with a better keyword extraction, scoring and retrieval mechanism that provides Parker with relevant and up to date SIM IDs.
 * Set up Prod stack for Amplify AI.
* If Amplify AI cannot support our requirements, and we still want a SIM knowledge base for Parker, explore setting up our own SIM ingestion mechanism.
* Come up with a long-term solution for Parker to support integration with multiple data sources in a scalable manner. (There will be a follow-up doc on this.)
Given the existence of Amplify AI and our bandwidth for the year, creating our own SIM ingestion mechanism is not ideal or realistic. We should either work with Amplify to enhance the current mechanism, or simply not vend SIM-based responses via Parker until a viable solution is available.
## Open Questions/Hotly Debated Topics
* Look into ASBX
* Look into SIM’s deprecation plan, and if we should wait for the historical SIM data store and Taskei.
## Appendix
### Appendix 1: References
* Amplify AI - Product Review 11/6 [Quip doc Zh8VAK1b7QoP]
* Amplify v0 | High Level Design Document [Quip doc 0CCtAtq2DZY3]
* Amplify AI Pipeline [pipeline AmplifyAI]
* Amplify AWS Account (Beta): [internal link removed: iad.merlon]
* SPIKE SIM: [SIM P229632303]
* Maxis Threat Model [wiki: IssueManagement / SIMTicketing / ProgrammaticThreatModel]
* Digital Central: Knowledge Base and Ingestion [Quip doc FXnSALyZD6X0]
* Digital Central - Data Ingestion Pipeline LLD [Quip doc MvvxAf7PooY4]
### Appendix 2: Parker CX Proof-of-concept
To test what the Parker CX could look like with Amplify AI integration, I tried to create a lambda in Amplify AI that would vend SIM metadata, as this information is currently not made available. As mentioned above, Amplify AI stores SIM IDs alone, mapped to the team name and relevant encrypted keywords extracted from the SIM data. But, this couldn’t be completed as the Amplify AI packages can’t be consistently set up locally by devs due to Python virtual environment issues, preventing CDK deployments from working. And they don’t yet support testing via SAM CLI, so there were no avenues to test changes, without either getting assistance from Amplify devs to push deploy your code or directly merging your change.
​
To simulate Amplify AI integration, I stubbed a test response from Amplify in the DC POC WebSocket lambda. The POC uses the AWS account: 440744236994 [internal link removed: iad.merlon]
​
To retrieve Amplify’s SIM metadata, we would require a request-response model like:

```
Request:  
{  
    "query": string  
    "knowledgeBases": List (optional)  
    "maxKeywords": int (optional) // Max num of keywords to be extracted from the query using an FM  
    "topNResults": int (optional) // Top N results to be returned for each keyword  
}  
  
Response:  
{  
    "retrievalResults": [{  
        "id": string  
        "knowledgeBaseId": string  
        "score": float  
    }, ...]  
}
```
The Amplify lambda would then need to extract `maxKeywords` from the `query` using the same prompt to Claude that they use for keyword extraction from SIM content. With the extracted keyword, we could query the `amplify-ai-knowledge\_base-db-\*` DDB table, once the keywords have been encrypted.
​
I used the test response below for the POC. (Since we can’t decrypt the keywords in the Amplify DDB, I had to work backwards from SIMs to figure out what the extracted keywords were. The test response contains SIMs related to the “Pix” payment method.)

```
mocked_amplify_response = {  
        "retrievalResults": [{  
            "id": "168aab26-b210-4cc9-b8cd-a45370100b3c",  
            "knowledgeBaseId": "AskSubsCI",  
            "score": 1.0  
        },{  
            "id": "86ed247a-e107-4cbc-ad6d-5722ecae9319",  
            "knowledgeBaseId": "AskSubsCI",  
            "score": 1.0  
        },{  
            "id": "a0099b1c-0895-4b99-a0cb-88623363e377",  
            "knowledgeBaseId": "AskSubsLM",  
            "score": 0.9  
        },{  
            "id": "55bda4b0-34f4-4c87-8998-032b1dfe9b12",  
            "knowledgeBaseId": "AskSubsCI",  
            "score": 0.9  
        },{  
            "id": "78e982f4-83d0-4265-b708-0dc5d9929472",  
            "knowledgeBaseId": "AskSubsCI",  
            "score": 0.9  
        },{  
            "id": "f6fda48b-1229-49f1-b87c-70b9af7f92e0",  
            "knowledgeBaseId": "AskSubsCI",  
            "score": 0.9  
        }]  
    }
```
Since Amplify as a “knowledge base” doesn’t provide content that can be fed to the FM, we need to treat it differently from Bedrock KBs. The POC chatbot handler logic was as follows:

```
Retrieve results/chunks from the DC KB  
If none of the chunks have a `score` > 0.5:  
    Retrieve results from Amplify.   
    Stream a generic soft-landing message, and feed the Amplify results as metadata.
```
The resulting [💬](#comment-22)CX is as follows:
[image: Screenshot 2025-05-02 at 5.06.28 PM.png]_**Fig. 3:** Parker’s response when we can successfully retrieve chunks from our knowledge base_
[image: Screenshot 2025-05-02 at 5.05.59 PM.png]_**Fig. 4:** Parker’s response when our KB doesn’t have relevant data, and we fallback to Amplify’s metadata._
As highlighted above under limitations, the relevance of the SIM links is not that significant. For example, the most relevant SIM for the keyword “pix” was AskSubs-3877 [SIM AskSubs-3877], which was a technical question from a dev working supporting the Pix payment method in Brazil.
In most cases, these SIMs would only give the user some insight into who to reach out to for additional information. To help with this, we can specify which team the SIM belongs to, but we can’t display additional information, as per Maxis’ restrictions.
### Appendix 3: Sample Amplify DDB Record

```
{  
  "keyword": {  
    "S": "HfRSlNwKp5xj60fFVZA5cicZFEgS0We+jMsp0Vi2f+5tDjCb1Ncpy4QT2qDIuUCT"  
  },  
  "knowledgeBaseId": {  
    "S": "DiceSharedInquiries"  
  },  
  "items": {  
    "L": [  
      {  
        "M": {  
          "id": {  
            "S": "d2a7faf2-7fdb-4b56-84ce-d9f517027711"  
          },  
          "score": {  
            "N": "0.8"  
          }  
        }  
      }  
    ]  
  }  
}
```


## Comments

### Comment Thread 1 {#comment-1}

> such as auto-bots

Prashant Brahme: they never intended to build any front end capability, is it?

Nitish Sekar: The way Amplify is designed, it's not possible to have a unified chatbot CX like Parker. Their frontend is used by clients to create applications and KBs, and configure how they would be used.

Rohit Yaduvanshi: This is true - we don't intend to create auto-bots ourselves.

### Comment Thread 2 {#comment-2}

> S3 buckets.

Bhubaneswar Bisi: Whats the requirement for this ? example ?

Nitish Sekar: Didn't look into this specifically, but should be as basic as configuring an S3 bucket as a data source for a Bedrock KB.

Rohit Yaduvanshi: creators have option to put any file in s3 bucket (such as quip docs, code packages etc.) - which amplify can ingest and create knowledge base.

### Comment Thread 3 {#comment-3}

> S3 buckets.

Bhubaneswar Bisi: Whats the requirement for this ? example ?

Nitish Sekar: Didn't look into this specifically, but should be as basic as configuring an S3 bucket as a data source for a Bedrock KB.

Rohit Yaduvanshi: creators have option to put any file in s3 bucket (such as quip docs, code packages etc.) - which amplify can ingest and create knowledge base.

### Comment Thread 4 {#comment-4}

> FM

Bhubaneswar Bisi: you mean Foundational Model here ?

Nitish Sekar: Yes . I didn't add a glossary as I'm building on information present in my previous docs. But I can add it nonetheless moving forward.
👍 1

### Comment Thread 5 {#comment-5}

> As a mitigation, Amplify AI stores SIM metadata in a DynamoDB table. They first extract relevant keywords from the SIM data - using a FM and feeding it this prompt - encrypt the keyword, and store it in the DDB table along with the SIM ID, KB name (i.e. the team name) and the relevance score provided by the FM.

Prashant Brahme: Is there a sample record we could look at?

Nitish Sekar: Adding it to the appendix. I wanted to show the table post-review.

### Comment Thread 6 {#comment-6}

> If the integration point is a SIM folder (i.e. an auto-bot that needs to respond to a newly created SIM), Amplify will retrieve the SIM metadata from DDB, query Maxis to get the SIM content, and feed it to the FM as context. This response can then be returned, as it is displayed within Maxis’ ecosystem. For more information, refer to this section.

Prashant Brahme: Do they have periodic jobs that poll the SIM folders and fetch latest SIMs?

Nitish Sekar: Yup they use EventBridge to refresh their KBs: https://quip.com/0CCtAtq2DZY3#temp:C:NGD2d1d9b48a0ad4d8ab87accf1d

Rohit Yaduvanshi: Right now we don't have - but something that can be enabled.
👍 1

### Comment Thread 7 {#comment-7}

> Wiki

Vaibhav Tyagi: are we planning to ingest quips in future by leveraging internal amazon MCP server?

Nitish Sekar: Depends on Rainy's data collection strategy.

### Comment Thread 8 {#comment-8}

> The backend data collection that we will do would realistically provide us more information than would be available in Amplify’s KBs.

Bhubaneswar Bisi: May not be. The backend data would be holistic Service level Data. But the SIm/TT based data would be more towards learnings on issues/queries which might not have documented yet

Nitish Sekar: Fair callout.

### Comment Thread 9 {#comment-9}

> The backend data collection that we will do would realistically provide us more information than would be available in Amplify’s KBs.

Bhubaneswar Bisi: May not be. The backend data would be holistic Service level Data. But the SIm/TT based data would be more towards learnings on issues/queries which might not have documented yet

Nitish Sekar: Fair callout.

### Comment Thread 10 {#comment-10}

> id

Rohit Yaduvanshi: is this SIM-Id?

Nitish Sekar: yup

### Comment Thread 11 {#comment-11}

> differently

Rohit Yaduvanshi: We will also need to obey throttling limits from Maxis. This is not applicable for other knowledge bases

So it might become important when to use wiki KB.

[package MaxisThrottlingRulesUploader, file configuration/throttle-rules/Maxis/MaxisThrottleConfig.cfg]

### Comment Thread 12 {#comment-12}

> 

Prashant Brahme: Do we query the Amplify AI KB for all queries or depending on certain criteria (eg: intent etc)

Nitish Sekar: not all queries, but I'll cover that in the next doc that would cover our approach towards retrieving data from multiple data sources. It could be intent driven, or simply a fallback if Bedrock KB's can't provide relevant chunks. Depends on the nature of the data source.

### Comment Thread 13 {#comment-13}

> They don’t have a Prod stack.

Prashant Brahme: So I'm guessing no App Sec review yet?

Nitish Sekar: nope, not that I'm aware of.

Rohit Yaduvanshi: Started the app sec review - but haven't completed it. It would need to be a red app.

### Comment Thread 14 {#comment-14}

> Amplify AI currently has knowledge bases for the following clients: Caspian, DiCE, Subs-CI, Subs-EC, Subs-LM, Subs-LX. We would need more teams’ SIM folders to be onboarded to the platform.

Rohit Yaduvanshi: How would governance work? How do you get the knowledge-base Ids for these teams?

### Comment Thread 15 {#comment-15}

> Amplify AI currently has knowledge bases for the following clients: Caspian, DiCE, Subs-CI, Subs-EC, Subs-LM, Subs-LX. We would need more teams’ SIM folders to be onboarded to the platform.

Rohit Yaduvanshi: How would governance work? How do you get the knowledge-base Ids for these teams?

### Comment Thread 16 {#comment-16}

> It doesn’t really say if the SIM’s content is relevant to the subject of our query in its entirety.

Prashant Brahme: I thought this was due to the limitation around Maxis's data classification. Wouldn't this always be an issue?

Nitish Sekar: No this isn't due to Maxis' restrictions, rather a byproduct of the approach they use for extraction and scoring.

A more nuanced scoring mechanism can/should be implemented to support our requirements.

Prashant Brahme: Got it, maybe we should make it more explicit that the approach they have chosen is not in alignment with the information we're looking for from the KB
👍 2

Daniel Saw: Can we compare the prompt against the ticket summary via this api? - [internal link removed: prod.artifactbrowser.brazil]
👍 2

Prashant Brahme: Does Maxis have concerns around clients storing ticket summary?

Nitish Sekar: Dan: could you elaborate?

Prashant: Yes. Nothing apart from SIM metadata can be stored.

Daniel Saw: 1. Get List of SIM IDs based on relevant words. 

2. Iterate through each SIM ID to get ticket summary

3. Have another prompt that compares how relevant the ticket summary is to the initial query from the user. 

If the latency is too high, we could fallback to a non-ranked list.

nvm, not useful since ticket summary is actually not the content summary

Rohit Yaduvanshi: A SIM which has all the keywords would have highest score. We can tweak the prompt to generate score for SIMIds that matches query. Prompt is customizable

### Comment Thread 17 {#comment-17}

> To address this, the keyword extraction logic during ingestion, as well as retrieval, would need to be updated.

Hesham Darwish: do we have an idea of LOE needed to update this logic ?

Nitish Sekar: Non-trivial. We need to come up with a new approach with the Amplify folks, and even then there's no guarantee that the resulting CX would be consistently relevant.

### Comment Thread 18 {#comment-18}

> 5+ years old.

Rohit Yaduvanshi: the scoring logic can include SIM creation logic.

### Comment Thread 19 {#comment-19}

> does not incorporate it as a factor in generating the relevance

Hesham Darwish: Can this be done tho? Could the Amplify logic be updated to incorporate that?

Nitish Sekar: We can, and it would have to be updated. But we need to have that discussion with their team based on how much we want this CX.

### Comment Thread 20 {#comment-20}

> Discuss ongoing operational support and away team model with @ryyaduva.

Bhubaneswar Bisi: Rather than away team model. We should find out how AmplifyAI team can help us with in house prioritization with adding the capabilities/features. Given its recently created and evolving.

### Comment Thread 21 {#comment-21}

> Discuss ongoing operational support and away team model with @ryyaduva.

Bhubaneswar Bisi: Rather than away team model. We should find out how AmplifyAI team can help us with in house prioritization with adding the capabilities/features. Given its recently created and evolving.

### Comment Thread 22 {#comment-22}

> CX

Kyle Short: Yeah, this really goes against the spirit of Parker. Requiring a user to click into a bunch of different SIMs is just not an acceptable CX (IMO) for Parker.
👍 1

On that note though, does MAXIS have any plans to vend their own SIM knowledge base? They have to have something on their roadmap right?

Nitish Sekar: For sure. Especially when that additional click can still provide bad info.

On the Maxis KB, I haven't come across anything that suggests they have plans. Going by their threat model documentation and stance on displaying data outside SIM, I doubt it.

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | FXnSALyZD6X0 |
| Quip doc | Zh8VAK1b7QoP |
| Quip doc | 0CCtAtq2DZY3 |
| Quip doc | MvvxAf7PooY4 |
| Quip doc | ucebAONFNXVU |
| Package | AmplifyAI |
| Package | MaxisThrottlingRulesUploader |
| Pipeline | AmplifyAI |
| Wiki page | IssueManagement/SIMTicketing/ProgrammaticThreatModel |
| SIM | P229632303 |
| SIM | AskSubs-3877 |
