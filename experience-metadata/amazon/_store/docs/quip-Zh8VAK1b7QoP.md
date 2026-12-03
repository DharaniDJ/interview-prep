# Amplify AI - Product Review 11/6

| Field | Value |
|---|---|
| Type | Quip document |
| ID | Zh8VAK1b7QoP |
| Project | Federated KB (linked) |
| Words | 5564 |
| Depth | 1 |
| Found from | linked from BfQDAcmIPrDz, EkKGAIhVeTYR, WQbsAAduJlRr |

## Outline

- [💬](#comment-1)Why this is important?
- [💬](#comment-2)Solution approach
- Measure of success
- Product and tech requirements \(P0 and P1\)
- Mocks/ screen shot
- Milestones/ roadmap
- Operating model/ execution model
- Partners/ clients
- Risks
- FAQ
- [💬](#comment-7)Appendix
  - 1. Detailed Milestones/ Roadmap
- Comments
  - Comment Thread 1 {#comment-1}
  - Comment Thread 2 {#comment-2}
  - Comment Thread 3 {#comment-3}
  - Comment Thread 4 {#comment-4}
  - Comment Thread 5 {#comment-5}
  - Comment Thread 6 {#comment-6}
  - Comment Thread 7 {#comment-7}

## Content

**Amplify AI** is platform to build developer productivity applications using LLM within DA (Digital Acceleration). The platform provides capabilities to use DA Knowledge bases and LLM models hosted on AWS Bedrock to contextualize the prompts for the team and fine-tune the responses from the LLM based on the team or DA knowledge repository. Within DA, multiple teams are trying to build Q&A systems like Oncall helper, Slack Auto-bot, chat bots etc to reduce OE bandwidth. Amplify AI is aiming to simplify this effort by providing access to DA specific knowledge base and integration options with SIM, Slack to resolve customer queries with minimal SDE intervention.
​
There are possibly multiple efforts in the company to provide such capabilities but none at a stage which are ready to adopt/on-board. We are making minimum investments (part time effort from team members from different teams) to explore and build something in small increments. We’ll periodically re-assess the outcomes and learnings to identify opportunities to leverage published solutions in Amazon and determine custom needs and scope.
​
## **[💬](#comment-1)Why this is important?**
We expect the On-call help solutions created via Amplify AI to reduce the resolution time of tickets/ queries from XX days to YY days. Experiences from similar chat-bots in the past show that on an average 30% tickets/customer queries can be closed directly by BOT response, without any developer interaction, freeing up developer bandwidth for more complex issues. During DA Hackathon in Q2’24, we saw 17 teams within DA proposed a application that aimed at building Bots/tools to improve productivity of on-call developers. Developers from DA have option to use tools created by central teams in Amazon/AWS (Cedric, Amazon Q, Smart TT Assistant, Partyrock) or create a application of their own. The central tools from Amazon are not trained on DA specific Knowledge base and are slow to react to specific requirements from teams. Individual teams are not able to utilize the full extent of LLM features since they need to comply to privacy requirements for various tools. Amplify AI aims to maintain an updated Knowledge base for DA that will provide accurate context to AI and prevent model hallucinations. We will also acquire and maintain privacy certifications for the most sought integration tools (SIM - ) for DA. Handling this work through a central platform like Amplify AI, will reduce the SDE effort that each DA team would have required for this by 2-3 weeks. Additionally, Amplify will enable real time feedback collection and automated re-training of model to maintain model accuracy.
​
## [💬](#comment-2)Solution approach 
[image: image.png]**Fig 1.1**_ Retrieval Augmented Generation \(RAG\) in overall Amplify architecture _([Edit]([internal link removed: design-inspector](Macintosh%3B%20Intel%20Mac%20OS%20X%2010_15_7)%20AppleWebKit%2F537.36%20(KHTML%2C%20like%20Gecko)%20Chrome%2F129.0.0.0%20Safari%2F537.36%22%20etag%3D%22NbjLHxLW6QE-QCdLt3Se%22%3E%3Cdiagram%20id%3D%22ijMlf88C-QJbEDUkAbNRD%22%20name%3D%22Page-1%22%3E7Z1rc5s4F8c%2FjWee5wUZkLi%2BdJKmm23TbZtuut13XIRDY4MLOIn76VcyyAZfMHZ8kewzs7ONZQxCSDo%2F%2FuccqYOvBq%2FvU3f4eJcEpN9BavDawdcdhDRLM%2Bk%2FrGRclmimXpT00igoytRZwX30m5QH8tJRFJCsLCuK8iTp59GwXugncUz8vFbmpmnyUj8sTPpBrWDo9kitGqzg3nf7ZOGw71GQPxaltlE5%2Bg8S9R75lTW1%2FGbg8oPLguzRDZKXShF%2B18FXaZLkxV%2BD1yvSZ63H2wX9NfzsOa%2FWu%2FjL70c1f4q6Hz79UMqzxeQ1Z8ffBg9uf1RW1kDT834lWTJKfXJNMj%2BNhnmS0h%2BlZWFx9CiNO7j7qtD2jXqxEsXZkLYgPRB3nzX6vx6Jo0BRtT8vv189XF%2Bp3%2F%2F98h4%2FaJ8%2B%2FPvh%2B8OHb%2B%2BVxgpmJI3cfvTbzaMkVp5JmtF%2Fiws%2Fl4e45bNJl9S1vI17MnDjPPKv3dy9SuLcjWKStjl78es8jeLexygnqdsvOklO4rxF8w7TZEjSvOy1j3nOulu3g27of%2FQkST%2FpjS8y4o%2FSKB9fuAP3dxJfBOSZfh0moziY1It%2BCCK3l7oD5TnKRtP60nKXPizDMUzFx0Go6D7yFU%2B3HfpRtULTdj3fsSY1uSnu5Pbr7cLz26hWCw8Z3fjJYJjEtD0y%2BsHWXVv1jFAxTB0puqtZimPYhkK8MPBMI9Q94u%2B2abJxlpOBMmBzBn1KtETVDewYjqXoyMaKHpqGYquOqrjEtEInwMTRnWqj0D%2BW9w%2F%2B7ZJBwL8qR9smI286FaRt%2BtCRR6Em9SjUYBSe3ShMvJ%2FMgCO173qUIib3VXZi2l38qP9tPCzbnI4J2vN8Zdp2xXF8%2BLrqL%2BQ%2B4O4H459ff6g%2Fexb9xbOCZ8ZxOuCzfMwNfcpahbAzqB18%2BfJIu%2Bv90J085RfKNrTsMR%2BwatFBeTm15ezYXt%2FNsvJvWqPIL%2F%2FO8jR5mlID%2B1ngZo%2BTS%2FAPn92cjop4UoJUVlrcCR1KOeEQ1XbaKQ9Mg%2FDvIe3uxc1UaCjLSM7a8KE6TnGlUd6TZEDydEwPLq%2BtaGrxrNVx5XCkvsxQyFDL8z9WMMiwnPrk0pueetZxdjk5Xmk3d%2Fo1Qs77L3fWe6uL775%2F%2FfTgKE1dQYLZsbn6MD1KMD3uvVH00NAcRwuVEPsmbRSdNoqnqnRUYMNUXc9Bob6qUaZ1eHl5uXjBF0nKbpGezmF3ym6CzgF0QlGyMe3Xr0pML4hzNg%2Fv8g5rLd5jL5IKnTtHfj5KCauHpxPi%2Brai6sRQdEIfuG06tC8Ghhl6jm55lrfXG2wcotHPu35o21fKlz%2B9d9d%2FP3W9T1%2BvDzM%2BVcP3Daz5SoB0TdEdH9OuGLCGwZZl%2BYaOzHAflppVvzDWWxvuR5e%2BrvfbmG3NaDTbJKCv6%2BXHJM0fk14Su%2F13s9LLumGvGHH6CNPxP6z8wuAff5SHTT5cv9Y%2BjctPP0mej0ulwh3lCS2aXfljkgw5JNTsP5oad1bl7Ux7dYQtby2jlEjctEcabYi9NSwUosdtsKb7LzJFSvq05z6TuQuJCAiaITUg8OrLAAh7eoI7boFFqxRooa%2BaJlGwbTIWIapiY1VXTJ%2BEOjW5qltqhIe%2Fd3vf925qlkfoPKb4IUUw3VU1xbWMQLE1EmAKIMgoEfVAhGAammGZSFUs3aP1sVRCbaATKJ7jhYbpmb6n75cQgHyXkC9g0zGxyW6NTTHtZU2cdBK8YwLvNPGOLTfv7NjiAe9IxTsm8A7wDvCOlLxj9nPmC4no3Zi9fMIMRZHHC76MSFbcSfEFPa03f%2FDk7iun2J3XqFl9mjGTtoHTSJtzFFUdSIsQRftGRFGBpOzMrGcWB3YEcxSVGjP3E5VzcsVRpKklTlUdRdYcVYiFRXKrQBKJQGdvO8BLdNpeopkR26QGSGXRhDfMw34zubz%2FSCcReu3ChAJ7iKG1VMI536q1zHxSNY%2FUzEEloU%2FKbKvRaA6INA00gmSJrG2uvgw8IqtQIbBIwwc3qDSg0oBKIxkprVdpPn68axJovHS%2BJEyYAFPhJPPXKOFfKNkEZWjzqpo2fC1%2BVn7PT%2FS%2Fq747CmiHp7eg%2FuFGT6Piz29R7sbFnyT3%2F1%2BpVXHJQylHJihHbZQjZKp15QhfGC21I0NkWjMlgTWJpjywZ6AcnZ1yRA1ra0t3BG3pIC86u3rVk1Jd0qydqUvbq0SrdClrnTC1f3nJaisvQQhQ4%2Fu5JQmwNFdftCnngArLjlvg7eoScCcIRacF1rLqwptKo4KJS%2Bz65DU%2FTgRQM36BjlNe26knimuG1lLFQSJTkSxQdE7W9FyMDag4p6PiTC2YMBKNoO9Lcko0bX09EmVW2W1lFQtklSZZRRY%2FUHP1RZsmTimbWuCgnb1LShCzA1IMxOwcSVb5ECcv%2FQlDLETpXLoZOY7c0py3DnLLqoQrA7XTW%2FhxYuKSLHnoEk06YFFAbzk7vWVq2gpDJozqIuhCFXKqLu3TrrZeGfB0srCctnoOrAzYqOfInYSlQRLW3vOQBNZzYGVA0HMEoO9TebUSTM%2B5Tgb08vR3C8LOMglnDylZ97d3RTj69%2BgpmgamXxwtBcsBLamVloR0fIpikiMJqkk044E5AzHp7MSkRbu60tAJIzTt%2BC1HQqGJthjJ8hU4MQvGWqMxaY0IMTlNjRPoGKGt400OYJZ%2BmERsDNOjjcuOcU1LmDBUsNTkB7Q1e8xe9EnITsWYIPLdfrcszplodJkV9PBtoiApungEMd32ckoQ9gJB6GgRILgXS0yA0GTZRa%2B5%2BqJNAmAvpbeXwIEbyxoVcwTr%2FwmhqOzMEYUaIYHEQZftRN2ZJmjX9oGsigw79wsd0otT2xRyiVZQlrV29pRX%2BMwIqoIamJu1stMi26qfo%2Bgg5c9mXWvhTKajNp%2Bo8JUtnGjS1ab3fWxE4f1YUkRBJ4oo4Jc4OQMOVnSJFf0rpm1Ne5aqTGaYp0nDq79qyx1v%2F%2FZdfeuEt%2B%2BVb9947u0bGUuW38eOdK%2FfWG7bxnHq1GwbvH7D67ds1ruNnYLXchGAIgwrT6o7HLJmS4m7C5zQASe2wonSftRwggsoEuGELjdOrLSZgBOAE4ATh8WJtVYKYEIAmFgBDNvs8dN%2BP%2BUNk022TxqpuRGmAYrTtJR%2FOpVslnYJLJ03uhvWp6HwbUDW56HwmEQhE1GWexQwl7PHS0%2Bwwp%2FQTVN3XDmspMyVV6ETZ%2B0qGBtzw6s4o3jOCiRLem9z9WUgMGl38YFFZsHjdD6QecChq%2B9Yjn578tdBQXB9%2Bkw3zl6YATnGqicapKq00qYMXM9U0VvuFSR2ogq3qsJz0TnZ03MxN6DVSaXVNY5PbsKOIEAd5n1BwjyUlNqZiDy7%2FRW80NZ7hSAVpQ0haLzLcedVOQPWwlOXEILYviveIsITQnP1RZsGwB5Kbw%2BB8zb1Xc0ZJHBUCeCocke9AW0iav%2FeCAkIIKEFJCC%2BXRx31GB1ARKsJTksgkMC93dKCgkIIAEgQcwbPDtImDNIAAkCQMLEs7CLQNiadQRKWEUJOt%2F9pOxsS7a0My3pIEHupBq0Yy8mQAJAAkDClpAwb5CAEgSgBGl3fkFGI5VADATPz5nb%2BcVEC1giYQwEMiThEolmHbBoEANxiqQm5dYvfIIT7c3loGjSTAvt03Fw8467O9n7ZZYt86P63YrUmVr%2BzY5yeoqW2Gc6DioVjvXpOM7WIHOgbJxN02jMOkbpllkdFYvrjmmO1vSDjrhpN1juPYh59UWbOA8Yu4923ARvT7s5pQ17YNMaUMJgcTiheU9vDn6t8l65xupKwNsRqInEZlhkODu%2BtKTLHTyrSxQ8C%2FyzB3wHAAIAAgCSE4De7IvLNnHGrbzam7f2cydLHLHeHIWRf7Qd%2FVCz7gc%2BQi5u1aQqbLV0EZqOyByHZNGxJJoMwdKBi%2FC8XYTZvGkTx2MoqPB9QIC6J%2F2ijD4k2gp0Zs7Zoour9zCecMcSzmExzUoZlcxAJy2M3hLS4WfKhm689FSe6z%2F1JqRB2aU%2FsWqMW%2BIop3Zj6SmfZoinevX4quIqW%2BBT61hvq5GYINa7dO9Z9bRxzcJLkGlJtDdfFE5QZLIkQabm6os2AwIgSA8IAL6bSjwrbPGicTsCQEn0xnVAegoJCRitvBEhMKw80wYhdDQXmM03KqyuPCPdJkxYbucZlsh5BgQBBHHSBFG3R4AIAiDCCjTYJiS7eXelN4RkSxOxwxenXR%2BxY2yNH%2BcQsIPl3qkJrzSs4jHHvp7g3hcbFzhgZ8eJPhCvAygG8TrCxOvc0lbs8VUP1DJLSIQQnfvbuw6id6ne9yeMzf789o0hT368gB3cvNQQBOxM08vq4pGi8QK50%2Fo5CAiPchJNiGDtIGbnFAW1xvG5xOw2G7wjSEyHeReSMIwnTnIWWzWpabYCL1p7o5qXCQJvVPmtdVHfJrJsuPoax9JthIBlWSaoufqizQVgPaW3nkCFm2ogS6wS%2BKQEUGFSEtJu%2FPhWToDA11bCg63NgYJuLIKCLt06x1juyFcMka8ACoLe4NmBQs0gASIIgAjdwbAfheO3IoItKCIwHw0PltGEQwaM7XlksOxFZJAv1NWWGxlsQAZABjFv8OyQoWagABkEQIY2sR3dIX1qU0HoGJsgFIs9QbzE2m2e%2BZImPNnGVi8WZQsZAyYcSSBEolkGzBcETJwiljUTSM2WHQFDDrOaoYTREOt4YYNlcdvn3BxoWVzyGuWV3RPopx%2FlOdnfs70T2Ae%2BdUJlywVroz0XiibaZ0aPXj6s9Rk9fLEeSOlp6KkSYE1z9UWbtU6Z0KRdSxjSc0A%2B2o6%2F9zX5on13%2BU2z8eSkrebI001o68i7TG1DaSLBFmx40Dze5Q6S1QUNkgXYgr0LALYAtgC2DgFb7Xf4lAa2bKRXcetCRU6zMEY%2FfObeOAExTMeAYU0zgSz7FTRXHzBMegzjAxUwDDAMMOwcMGwusOnv2%2BXhTM20tkngUtHeELi0Pt%2BqvjeToS1uNKAbpbtJnrAlPtyEZx3JAQFMCIQtnXTYErNUm1x7r8FKu4aIsw5WMmYztCDBSgfQUlqvCGyBlNK0pKoqCV40V1%2B0eeSkJAiBVwTecTI%2FyC8gv8CKwMJkjd1Mt7XYwTLA019%2BJX6SBswuHSMPTYd1e1vJOQgbc7nwy7Z9WpqHxtfUEZO4uL0WnrgkmrfAKIGgc3aCDreOM3smjrwDK%2FP6KZls43lDL%2Bf2yAqEaLugjg5r7rWBBvpuVEMG3UELyOCoi8Qg9vI5utwr7umw4h7YR0Fv8BS5r3GILjVLsIyOAIIIfTDBVKtIufSwo52m9ebVb4Afygs5eH4BPoyWLH%2BzbLdpZAvNELKsftNcfWAIYAjRbvDsGIJZKthxWjiAiAb05p%2FfqjQYGpBCG1JA6hwpTNflrXKCdNsAGTwCR05O4NUHTgBOEO0Gz44TagYJEOHAiMDaL0nyyqHv2aC6Yw%2BbFv4H%3C%2Fdiagram%3E%3C%2Fmxfile%3E))
​
RAG, which stands for Retrieval-Augmented Generation, is a machine learning technique that combines information retrieval with text generation. RAG enhances language models by allowing them to access external knowledge sources during the generation process, rather than relying solely on the information encoded in their parameters.
​
A [💬](#comment-3)RAG based LLM application is based on an offline Knowledge base which is prepared by ingestion of relevant text content from Domain knowledge sources. Internally within Amazon such sources could be SIM, Wiki, S3, Code, Slack, Quip etc. In real-time (online), when a question is asked, RAG framework queries offline knowledge base to retrieve a Context which is then augmented as context with the question for LLM to answer the question. Following is an example of a RAG based LLM prompt:

```
You are a helpful AI assistant answering client questions on behalf of a   
team's services and products.  
<context>  
{context}  
</context>  
  
<question>  
{question}  
</question>  
  
Use the information within the <context></context> tags to   
answer the questions within <question></question> tags in markdown format
```
Here _context_ and _question_ are inserted in the prompt based on online query.
​
AmplifyAI in a nutshell, is trying to solve 1) creating knowledge bases using Amazon team specific domain knowledge sources, and 2) integration with conversation tools (SIM/Slack) to integrate LLM for answers.
## **Measure of success **
Our target for 2024 is to
* Onboard 2 usecases to Amplify AI - To achieve this we are working with 4 teams ( 2 from Ramya’s org - Post Transaction Team and DICE FC team) and 2 from Ratish’s org (Subscriptions and Everest) for the first phase of implementation.
* Achieve model response accuracy of 70% by EOY - We will collect feedback on model responses from the respective teams. We are targeting [💬](#comment-4)70% accuracy in 2024 and will incrementally improve in 2025.
## Product and tech requirements \(P0 and P1\) 
After reviewing the ideas submitted during Hackathon, below is the high level product requirement for Amplify AI.
* As a developer, I am able to select Seed data for model training from variety of sources maintained by my team - Wikis, documents, SIM Folder, past queries, oncall runbooks, stack-traces, code base and design docs (wherever applicable)
* As a developer, I am able to use a localized version of LLM model customized to the data of my own use case.
* As a developer, I am able to limit the access to the raw data and usage of model customized on my data to other teams.
* As a developer, I am able to integrate the trained model to various existing Amazon tools - SIM ticket/ SIM Template, Slack, custom chatbot, Quicksight DB, Document template,
* As a developer, I am able to provide feedback on the model response that will be used to auto re-train the model
* As a developer, I am able to create and update Knowledge base particularly for my usecase.
* As a developer, I am able to have followup conversations on Amazon tools - SIM/TT/Slack/Chatbot.
​
We will develop the following P0 product capabilities in Amplify by EOY.
* Output Integration - SIM and Slack
* Input/ Knowledge base Integration - SIM and S3/Wiki
* Feedback for Model results - Generate model efficiency metrics
* [💬](#comment-5)[💬](#comment-6)Model Used - Claude Sonnet
* Customers targeted - Dice FC, Subs, Post Transaction (Caspian) team
## Mocks/ screen shot 
There are two main customers for Amplify.
* Primary Customers: App Creators   
These are the direct users of Amplify. They include teams that use Amplify to assist answering SIM/Slack queries. Creators use Amplify to:
 * Create and manage knowledge bases
 * Configure applications with knowledge bases and integration points (like Slack or SIM) for QnA assistance.
 * Provide feedback on generated answers
* Secondary Customers: End Users   
These are the indirect users of Amplify. They are the clients of the app creator teams and. End users:
 * Use integration points (SIM/Slack) to ask questions and receive answers
 * Benefit from the knowledge bases without directly accessing Amplify's interface.
 * Provide feedback on generated answers.
​
Primary Customers are able to create Knowledge bases using SIM folders, Wiki or S3 content. This knowledge base serves as a context by Amplify to answer questions. Primary customers can create customized applications using their created knowledge bases, and that’s how Amplify create tailor-made GenAI applications for each different use-case.
​
On AmplifyAI tool, customers can access already-created Knowledge Bases and Applications. These Knowledge Bases are shareable and reusable (within permissions groups such as POSIX, Teams). An application can use multiple knowledge bases as context.
[image: Screenshot 2024-10-16 at 8.12.54 AM.png][image: Screenshot 2024-10-16 at 8.11.00 AM.png]**Fig 1.2**_Primary Customers can browse already-created knowledge bases and applications_
​
​
They can also create new knowledge bases and applications through UI tool. An application can be created using multiple knowledge bases and one integration point (where Amplify will listen to questions and post answer). Optionally, users can customize prompt based on their use-case.
[image: image.png][image: image.png]​
**Fig 1.3**_Create Knowledge base_ (left); _Create Application_ (right)
​
​
Secondary customers will see response from Amplify application when they create a SIM in application integrated SIM. They can also comment on the usefulness of the answer using a followup comment, ex: `#amplify 5`. Additionally, team oncall/members can also validate the answer for the secondary customers.
[image: image.png]**Fig 1.4**_Amplify bot asking for feedback for its SIM response_
​
## Milestones/ roadmap 
Following are the high level milestones planned for Amplify Implementation
||A|B|C|D|E|F|
|---|---|---|---|---|---|---|
|1|Sr No|Milestone|Owner|ETA|Status|Comments|
|2|1|SIM API approval ASR|Rohit|10/3/2024|Complete|​|
|3|2|Align with DA teams for on-boarding to Amplify|Hamir|10/15/2024|Complete|Aligned with 4 teams|
|4|3|Bedrock Setup and Invocation through Lambda|Khoa|11/3/2024|Complete|​|
|5|4|Ability to listen to SIM events|Tatiana|11/8/2024|In-Progress|​|
|6|5|Generate Answers for Prompt Questions using Bedrock|Khoa|11/19/2024|In Progress|​|
|7|6|Rank Input content for Prompt Engineering|Khoa|11/19/2024|​|​|
|8|7|Integration with S3 for Input Knowledge base|Rachana|DFD 11/8|​|​|
|9|8|Generate LLM responses and post to SIM|Tatiana|11/30/2024|​|​|
|10|9|Create UI for Amplify AI|TBD|TBD|​|​|
|11|​|​|​|​|​|​|

## Operating model/ execution model 
Each SDE in the development fence, contributes part-time bandwidth to this project (2 days out of 5 days per week - 40% bandwidth). This translates to roughly 6 days( or 1 week) per month (considering once a month oncall week).
For maximum parallelization project is divided into 5 work streams - with one SDE working in each. We will come up with standard development guidelines since contributing SDEs are from multiple and different teams. CRs are reviewed and could be merged by 1PR from fence. We conduct weekly once sync - where we discuss any open design discussions and cross-stream issues/blockers.
​
[image: image.png]​
**Fig 1.5**_Project Architecture - which is also basis of workstreams_
​
These work-streams and owners are:
* _LLM Infrastructure Setup (Owner: Khoa/Kewei): _  
This module is responsible for establishing Large Language Model (LLM) capabilities and implementing prompt engineering. Using this module, Amplify will generate answers to queries and keywords for SIM content storage. It also includes ranking multiple source content to produce the best possible answer.
* _Input Data Ingestion (Owner: Rachna): _  
This module is responsible for integrating with input sources and ingesting/storing data within Amplify for created knowledge bases.
* _Answering (Owner: Tatiana):_  
This workstream involves listening to application-configured integration points (SIM/Slack) for queries and utilizing the LLM infrastructure to post answers on these integration points.
* _Frontend and APIs (Owner: TBD):_  
This module encompasses the API layer and the frontend for users to manage knowledge bases and applications. It handles permissions and knowledge base sharing.
* _Feedback (Owner: TBD):_  
This workstream is responsible for implementing feedback ingress points, allowing users to provide and record feedback.
## Partners/ clients
We are working with the following teams during the first phase of our implementation.
||A|B|C|D|E|F|
|---|---|---|---|---|---|---|
|1|Team|POC|Source of KB/Base data|Frequency of updates|Output format|Privacy of Base data|
|2|Post Transaction Team|[Quip doc HGG9EAXpq4r]Abhishek Chatterjee [Quip doc HGG9EAXpq4r]|Wiki -[internal link removed: console.harmony]  
Slack Channel - #**caspian-onboarding-help  
**SIM Folder - for trouble shooting ([SIM 6d0b62bb-812b-4576-81dd-7b8e229dd7be])|Wiki updated once a quarter. Real time updates on SIM folder|P0 - Slack  
P1 - SIM|SIM level Privacy is sufficient|
|3|Dice-FC Team|[Quip doc cfb9EA3Qjny]Zun Wang [Quip doc cfb9EA3Qjny]|SIM Folder ([[SIM DiCE-\](Shared\)%20Inquiries/942af414-2d80-478e-b50d-dc3bf8f7d31d]([SIM DiCE-](Shared)%20Inquiries/942af414-2d80-478e-b50d-dc3bf8f7d31d) )  
Orca/HERD Logs ([internal link removed: us-east-1.studio.orca] )  
Workflow details|Real-time updates on SIM folder, HERD logs|SIM|SIM level Privacy is sufficient|
|4|Subs|[Quip doc CUE9EAqshDK]Alex Nikolenko [Quip doc CUE9EAqshDK]|[SIM Folder]([SIM search](Open)+in%3A(60554679-5165-40f3-93b9-904de4ab3db6)&sort=lastUpdatedDate+desc&selectedDocument=ee91f400-9d0e-46cf-a17b-9b6d58fd646d)(Subs-CI), [SIM Folder]([SIM search](Open)+in%3A(caa7f4a5-8e75-4106-be77-626b0c664566)&sort=lastUpdatedDate+desc&selectedDocument=91833c86-9a9a-424f-9ac6-86ba3f730a65)(Subs-LM)  
Wiki [wiki: Subscriptions]|Real-time updates on SIM folder|SIM|SIM level Privacy is sufficient|
|5|Everest|[Quip doc UPW9EAWS0tJ]Rachna Reddy Melacheruvu [Quip doc UPW9EAWS0tJ]|Slack Channel - **#everest-community** (P0),  
[SIM Folder]([SIM search](Open)+in%3A(271f2286-69d2-416b-913c-f3d885e0c809)&sort=lastUpdatedDate+desc&selectedDocument=33f49411-d669-4312-9f25-8b7f7de39ea4), Wiki [wiki: DREAM / Everest] (P1)|​|Slack|​|

Additionally, we reviewed Amplify AI with Digital Central team (SDMs: Bhubaneshwar Bisi, Shashank Agarwal, L7 SDE: Mitul Patel) and have received positive interest from them to on-board Amplify based chatbot on the Digital Central page as the product matures.
​
## Risks
* Slow Progress due to limited resources/ bandwidth: Since Amplify AI is not aligned as a goal for DA in 2024, we have pooled in resources from teams that were originally interested in LLM based inititatives. However, these SDEs are working part time on Amplify, while managing the workload from their teams. As a result the progress on Amplify initiative is slow. We expect to pick up pace from late Nov, when most of the team goals will be complete.
* Central teams/solutions will catch up: Currently we see several advantages of Amplify AI over any of the similar products launched by central Amazon teams. However, we expect these teams to catch up on the product gaps in 2025, since they have dedicated LLM charter and teams.
## FAQ 
* **What are the Trade offs you are making for Amplify AI?**
Given that multiple teams across Amazon are working on GenAI based tools and this being not a fully-funded project, we're implementing an agile, cross-functional approach:
* Cross-Team Collaboration: We're forming a development fence with part-time contributions from SDEs across multiple teams.
* Relaxed Development Process: While maintaining core quality assurance practices, we'll optimize our development for speed. This means we'll prioritize internal fence design reviews over external, E2E/core unit testing over integ testing and HLDs over LLDs.
* Empowered Decision-Making: We're entrusting work-stream owners with greater autonomy, encouraging them to make informed decisions quickly. This aligns with our "Are Right, A Lot" leadership principle, while still promoting thoughtful consideration of key alternatives.
​
* **Which Central builder tools / other tools have you reviewed? **
|Tools|Description|Similarity w/ Amplify|Differences w/ Amplify|
|---|---|---|---|
|Amazon Q [internal link removed: ask.qbusiness]|Q creates custom app tailored for your needs using text prompts.  
Can upload documents, text for Q to use to perform tasks such as: document summarization, market content creation, question-answering, etc.|+ Can create shareable and custom app with your provided knowledge sources using a few clicks.|- Doesn't provide out-of-box integration with Amazon internal websites/tools to use as knowledge source or to reply.   
- Serves a breadth of use-cases and not just limited to QnA.  
- App creators don't get feedback|
|TRI Bot [Quip doc gljXAxZVWQpw: Introducing TRI BOT Your On Call Assistant for Streamlined Operations]|Developed by the Digital Acceleration team. Can do   
Automatic ticket summarization,   
Historical ticket insights and   
provide ticket daily summary on Slack.|+ Integration with TT/SIM/Slack  
+ Assist oncalls with TT/SIM queries with historical data|- Doesn't provide easy-to-onboard user-interface  
- Not customizable wrt prompt or use-case  
- Can't use multiple knowledge bases to answer  
- App creators don't get feedback|
|SmartTTBots [internal link removed: ttbots.aka]|An operational-excellence tool which accelerate root cause analysis of tickets by directly updating them with helpful information from logs of your application.|+ Works with TT  
+ Onboard with a few clicks  
+ adds previous ticket references|- Automatically adds relevant error logs on ticket.  
- Adds most expensive dependency from service metrics|
|A to Z Assistant [internal link removed: atoz]|An AI assistant to help you write like an Amazonian and transform your draft documents into successful narratives. Start a conversation with AZA to find internal resources, upload files for summarization, convert draft meeting notes into formatted output, brainstorm new ideas, and more. AZA pulls content from internal sources such as Help Center, GREF, IT Services, Learn, Wiki, Tools, Phone Tool, and A to Z News.|+ Answer using Wiki, internal sources|​|
|PartyRock [internal link removed: internal.partyrock]|Similar to Amazon Q|+ Can create shareable and custom app with your provided knowledge sources using a few clicks.|- Doesn't provide out-of-box integration with Amazon internal websites/tools to use as knowledge source or to reply.   
- Serves a breadth of use-case and not just limited to QnA.  
- App creators don't get feedback|

* **How do you plan to make it bigger?**
 * Conversational capability - Amplify will support conversations by effectively handling follow-up questions, providing a more natural and interactive user experience.
 * Learning/Improvement through Feedback - The system will continuously improve based on user feedback. It will also provide valuable insights and improvement areas to application owners, enabling data-driven enhancements.
 * Real-time data Integration - Integration with real-time data providers. Similar to the DAAgentStudio implemented by the DA's competitive pricing team, it will employ advanced prompt engineering with real-time data provider agents to answer customer queries with up-to-date information. App creators should be able to onboard their specific plugins to Amplify.
 * DACentral Integration - Amplify will be featured in DACentral, serving as a comprehensive assistance tool for DA clients. This integration will provide a centralized access point for clients to leverage Amplify's capabilities for various needs (QnA, debugging, onboarding).
 * LLM Model selection - Additionally, customers should be able to select Bedrock supported LLM models (such as Titan, Anthropic, Meta, Mistral) as per their need while configuring their applications.
 * Code migration support - Using examples to write translations for org-wide migrations such as JDK, Gurupa, Rio etc.
​
* **Which Clients/ partners chose to not participate at this moment?**
The following teams have worked on LLM solutions within DA. However due to reasons mentioned below, they chose not to partner in the Amplify initiative.
* Team SDM: Bharath Kumar S. L8 Org: Ratish
 * Product: TRI BOT - Introducing TRI BOT: Your On-Call Assistant for Streamlined Operations [Quip doc gljXAxZVWQpw]
 * Update: Team built the TRI BOT some time back. However, due to attrition this product is currently not under active development. TRI BOT caters to a specific use case where they are making a real time call to their KB. Bharath shared the code base for TRI BOT and we will use some part of the solution in subsequent phases of Amplify.
* Team SDM: Sudhir Srinivasan. L8 Org: Ramya
 * Product: Sudhir’s team is working on LLM product that will review the CR comments and summarize for the next user. They are also exploring reviewing the actual code base and reduce the time required in approving CRs, thereby saving SDE bandwidth.
 * Update: Since this usecase is different from the current Amplify solution, we have decided to not collaborate at this time with Sudhir’s team.
​
* **What Amplify is not or not doing?**
_Responsible AI_ - Amplify is not planning to perform output evaluation or storage. For now, we plan to vend the output as it is generated by LLM models.
_Compete with BuilderHub tools_ - Amplify is bridging gaps in current offerings from builderhub and AWS - these gaps are not in proposals for these teams. In future, we’ll be ready to merge Amplify into builderhub and not necessarily compete with their products.
​
## [💬](#comment-7)Appendix
### **1. Detailed Milestones/ Roadmap**
**MLP features**
* Output integration with SIM
* Input integration with SIM and Wiki/S3
* Customers targeted - Dice FC, Subs, Post Transaction (Caspian) team
* UI - TBD
* Feedback Collection - Metrics
* Model Used - Claude Sonnet
* Prompt Engineering - Check Kewei bandwidth
* Refresh KB data - Not covered in MLP
​
**Milestones to be covered**
​
||A|B|C|D|E|F|G|
|---|---|---|---|---|---|---|---|
|1|Work Stream|Deliverable|Owner|Effort|ETA|Comments|Dependency|
|2|Bedrock Setup|Setup Bedrock Infra for integration|Khoa|Done|Done|Done|​|
|3|​|Generate keywords from SIM content using Bedrock|Khoa|3|Done|Will add feature to generate keywords for multiple documents with scores|​|
|4|​|Generate Answer for a prompt/question using Bedrock|Khoa|Done|Done|Done|​|
|5|Prompt Engineering|Prompt Engineering criteria decision|Kewei|​|On-hold|We received alignment for P0 requirements from Kewei|​|
|6|​|Prompt Engineering implementation - key word generation with scores|Khoa|Done|19 Nov|CR merged without scores. A followup change to generate score is pending.|​|
|7|​|Prompt Engineering - Getting Answer|Khoa|2|19 Nov|Getting the answer using KnowledgeBase is done. SIM based content is pending.|​|
|8|​|Rank Input content for prompt engineering|Kewei|​|​|​|​|
|9|​|Implement Ranking for inputs|Khoa|​|​|Discussed that we will not rank the inputs. Instead we will feed combined data input sources into LLM for P0|10|
|10|Ingestion|Integration with SIM API for Query|Tatiana|5|4 Dec|{knowledge_base_type: "SIM", "sim_folder": "dummy_folder", knowledge_base_id: "dummy_kb"}|​|
|11|​|Encrypt and store SIM keywords|Tatiana|2|6 Dec  
12/9|Done|​|
|12|​|Integration with S3 for input knowledge base|Khoa|On-hold|​|Not needed for demo|​|
|13|​|Store S3 KB in Vector DB|Khoa|On-hold|​|Not needed for demo|​|
|14|Generate Responses|Integration with SIM API for notifications, responses|Tatiana|5|13 Nov  
11/19|Done|​|
|15|​|Encrypt SIM keywords from query|Tatiana|​|19 Nov|Done|​|
|16|​|Integrating SIM events with Request process State Machine|Tatiana|5|13 Nov|Done|​|
|17|​|Query DB to get matching SIM IDs/ keywords|Tatiana|3|26 Nov  
12/16|Done|11|
|18|​|Integration with SIM API for matched SIM IDs|Tatiana|2|13 Nov  
19 Nov  
12/16|Done|​|
|19|​|Query Vector DB to get S3 KB data|Tatiana|2|26 Nov  
01/15|In-progress|​|
|20|​|Generate Response|Tatiana|2|30 Nov  
12/16|Done|7, 8, 9|
|21|​|Post Response to SIM|Tatiana|2|30 Nov  
12/16|Done|​|
|22|​|Slack integration|Khoa|In-progress|​|Need refactoring. Put slack integration into State machine that Tatiana created for SIM.|​|
|23|​|Address shepherd risk for Slack integ|Khoa|​|​|[internal link removed: shepherd]|​|
|24|​|Remove hardcoded slack channels. Read from DB.|​|​|​|​|​|
|25|Amplify UI|Setup UI infrastructure using Harmony|Khoa|​|​|​|​|
|26|​|Restrict access to allow listed POSIX group|Khoa|​|​|​|​|
|27|​|Create and View KB page|Khoa|​|​|​|​|
|28|​|Create and view App page|Khoa|​|​|​|​|
|29|​|Create APIs for read and Write Operations|Khoa|​|​|​|​|
|30|​|Create DB for KB and applications|Khoa|​|​|​|​|
|31|Get Response Feedback|Listen SIM Feedback rating and comment|Tatiana|​|​|​|​|
|32|​|Generate and store metrics for feedback quality|Tatiana|​|​|​|​|
|33|​|Display metrics on UI|Tatiana|​|​|​|​|
|34|ASR|ASR review|Rohit|​|​|​|​|
|35|​|​|​|​|​|​|​|

* **Usecases we explored**
||A|B|C|D|
|---|---|---|---|---|
|1|Team|Developer Use Case|Covered in Amplify (Y/N)|​|
|2|Caspian|Customers have several questions during on-boarding process. SDEs have to refer to previous use cases or documentation while answering the queries. Complex use cases are handled by SIM.   
We will use LLM to answer queries using Slack and SIM|Y|​|
|3|Dice FC Team|Refer to SIM folder to generate first response on incoming tickets|Y|​|
|4|Subscriptions|Refer to SIM folder to generate first response on incoming tickets|Y|​|
|5|Everest|Answer customer queries on Everest Community Slack channel using LLM integration|Y|​|
|6|TRI BOT|On Call helper uses LLM to summarize conversation going on in the SIM, shared past relevant SIM details, suggests resolution step|N|​|
|7|Sudhir Srinivasan|Sudhir’s team is working on LLM product that will review the CR comments and summarize for the next user. They are also exploring reviewing the actual code base and reduce the time required in approving CRs, thereby saving SDE bandwidth.|N|​|

* **Design**
3.1 _Creating a knowledge base from SIM folder and wiki \([Edit]([internal link removed: design-inspector](Macintosh%3B%20Intel%20Mac%20OS%20X%2010_15_7)%20AppleWebKit%2F537.36%20(KHTML%2C%20like%20Gecko)%20Chrome%2F129.0.0.0%20Safari%2F537.36%22%20etag%3D%22NbjLHxLW6QE-QCdLt3Se%22%3E%3Cdiagram%20id%3D%22ijMlf88C-QJbEDUkAbNRD%22%20name%3D%22Page-1%22%3E7Z3ZduK8soCfptfa%2B4JeHrF9SYBOSMekaUjS5OYsYxti5s0Qhqc%2FJdkynnBIAokEOvvkbyhkW2PV51JJ%2BiGXR%2BvrmTV9MSeOO%2FwhCc76h1z5IUmirgvwD5JsAomkFX1Jb%2BY5vkzYCZre1g0SEunSc9x5IPNFi8lkuPCmcaE9GY9dexGTWbPZZBVP1p0MnZhgavXcWDaQoGlbQzeV7MlzFi%2B%2BVFcjqW9cr%2FdCniwKwS8jiyQOBPMXy5msIiK5%2BkMuzyaThf9ptC67Q1R7pF6k%2B%2BmfjrHWquPG9kVYDLzS73q7ENxt7K4XKH3NebSGS5JZuRje%2BK87nyxntltx5%2FbMmy4mM7hqFgj95MvZ%2BIdcWheggr3euOCN51OoQkgol15F%2BE%2FPHXtOQRBvr57Kj5Wy8PTcuJYfxfrv599Pj79b14XcHM7dmWcNva218Cbjwqs7m8O%2F%2FoNfgyRW0DizjLwGxWi6I2u88OyKtbDKk%2FHC8sbu7JC7%2B1cvZt64d%2Bct3Jk19HvJwh0vDqjf6WwydWeLoNu%2BLBaov5V%2BSL%2Fg%2F%2BEmk%2BGkt%2Fk5d%2B3lzFtsflojazsZ%2F3TcV%2Fi5O1mOHZwv%2BOJ4Vm9mjQqv3nwZ5hfkliSpqqEWC7bsdAuKLdmFjqIb8FXQukXd6tiGhnPyyy9J7W8t1X7vylWqkaVf9mQ0nYyhPubwRVcsXeio3YJaVKSCYolawVB1teB2uk6nqHaVjmsft2rmm%2FnCHRVGSGlAK4FEUFTZUA2toEi6XFC6RbWgC4ZQsNyi1jUc2TUUI1op8CG7f5BfMwYB%2BSkYbu8ZeqEumB3Sh755FIpMj0KRj8KLG4WTTh9ZcEkYWh3ACFyuoBNDd7G9YWszDeocxgT0PLsQ1p2fjgxfS%2FifZD3Kpd%2Fqv%2F%2FdCP2eBle8FmQp7JHhgJ8vNsTSz1CtuOgOwg%2F5avUC3bU5tXArrwBuQPayGKFswaC8Co05StsbWvN58Bly5NnB5%2FliNhmE2IAuc6z5C34E%2BfLHWsCoGGOJJCCpXxIYSguXUNShaidIOHO6D1Po7n5hIjg0n7sLVIeP0XEqRyrl2p2M3MVsA4mDZxdEwW9rYRNJLgmrHQupQnD%2FlwgHqZoRVy698Na7jnNM5VgWf5lKRZKM64apXWsl2Xz6W380CnldgQHtmJ99rh4ZUI8nrxSlq4qGIXYLXdkuQqUoUCkdQYBRIatFweoYUlfZVylhHlar1c%2BV%2FHMyQ0WE2xmopKgQoANAoRTmG%2BjX68IYHigvkB4%2BZgljNd5Db5IF0J1Le7GcuSgfHcV1LVsvCIqrFhQXGlwvGtAXHbXY7RiK1tE6Jy1g7hD1%2Buawq%2BvlQuO2U608DEqd%2Bt%2FK14xPQbVtVRbtgiMpYkExbBm6ooMqRtY0zVYVqdg9haVG2feN9YcN94sF7%2BvDQ8y2qOaabdeB9%2FXg62S2eJn0JmNrWN1Jr%2BKGPWLEoQlnm39I%2FlMlX9tBMvylso592wTf%2Bu5isQlcFdZyMQHR7sl3k8mUQELM%2FkuhcUdZ%2Fphpj46w7NpSAx%2BJNeu5uTZE%2FzAs%2BF6PmvNG908zxcwdQs99dRMPohEQRJVpQCDZ54DAACCci3U5NQYUVVHVipJQ0JQOVK4muJAVwyl0jE5XLXaKdkc5LQZkFfBE%2BufI4zddmY7YtYVi0S3IehENFFco6LKgFIq221UAGAUrcHF%2Ffdn1U5e9KGodF6xwwe6CflAsQSxYmuoUdNF1ZMBnSQ1esJjGJv1gbBqD%2BszjpLPgnSLnnTze0dnmnSPrDM47nHc473De%2BZKyFy%2Bad4rDBZoL8aAcxd4CM4Mv6hBBY%2BnO%2FbL5P8BtO8nEeFhHbnG8WaN879OOmcR3TBqJiYmi6ARSGqKgV3iACu4M3RmpXD%2FhD8omigIfM5knCnp1ZKJIFAKcik4UaQmqoAuL2PYCcScQO1DEZ4nOe5ZoZ8TekwNJQOGEv9AM%2By%2F8ePsFlAg82zehZwjVTPpaIvGcn%2FW17OakYjNSuwkqBuekiof6aESDO2lyaERiJbI2P%2FucRxjgkXOxJ9xJw5CjgmInDTFN3Euzx0tzd2fmOWg6s6SkO0EOmAgnFf%2B3nJAfCnOMMlCxgihO1%2F5lwe%2FkRv8pD62lA1UHRRBuLG%2Bw9D%2B2vIU19j%2B6C%2Fu%2FkVz5j%2Fwqz9FuLQ73HOV4jqSiEPccyT%2FVA31HKs20VmQE1i7JmJ8jqXHP0Xl7jsCwHmzpvsG39CWoeKxXPSa9S6J2NO%2FSx71E%2B%2FxS2luOqdO7l7RD3Us8BCj3DUdjBFjys0%2BbyuHMwr1L3Lt0gP458vhlyrvEQ4DynUvo%2Be568T0RQPn4xf04wbON%2BEJxURUP9OJINFMRK1B0SUbzHImIe3HO24sTWjBqXDSUvi%2Bx6aI5dK6HoZVV%2BqFuFY27VfLcKqzMA%2BVnnzY1wSGCu1W4W4WG1dQUu1VO7lJi3K3yezxZDTFDpKJ0rqy5%2Bz3ulvx169zdsm%2FBlSod5m8h6ejEJVbWoV%2BSNT1HVOL%2BlvP2t4SmzTdk1HhdKN2ogk2vy%2BHLrj68M%2BD5rMIyDvXn8J0Bc%2F05bC%2FCEvkiLHYghRMo9%2BfsUeMX6c%2B57J0B3%2FbnVCYjeDxcl3LsZLlwTrAkq1kz%2FXD0J2%2FghYHpP79tCZbBfUkH%2BZIkRT5HZ5LBCKpdkik%2FR07jzqTzdial7epeQ0eNo%2BnInMigowlqzJ0v9uDELhjrDR%2BTmIsQ%2BDYxToAxArXTwQmQpZ9OPDSGIbV69UOtgAQ5hnyWwhdAbfaQvRi6XXQrxASebQ1LgXiBnEZXc58eWtiDVFDoI4jw3MuQIPQUQShSGiDILBadACGycopefvZpUwLcXjJvLzkHvttfFzFHfP%2B%2Fs9r%2FT5RyIcEdOyV0FPWPcIF27BzIqJPh6PNCXzmLEzsUMsNXEMgOnuwJnvAHEVQENWRi1oJOK%2Bla%2FB5%2BBwku23Wt1J2KhpB%2FI3%2BuLHUj3NXCcn83opB%2BzCiiSGeKKCxOWXADzq3oe63o%2FRjqGnqWUMAaZoArXvhfbLvjj799R986%2Bdv33rdvOfH2LakZ2%2B%2FLBnOv3zLbto3g1LnZNv76zV%2B%2FWbPeh9gp%2FlpOA1B0u5GWKk2nqNpmrnUMnFA4TnwIJwL7EcMJ4kBhCCcUtnFir83kOMFxguPE1%2BLEm1aKwwQFMLEHGD5yxs%2Fh5ym%2Fc7HJxxeNxKYRwgDFcFnKvx%2BR1SyHLWD58cnphreXoZCDFN5eh0JiEqlciJI9oyATd%2FYm8wZ75hNKs5m1iSQLKHPvU0Bxxp4iy2piePl3pG%2ByQmJleW9%2B9i%2BOwM7OfDNkLS9yJorZU3woXj2jHNkdfXbLZ0rj%2BQoZkO%2FY9UTkS1UO8k2pcnylinLgWUF0L1Qheol6Lroku3mOUMR9dcz76nLHJzFh3%2BCA%2BhriYnAdygzsjOe%2BWsM9vHDo7JXEl6IcQggi6XJk8irQgLHw1AxCoHvuitQI9YSQn33a1AC3h8zbQ85573V%2BJQwSn6iiYKLKWvZGUEVg%2Fz4JCRKHhAMgQSLHxZGJGllIQYKWsYaFckgg852MQoLEIYFDAp0FvDhISBgkDgkUQAKeWThGIGzMOnJK2EcJCjn9JOhsGUfaFTXmIIHtRTXSkWcxOSRwSOCQ8EFISBokTgkUUAKzJ79Iai6V8BgIsj4ncfJLUUphCYMxEJLKCJcwpHW4ReMxEOdIakwe%2FUIUHG1vLl%2BKJvm0cPhyHDn%2FxN2jnP2yWy3Tjv62Z%2BlMbP3Nkdb0%2BDVxyuU4UuDheHs5jvFhkPmi1TjvXUZTjGOUohWjoyK975hoiHkX%2FKB32Y3M9hnEJPu0KU5OV3zZDV92c8ir3ZEHMFPLbk6%2B5IjqVTfH4j0lP%2Fg1ynvBHqt7Ae9IoEYTm8k0w9n3u5YUtoNnlUsNnuX8w%2FmH8w%2Fj%2FCNfNgB9ei5u%2Fp7JuL1P%2B%2FTRfhbe4gh1Ca%2Fr2d92op%2BU7%2Ffjc4TEuRVzVcnagVOERYNmjpNY8WNdkp0%2FR4jjU4QXNEU4T5o2emYMKXV8fyFANd2hL4NGgloAzbxAmy7uP8MYc0cG56CY5kIQlYxAZ%2BYbvQzSIXeaT61x5q06lj3oYdIAdhliq4a4ZewtwG5k3nKwQzyhE4%2Bv8p%2FyAXw6ONZbyyUmHusdTO9p8WXjoiZnIFNGtDfZFI5SZNIYQab87NOmATkgMA8IHHzf673cY4vTxu0bAIqhN64vpKeu6zqIVj6JEDLfeeYQhFCkRGA2OagwuvMMc4cwyWxPnsmXOnnGCYITBG0EEbdHHBEoQIQ9aPCRkOz805U%2BEZLNTMQO2Zz27Ygd9cP4cQkBOzLbJzXJew3rmTPH2RkshmwGD9g5ov45%2BVb5FAfsHHmZ2tnF69RAP%2FTIrgdCsEqIhhCdZs38IUEpheYQMzb62Goh5Fl8X8COnL%2FVEA%2FYCZeXxZ1HBZEI2F7WT1Qp9Sh3Sab%2BHDmOO9SYd6jljs8Ms5tv8L7BxfQ1NMlgGM94skCxVTin8z14cfBsVP42QXw2KvhV%2Bxk%2FJjKouPgex8wdhCCzsk1QfvZp0wXcejJvPTkVvte7l2GV%2BJwUBXNSM7cL3fjls5zAA18PcjzoYgIUFDUNCgpz%2BxzLbEe%2ByjzylYMCpQW8OFCIGSSOCBQgQmk0HXrdzWcRQacUEdAcDQmWEalDBlnWk8ig6WlkYC%2FUVWcbGXSODBwZ6CzgxSFDzEBxZKAAGQ6J7ShNodVCh9B3HILgb5fD4yXePOaZbGlCFtvows%2B024LFgAmDEQhhSMtw88UDJs4Ry%2FIJJGbLvgFDvmY%2FOAajId7ihXdsi3v4mpsv2hbXXXuLyOkJ8K0d3BN93p2dgL6QoxMiRy5o7zpzwa%2BiU67oUYLGentFD9mshy%2FpyempDGBNfvZp01qc0Dih8SU9h%2Bgf6bity9SSntNvQEz1mp6j0VZ%2B5Ol7aOubT5n6CKXRBFv8wIN8Zcd2kKxCaZAshy0OWxy2OGzxAw%2B%2BArYOP%2BGTGdjSJSWKWz8Fych3jMGXP2Q2jkIMU2SOYXlqkJXzCvKzzzGMYxjHMI5hbGEYsU0XimGJwKaHWnY4Uz6tvSdwye9sPHDp7fVW8bOZVDF90ICiBtNN7IQtEV1DPetwQLhwQOBhS1SHLSFL9Z5nnzRY6dgEddHBSupOQ1MSrPQFvpSDdwTWuCslb1NKgRG8yM8%2BbXqEEwbfEZi7UqjwJlDsSjnyVhRMelLyVo39Co%2B1OMI2wOGVf117MnOQXfqOdWgK37f3IHeOJKuJtfBZxz5lrkMje%2BrQSVxE41FPXJdkkc8Rt7hD57wdOsQ67uwZPe4dvjOvPXPxMZ6%2F4HFWz92DEIduqKPwPfcOgQZ4b4ohg2JIKWQwhDQx0L19jsL2jnsK33GP20dKC3iO3Jc7RDPNEt9Gh4JtdKBhnNBXMSOuhyOdNK3k737D%2BSF4kCEnN%2BCTpYztb7JOm5Z0qhmCld1v8rPPGYIzBG0FvDiGQJaKnzhNHUB4Iyj862c9DarISeEQUpCEBCmE%2B%2FJGOYG5Y4BUEoHDJieQ7HNO4JxAWwEvjhNiBokjAgWIsIcNcmNOR%2F3r8o00HFwp3fvf11fl54GyMQvq4Rvk7WJGqzvp%2FhDUQ6NO%2FVweJ8Z0TxmD%2BorGmO5J%2BfH1upRFj9arLbPdqmutv7fC7ytVkqtVs3JdLOT1AgZoIT%2F7LNDCqVpQOm4VfHP83TsLT91SxosMLeUUxUnm0wtxg3MhSqh7FeDvmAtz81Qnj%2BR8c2GuKOoxT4lGVm3QtjL3Y6aTevhhSINw88ADOc%2FReXTIkUYx0%2FUNLpOveUFgMJTziF6T%2FDCM8%2FCaZKzM3ZNSv1CvCSuxGPnZp00jnJXjgGavyZGPw%2BReE%2B414V6Tb%2FKa%2FEEd687a7FsOe0R3CV%2F4erC7JBFaopNlLYw7TPjKV%2B4w4Q4TKoCAbYdJ1GrR4ynhi15TfNGsmYFTy7TW3rzpzl496K%2BnRo3884Q4ahDUkGUlBhoGAYjoFhtFnTnQYOWYHg4aHDQ4aNALGvvMFz3MQemJXt%2FJHE%2FewPsq0Mg%2FS4eDxg404h4NUVD0syANVk6i4aTBSYOTBr2kETNa9OAFpSdVfSle5OPC4cEfxZMtmdmdw%2Fcjcgpf5FC%2BPefwURQ0Elj%2Bt4NGihe61KbI9lKbIl9qc%2Fq4CYqDRoonj5jhQSM8aIQHjdBNQPnzMucR%2Fno4yUgXSjKszM7kZ5%2BTzIWSjMRJhpMMJ5nLJhmd%2B3KOQEDFCyUgnW0COrL55wTEGAEdeVaAExAnIE5ArBHQJSxlPpxkPn7K8CdIBl9ams2sTSRBsP%2Fu7s5%2FkGAXiyNpwfrdMBRHjhmSty%2BQleRkrJ%2BHXZ8MC%2FPdoMX2SmuSfQ5aFwpa1B0Qy0GLgxYHrS8FLW1nQk7lahLP39VEAuUvzdWkCUwTEMk%2BJ6DLJKBjr2%2FhBMQJiBMQawSUfyTRhbma1AudNNNYOZkoP%2FucZC6UZPikGScZTjKXTTK6xkkmUhsXSjK6xjTJ6EeeleAkwxbJ6JxkOMlwkrlskjGkU5HMJc1KGcfca4chAjJIT2STgEj2OQFdJgEZR%2FblcQLiBMQJ6EsIqASdDNpRqI177tzPrr9FoOO97nYIDHcNjEkz2QkE0%2F%2FrLsc2utn8EHRS89eOTZYL6A4uVMIYl8TfAxDYwIOmLUPbQNkrY%2Bi34XaARAjDpov%2FD37pesNhRA7%2F%2B4WeeOVY85eQutD2gJ4NdITq589k7i18AznyHAdDGklQGsLYgR86k8ViMoIfrEBgQ55QO0UBLmufwy40acBmokC%2BB2XGmx%2BGmxfK%2FlaIuHpHa6yJflqrufITOq0D%2BqhmoyxeTWf%2Bh3iaRGPQtg1iMR5IbWhBdENkD0Q9wJ7oFoiimGAhumBOZXs127FJ5pQwd1SL5%2BqiagsC2DlXNsDi2VJB74pSQRU1S4ScFTvS3r3omN0GkelNAjOM13uycqStAjlYZIGFv1X0b3ezmswc9PI%2Fgf%2BAsOZg8z6ZuZ8lDWcztmDodA5hjGK%2Be4YzxscZI2wG2uhCEYyfqV2Wz4IwyJYrjBLGsXeMYYYwupKgd2yrU9AMB0y87Shg2DW5YHQBfgVN6yrOkbcF5IRxjAMP8q0YR45vQI7Qir9h94Px9GoNly6Z80mcj3DlOrOJPcg%2BG%2BGdiBISBTGn3sjquTlmP7TuSbO%2FQBM0VxbWJPC1662RSbzC9ysRqUAk8BlazoKW9r%2FCyH%2BF%2Fna1BkKQyn9u6tLz5krpPK2X9lbwrJu%2Fgl2ZvN7JjuxsVNncqK%2F2yH41%2B6WVWTa2zsj2ajcvi861ur0fv8ytJ3X2p3k7cW7%2Bru49%2FRWuku%2FG9vZuZGyeN%2Fr6vjVQ72Q%2FXc27kq2nv4JVEbz7ytXKLdd61vXj9Fl6Ef40a4p5c6VAGsl6epQbI0MB2apWKfXu%2FT947vPQHtenHUkxav3q0myC%2Frm69epKuzXv1cql3p%2Bbv1Pnej38Mxj2IdWi8e%2B2b10PheenuuD8ux3ebdvCnfBr05Zeuo0nEQaYsbx7uB0%2B39y%2BtqVFt95v6HdycA%2Bv3Xevqxq6b62yHteuhwMo6W1bQtfge0C6x75z87h5bupSvWxc2aP65J%2Fwa9H%2BN33teGL5%2BenvpiPVZ%2F%2FguVCyrQPPsaQHozZSXzujByhRXbBHxuy5KYY1A6XqPY%2BG8w587kD%2Bnsn3srhxniBfzduhM3pcdqS%2Fg1pfGdXkl5f7TQmXH9fBtd2znhpGbV8dPNze%2BPUgvqAyQD4WrevHF3ukwmdo3evnaed6ZdQ8c2U%2BVJX7asOL1UXk78%2FN7bAtN%2FznDdHnvy%2BdkTNHeXZRWaCF3Zb%2FrwMj0LnuQcv1VlAXk%2Ben4di6aQTf9URL%2BrW%2Ben3evl3CB%2Blx44yGfdIKnadfRVzy0eMAardviUgOObi5femM66OOfLuAWoSa%2F7W0pfWLc%2F0wMVu1pVmBPg5%2Fd%2BXS2vSUVfB9CrkdWU%2FrOfTH%2Ft%2FB8zX6y6r5oKes2v%2F%2BTmrXKH%2BCaHqrTd1TVBgHyn2rqtSqpmiWFfhsz81%2Be4nGx31lsL4vl0CO067NSs1PW3lY3VVqwl0f0rR6qtnq9RpbLNve9Xtqve%2FL6q3SEu4hg3wTTVtv1eAZtcgzrir1lrk0W6VtOm0D0proPhLJTx3lpxzPez2dR8hLdWVuEuWsPGzgGVL0Ga0M2ZN3VQfdAnmqQp7QvQar%2Bpakr0LanlRvrkTcHi0zyMdqY24UEZ4p1DeKUq%2FYO7mngAzkkMc6yAL5GpUDrp%2F7dWULQX2Y9018D8HsP5C06l3FVO76D9t6JcwHtMGDCPnYwn0Uc7u7L%2BRDqFce5uYW1WtbJveFe6r11gDk0MbQhkQO%2FWGLrjHDOl2hOkHPk3f11FvWoR38tofyh%2FVhLyH%2Fgt%2F%2B1a0Zpq%2FhvmT2bSnyHFQXYn0bPke5q1RVuE7cXVcV%2FH4QfTaWQb03tmb43AHkpyeCHF0PdRWmXcG1a1QvqE%2FXW%2B1dfTdXm%2FsytMGuXtf3TQXqAdUVaoOHXV6h%2FaGtsu4vpfOCZZt4%2B9TWQfvA%2FaLtY27MJvpuziHdErS7GPRtqBucFu4b9Cl0z0pVjvdXLFslZKs9Mri2IcX7zECE%2FrVBdWP2G5H%2BhdOud9cP5pAXaCs%2FL2YT6gTGY72pSPWWHZNBH46OZ5C1M2XQT4X7Vml3bTjGkJ6DdPivivIO%2FaKxrG9rq7jM3CbqHX1XoI4FE40tMv79sQV96mFer5iJdu1BWz%2FAvdtiVAZtjfqqEm3%2FrPGPdAP0d7iHndBhSDZAemwTtKcAfQt0konlEZ0q3JdXW%2FgtqsOQbvD1byJt3cNpI7qtAX3NlOP6F8ukmP6ttAP9a4oxnVrxyx%2FLe2UQ6N9EWlymdkz%2Fgj3YIj2yy%2FsqLfs16bVaDeh%2FjWQ%2BkUzFujnIZ1BnW1%2B%2BSwttPEf5iuYzyIucTtueB2Ugdb%2BFehPi%2BTR9Ga7nQCeQOkO6OdoeSNdWGmI876Ya2JREWlymRN2XID%2Bx%2FmFmyKxaVYC2XUXraI3yCbLo%2FdaQHzXIpxhLW2msoX%2Fu7gnjBOp4E%2BQzmRbqONKWkBbGxjxaRzAmK0gW7W9ms4THlunLI2lB3lyp6bz7%2FTiRFpUp2u5%2BmaL1gcd4WuaPN2RLSsnxBu2Nyl9bJfo36O2e6uvjmhyVQ%2FqNb6eietJcZcuqSlyGnhWXQV1jHQ91jfR2tE9s%2FLQPoV2rI3vYSvYJJKsi%2FSTvxqKJ9B6W10Gnh3oA119PDPQQak8xWVeQHxH1B7Cv20gbg14rIf0QSwv3npuJtocxh64VkmlB1yG9D3Vphu0JfTHVb0GWyCNiFqS3q2tkW8zKbnwkym36snasfsAmZ8tS%2BcYyEcYLyd8G%2Bp8M%2FITkUAY7Kt9i%2B7RRVvWkLdoiOw7%2FAuMGZV9je12GtNBWd6jPQR8FPaOgdq1hdrEF4M8FSoNsGJQR2bFVHXgdswV6FjAH6Fz%2FWa2qz0yYpWzok6a4az%2F0vadg%2BbYqhG2F67otBHYc6tVOjltgO7B5cYZDHLRCbGyi8bzjD5BXVcxiqC4qpM9CHcL7K%2FAI6XNoXKzjY6CEmTKmk8uYP7cw5sh9oAwD6P8msAbSs4GORva4AqywbUC7R5kU7Fs5xoRy2m5AedH43T4EzFqC36E85RXYUgX0WcAxYb02FMSoEU6AdmqooP%2BBx4AJ%2B4TZTdRGmOWRTq8Tlsfpexsi341rxFQPCbuA9E91Fdw7nrZfWyM9jOWh%2FUZyc03SQ7lC5iZ9E%2FQd1HFDCeu4P0A6AY1t0Gm9tRnavRJOC2OctBkwL9jjGFsgDk7yBrLXmTLoy4ijwr6yhTxuUD0jnroneUVti20ecHGYl0bSvlWwDI2ZfkkM7TLWIw3MWxHOgT6QzLcpQJ%2FZmJV2Mi3YI8Qc6LeHiL5NscYmmUfQMVi31hFbov5Knt1MlhvVDe6XMX4IZEL4bue%2FkyH9H%2BcfzA%2BmnLYpmbJNws6g9wgYJ7WErYA89%2FF9of%2F1hEg5YZzVcN7q6D2TjPNKQ%2FCfV1vtuKSR5tYKardYGwlhG1Xi9Y76QaKNxLCN4mmRj0GItxF6z05yK5ZBeWyVjNWgv0g%2B6ye51Uzk3Q50djJtG%2BqqF%2BigqkLYHclB%2F6q%2BvKHu3jkbyHcB94d3gG30%2FmCL%2B2C7KuYa9aPdfUysn%2B9Q%2B8Wea%2FrvkUl7lSXrPyTaN%2BSThH5BugzqEN7ZoI%2FJ5s6XscJ923%2BnTfo4EpzyIOB%2B4KXSovdWv4%2BEzA%2F2qt9IsFYb%2B2xCrsB%2BGL%2Fd41yG2x3Zy%2Fj7QVL2a%2BIFnstr5MO6a1W9uyyfWtkYxz2eEd%2FbdvVqy8%2FjP734zDLtc7qGWDxoSlene0ZXpmdG9xTToEHwxvxIs2XevOJ2oVDOVaz9Tj6BK1mGLAlat9AVVbugqGK3YGlut%2BB25W5HUBzH0I98rt%2BJg6K%2F5nA6aibomZ6LDucp%2BYTzV0w4Z68XTMwdP2I1UbnKnjzODFsLFxcSxXJQ%2FFoxN35tt3hwXzBYxKLPXyxnsgq%2BQC48mwS8DcEkB5%2F9KLenwKZKKPoLcg0W0501w7gxgUY%2BiEd8ibqewgMjAw9UiWo8KNKDB%2BeiJ%2FgKqlNEe71VKUpXBZsI3NSV7SJUigKV0hEEGBKyWhSsjiF19xIUHQvnmGaInb36Boj4mtNzjgWbJwpcy8KK3%2BPJaohW4F9Z8zAsvjMjIGG6CwtHd0lCMxo4v0vxpaH0%2BXs28VD6cwylF%2BVkKL1EFv0zHkpP0d5TPP78jNd0XzZ3xCxc2p7RAyOU7uX2hTDyltviHftUn%2Bx4%2B92hsLttkNo%2Forsg0b4nkha85Rywv7V0RHvO0J5IZDMAGizzR%2Fa3PvJJDQzuiaQdeS6EqT2RyLDleyLxPZE4P9MzrXMQASVmecoz18Ld4QgrBBNYtZy7s4NYSsllqTeXF0bgac9Kw6RLJO6cCTw2Cb%2BMIFxVf0lZLo8t6ISfuHC0%2BTL0uCOjKKcniBSNeDtiU0RUOzKIsWUVl47MCtSEHLxpU0RVl8WOUhBVUQE9CAbTEjSrYBiqaKuO1pGMI2%2FIRMEsEdO%2BjNAafIPXghvsLINtoxaBBhQGxM0EnzuZcylhUms63WOSwUodFJOh5cdk4NvEDC8MGKjODk6AvBHByeSQWr36oVaQEV4uwHZvybQCsclDt7vYa7iDuYcWdl4UFOrsrSjGQzK03VxCxOSKspy2uJJOtcVlJSgjP%2FsXZ3F5CMKpzSd%2FEX%2Fvi%2FheC5a2V5w4qCGO31f%2FsQkMCqNwVgtuIIBJ9%2FeO6k6GDlLkZWzvBt4cLP1%2F93FJaTrde0dgBReqya8bMsOAfxl6c5S9CVQGmK35fz%2FLNfkBHpxrCNdoMa7RxWIG18hShieBcq6hKCTiI1xD6RQu5xrONRfKNR%2B2k8e3ipyeKKAnqLFeD1sBL75z98eZJf8MCc4s2b4YQxYymMXIQBZRoRpZ2D5yQbvUIxc4snBkoQ1Z9honjg4UoEPXXdgvSI1jE%2B%2BjYxBL3MX2Jk6Tn4MKg0PFAVBREElkBKGKophiCpHYOIagwmAbKgwOFRwq6CzgxUHFB8wWxw2KcAN5pCI19jmu0Hd6nXNFLleIMa4QBS0dqykipcUWWJBlsoyCBck%2BBwsOFrQV8GLBIstAcYKggCD%2Bt3SxURv4Z4jNCfElA0B8ADwSYIgcMA4ADMlQ4n4LRUjjhSim8YLu%2BA2dLEJmFC9Il%2BB4wfGCsgJeHF5kW68MW8VZgwLWAFyYbaaLWHslOcMaOz%2FCo0tJOvjRGiGTPe7Mp5ElrLvLYgefjqzpFHe2z1GKxCnlEErR43GmoqBLh2GKIlGNKRLbmCJxTOGYQmcBLw5T0oYv08ztN2IcXyjAF2%2FsgMENfVn%2B%2FNjnECNqWjliHOoIEUUj41AVI00YlM%2BzUHSoykcI41xP4eCEwQmDNcLYa5s4OVBADisoUmL1dNKB4W8HgngBtD2Gw91Cos8xRv7OXJwxiBsjwRjy7ii3qCODvfWypGCsYsal7rzFMYNjBm2YkTJkb5ktjh8U4EdpOh2CRfYzuv%2F0lu88tUXP36yMn9pyhqe2FBNn4UlFPYO4GDy0Rado5zV%2BaMsZbzp99oSW21ARs2Z%2BJ3TkKwHa3lu%2B3u3xVuyGlYcnx%2FKC8A04DjHJoiTFbbJIztqOWGRyCBFDsRxs77%2Bh8%2F03uAuE0gJepgskYrK4v4M6f8ceVvjAEXEGPyJuv1UKXt%2FfPiKOhG9c2hFxBttHxBn8iDjSxy%2FyiDjjyDNv6cLzI%2BI4jl2Ot%2B5LCShxRFwJbc8v%2BKe5fd8pcXr%2BjmX8lLjDHTWCqMc8NedyThyxuNQzE0OKhx8Sxw%2BJS8%2BdhPaAnikTSrcE%2FE7Dfb94wRqriR8wz7be%2Be4OMlIPcnjkb82xc2fsC2qImGgwp85kFXyBXHh24MPoDcHkBZ99A%2F0UGC1khaHpPTBI7qwZxj8I1Nnfgiwn16So6ZkSsZixqyg5eZtO%2B2uwsjsHt79sv9XxyaPzJoyU4aIGM4iKu2jMONoMSf5pbJ%2BYITl0psNdewt%2FIkVTg6%2FtyE%2B7eRT0hUyj%2FDj59Ajxnh4wPVI8Ip%2BwND3C9kFuBqUHuZ0zNZ2qJx45Vo%2FPdPCZjmMxMbOTe%2B%2Bd2WQSf0Qhf7P0L%2BUfiVH%2BMS6Tf4K%2BwywAhfnnBMQ%2BAZ080IUTECcgTkD0EFBmgEj8uOL%2F4I100WHFzaFlD%2FyPAEeLzmTx35PPROXvW8JnooJn62IQ4xF0YI3Ed0QDQdSgrzM0D8XKriWM8wS3OHwe6qznoT5g2OiZqaJ07yNGXTXfPlX1BV6X4qFeF1G40FU5QT9gAC3eyD9tWuGsJmwoXpcTjlzurOHOGr4wh%2FGFOX9Qx7qzNvtW5hzRo5K%2Fxxr3qIRra9T42hpd1VIuFdFgz6VC0bZk56I6uF3gLpXLc6lEbRY9zhK%2B4Rq0KCgDoTsE05zaSe0%2Fe31dH95VzeC7qh0EFGJRigOFqGbsdGrIaaKge2t5g%2B191Y69KJXvq8btJ%2BfCD%2FoLIrZrv6Xi26tR4cM43pRM%2FgF45zElc%2FA%2BaaJwTPhgakqG7aPwwvyzQBLMRpBSPSVz5DWlfEqGIxafkvkSnGnWm5%2Fd%2F2w%2Bnh%2FkLsnf%2FowfcvPxQ25QC9Dm9tEN6Wc8NldXlAy%2Fjyam%2FT4G1bxGbD2juHZsVGHG7yOoYkeQLKVgq1KnoDiyXDBEu1sQ7I4mi65aVKHbU2bRzt5VlNuBsXHing9KUOGYno%2F8qZOz8HyEb0XURqPiS0uzmbWJJAgmpXZ3%2FoME0fgQoRgz6%2FD6L0d75PuvgA9%2BLnYdMyzOt%2Ftm2J7kCfNPm7U%2FF%2F3LI1%2B5m%2BXS3Czn5Vqkep3y0YjLH7enIK7dWT6xk3yC%2FeiYOMznHaj2Paf5fIjUNCOJXfGO%2FOYFWnD0HgOYJpOxwiimkfzThmmXrerPaj8Oznac7fgU2gkorRQEb8Edoe3nbjr4GANbUJLkb5%2BefVu40%2F%2FrLsc2uv1BE3GBouUzcaeYiYu3BnWTcuSQkWCcGkZ6uxw9EEUn5ESJ6mOTQnSgHv8Y0qAnN4%2BuLqq2IIBRdGUDzKMtFfSuKBVUUbNEgNJiR3JpM4%2BXPR%2BXtHRRu%2FYN03Rf9B7B4FIoy2%2BoJGv4S6MyMeLQRU%2BikO9I4queAssqp8JfBD0j%2FEXJCH%2Bhe9lT0AMYMLZv5J82%2FcAXPjFvPblL4b0uBWypdnaJB%2FpQ4NDYgwgfmXaS8l0NZxLoc%2FBm%2F%2BF7NAPTR6KUmj96K9AneYUuMRPnI7HiQXgj%2FyxADbvxMRRPIIWqhc8g8RkkanGPA9epgetka8r3xfmwFOZzOKiJ2neAGgXeHYnxxegk%2FxyELhWExCPvEM1BiIMQByHmQEjlnqdY0m85Z%2FKjnift3Z6n%2BBWGqjLjeVIZBy6VA9dlAxdRLRy4OHBx4LpY4DrZmv4L8zx9yzaIHwU18d2glrhCZGeRmcT4XgASpXsBcFL7MtcY36iRkxontQsnNXlnRjipfYbUmArm%2BjSpyezs2iQLbJOafORYHk5qzJEaj%2BbipMZJjU1SS5xyGtkYwBqhxWvjznwaWee%2FW6B37S%2BoRF1n3z4BP2Lno35u74ChNeo41kHM6GvjvcwYX9R3Bcqr7P%2BpFXSSDUh%2BonmilDBLpqWFYjoZ%2FCNmPSEpzJJpaaGYToa%2BkVzHhVkyTU3nOHm1mHG1mLgar4g8aAsGUGG%2FNL0qKJHfKt7MtYNNFMYIodM7MVQEtSxquXs3HLRHQ7gVQ%2FYCzbwNGqKbMUiJzRjQIy2sQOFL11ujfGTtxyAJP4mqDnZkgK%2FpLRkgWdDLaVshKopifIGoQY7Ae2MzBj1BrpQFEBJuY5W9j82dzCwPdYvQJ2VRLDiWLKHVk3rB6khiQRAcsVgUOlLRPTKU8v0YPrcfAwGLCDa8Jyt8EeUpD1apmSD47W5Wk5mD%2FEkT%2BA8Iaw4mp8nM%2FSy9OZuxBUOncxi%2F8dNXTrXnU9gO1BGGIgmJTSgMsjnKWxs%2BiZRDBitnsDCkHE8OGF1J0Du21SlohgMW3nYUsOuaXDC6qGNqWldxjrx4gwPGJw9gOcCIfQNxfFEcIuUbP4V2%2FA3TT1T5qzVcuntcVFeuM5ugU4eP4GQKoYJYVG9k9dwcy%2F%2BWJyHpDcD3KxGpQCTwGZoOXvRL%2FlcY%2Fq%2FQ6a7WAAlS%2Bc9NXXreXCmdp%2FXS3gqedfNXsCuT1zvZkZ2NKpsb9dUe2a9mv7Qyy8bWGdle7eZl0blWt%2Ffjl7n1pM7%2BNG8nzs3f1b2nv8JV8t3Y3t6NjM3zRl%2Fftwbqneynq3lXsvX0V7AqgndfuVq55VrPun6cPksvwp9mTTFvrhRII1lPj3JjZCggW9Uqpd69%2FwfPfR7a4%2Fq0IylGrV9dmk1QQle3Xl1pt%2Ba9WrnU%2B3Pzd%2Bpcr4d%2FBsM%2BpFo0%2Ft32reuh8PxUF5x%2Ft8O7bVu4E35t2tJLt%2FEkwigzlncPt8Pnm9vXtrTo1vsN%2FU4O7uG1%2B%2B51VUP3rVXW49r1cAAlvW1L6Bp8D0j32HduHjfPTV2ql40re1Sf%2FBN%2BLdr%2Fpq8dTyw%2FP%2F3ddKT67B88F0q2deA5lvRg1Ebqa2f0ACWqC%2FbImD03xbBmoFS959Fw3oHPHcjfM%2FleFjfOE%2BSreTt0Ro%2FLjvR3UOsro5r88nK%2FKeHy4zq4tnvWU8Oo7auDh9sbvx7EF1QGyMeidf34Yo9U%2BAyte%2F087VyvjJpnrsyHqnJfbXixuoj8%2Fbm5Hbblhv%2B8Ifr896UzcuYozy4qC7Sw2%2FL%2FdWAIOtc9aLneCupi8vw0HFs3jeC7nmhJv9ZXr8%2Fbt0v4ID1unNGwT1qh8%2FSriEs%2BehxA7fYtEckhBze3L51xfdSRbxdQi1Dzv5a2tH5xrh8mZqu2NCvQx%2BHvrlxam56yCr5PIbcj62k9h%2F7Y%2Fzt4vkZ%2FWTUf9JRV%2B9%2FfSe0a5U8QTW%2B1qXuKCuNAuW9VlVrVFM2yAp%2FtudlvL9H4uK8M1vflEshx2rVZqflpKw%2Bru0pNuOtDmlZPNVu9XmOLZdu7fk%2Bt931ZvVVawj1kkG%2BiaeutGjyjFnnGVaXeMpdmq7RNp21AWhPdRyL5qaP8lON5r6fzCHmprsxNopyVhw08Q4o%2Bo5Uhe%2FKu6qBbIE9VyBO612BV35L0VUjbk%2BrNlYjbo2UG%2BVhtzI0iwjOF%2BkZR6hV7J%2FcUkIEc8lgHWSBfo3LA9XO%2FrmwhqA%2FzvonvIZj9B5JWvauYyl3%2FYVuvhPmANngQIR9buI9ibnf3hXwI9crD3Nyiem3L5L5wT7XeGoAc2hjakMihP2zRNWZYpytUJ%2Bh58q6eess6tIPf9lD%2BsD7sJeRf8Nu%2FujXD9DXcl8y%2BLUWeg%2BpCrG%2FD5yh3laoK14m766qC3w%2Biz8YyqPfG1gyfO4D89ESQo%2BuhrsK0K7h2jeoF9el6q72r7%2BZqc1%2BGNtjV6%2Fq%2BqUA9oLpCbfCwyyu0P7RV1v2ldF6wbBNvn9o6aB%2B4X7R9zI3ZRN%2FNOaRbgnYXg74NdYPTwn2DPoXuWanK8f6KZauEbLVHBtc2pHifGYjQvzaobsx%2BI9K%2FcNr17vrBHPICbeXnxWxCncB4rDcVqd6yYzLow9HxDLJ2pgz6qXDfKu2uDccY0nOQDv9VUd6hXzSW9W1tFZeZ20S9o%2B8K1LFgorFFxr8%2FtqBPPczrFTPRrj1o6we4d1uMyqCtUV9Vou2fNf6RboD%2BDvewEzoMyQZIj22C9hSgb4FOMrE8olOF%2B%2FJqC79FdRjSDb7%2BTaStezhtRLc1oK%2BZclz%2FYpkU07%2BVdqB%2FTTGmUyt%2B%2BWN5rwwC%2FZtIi8vUjulfsAdbpEd2eV%2BlZb8mvVarAf2vkcwnkqlYNwf5DOps68t3aaGN5yhf0XwGeZHTadvzoAyk7rdQb0I8n6Yvw%2FUc6ARSZ0g3R9sD6dpKQ4zn3VQDm5JIi8uUqPsS5CfWP8wMmVWrCtC2q2gdrVE%2BQRa93xryowb5FGNpK4019M%2FdPWGcQB1vgnwm00IdR9oS0sLYmEfrCMZkBcmi%2Fc1slvDYMn15JC3Imys1nXe%2FHyfSojJF290vU7Q%2B8BhPy%2FzxhmxJKTneoL1R%2BWurRP8Gvd1TfX1ck6NySL%2Fx7VRUT5qrbFlVicvQs%2BIyqGus46Gukd6O9omNn%2FYhtGt1ZA9byT6BZFWkn%2BTdWDSR3sPyOuj0UA%2Fg%2BuuJgR5C7Skm6wryI6L%2BAPZ1G2lj0GslpB9iaeHeczPR9jDm0LVCMi3oOqT3oS7NsD2hL6b6LcgSeUTMgvR2dY1si1nZjY9EuU1f1o7VD9jkbFkq31gmwngh%2BdtA%2F5OBn5AcymBH5VtsnzbKqp60RVtkx%2BFfYNyg7Gtsr8uQFtrqDvU56KOgZxTUrjXMLrYA%2FLlAaZANgzIiO7aqA69jtkDPAuYAnes%2Fq1X1mQmzlA190hR37Ye%2B9xQs31aFsK1wXbeFwI5DvdrJcQtsBzYvznCIg1aIjU00nnf8AfKqilkM1UWF9FmoQ3h%2FBR4hfQ6Ni3V8DJQwU8Z0chnz5xbGHLkPlGEA%2Fd8E1kB6NtDRyB5XgBW2DWj3KJOCfSvHmFBO2w0oLxq%2F24eAWUvwO5SnvAJbqoA%2BCzgmrNeGghg1wgnQTg0V9D%2FwGDBhnzC7idoIszzS6XXC8jh9b0Pku3GNmOohYReQ%2FqmugnvH0%2FZra6SHsTy030hurkl6KFfI3KRvgr6DOm4oYR33B0gnoLENOq23NkO7V8JpYYyTNgPmBXscYwvEwUneQPY6UwZ9GXFU2Fe2kMcNqmfEU%2Fckr6htsc0DLg7z0kjatwqWoTHTL4mhXcZ6pIF5K8I50AeS%2BTYF6DMbs9JOpgV7hJgD%2FfYQ0bcp1tgk8wg6BuvWOmJL1F%2FJs5vJcqO6wf0yxg%2BBTAjf7fx3MqT%2F4%2FyD%2BcGU0zYlU7ZJ2Bn0HgHjpJawFZDnPr4v9L%2BeECknjLMazlsdvWeScV5pCP7zaqsdlzTS3FpB7RZrIyFso0q83lE%2FSLSRGLZRPC3yMQjxNkLv2UluxTIoj62SsRr0F8ln%2FSS3mom824HOTqZtQ131Ah1UVQi7IznoX9WXN9TdO2cD%2BS7g%2FvAOsI3eH2xxH2xXxVyjfrS7j4n18x1qv9hzTf89MmmvsmT9h0T7hnyS0C9Il0Edwjsb9DHZ3PkyVrhv%2B%2B%2B0SR9HglMeBNwPvFRa9N7q95GQ%2BcFe9RsJ1mpjn03IFdgP47d7nMtwuyN7GX8%2FSMp%2BTbzAc3mNfFh3rap3l%2BVTKxvjuMcz4nvbrl5t%2BXn8pxefXKZtWlcRYpO6oqRqGUcLMBg7JlK0buMU06FBDMf8SLNm3rzidqFQzlWsAU8%2BkStZhiwJWrfQFVW7oKhit2BpbrfgduVuR1Acx9CPHETHA9n5hDR6SjhPSc%2Bs87FX6tA263zQEodHrCcqe1YpZIavhStXiWY5KI5NzD9QYLcydV9QWMSsz18sZ7IKvkA2PJsEvg3BLgef%2FWi3p8Csomh1aGUPjKY7a4bxYwKFkCDHI79EsSilEMHIQARVohsRWNmo%2F5JsyjmufOPHMZ03SuxMFkUsQekpHieKYDsILfwYxAL8mdbamzfd2atnu6cHDY2DxkGgIet6IshcFIrFFGqIRZ091tA4a3DW4KzBWeMocfRpG0YReRz50AQGyaM0nQ49O8hocvsF011YOLp878YMX7KMT8rfuosv4zvLZXxi%2FFhFrXjodA%2Fty%2FikM5%2FvYX75G6fOc8CPiGXb2TF62OPYJ1cyyB5oq8kUWVjTaVr4%2B2q%2BByTAWB3m2pCkXIjA94lZZRg3UIudcH%2Be%2BG5PaMMitGnnPLDRERM%2FdLuLvev6Arvdwrt7FhT67K5kGDG7q8tCht0NdsmL2V2Fbr%2BGJNFjdj%2BkMCQ6FQZ%2FjWfejnL31HspEEwXGKrQLPHNhyjYfKjrjZ00OszcoftqjTNIA2%2Fp8HmuKHKuOGjGhGwxRzblyYjMUGX2qKLIOFUUOVVwqqCzgBdHFciCEXsVtU4cL2jAC3dhv2RSRKT%2BPgsT%2BfEXHCZCJ0UcJkRB1VI0oSlpmiCngdFKE6zEXryRf04TnCZoK%2BDl0QQyWBnmidMEBTQxA6vjua9uGihw5SFeELJDL7qzyQh%2BHIPq9hvXz9LnHRn5myVz9gjZQ4%2Bzh6iltxcOjx1lyZXByvbCb%2BSfwweHD9oKeHHwQexb3Jrl2y4OJhSAyf%2BWLjZ3d3eofXD3mGdACLZL3ni6RJcH16RCOdB8jBD2gM%2FhiZy%2FBpbjyT48kfT0REu4azhDeCKzsgb2jfxzPOF4QlsBLw5Psqxchk3LsGAcUiiAFAtGg50GjulknhHnMQtPIv0kgUQtLyeQfQSiGWpqaayqpxBEZZBAZMYJ5MgrLTiBcALhBPJBAsEmDBmsuHnieEEBXuCFKcKuYQ7yfnwSLvKPGudw4f9qZOy7IWYsC9XScEF56IfM%2BAnS8l4LyuGCwwWHi69enhIxYHvNFYcNCmFDwM2VRI7jwobKYeOQuRSRRJWSNSty2o9hMIgaKuOooXLU4KhBZwEvHDV888VR4%2FtRA9XfZLKIJL1Gw81E3QCE%2Fw8%3D%3C%2Fdiagram%3E%3C%2Fmxfile%3E)\)_
[image: image.png]​
3.2 _Replying to a query_
​
[image: image.png]​
3.3 _Other features_
* Support to upload files for KB creation
* Code.amazon integration for basic code generation
* Application Dashboard - to show usage, feedback, knowledge base coverage, etc.
* Feedback gathering
* Refresh/re-ingest data
* Filters - remove data hallucination, relevancy check
> Migrated to Pippin by @ranapure on 2026-07-31 —
> view in Pippin [internal link removed: pippin]
> . This Quip doc may be out of date.


## Comments

### Comment Thread 1 {#comment-1}

> Why this is important

Rajesh Rana: The paragraph answers the question - Why we need another solution (when Amazon has so many). Which is partly the answer to - Why this is important. Let's try to add some examples and guesses on impact/improvement to developer productivity once we have a useful solution. For instance we can say, for Subscription we can reduce developer engagement on x% of sims.

Hamir Andhare: Added additional impact and improvements in the doc

### Comment Thread 2 {#comment-2}

> Solution approach

Rajesh Rana: Can we add a feedback loop/process to the Answer ...?

And perhaps color/shade the external boxes like LLM api.

Consider making it a bit more detailed to make it look closer to an architecture diagram - like how does Knowledge base work; or Question and Answer storage or what have you.

Hamir Andhare: The diagram is updated with feedback loop

### Comment Thread 3 {#comment-3}

> RAG

Rajesh Rana: Expand and add a phrase on what is RAG.

### Comment Thread 4 {#comment-4}

> 70% accuracy

Mudit Jain: interested to know what you mean by this. i.e. in a subjective Q/A how do you measure?

Rohit Yaduvanshi: It will be based on collected feedback

helpful answers/(total answers)

### Comment Thread 5 {#comment-5}

> Model Used - Claude Sonnet

Rajesh Rana: Wondering how hard is to provide a user (a dev team in this case) an option to choose a LLM model/api from a list ... It can be a P1 requirement.

### Comment Thread 6 {#comment-6}

> Model Used - Claude Sonnet

Rajesh Rana: Wondering how hard is to provide a user (a dev team in this case) an option to choose a LLM model/api from a list ... It can be a P1 requirement.

### Comment Thread 7 {#comment-7}

> Appendix

Rajesh Rana: Please add list of developer productivity use cases we explored. Like 4 in this doc which are in scope for Amplify and couple others by teams choosing to build their own. Let's keep collecting ideas as we go and add them here.

Hamir Andhare: Covered in Appendix 2

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | HGG9EAXpq4r |
| Quip doc | cfb9EA3Qjny |
| Quip doc | CUE9EAqshDK |
| Quip doc | UPW9EAWS0tJ |
| Quip doc | gljXAxZVWQpw |
| Wiki page | Subscriptions/ |
| Wiki page | DREAM/Everest/ |
| SIM | search |
