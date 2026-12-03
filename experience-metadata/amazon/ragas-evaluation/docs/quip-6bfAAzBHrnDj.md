# Parker Tool Specification for LA Queries

| Field | Value |
|---|---|
| Type | Quip document |
| ID | 6bfAAzBHrnDj |
| Project | RAGAS gate |
| Words | 2737 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- Overview
- Tool Spec
- Appendix
  - Appendix 1: References
  - Appendix 2: Test Results for Tool Spec
  - Appendix 3: Test Results for Stubbed Tool Result

## Content

## Overview
In addition to answering a user’s `query`, we want _Parker_ to perform actions on the user’s behalf as well. These actions can be executable backend actions or UX actions that add to the user’s guided experience within Digital Central.
To have _Parker_ take actions, we need to leverage function calling [AWS docs: tool-use] within our RAG architecture. For more information on how function calling works, and how we will leverage it in _Parker,_ refer to Digital Central Chatbot Implementation Strategy [Quip doc c1GxANM1bn4B].
​
The initial tool(s) we want to support, as a part of the P0 requirements documented in the _Parker _BRD [Quip doc IDQfAEF9zQsL: Parker DCs Virtual Assistant], is answering queries about active launches in LA. To do this, we will integrate the `GetBusinessLaunches` and `GetLaunchSummary` APIs with _Parker._ But, there’s a catch: [**APIs are not MCP tools**](https://www.youtube.com/watch?v=eeOANluSqAE). As I’ve called out in the aforementioned DC chatbot implementation doc:
* LLMs need context to be direct. This means tool specs and descriptions need to be bespoke. We can’t simply reuse existing API responses, as they can contain _a lot of information_ which the LLM wouldn’t care about. Just look at the `GetLaunchSummary` response [internal link removed: paste].
* Simply converting APIs to MCP tool specs would not be conducive to building good conversational CXs. An API would’ve been built keeping service-to-service communication in mind. But an MCP tool spec should be defined keeping the relationship between a Human-like FM and a service in mind. Converting an API model would result in the model receiving too much unnecessary context related to the API request, and as a result the model would require too much information from the user before it can invoke the tool.  
If we take the `LADMS` APIs as an example, let’s consider our use case for getting the status for a given launch. An MCP tool should have an input spec that needs as little information as possible. So we should be able to provide a launch status based on `businessName` and `marketplaceName`, for instance. But the `GetLaunchSummary` API requires more specific details such as `clientOnboardingID`, which no user would know or provide in a conversation.
So, we need to define a tool spec for launch-related queries that simplifies the `LADMS` APIs in a manner conducive to conversations. This 1-pager proposes a tool spec that would require minimal information from the user, and return filtered information to the FM that lets it answer questions.
## Tool Spec
Broadly speaking, we want to answer queries around the following categories:
* Launch status
* SLA for launches/tasks
* Failures/reasons for failures
Examples:
* Provide me with a status update for my Wondery UK launch?
* When will be able to start UAT on my X launch?
* Can we launch our Comixology IAP subscription by October 1st?
To initiate simple conversations, we could collect just two params from the user: `business`, `marketplaceName`. This is how the tool specification could look like:

```
{  
    "toolSpec": {  
        "name": "get_launch_summary_info",  
        "description": "Fetch summary information for digital subscription launches for a business in a particular marketplace. "  
                       "This tool should be used ONLY when a user asks about the launch of a digital subscription. ",  
        "inputSchema": {  
            "json": {  
                "type": "object",  
                "properties": {  
                    "business": {  
                        "type": "string",  
                        "description": "The business that a given launch belongs to. "  
                                       "Examples of a business include AlexaEmergencyAssist, AmazonMusicUnlimited, Banyan, Comixology, "  
                                       "Eero, KeyForBusiness, KindleUnlimited, PVPrimePayments, Prime, UnifiedServicesForSellingPartners, "  
                                       "and WorldWideGroceryStores"  
                    }, "marketplaceName": {  
                        "type": "string",  
                        "description": "The marketplace in which a launch is taking place. The marketplace name should be a two-letter abbreviation "  
                                       "followed by the suffix 'Amazon'. For example, USAmazon for USA, MXAmazon for Mexico or MX, etc."  
                    }, "productType": {  
                        "type": "string",  
                        "description": "The type of digital product/subscription being launched. This field can have one of three values: 'Subscription_AmazonWallet' "  
                                       "for 1P or web subscriptions, 'Subscription_GoogleWallet' for In-App Purchase (IAP) Google subscriptions, and "  
                                       "'Subscription_AppleWallet' for In-App Purchase (IAP) Apple subscriptions. "  
                                       "If the user doesn't specify the product type, the tool should ask the user to explicitly state the product type."  
                    }  
                },  
                "required": ["business", "marketplaceName", "productType"],  
            }  
        }  
    }  
}
```
The tool would then follow these steps to get launch info:
* Call `GetBusinessLaunches` to get list of launches for the business
* Identify the launch for the requested marketplace
* Call `GetLaunchSummary` for with the `coId` and other request params fetched from the `GetBusinessLaunches` response.
* Transform the `GetLaunchSummary` response to adhere to the propose tool result structure below.

```
{  
    "status": "",                 // success or error. This is the ToolResult status, NOT the launch status  
    "content": {  
        "clientOnboardingID": "",  
        "launchStatus": "",  
        "currentDate": "",        // LLMs are great at a lot, but they can't answer today's date :P  
                                  // To answer questions around SLA, the model should know today's date.  
        "inProgressTasks": [],    // Task display names  
        "failedTasks": [],        // Task display names  
        "message": "",  
        "tasksBreachingSLA": [],  // Task display names  
        "taskGroups": [{  
            "taskGroup": "",      // Task Group display name  
            "taskGroupStatus": "",// IN_PROGRESS, NOT_STARTED or COMPLETED  
            "estimatedDaysToCompletion": int  // This should be present for IN_PROGRESS groups.  
        }],  
        "estimatedDaysToLaunch": int,  
    },  
    "toolUseId": "",  
    "metadata": {}                // metadata is not a part of ToolResultBlock struct.  
                                  // But it will be used to render any action buttons on Parker's frontend.  
                                  // For example, the link to the actual launch in LA.  
}
```
For example, this `GetLaunchSummary` response for a test launch [internal link removed: paste] would be converted to the following tool result:

```
{  
    "status": "success",                   
    "content": {  
        "clientOnboardingID": "LA-Music-Subscription_AmazonWallet-AUAmazon-d2255f6e",  
        "launchStatus": "In Progress",  
        "currentDate": "2025-06-24T12:00:00.00Z",  
        "inProgressTasks": [  
            "Subscription Tech Inputs", "Legal CX Review Point of Contact Input", "Accounting FBI Point of Contact Input", "SOR Approval", and so on...  
        ],      
        "failedTasks": [],         
        "message": "",  
        "tasksBreachingSLA": [  
            "Legal CX Review Point of Contact Input", "Accounting FBI Point of Contact Input", "Create intake request to TEB (Tax Engine Business)", "DA System Onboarding Inputs", "Payment Onboarding", "GL to ProductType mapping", "Create intake request to Tax Planning", "Subscription Tech Inputs"  
        ],  
        "taskGroups": [  
            {  
                "taskGroup": "FRK Onboarding",  
                "taskGroupStatus": "NOT_STARTED"  
            }, {  
                "taskGroup": "Requirements Automation",  
                "taskGroupStatus": "IN_PROGRESS",  
                "estimatedDaysToCompletion": 95  // This is the sum of task SLA for any task that is in IN_PROGRESS, NOT_STARTED or FAILED states.   
                                                 // The idea is to provide the max possible SLA. But we can have a more nuanced implementation here, such as  
                                                 // subtracting elapsed time from SLA for IN_PROGRESS tasks.   
                                                 // NOTE: We need to think of how to share this number for late groups that haven't started, with Parker.  
            },  
            ... and so on  
        ],  
        "estimatedDaysToLaunch": ,               // This number would be the sum of all task SLAs (minus time elapsed)  
    },  
    "toolUseId": "toolUse_someToolUseId",  
    "metadata": {  
        "resources": [{                          // This resource definition is consistent with how Parker generates redirect action buttons  
                                                 // Code ref: [short link removed]  
            "action": "INTERNAL_REDIRECT",  
            "resourceType": "APPLICATION",  
            "url": "/features/launch/subscriptions/dashboard?coId=LA-Music-Subscription_AmazonWallet-AUAmazon-d2255f6e",  
            "title": "Music - Subscription - CX",  
        }]  
    }                  
}
```
## Appendix
### Appendix 1: References
Documents:
* Digital Central Chatbot Implementation Strategy [Quip doc c1GxANM1bn4B]
 * Appendix 2: Proof-of-concept for Tools usage with Bedrock’s ConverseStream API: Digital Central Chatbot Implementation Strategy [Quip doc c1GxANM1bn4B]
Bedrock references:
* Converse API function calling [AWS docs: tool-use]
* `ToolConfiguration` [AWS docs: API_runtime_ToolConfiguration] documentation
* `ToolResultBlock [AWS docs: API_runtime_ToolResultBlock]` documentation
Sample `LADMS` responses:
* GetBusinessLaunches [internal link removed: paste]
* GetLaunchSummary [internal link removed: paste]
Miscellaneous:
* [**APIs are not MCP tools**](https://www.youtube.com/watch?v=eeOANluSqAE) (Youtube)
### Appendix 2: Test Results for Tool Spec
With the aforementioned tool spec, I’ve tested the following scenarios with results as expected. Since the tool hasn’t been implemented, I’ve hardcoded an error response. So the final response from the FM will always be an apology.

```
# Scenario 1: Tool use expected, with immediate tool invocation.  
User: "what is the status of my Comixology IAP Apple launch in UK?"  
Assistant: "Let me check the launch summary information for your Comixology Apple IAP launch in the {ADDRESS} marketplace."  
(Mimic) User: { "toolResult" : { "M" : { "toolUseId" : { "S" : "tooluse_bGAQeZ5iTGGNJiBsEQ0YEQ" }, "content" : { "L" : [ { "M" : { "json" : { "M" : { "message" : { "S" : "Currently unavailable." } } } } } ] }, "status" : { "S" : "error" } } } }  
Assistant: "I'm unable to retrieve the launch summary information for your Comixology Apple IAP launch in the {ADDRESS} marketplace at this time. The system is showing that this information is currently unavailable. You may want to try again later or contact the Launch Acceleration team through their Slack channel for direct assistance."  
  
# Scenario 2: Tool use expected, but after clarification  
User: "what is the status of my Comixology launch in JP?"  
Assistant: "I need more specific information about which type of digital subscription you're asking about. For Comixology launches, I need to know if you're referring to:  
1. Subscription_AmazonWallet (web/1P subscriptions)  
2. Subscription_GoogleWallet (Google IAP subscriptions)  
3. Subscription_AppleWallet (Apple IAP subscriptions)  
  
Please specify which type of subscription launch you'd like to check for Comixology in {ADDRESS} (JPAmazon), and I'll be happy to look up that information for you."  
User: "Subscription_AppleWallet"  
Assistant: "Please wait, while I gather additional information for my response."  
(Mimic) User: { "toolResult" : { "M" : { "toolUseId" : { "S" : "tooluse_NWJb-uPjS9uin7EL6U7y0g" }, "content" : { "L" : [ { "M" : { "json" : { "M" : { "message" : { "S" : "Currently unavailable." } } } } } ] }, "status" : { "S" : "error" } } } }  
Assistant: "I'm unable to retrieve the launch summary information for your Comixology Apple IAP subscription launch in JPAmazon at this time. The system is showing that this information is currently unavailable. You may want to try again later or contact the Launch Acceleration team for assistance."  
  
# Scenario 3: Tool use not expected. Response generated based on KB context  
User: "what is launch acceleration?"  
Assistant: "Launch Acceleration (LA) is an application within Digital Central that simplifies the launch process for digital subscriptions in Amazon. It provides a centralized, guided experience that reduces complexity and launch time from 8+ months to approximately 4 months. LA supports Web Subscriptions (1P), IAP Apple Subscriptions, and IAP Google Subscriptions across various marketplaces including US, AU, EU9 (DE, FR, IT, ES, NL, UK, BE, PL, SE), UK, JP, CA, and MX. It offers key features like automated task orchestration, tax compliance simplification, integrated document generation, and automated approval workflows."  
  
# Scenario 4: Tool use not expected. Response generated stating a lack of KB context.  
User: "is pix a supported payment method for digital products?"  
Assistant: "Based on the provided context, I cannot definitively answer whether PIX is a supported payment method for digital products. The context does not contain specific information about PIX payment methods. To get accurate information about supported payment methods, you should consult with the Digital Payments team or relevant payment documentation."
```
### Appendix 3: Test Results for Stubbed Tool Result
To test how the FM responds with a given `ToolResultBlock`, we’re simulating responses for the following queries:
* What is the status of my Music launch in AU?
* What are my open items?
* How long will it take to complete the launch?
* Can the launch be completed by October 1st?
​
Against the following test response:

```
{  
   "status":"success",  
   "content":{  
      "clientOnboardingID":"LA-AlexaBanyan-Subscription_AmazonWallet-PLAmazon-f1158487",  
      "launchStatus":"In Progress",  
      "currentDate":"2025-06-26T12:00:00.00Z",  
      "inProgressTasks":[  
         "SOR Approval",  
         "Create intake request to TEB (Tax Engine Business)",  
         "Fraud Intake",  
         "GL to ProductType mapping",  
         "Legal CX Review Point of Contact Input",  
         "Accounting FBI Point of Contact Input",  
         "DA System Onboarding Inputs",  
         "Required inputs for Payments onboarding",  
         "Create intake request to Tax Planning",  
         "Product Classification Approval",  
         "Subscription Tech Inputs"  
      ],  
      "failedTasks":[  
           
      ],  
      "message":"",  
      "tasksBreachingSLA":[  
         "Create intake request to TEB (Tax Engine Business)",  
         "Create intake request to Tax Planning"  
      ],  
      "taskGroups":[  
         {  
            "taskGroup":"Launch requirements",  
            "taskGroupStatus":"IN_PROGRESS",  
            "estimatedDaysToCompletion":0  
         },  
         {  
            "taskGroup":"CX Onboarding",  
            "taskGroupStatus":"NOT_STARTED",  
            "estimatedDaysToCompletion":91  
         },  
         {  
            "taskGroup":"FRK Onboarding",  
            "taskGroupStatus":"NOT_STARTED",  
            "estimatedDaysToCompletion":28  
         },  
         {  
            "taskGroup":"Accounting UAT",  
            "taskGroupStatus":"NOT_STARTED",  
            "estimatedDaysToCompletion":28  
         },  
         {  
            "taskGroup":"Commerce Onboarding",  
            "taskGroupStatus":"IN_PROGRESS",  
            "estimatedDaysToCompletion":266  
         },  
         {  
            "taskGroup":"Payments UAT",  
            "taskGroupStatus":"NOT_STARTED",  
            "estimatedDaysToCompletion":28  
         },  
         {  
            "taskGroup":"Requirements automation",  
            "taskGroupStatus":"IN_PROGRESS",  
            "estimatedDaysToCompletion":95  
         },  
         {  
            "taskGroup":"Payments Onboarding",  
            "taskGroupStatus":"IN_PROGRESS",  
            "estimatedDaysToCompletion":28  
         },  
         {  
            "taskGroup":"Tax UAT",  
            "taskGroupStatus":"NOT_STARTED",  
            "estimatedDaysToCompletion":16  
         },  
         {  
            "taskGroup":"Tax Onboarding",  
            "taskGroupStatus":"NOT_STARTED",  
            "estimatedDaysToCompletion":35  
         },  
         {  
            "taskGroup":"CX UAT",  
            "taskGroupStatus":"NOT_STARTED",  
            "estimatedDaysToCompletion":7  
         }  
      ],  
      "estimatedDaysToLaunch":622  
   },  
   "toolUseId":"",  
   "metadata":{  
        
   }  
}
```
​
Based on our testing, here are the results we see:
> **\# Query 1:**
> 
> 
> **User:**
> "what is the status of my Banyan launch?"
> 
> 
> **Assistant:**
> "I notice you're asking about a Banyan launch, but I need some additional information to provide you with accurate details. Please specify:
> 
> 
> 1. Which marketplace you're interested in \(e.g., USAmazon, MXAmazon, etc.\)
> 
> 
> 2. Which product type: Subscription\_AmazonWallet \(for web subscriptions\), Subscription\_GoogleWallet \(for Google IAP\), or Subscription\_AppleWallet \(for Apple IAP\)
> 
> 
> Once you provide these details, I can check the exact status of your Banyan launch."
> 
> 
> 
> 
> 
> **User:**
> "marketplace is PLAmazon and product type is Subscription\_AmazonWallet"
> 
> 
> **Assistant:**
> "The Banyan launch in PLAmazon for Subscription\_AmazonWallet is currently In Progress. There are 11 tasks actively in progress, including SOR Approval, Fraud Intake, and various system onboarding inputs. Two tasks are breaching SLA: Tax Engine Business intake and Tax Planning intake requests. The estimated time to launch completion is 622 days, with Commerce Onboarding showing the longest estimated completion time of 266 days."​
> **\# Query 2:**
> 
> 
> **User:**
> "What are my open items?"
> 
> 
> **Assistant:**
> "I need the same context as before to check the specific open items for your launch. Please confirm if you're still asking about: - Business: Banyan - Marketplace: PLAmazon - Product Type: Subscription\_AmazonWallet Once you confirm these details, I can tell you exactly what items are open for your launch."
> 
> 
> 
> 
> 
> **User:**
> "yes, i am asking about Business: Banyan - Marketplace: PLAmazon - Product Type: Subscription\_AmazonWallet"
> 
> 
> **Assistant:**
> "Please wait, while I gather additional information for my response."
> 
> 
> _\(Fetches Tool result\)_
> 
> 
> **Assistant:**
> "Your current open items \(In Progress tasks\) are: SOR Approval, Tax Engine Business intake request, Fraud Intake, GL to ProductType mapping, Legal CX Review Point of Contact Input, Accounting FBI Point of Contact Input, DA System Onboarding Inputs, Required inputs for Payments onboarding, Tax Planning intake request, Product Classification Approval, and Subscription Tech Inputs. Two of these tasks are breaching SLA: Tax Engine Business intake request and Tax Planning intake request."​
> **\# Query 3:**
> 
> 
> **User:**
> "How long will it take to complete the launch?"
> 
> 
> **Assistant: **
> "Based on standard SLAs, a typical launch takes approximately 4 months to complete from start to finish. However, I notice there are currently two tasks breaching SLA \(Tax Engine Business intake and Tax Planning intake requests\). To get a more accurate timeline, you'll need to ensure these delayed tasks are addressed promptly. The actual completion time could vary depending on how quickly the open items are completed and whether any non-standard features or complexities are involved in your launch."​
> **\# Query 4:**
> 
> 
> **User:**
> "Can the launch be completed by October 1st?"
> 
> 
> **Assistant:**
> "Let me check the launch summary information for Banyan in PLAmazon to provide an accurate response."
> 
> 
> _\(Fetches Tool result\)_
> 
> 
> **Assistant:**
> "Based on the launch summary information, completing the launch by October 1st is not feasible. The system estimates 622 days to launch completion, with several major task groups still not started and two tasks currently breaching SLA. The Commerce Onboarding alone is estimated to take 266 days, and there are multiple other task groups that need to be completed sequentially."​
> **\# Query 5:**
> 
> 
> **User**
> : “how much tasks left”
> 
> 
> _\(Fetches Tool result\)_
> 
> 
> **Assistant**
> : Based on the launch information, there are currently 11 tasks in progress, and 7 task groups that haven't started yet \(CX Onboarding, FRK Onboarding, Accounting UAT, Payments UAT, Tax UAT, Tax Onboarding, and CX UAT\). The estimated time to complete the launch is 622 days.​
> 
> **\# Query 6:**
> 
> 
> **User**
> : “when will I be able to start 'FBI Test Execution Report Approval' task ”
> 
> 
> **Assistant**
> : “I apologize, but I don't have access to a tool that can tell you specifically when you can start the 'FBI Test Execution Report Approval' task. Based on the context, this task would typically come after UAT testing is completed and before the Go/No-Go meeting, but for the exact timing in your project schedule, you'll need to check your project management tool \(like Workfront\) or consult with your project manager. ”​
​
My Launch Questions:
Why my US onboarding is mentioned as non-standard ?  
How is that impacted the US launch timelines ?
Can I remove the non-standard features from the BRD now?  
How to remove non-standard features?
Why my DPP step failed ?
What to do or whom to contact for the failed steps?
Who is my Tax POC assigned for the TRD approval ?
Why my TRD / ARD / JEM approval failed ?
Can you share my US launch TRD link to download ?
What are the task which completed beyond SLA ?
How does it impact my launch timelines ?
Can I change my FBI POC now ? [ARD/JEM approval is already created]


## Links found

| Kind | ID or name |
|---|---|
| Quip doc | c1GxANM1bn4B |
| Quip doc | IDQfAEF9zQsL |
