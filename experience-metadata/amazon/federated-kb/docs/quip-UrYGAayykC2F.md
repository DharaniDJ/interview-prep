# Digital Central: Expanding Tools Available to Parker

| Field | Value |
|---|---|
| Type | Quip document |
| ID | UrYGAayykC2F |
| Project | Federated KB |
| Words | 6414 |
| Depth | 0 |
| Found from | seed: projects.md index |

## Outline

- Overview
- Requirements
- Proposed Solution
  - [💬](#comment-3)Bedrock AgentCore MCP Gateway
  - Semantically Searching Tools
- [💬](#comment-9)Open Questions/Hotly Debated Topics
- Next Steps
- Appendix
  - Appendix 1: References
  - Appendix 2: MCP Gateway Proof-of-concept
  - Appendix 3: Meeting Notes
  - Appendix 4: Authorization Leveraging `\_meta` Fields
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
  - Other Comments

## Content

## Overview
In delivering the first iteration of _Parker_ in 2025, we’ve observed certain limitations and areas of improvement. Specific to agentic CXs:
* We currently do not have a convenient way to integrate new MCP tools with _Parker. _This results in integrations that are effort-intensive and time consuming, as evidenced by examples such as Amplify AI and Digital Competitive Intelligence (DCI) Audit last year. Integrating a new tool with _Parker_ currently [💬](#comment-1)takes anywhere between 1-3 months.
* We currently do not have features that aid the building of agentic CXs on Digital Central. Teams currently have to build and manage their own MCP-based features. In doing so, the tools they build might not be reusable across other agentic and conversational experiences on Digital Central.
To avoid the proliferation and redundancy of AI chatbots and agents across DA, we want to allow DA teams to integrate their tools directly with _Parker_, or build their agentic experiences on Digital Central leveraging their tools. And we want them to do so with minimal intervention from the ClientX team. _For further reading: Digital Central’s GenAI Ecosystem - Mental Model [Quip doc vZ6mAQNmFzm6]._
​
The purpose of this document is to elaborate how we will build a remote MCP server to expand the tools available to _Parker_.
## Requirements
* [P0] The remote MCP server can be invoked by lambdas (Parker) and [💬](#comment-2)strands any implementation of agents.
* [P0] The remote MCP server should support federated tools.
* [P0] The remote MCP server should not have strict limits on the number of tools.
* [P0] The remote MCP server should support IAM based authorization.
* [P0] The remote MCP server should support Digital Central-specific authorization.
## Proposed Solution
### [💬](#comment-3)Bedrock AgentCore MCP Gateway
#### Core Concepts
Currently, the fastest way to build and deploy tools used by agents is Amazon Bedrock AgentCore Gateway [AWS docs: gateway]. As we have previously discussed, [Quip doc c1GxANM1bn4B: Digital Central Chatbot Implementation Strategy] this is a managed AWS service built to host remote MCP servers in a manner similar to API Gateways. By adhering to the Model Context Protocol \(MCP\) [Quip doc c1GxANM1bn4B: Digital Central Chatbot Implementation Strategy], Gateways standardize the integration of tools with agents.
​
Bedrock AgentCore has the following core concepts [AWS docs: gateway-core-concepts]:
* **Gateway:** The actual MCP endpoint we will integrate with Parker.
 * An AWS account can have 1000 Gateways, with a max of 50 open connections at the Gateway level.
* **Gateway [💬](#comment-4)Target:** A target defines the APIs or Lambda function that the Gateway will provide as tools to _Parker._
 * Although Gateways support four types of targets - Lambda functions, Smithy APIs, OpenAPIs, and other MCP servers - our primary focus for Parker should be Lambda function targets, and to a lesser extent Smithy targets. As discussed previously [Quip doc c1GxANM1bn4B: Digital Central Chatbot Implementation Strategy], there are inherent drawbacks to modeling MCP tools based on existing Smithy models.
 * A single target can have a single endpoint configured, i.e. one target will have one lambda handler. If a target has multiple tools, [💬](#comment-5)a single lambda would need to handle tool invocations for all the tools.
 * MCP Gateway follows the naming convention `{target\_name}\_\_{tool\_name}` .
 * An AWS account can have 100 targets per Gateway, with each target having a maximum of 1000 tools.
* **Authorizer:** We will use `AWS\_IAM` authorizer type for the MCP Gateway, to authorize select clients to invoke the endpoint.
The flow of requests when a connection is established with the Gateway can be seen below, adhering to MCP:

```
1. initialize                - Establish connection                                        
2. notifications/initialized - Confirm ready. No op.                                
3. tools/list                - Discover available tools                                    
4. tools/call                - Execute tools as needed (can be called multiple times) 
```
[image: MCPGateway.png]_**Fig 1:** Bedrock AgentCore MCP Gateway_
A client or Strands agent would handle steps 1-3 automatically on startup - by initializing a `streamablehttp\_client` - and then call tools based on user requests.
​
Here is a basic high-level view.
With the Gateway set up and integrated with Parker, [💬](#comment-6)we can migrate the existing launch summary tool implementation to it’s own Lambda handler and configure it as a lambda target.
#### Access Control
For Parker’s use case, simply integrating the tools wouldn’t be enough. Certain tools should be gated, and only surfaced if a user/client has the required permissions. This would especially be the case for tools that vend business-specific information (LADMS APIs providing launch summary) or tools that are specific to native DC applications that have tenant-level permissions (BRD to launch conversion agent). To support access control, we can leverage the concept of **interceptors**. Gateways support two types of interceptors - `REQUEST` and `RESPONSE`. The terms are self-explanatory: each time the gateway gets a request from the client, or a response from a target, the payload will first be handled by the `REQUEST` and `RESPONSE` interceptors respectively. The high level view above can be updated as such.
[image: MCPGateway2.png]_**Fig 2:** MCP Gateway with Interceptors \([source]([internal link removed: design-inspector](Macintosh%3B%20Intel%20Mac%20OS%20X%2010_15_7)%20AppleWebKit%2F537.36%20(KHTML%2C%20like%20Gecko)%20Chrome%2F144.0.0.0%20Safari%2F537.36%22%20etag%3D%22mYRH9fR-_TQXbSrDWw3U%22%3E%3Cdiagram%20id%3D%22-IWh1-s2JCqosJE96s-Dx%22%20name%3D%22Page-1%22%3E7V1Zc6pK1%2F41qfq%2BC1JAA8qlUxJyRHeiGczNLmZxwgM44K9%2FVzMoIDGTJnjSqeyt3fSwevUanvSwuECN6fraVeZD2dGNyQVL6%2BsL1LxgWVZEHHzgnCDKYRhejHIs19bjvF1Gz94YcSYd5y5s3fAyBX3Hmfj2PJupObOZofmZPMV1nVW2mOlMsr3OFcvYy%2BhpymQ%2F98nW%2FWGUW%2BXpXf6NYVvDpGeGjp9MlaRwnOENFd1ZpbJQ6wI1XMfxo2%2FTdcOYYO4lfInrzYy1j59I%2BqMyWcRkccy2hXvDcxauZjQNT3Ptue%2B4UMmNM6PSC3d2gWprCjhpWzPKnnlz4BUURLUlA%2F9ZxszWKZr55%2BaOrzaeqy356emm8dQQ6Zv6nYheqGQIhmsrE3uj%2BLYzo5aG68Fn1MUyLqLE%2FHYLqIoJ7hlTZebbWlPxlYYz8xV7ZrjvaT2q7bv2zGrbvuEqk2jifWPmZ1g2d5254fqxzA19HwtL7YK9gl8o7kwcK7j0DG3h2n5wqUyVjTO71I0lPDadxUwPKYCEbiuWq0yppe0ttpRBvsKyPC%2FyAqUh3aQ4jdUolauKkKQrplBVVE2shJRcRTRL99LenHyIqr2JY680Zzp3ZjByDxJVTqnSKm9SvMCxFKcwFUrkqzxlqKauCrzJqYZ2XNZ4gecbU2qKNR7mA3JojkciL1Yojq0iijMFnqrSIk0phlAxRR0ZIiemmQJfiiUheVog2MmjWFeK9Warsm5WLr5NW5gz0RaGaMuv0xZHHWE3ydITRQVfHY4rFlcQDM2e9IN5zHOQc5AxjdryLiqXqNlcavC2Ka6vq4Zw39LXutn2TArtZG%2BrmJ4fJO7UxVwxcAv0BaqvhiCYvbkSzvIKEATkDf0pJgsUrR71B6LtG%2BtXVTvOcnXzYQ7iFzWewgCeZ%2Fh4TI9pDUEpIq8NZ2r4bgCFk164WD3jeeeT9GqHANhKnDdMeX%2Bezum1tW17N5PfYYEOzc0ZGCZKehoylMfeNv51vNuWKHhUc%2F09xormNY1HjEbpgLEoTtQQ6KUOFktHlUpF4zlWMImxesNYnZwpnMkzosiYlIk0AZjCAVNUmgaVQLxAK6rImtxrTNnSsFqtLlfo0nHxEKE5EY8UDwIEEMwJ5QUg1GtqBh0iH1vFY44ww3EL%2F%2FFEeb670PyFa2A6VM4wFK1K0ZzBU5wBE14VRCyGvGCqIldRK%2BpJB3hQPw%2Bbl7LhiWO5Tkx%2B5D2%2FxZMy%2FPl7Uh5lPamA9j0pUy3wpIgttSeN5oZ4UuJJiSclnvTonjQxL8STvupJh8pshtea3%2BFHhYN%2B1NAtoxcnHdcfOpYzUyatXW4962lTXtVY2%2F5znI2%2FD%2FD3ywofJ5vr1LNmECdGhu8H8Tq3svAdyNp123acedw4yLAzNhowx25IKBLDn60zx3S%2F5crTOsWMbpl%2Fpk%2Fo%2BS%2FryYav%2F50Pbq%2BP6PFdYwJitTRyLex777jqH8fGOChBCrk%2FuStizn36imsZflxpJ5E111WCVLE5LuC93k2luJurTxWHL1H%2FOxnfMuSnAYpAAMqxAcpnDLlQTkN%2Baqcr8AxfEViaqnAqYJ0KbQBXRZ1SRdXkBVXQVO60TpeAyXeCya9vdrzuV4418n350hlTowXBoFBVwNw3aKqKaI4SNMPkALHSCp%2B31GcIXConAy4zcFFb5IITEXRh%2BSS9wy5h6ifAS%2BTxzxK88DnXGsnW0cEL%2FzHwsqcSpQUvFQJeygBeKgS8EPBCwMvR5YupqAa4QEozgfGcQjOUUuF1qsoYOlK4Cssj9sfAizCBx3WQb8HyQ3cdZZhO6Fm0rUcX%2Fl04UYHEt6eyorqNiR1udUQthHwJk5mGIXuvM91eFhTL5BZirIkyVXXlr7mYaRHz34GxqgcxlrPwQVwByCSHCzEI0hVvuEVVeE%2FF1gD8YCb%2BcTzbj7yI6vi%2BM00VqE1AROGBj0FSXYlTGnAIz2QanXlDJRzRdB3KzqWy8tBlfmwwJfZkkkJYV6DAiIN8jIUw45NnM1D7H9wConJbQJXkSGhqC0iIz4Smd4Aq7OsorAQbQFUCUc5uA8gQWIZBDEPpCmLxVkCVUlSWoWhaZwSBVlnBOPIWdgk2gM56eyRxIR%2Fpn6XxKawrGmzWVdi5NgT1gp4jP%2FdFTFwtJyY%2BV4xwb%2Fy7MDxcTcKOUDMiu1hqyCCeCDJEyCCPF7ZA4vshwyRH4Lbnn8ISLEdf8hk0wVf%2FE2hCJGiCoAmCJk6MJl5xNuUBFyIBF8cEF72p7Q%2Bx%2B6j9wWLfjzYUvg9cKHP7r6X4xkoJ3gMsUreUioBFvDsA3%2Fk6%2FELhRvSPh6cNnIP3b%2FYzi%2FIq%2B5nMfjH4YIp6yGcW5VX2M5n9YjiVUJ3NLMqr8PsU52szBbWZXG34RfVCnJYHQli4OL55xaaeNW3XiAEVACUXo448sOJriK7zRftgZvjzDYtIWLbjjTqGTdKxMOEuldCrQcK015iOIgjJ0peJq5C0EEBCMvqWK5aW9B88bVzlcvCwmlzIScHDouPG1Ry6Khc83N4gJvDwfOChLiCTp1mTQiyvUpxqKgCFTIPiBYPTWcXUVPHI7p7Aw6%2FBw1fgQmngYVlvt%2F8APPwYGkyhqBREzIHF6wSoxRPvvQoUC7EeuLp33ephd4EbikBe2EzGkYM2wtSoW8edhYEYyeCDOF7s6lOoYGKY%2FqvQwZsrGshfPzyxQ3E%2FekUo67IFJOy5bIYp8NnlviG0PYJNfPb5%2BGxyGebUDpgcbSmAXQf1s8AvlQeRlDSCyLcikkI48InjvlFbpzju%2B52ndstwHHd7eXh78jW3%2B%2FPKedy9hvLXl%2FcaOtKtJMTn%2B2HihYzXKHuzxkV5j%2FdulYZAo%2FJAI3Im9r8GHA4rH3HZx3DZaf9VMpddfDn58N3k97v5tBoevsNeBkDAvXKP98OAYA9ZfPmackr%2BS%2BShEfHQxEMTD%2F0zHhqV00Of5ALO98Q%2FObMLxJ8%2F8YJDY2NV0RSMRU6yf8EdhDy%2FcP%2BCyyICNr41mT6Qen67FxwBAKUDAGT3guxenBvEyTqk8mxcvKoIv2gV5PMw48qehZwGTQDZ9YwTQY3DAVB%2FIdTILz7sn5QQzw9qkFCqBGoQqEGgxlehxr5TKg%2FcIPFcvwI3%2BgAiL7AXi%2B8GuckDe7Z0tHjwJ0Egh0PH%2Fj4EwuX3P5j91Y6iF6OgckMQEiyVQBACQQgE%2BSoEiR1V2i2VB4OUNBTxeWGQfcSxQyP51ZDdkxOhk8PxYQk6qYj8uxZISo5OShQNlbgE8o6W%2FyLU%2Ba%2Bg7o%2BhkzKulJQ05vAPoJSjhEBphzHALn4g%2BMknIquxJBjrqXeQxCxCEqr7W0jnFz6NJcFYz2%2F9hoRPOzcctOdLyoMaSFTWI0dlTYDh%2BYRlZU8VlpWAh230VT4XXktMFlzOGz6Q6KsEPhD4cProq8VOpTwogoRffcUdf%2BJqLDoc5%2Bpnr8ZuX393yXDbV95FF2Sr%2FFvvwAtTf4Af4MLwJHzw5mz6tXaHwwCX4eYsm0S8SLZUuJwnPNKr7VieKeynMJrFm1QKQo7KV67lXpTp0i0iEcPOD4b8yv2qst9E%2FoTvT5SvbL7%2FOy%2FdHhn%2BFAhGmV98dzTgw5YY%2BCQxQRKYs40LsksXRwbBic9jnndECykR5kF0bpMkOTp1bMyTBIDeYh7hA5gnT2VS%2B7wwT6J4BPMQzEMwzzdjHpZgnpNjnlIHGjka5ilxHLT3o5QyYI%2F8SoaYKOnR11ty%2FbB55P2R9ZYqnaPyLLAHCXJGsAfBHj%2BEPUoa5Ow83e%2FhmFzE%2FX76T%2F%2Ft%2B8OO7H7z%2FYjsV%2F70F%2FMLFGfhfkmIMeJ%2Bifv9IfdL4l9ljigWvCEMX5%2Bk4sN9NSxA0XG2gjeHJS15c2VW2FR89jJsxVL%2Fj%2BERfi8pS6e%2F%2FH%2FYEK0q2tgK3TGVqmXPbB%2FMWGHv25cab49XRnQcPnX5bWN%2Fe0D0%2B9mT732uBBNH0T819s%2Bciz0%2B34ppuzjqPWFE4qhlD7IyYnb5QqjEjb0Rs7Xc94QRCaR2foCKXO0lUUzKFsUkRhRb5%2FqRyTnpAV1Ewqh9KYSJq8w803GnxhYxpYOXZGDkO2KXfA8U%2BkUwjQSby8I0RFffhGnV84NpJNgcgWkEphGY9uVgczt3vnXe5YFqJNrc5xBMAVzZhyXbd0KfBIeQsHK55SKuksEhfHLS9qxf8YNKFFaO4BCCQwgOOVMcsnVG5QEfJIjcf2V3s2DN6uL8dvm%2BsDuab7LglUvv5wZZwzv1Gt7hCIa%2FEDsna3bJgboEKJ%2F3Gh4JOEiwM8HOBDsfdQ2vdMGYEQmr%2BBUIc%2F%2FW2zEJ%2Bjoy%2BjocAvL3oa%2F8DmpV2H8hRtHrukq%2BckniNRL0RdAXQV9fP%2BhWPsj1u2JQbt104tiZ0S3zz%2FQJPf9lPdnw9b%2Fzwe117D6VycIoWN3MIgq1GP5EebWQT9BWHfC2o40hX5lilz1Tvfnb62QXBRGui3HNhwmzwjDP2JDQb23uvp8WNot%2FkmjU9lTBtzE%2FHfA6NA%2BQNO01xij1sL1akksnOfAdxFABsY2SoM5L0J%2F6GuAX2%2Fhz02FfgjqnPq0X2oa2lZt7Wms6yzbSkR7wSA74pTbVlvKotpIb4kafarZ0M%2FTVa37TnQ095Yl3%2F%2FRuHf3mftW1q0uohdozbdOeisFLUF13%2B2O%2BjaJykl2fvzRpu%2FfUWaozGdp5mWizzlxlOVEatRZyT7L06WSi07dLA8rJjdpKarag39pabtbsP%2FZgZFy3KlKjVpV6tC%2B19Ik6fQwGz%2FdLbeRYd0%2F3y8H0weo9rT39uUNrU%2FAGSLLk0XjR6XHrdqPefxxr1v3zcKWiW1q6qnv6k%2Bb3njiwDtGzR2hPYydLFdqTbagzqll3s8e5en1nyf279T%2B9mtXugeGp39odbtD3LKm5Hr88vWxS1OG8jX4z8V763FRCw2E3gDyc3%2BA3ehOkLEiVDf%2FVofztUmEfBKkhM%2FJmOH4ZaZVtH1EZMU4XtelFn634UyrqY6oAZ7p2faGy%2FKSbe272onS2z9pCQ3erdvQZSDf5vmuWhu4DlfUn7af1HGbjX5WdLKCPQEWPi5fmgfLP%2Bvzl5t7p2rVAu7E%2BMNbCsaX5twJp%2BUB7clF7I%2FV6smo%2F14f6tSVIN4%2BB2rBGA3Y9127CvPkH%2BEcX8e1lOvHUpmNJm4dN9%2Fp%2B2tnkytzQ6XS1jTq08bSe5OQspPPh%2BopWGpF2pWi0M2Xh35%2Bb28kA3VlQZqghWZRmHRprHda2TnOwkPst0MoxaCNozMiC79Ec%2FelJdKfBbUCDnZenyUy5uYMy1qo9avGSXU1rA%2B6lIe6oau40APLzmlLVIsqh%2FNUG2x8sbdDLGGxKJ6RoJHnd5t2i23wZyf3xQt5YntxYbUCfV90evYZPJPe26ejzUWbhk203W3R7NODazTu2PZKCJJ2juLnG1mkiXXe8wXNnAz1jfYKxW2sYNyf3uE3Io34LxnzHt0caAgo5eUTb3f4DUIYt2TjAPOoCNZ1AWqZHOGAnAfA71%2F6dDWkO6vBAKScHkjVA43T7uL0NWB96j9qR8nwL%2FHrIzGKngVuw8KxACxLUqo%2BMPtjQjbXoNMdAoQTP5IUMPbc3qTm57sy1acd76WXmIKoPUtFtAs9HIbU8UMQCN1Yd4IYGo5cD%2BN7IjhbmfZFraxVyC2jpbLBUhdzCnN10GxxwDEsfps3iYG4YKMtjziZ0Z2nFFiY7brmB6%2BOZ0WDcg01YH%2FeF%2FUnzAc8i5iS37auP%2Bxpgu87scXaWnSPZzunabF%2BfQj3bowjrYb%2BvMaAf63bzIWiP7ta6TUP60Wn3Qaqnst8eQX7%2FDnRu4IOnCWSbRu3RmMV5nc2DD7oII3j0QO8YuUeD5D6s230Z5G3sA%2Be5bpgHIwHt6IyuRviZ3JfCtuAZSLyFcF5nA%2B33a4tu%2F86HttbybOB3bI7vXFs%2ByB6jjzSo9ziK2sZtyX4n4DadxgrolqCN1irSHvys47VB5uWNjOtu5IAGGQWJa4Z0eZAHkriCcd7Rg4CG%2Bq1NuylB3y1MM9OxV0CXHI5Rbsoepkvu3wJPNKj%2FiLWWUZrh9xG0gXC7wAsPpA76ADpHLcyPlRys1jIey3Tlp%2FtM6Ij4g%2FPkTUQvljvIC8cE%2FWPLsgF6G2E7wPsV5uUm5oUT8sXGPBzTgw2mVfOjepg24HGos2FdvtPA89AK1JA%2FIX0stkghX%2BL5Ss8hyOii05cxP8Bi4X6BtyATIf8aYD%2FAqoVa9mRB%2F7fKvn193arUEqtC4xlMbADoEVA2iG1AC7hSCwqtdlq%2Bq21Wy2rHSmXX%2FAsrLrJ9StBufQkWlMb63mk%2BwIyNAStJMFtjK0l3m9hSapa8aUG6ZXVh5mFOwnLAUSu0DX1plx5hbj5YmNPdRo3p4lnq1UBvLU5qyqDrYwawIczmgIc0cPshlW5hW0JDPpTXWAlmrZOiJabtbdtiJ7YFW2Jra1vkEW5PSmxLgKUNW%2FDItmAapLxXLPQxUuJjQP7SPkYLIr8a%2BZiUX8a9YU6s8z6mwOoGidWVN9iLDhKri3D9pG2w7CDbg6RtLvRFvQ%2B0PZLSFj2hLbbomBN3bGLRwxnt57gOkqMCTi7mzU6qwN5gOgHJ40%2BQkiQNn53%2BQ5gPfhhmuIY9XDjDeMbj55%2FrE%2Fv2vmV1sLT05VQfMPvNVqZPkKwPSBOWSoxCYk8Vtf%2BKNIENBN%2BRkSaMBNmXDZddQw9XPeqOqxtuUfwf%2FLdrUX5UbXv8JVXEDH926%2Bj1%2BM%2FRJvuDK%2Bkslw25U0HvO8dQLclK%2BoF1lTIso59i7TLeRvKOtLpne03DhEHp9czknXzVVTA1VFF4k2JoQac40dSoqq6wVEVXkKojHmmsclarrr9pV6TsewYHJyq%2FWlq4SPkDK%2BcHbNl%2FeNncdRw%2FHcYNC5OMVRQy%2Fwc%3D%3C%2Fdiagram%3E%3C%2Fmxfile%3E)\)_
​
Although similar to lambda authorizers used by API Gateways, the interceptors do not actually authorize the request. Whereas lambda authorizers return a policy document outlining whether a request is authorized or not for an API Gateway, interceptors for MCP Gateways can **only transform a payload.**
​
Since the tools vended by the gateway would be used for Digital Central experiences, DC’s access control mechanism should be extended to support tool authorization. With JSON Web Tokens (JWT) enabled as a part of DC’s server-side auth [Quip doc BPe4Ay4coRg1: DC Access Control Server Side Authorization LLD] solution, we can leverage the same with gateway interceptors. When a connection is opened with the Gateway, we will persist the JWTs as headers. The interceptors would look for the JWTs, verify them, and check if the request is authorized based on the scope. This would also keep the interceptors lightweight.
​
There are two main use cases for access control:
* **Authorizing `tools/call`:** When a tool is invoked with the intention of retrieving business-specific information, we can use the request interceptor to enforce authorization. If the request payload contains a tool input schema with the `businessId` filed (for example), but the JWT scope doesn’t contain the business specified, then we will mark the transformed response as unauthorized. [💬](#comment-7)This can be done by either adding a custom header to the transformed response, or a `\_meta` field to the transformed response payload.   
This new field can be used by either the target or the response interceptor to return a soft-landing error message that will be relayed to the foundation model (FM). Since we want targets to be federated, we do not want to rely on the target enforcing the authorization. So, we can have this logic reside in the response interceptor.  
There is a catch, though: even unauthorized requests would result in the target being invoked. This is fine for tools that retrieve information, but not ones that take action. This brings us to the second use case.
* **Filtering Tools during `tools/list`:** When a client requests a list of tools, we can filter the tools available based on a user’s permissions. For example, if the pricing audit tools built by DCI can only be used by users with access to the Orbit or Pricing Config Management Consoles, then only those users should be able to invoke those tools via Parker. To do this, we can leverage the response interceptor.   
[💬](#comment-8)As a pre-requisite, we can have targets follow the naming pattern `{DCApplicationName}\_\_{toolName}`. When `tools/list` is invoked, the response interceptor will have the list of tool specs. It can filter the list by checking if the `{DCApplicationName}` prefix is present in the JWT scope or not. If not, the tool is filtered out.
#### Call Pattern
To integrate the MCP Gateway with Parker, we need to ensure that the information required from the frontend - JWTs - are persisted through to the Gateway via the web-socket. The JWT tokens would be stored as same-origin cookies in the browser, so they will be included in the `Cookie` header in the request when a new web-socket connection is created, i.e. the `$connect` request.
​
> **Problem 1: **
> Headers can only be passed as a part of the
> `$connect`
> request, and not subsequent messages.We would need to store the JWTs in the backend, to be used by sequent messages if tool invocation is required.
The JWTs can be stored in the `ConversationDatabase` DynamoDB table, as a part of the `METADATA` records for conversations, during the `$connect` request. If tool use is required for messages, the JWTs would be fetched and passed to the Gateway where it would be verified and used. When a connection is closed, we can delete the JWTs from the `METADATA` records.
​
> **Problem 2:**
> JWTs can expire after a short period of time, but a conversation with
> _Parker_
> can go on for a while with the user renewing the connection multiple times.If a new connection is created for an existing conversation, we will overwrite the JWTs. Since the access control hooks in DC have a 5 minute TTL, the JWTs would be periodically refreshed. Whenever the user renews the connection with the web-socket for a conversation, the `$connect` request would have the latest tokens. And as mentioned above, the tokens will be verified by the interceptors at the Gateway, so we would be able to handle use cases where a token is valid when a connection is started, but expires a few seconds later.
​
In addition to storing the JWTs, we will use a server-less HTTP client to connect to the MCP Gateway and maintain one connection per container.
​
With these changes, the call pattern for a standard conversation with _Parker_ will look as follows.
[image: MCPCallPattern.png]_**Fig 3:** Call pattern for Parker with Gateway integration \([source]([internal link removed: design-inspector](Macintosh%3B%20Intel%20Mac%20OS%20X%2010_15_7)%20AppleWebKit%2F537.36%20(KHTML%2C%20like%20Gecko)%20Chrome%2F136.0.0.0%20Safari%2F537.36%22%20etag%3D%22RRVX2MqBjmkAkTJZu9Y8%22%3E%3Cdiagram%20id%3D%22Rln0IOCqnHKm26-6Bkywh%22%20name%3D%22Page-1%22%3E7X1pd7JKs%2FavyTrn%2FWAWo8NHFZOQLRijJjFfzmIScSJbcIBf%2F1Y3YJhiErdJIOn7ebKVsumurq6u66Ibigu2vdxfr5WXqWTrxuKCofT9BStcMAxbq3PwgSReIGEYvhFIzLWlBzL6VTCwfCMUUqF0Y%2BmGkyjo2vbCtV6SQs1erQzNTciU9dreJYtN7EWy1RfFNDKCgaYsstJHS3engbTOU6%2FyG8Myp1HLNBX%2BslSiwqHAmSq6vYuJ2M4F217btht8W%2B7bxgJZL7JLeN7K2LvoF1F%2FUBabUK3Aivi8e8OxN2vNEAxHW1svrr2Gk9ahMCi9Wa8u2Oa%2BApa0zFXFWjkvYCsoyDa3NPzHNFaWXqHo24d6a%2Fw0pO7umWrn%2BoltPlw%2F8%2FdyrRJ1wVhbysLyFdeyV5WtsXbgM2hiGxZRQnuvc7QKFR4YS2XlWpqguErbXrmKtTLWH6k9ONtdWyuza7nGWlkEA%2B8aKzdhspe1%2FWKs3dDnpq6LnKV5wVzB%2F6G4vbBN79IxtM3acr1LZan49upSN7bw88TerHSsARzolmKulWVlazmbg2YgV2AA%2BAZfrWisPqlwGqNVVK7egEOqNqnWFVVr1LAmV4HO4r2YGZNPaZUZOOZKs5cv9gp67sBBnVPqlMpPKnyVYyqcQtcqDb7OVwx1oqtVfsKphnZe0zie4xrLyhLNeBgPkFAczzb4Rq3CMXW2wk2qfKVONaiKYlRrk4bOGg2uETcKfMn3hOjXHMeOfgrnSv68OUzZddIvvm220CWZLTSZLX9uttjqDMEkQy0UFbAa9%2BuCqS7AJVoqfDHRl0gwgVaw0yxQbVC0%2Bu%2FGDgqwDfwvLgrOvVPWc%2BygIzGqBlsD1ZSsHcSZFnVrm1MsIcVTC5xYsxZD7yX0j4UCPX4JfozigD1reXe9ltWoS3r75t9Bm71nZsHkTAYOx%2FUiuD%2BANIWUUZypoYcHU3eJzAUBoOW4a3tutEOrrMCvQIjteWc7lhvMQw2cDQ1PC6YmDJqy6KYKqLbr2stYgeYCvBZ%2BQB1hW0p4dKgHVMO9Xe5NxLUuFX%2BzNi7DjsNYWYtF%2BzBQbE1A%2FzsYDLVh7N%2BMj6ForU9GL1C7biRDqeI4houM%2FRAPM2zMkteGvTTctQeFw1bAncMgF86eCh2Rpt0rkWqEommMQ1VTwdE81P06Hb4jjB%2FxnxIE9%2FvFihJ77X9XN%2F8smWql2pp7u%2Bn3BHyK1zSepbWKznB0hWtoLDiDDlFfZ2u1msZzTHVCAv47Af%2FLjcJNeLrRoCeVCatVwSgcGEWlKJgRLF%2BlFLXBTLi3jHLQYbfbXe7YS3uNukhjQLiiUCdgvkM0qTgeOPW%2BsoIGWRdF63P2MGFxHBQrEJo3mguBEemhcoahaPUKxRl8hTNgwOvVBnJDvjpRG1xNralf2sGj8zOBk59RgqFQYL2iIBBdYQ20KUQRaD5A9I%2B2fzS6FY0Snov9IPUDAvQuGTqF%2B2SIlGCZlqss2mB1PAThz%2Bvo92tj1RSbjmM5roIJ0pvE6A0OdTpfWqq68hG%2BxBzlSy%2B2haIJfOdb8H9wzHbwx8OvbSS5ZPgcYZ6slhXS2WLwQee1kBbmyWpZIZ0tho4irZPCPFmNz2qcPpvOOZtOnc0jsmZvXIALoJbRYhZinoiQWeBBMXZ3Vat3KC72m2Ct4YSAJKzsNaJXaUYoUHybrmXoK%2Fwywf%2FShPdcvDVGnJEHh0t8NBMdh86EmlQwVMHBxNojPbKcd%2Bcw1GUEGaKGFGrBYfAtVSz08R%2BkwDzzAQpcLR0FZkpCgY9qXzSI%2B3K%2BZ1QZmmZpuqIrLIPoUL2iqAxdoSidrlYplakaZ14%2BLQAJLjVFTLKHNFf4Ac5YomvKL2KMmcXm%2FBjDhpDzumFz1jW2lqGvbW0Op%2F3zHkH8T4ts8WUxjMPWEm%2BXncwN0viO62tGUiqSwHdwCIDuZnAIoWQLbtzaA5Ng2nc3MvPstTj1cb%2FRfMpSbu4pTbC3XVZndY9nJY%2FfakttK82aO6nd8PWlZok3U1e95v3eauooj%2Fz6bnBr6zf3u55V38JZbHel%2Bd1lw3v26vvecM532aCcaLVY5fGeUgTK6gmtndEWTeX64eWZmVJ3A5GTbloclGGUxwe2v2xwINuJQtPsBX%2FQ7vNCW8kvKsM1xFlnIw0goLVuLZkbDx1TbDfNu5v7F%2F16v7ibL2ZQyu0%2F3c6U6wX1%2FChT%2BtPtouuPqS515Y2Z6aT%2FSMO8bWy6o9vF883tdsy4E3nWr3fZsA5rPDOuOzVUryjsV%2BL1Yg49vR0z6BxcB5R7mOk3D97zoM7I7UZLW8r2E3Xljp9etqpFt58f7z2VkddP0C70zNehHYUZNcQlv1WXI%2BiRTGnLxvp5QB8sA70yn5cLR4XvKuj3HB23aU9%2FBL0Gtwt9%2BbBRmfu5OOOWIjud9rwm7j%2B2wbVmKo%2F9hviWDUa3N4Ed6CnqA%2BjhDq8fptqSh%2B8wutfPL%2Br1riFa0k4adbhep28lbBH7u7u5XYzZftDeAn2%2Fn6pL3UE6G6gvMMLGMPjUmcVcvzZh5Mwd2MJ%2BflyslJt%2BeFxPjWRg9d322X%2B%2FhyPmwdOXi1k0CurjVRX3fPkwB%2BvOFBrJQYOb26m6kpcqe%2BuCFcHyVxuN2U%2F165EtDcWNJICPw1%2B33dxLFrcLj19A26XyuHfAH2f38%2Bdr9Jdn%2BdBTduOne1u8RvpRtGTtPNnieJgHXG%2FY4cSOREttDr5rjjQbb9D86Anzfa%2FdBDkuu5cEMSgrjHZdQaS6MygzNHlpaJp9H8v87szk5Vkgk4fNDdTBgtyLl5WHIrQhxtpoCfJQ2kjDpp8t24eyEqqHifSRkT7tpO5yVkfQpbOTvFQ%2FhZEHbTDxNoY5skerJUNsAZ06oBOqa76T%2Fah8B8qajDzY0Xg8hlKox86TPI6GNinZ4zhZ0F7lFgcykIOOMshC%2BR71A853AltpVGgPqTfAdVDSbBSV5buCxHVnI18WDnrAGIxo0MOHejjJf60X9KBkYeRIPrLrmI3qhTp5eTgHOYwxjGEkB3%2Fw0TnSwaY7ZBPUHvtqJ3MjwzgEYw%2F9P9hD24D%2BVDD%2BHV86lBexL0kzjYm1g2xBy%2F6hHa4rdHg4j349r0MFfhBvG8vA7n1fOrQ7B31MGuTofLDVoewOzt0juyCflofjV3sPdl6vDWPwatd9b8CBHZCt0BiMXnWF8YexyqufyeqCZV5yfMR9OD5QX3x8JE8aoGPJgXIbiO506NtgG1wW6g19CtUpdNikv2LZLiXbvSGDc%2FtM0mfmNPiXh2wjzfox%2F8Jl96%2Fnzx3QBcYq0EUagE1gPsoDjpGHWkIGPhyfzyAb58rAT6nesPl67mGOoTgH5fBfB%2BkOftHfyL64S8okP2V3dMyBjSkJza1o%2FgdzC3xq5MiClBpXE8Z6BHWP6bgMxhr5Khcf%2F7z5j2ID%2BDvUoaViGJLNURzzwvGkwLcgJklYHoupVK%2B98%2BG3eAxDsSGIv6mysoXLxmJbH3xNYpPxF8uYRPwVxmH8lehETBWC%2Fid0F%2BZh%2FE2VxX0aJ%2BIv4IGP4sir7rus7Mo2h8M%2B%2BF8%2FrSeS8Tg2h3qGNvMD%2BWtZGGMH6RXXM9SFzZYdO2EfItv7YDcqqacUyLCdw5gQ2QzF5vh4oFgr9Omk7hIfYkqqLO5TyvZN0CfhH1KOTBE7FIztLm6jPdITZPH69qAPH%2BpJJ8oK%2FT3452udME%2FAxl6oZ7os2Dg2llAW5oYTtxHMSQHJ4v4mDZp4bkmBPFYW5IMdn9U98ONUWdSn%2BLgHfYrbA8%2FxrCyYbwhLmun5BuON%2Bi%2FuUv4Ncdvkg3gssnE5lPcCnIrHSWmXL%2BtwSRlqKykDW%2BMYD7ZGcTvuE15QdnTANRnh4TDtE0jWQfGJfZ2LEop7WC5DTD%2FEAWw%2Fkw7jEBpPOm0r0IdG%2FgD46sfGGOJaE8WHRFmo25FSYw9zDp1LpctCrENxH2wpHcYTfDHjtyBL6Yg4C4rbnT3CFkl4nR%2BpfkuBbJywD2ByviyjN5bRMF8i%2FTzwPxb4E5JDH7S43Mf45HE7OY1FPsJx%2BASOG%2FZ9j%2FG6DWVhrLrI58BHIc5waFxFzF00Cvini8ogDIM%2BIhzbycDXMbdAbQHngJgbtDXsBJwJcykNfFKiX8cPHZsclvsd6jBW2NZjKsRxsKuWnrfA7QDzkhwO8aAd4sYSms%2Bv%2FAPkHR5zMWQLIfJZsCFcvwIfiXwOzYt9cg40MadMxOQ25p8%2BzLmoHujDHPxfAq6B4mwYoxEeC8AV%2FD6Me5yTAr61E5yQzeIG9BfNX38UctYm%2FA79ae8ASzmIZyGPOdi1zyGOGuMJME59HuI%2F8DHghLOIs0tojDCXRzFdjrg8Lm96kfx1XiNONUrhAoo%2FnV1Yd7LsTNyjOIzlB%2FxGcmkflYd%2BHTh35JsQ78DGfe5g49kcxQQ0tyGmmXvpgHtNXBbmeDRmwHkBjxPcAvHgNN9AeJ0rA19GPOrgKz7o6CE7Iz7Vi3RFY4sxD3jxQZd%2BGt8ELENzZtakD7iM40gf860YzwEfSOstUeAzniSM02UBjxDnQL%2BNYvE2wzW8tI4QY3BslRG3RP4atT1I9xvZBvtlgj%2BEMupwbRdck6H4n%2BQ%2FmD9IbBZTcmVeCmfQdQTMEzGFFaDzDNcL%2FmdSsX7CPBOxbjK6zozmudCngvbE3Ssv6Wd5q4DGLTFG1GGMhKTdkR%2Bkxog%2BjFGyLFpjoJJjhK6z07wVy6A%2FGh%2FN1dBfmIDrp3mrlNJdC2N2uuwYbGWGMajDRdwdySH%2B8oG8z79ec%2FbR2gXUD9cAfrx%2BwOIZYJcg7ZEfvdYj4fjcReOXaFcKriPTeJUnm41S43vgJ6n4gmIZ2BCu2cDHWOl1LWOHfTu4pk2vcaR4yojCfmBlyqLr1sBHDpwf8GrWT3GtMV6zOfAKvA4TjHuSl%2BFxR3iZvD5Iy65sK1y5vEZrWN1hx%2Brmram1G6vkimds7c3fbTX2eXVnJnegf2wrmPnI3ZDl2wpmi7MV%2FBUbqOF9M86ZdtssRzAm0Cm9lRi%2BL9%2F6ZZQGy1C1SWVC81qF4%2BlJRakZk4oxYScqxel6o%2F7mrX4%2FtfV7ws4%2B%2B0t39ku9iZ3cqySb1t%2Bxaf3BXWr%2Ba3epr2ImosJHQ8leNdmrJnvVZK%2Ba7FWTvWqyV032qsleNdmrJnvVZK%2Ba7FWTvWqyV032qsleNdmrJnvVZK%2Ba7FWTvWqyV%2F1De9Xcr9yq5slWNdmq%2Fv6t6hJtP%2F7tjeq87crC5OXhi3lrw7k2rPMT8eRmroHoDzFWq2hTZbWKxuj4Pnc1BnfZFDbGSm%2BiRMEXh1R%2BhzQo9LG8fzCyGv53gGpDz%2BQSzgC1q6xN4yMpmE5A9CAdsai%2FE3iywB%2FDdT4H1yPZ2liAo2yNlD5ZsA9buEPJgWK8osbzCWJRq6UAN%2FCV8LRXL8vWVK0nKQpLp2oKzJypCbvdoeM%2FTEiqxSEkJ0SkajEjEsHij2Fxlaf5WpWhKjVOBaJTowxQpaFX1IY64atqVVO5r8VikvTxg%2FluvjaP6bn6nuNhdE01ABMr2gRMzykUDUye1yt12tBZhasxPMt8BZe4%2BEiOv3NRi1qpqAXza6kF10gSgkPy4U9TC65BX7JcjUPRsUbT9RqbqJhmSsg0aiVhGgSfCT4XGp9P4Mm1YvLkb2QaDGEaZ2Aa9VIxDfbXMg26RicIQS1NCD7MNKCmX8c06oRpEKZBmMaPMI36n2caZ34A9I8yjddXC5aBafC%2Fl2mcjWikeAbTKD%2FRaBCiQYgGIRo%2FQjQaf55onPl2jD9KNOjXGFosptGn9xTTsntNinlavvzfk%2FOv9bCqcPXfSjVoLskITqYaUNElzTMALWyNqddpppaot1FCohHdWUKYBmEahGl8M9OIJt9vohr%2F3AzYTu2Ofr7q9x9vH1tj%2FkkePtb6leOo80e5xn97zeHScByclOcDZOT4i6FjbOPdhEKZV%2BDlZxgKWMtjiPBMHo%2BhqDp1RWXf5Xd4Y9%2Fb76tOvzrPsp3apQVzzrmMrALVLqyXm4sfftykkXrehI6OY%2BQHTJFlP8V%2B3iRavik8cTiufhlC75%2BHVvKy6N%2F9bEqJuP0vZQdxDPsr7ODnGEHqvbkck8MIuPIxgl%2BeLZkgxrciBmFCv%2FhZ3FMYe0HzX%2F8AIzglXXEm9%2FHjVEGVWA7aHZgauKXNSpti6FfcDZJPMHq0lJWnoMeGD3WsD5UYKiq%2FUYOugQXRaRZ%2Bxvjpgr06lvv4Ip0mOZfFADi7H6Iw3FEKg6tJ7KpAZIFBV3EBxBle0Do9xiW%2BdcELiMpsXCA4vhGeEDGbhTFx3%2BY1L4oGnj1EB0KF%2B1GawSafR83Lc5G78MAWm2ZwxaEZp4SxM%2Bd3KM3CA2FMhDEVjTGdgIHvI95nRpi8BKIct3LwR8lF7FYObQFYbWnv3MARkrTP3MDx%2B27LqNSoepKgnJwwI%2F18bKamUtyKUaAUXqcQm4Im8SF3YxDYJ3D5vXD54ZRUBC4%2FDpcsmwQ55j8kgUjBZaNxyZcQMMuSYqpE8YagJUHLj9G9gmZI%2B1bAPOPrBEFRFFvCbqfX2VFXVMUxvvIVgync172VAi6lfgjwjyeKSi6ttyBqtoM%2FHn5tI8klw%2BcI82S1rJDOFoMPOq%2BFtDBPVssK6WwxdBRpnRTmyWp8VuP02XTO2XTqbLwvYW9cmOdAkICPHd7WiLiOBXM2Rps4ocZcsbHfBGsNJwTwtbLXiLSkb66Af1yrkUfCDrddJO60OPX1k%2Bm7RGL0Dzn2INx2YaLj0JmovFdXpu%2F2UHYOQ11GIV7UkEJouyf4lip2cPMf3Klhq0k%2B9ktSktNlScx1XP2iIdyXM5gJQ9VVTVErtYYOFELTOSAONbbSmKBnnGq1CaefeS%2B%2BALeIFn1z56gDx8nDK1UgGxG%2Fb2WlXHmyohD6B1ZjTk%2FJybK%2FL1EWTTJlkaUZsjTzQ0szJFXWubl7yR4rPRvd%2BHCyLLKR85kcm6mNHO5cGzmZmkrBFUiyK8IVCFf4Ia5Q0GxXpYRL5sMZnwhcfjx7E5%2FEOPbkRJFptMzUVAa0jHQmaEnQkqDlN6NlNPkIWp4DLY%2BnJCJoedLFZQbk0nvEH8%2Br%2FE5FpUDLsmQpImhJ0PLXoWVBc2yVEy0ZgpZfsBSbysRztlvqMzWVAi0jfyVoSdCSoOU3oyVD0PJ8aHk8oR1By7NcW3L10%2B95ytRUxifQomEjgEkAkwDmdwMmSQh31oRw4v9gmJwaixcUmO0NqnFqaPOLbHKczXKpYOTJPqqWypeDM%2BMEp0tP8B84b264LwtFMy6%2FLzscQ7LDpbPD0cnscFyEyO8loS12djimQNnhSKAnudy%2FgMAU%2B1GkEjHNo%2F04CQ0%2FhX2fGaEzPZ51PGb%2BaSJ1tpUHkiruO1Ye%2BFNXHqr1d2oqxbpDWVLFlQgNyLrDX6Sjp8BlQRMdlhMuSaq4b4BL%2FuQ33vLpilLKlAItSZ44gpYELX8ILUmeuDOi5fE8awQtT0HLDMZVU1WcfBMYX8pbpsuStYugJUHLX4eWBc05V060%2FHCyLIKWp19bVk%2B%2BZ5p%2Bp6JSoCVJdEXQkqDlD6FlQRNdlRMtSa6nr3%2FAqHq2VE%2BZmkqBliTVE0FLgpY%2FhJYk1dN%2FfSfG0nAcgJuPwCl7PBdUDDnffYVC5mUJb9xcjBH4McQ1Jg%2BTKapOXVHZtz4c3u3gTBUdYzyVftFD%2BiULlu3ULi1wO%2BcysspP3s3MpNAx713XeXczF%2FsNCtG91kXAS3Ljbulv3CVI%2BovfFHkCI4jCC2EE53mCaohv9T7c%2Fn24QRy%2FX9xemTb20DaGJRf9gO8NTz9A5SrOHJ3wFBQdo%2BC%2B0uG%2FzxfhLeUwXibMYucbH6BijyfrIg9QMdXqBylHsR%2BgYguUMYvgFXmA6jfysD9BOU4Bw09B32cG6Eufn4pC5p%2BmUefahgjemkG2Ic67DZHZPTg5c0v6%2BalMTWXYh2Ajhy0AyfktYED2If4iGz0FLhkCl%2BeDS5Lo7BvgsnbyOyfSic6gpjImOmNJojMCmAQwfwgwSaKzsy7T9zdGmLsMfqMkw1XANMo3rqWTZGSptfRq6o2IdM72%2FeE9yHHAT%2BNywdbSC5SM7JS4U9C8QGQFvPQr4IQafJYavAVaP7AKXiKOXVaKcmW4eLMEFEYBPex%2BTrbVG8sBnb1vJC%2FH85v9QfLCpclLtZYlL2z5bgQoUI4xAhfkRoDfSIN%2BC8we7ccbWHZArh9gMMcjXtGud8pKYu4BzCxjawRjHxCMb6Mpx%2FPK%2FUGawtaT9yse1k7iNIUu3xpLgZK7EZpCaAqhKSWlKXloVRxqQrLonZWadIF8QiU2uAc1tO2F843M5HgOP8JM0GOqGWbSKB8xKVAePUJMCDEhxKSkxCQHq4rDS0i%2BwrPykrs1BBD3sM13IKLhcXITEDlDUGhimd9IYI6nVSQEhmG5LIHJfRS04AymQLkNCYMhDIYwmJIymP%2BCasWhOiTZ5HlfN4ySWS0NMIOL1txAS4g7jpH2g5FjfCO1OZ4Dk1Abhq3nUJsS7hoVKBEloTaE2hBqU1Jq8xkUKw6VIZlAv4fKfBdv4Y4nG%2F2DvKXKJ3kLx2Z5C533CHGxeUu0iER4C%2BEthLcQ3nJ%2B3lIYkhKFOkJSzkNSRi96MNbFe6aII8lF33mmiOOqWfpSvuSiHEkuSugLoS%2BEvvxX%2BvIWmBXvoaIo5BEac661lq09R0sryhJh9kp1XmLFrEMS9eBGqSsA%2BUWMtFixehMVTDAI4nzs1MBYQB8Axg%2FLd8Fa3o0B4L5G%2BWn%2F9%2FZx%2BP%2B%2BkR8xhB8d35bic24ZZvOeuS748g5D%2BBHhR4QfEX70n5d3EErGQfAkgCsOi2IIizrrm2qCYQftNotvfCqbO56tlhAZhs%2B5dbhePh5ToHSxhMcQHkN4TEl5TAqnisNHSEreL37uaXsZX85L3k317bSFJOx9j7bk3RZcwvWXAiXsJbyF8BbCW0rKW07Ds%2BLQm4Jm%2Fi4rvbmyVko40N99ZzBJ1%2FsOdanm5cGjykddSLpeQl0IdSHU5T%2Bn681gVXFoCUnQ%2B8W05MfeicSRfL3pJ5iqqRftVnN4Sq18PIXk6yU8hfAUwlPOz1OK8G6k40GPEJff%2FywTSe%2F7zrNM1WgBpuTPMpH8voTIECJDiMwfepbpb2X7PeB3hPh9ek8xLbvXpJin5cv%2FPTn%2FWg%2BrChcmBtwqi42RJDsZrnEK%2B5Had3DKNfjITvHeJC1v8xvd2uYUS0iZJElxpgqmPdZSMY0YxegiH7oDLuIGIKTarmsv3%2BQgCo6bcDix9ohItHB9zUhKRRL4jvk62wwOIfhvwZdbe%2BBITPvuRmaevRanPu43mk9Zys09pQn2tsvqrO7xrOTxW22pbaVZcye1G76%2B1CzxZuqq17zfW00d5ZFf3w1ubf3mftez6ls4i%2B2uNL%2B7bHjPXn3fG875LhuUE63Wy7NAWYNHeauuJKjneaGt5BeV4RrirLORBqKpLxcLnbrdGlBOajd3otCBdpt7SWhad9Z4Zlx3amK7WRcHlCt29IW6fPDGT%2FdbbWab%2Fcf77Xg5MgePe0d%2FkiltCTGWFU1pNt%2FIA27fbbeGD3PNvH%2Ba7lT2lhKvWo7%2BqLmDRw5mavDbA9SnMYutCvVJFpwza5r91cOLet03pWF%2F%2F8%2BgaXYH6Fro1pK58dAxRWE%2Ff3589mPaIZmv3yyc5yG3FNnptOeBDMnbvK8LwIm8WFn814Lyt1uFGVXFtkRL%2FnT%2BPNNqhzaCMo3wOK9OJ%2FjshJ9iXhtLBSzTs1obleEXvdTvk0FwnGyzudHY%2Fq4bfHriTbrtpqmx957KuIvu4%2F4FRuNflVlsoA1PZR82z8KR8k%2F6y%2FPNvd2zmp52Y36ir7l9i9tvB97yifqkvPpm6vVi131qTfVrsyrePHhq25yNmf2LdoNlL5%2BwH5Vnt%2BflwlEF2xT9kd%2B7vl%2FKfqrMDRU%2FrndZmTIe94uUn2E9R9dXlNIOZldMRytRFv7ubm4XY7ZvQpmpxkoNcSVTaNah2SYL44007MCsnMNshBkzM%2BF7MEZ3A5GS25wPM9h%2BflyslJs%2BlDF33VmHF616fDagVtqNV62E1xkA8vRMqWuB5lD%2BykfxB3kbtDKHmCJjjWai0xP6m57wPJOG843km47U3vkwn3e9AbWHT1YaHI6DzweJgU%2BmK3So7mzMdYU%2B052JXnSc0ljYo%2Bi0EK9lZ%2Fwk%2B9Aymk%2FQd3MP%2FeakAedjGw070Oc%2B351pLGjISTPK6g1HoBmKZHMP2agH2sieuI33cMwsPLB3qv6%2BBcccnMODppzkieaYncfrR%2FX5EH2ojLYz5ekW7DVKjKLcRjWYaFSgBhHOas2MIcRQ39zIwhw0FOE3aSNBy10%2FNibX8ou2lJ3nQWIMgvPBK3oC2HyGteVBIwassZPBGhr0XvLgezvZWxj3TaquHbYW6CL7yKuwtZBl%2FV6bA4sh70O6mRyMDQ1leWTZSO%2BkrijCJPsttdH5aGQ06PfYx%2BejthCeCCM0isiS3KGtIWprjOI6nbHsKjlGkpWaa6vsfMLzLKMRmofDoUbD%2FNh3hZHXnfX3ukXB8YPdHYJXLyW3OwP5sA9zbuwC0niSRbHd2ZxBMtkfuTAXoQcPDsw7WhpQ4LmjfXcogb%2FNXbA818My6AnMDnl2NUO%2FSUMR1wW%2FgcebLJLJPtQ%2FbG56w74Lde2l1diVLY6Xr00XfI%2FWZxqc9zAL6kZ1Sa7scb7c3oHeItTR2QWzB%2F0mO13wecmX0Lm%2B5FHgo%2BBxAtbLARl44g762afGHgXnd%2FyuIELbHaQzLVs70EvCfZQEyUF6ScNbsIkG5z%2BgWUsrAv4%2BgzpYVC%2FYwgGvgzZAz1kH2WMnebu9hPqy3LnxNiM9AvsgmeQH%2BiK%2FAxnuE7SPIosP%2BrZxPWD7HbKlH9rCxnaxkA3n1NhHumpucB7SDWyM5yw%2Bl5fbaBw6nortg%2FVjUETCdgnHKz6G4KMbeSghe0DEQu2CbcEnsP3aED8gquFZ9mhC%2B7dKNr6%2BHVWaUVSh0AhGMQDmEWg2DmNAB6zS9HKjdty%2F611GS86Oncrs%2BWemsUm2KUK9rS1EUArNd1kYwYjNgSuJMFpzMzruCShSaqbkd%2BC4Y%2FZg5GFMcDmwqIljw1B8PZ4ha45MZOleu0n30CgNmjBvTU4UJJjrcxq4IYzmmIdjsPYodtxBsYQCOZTXGBFGTY7pEur2fmyxotiCIrF5iC3SDNUnRrHFQ96GIngQW5AOYhoVczFGjDAG%2FC%2BOMZoX4GqAMTFcRq0hS%2BzTGJMTdb0o6ko%2BQtFxFHVZdH5UN0R28O1xVDeHsWjwibpnYjyiR7qFER1Zos9EER2P6DBldfAcFXhyvm1evQriDdITmDz6BC%2BJjuFTHo6wHHAYRriJEA6PMBrx8PfT2kTYPjRNGXnLUIq1AaMvdBJtgmd9wpuQVyIWEiJVUP8b3gQxELAj4U2ICTLPPpdc6MYrEC17rRvrdnj9u7JXRnQVGPyCL0CjS%2BHoF0Wbm2u0cBD8OsH%2F0FK5sbaWhmusB8Fqd9jQT61000xyobtySDAaW%2Bmu5ix0V793ofufmwHbqd3Rz1f9%2FuPtY2vMP8nDx1q%2Fcnx947cudIdbPed6rZblCMYEOqW3EuP35avR1YnG1hR%2BUqGpql7hGhOtUtcVplLTFVbVWZ7VmDe3RH9qif7oGuRxbyzaGuTfXotPrVH%2BwIr1aDVf2bvVHV5ALOIewLkWqfM313P3rCHgQ1TVKtpUWa1CW763mH38DSjGSm%2Bu1%2FYOjrQFYKSlJTEePNaeG%2B3D8vYrkgeNG7ppfAEko3pMQ9Tf2RjKIncMmPOSgUeytbGAYd8aKX2yaB22cIf28ONb4I0kMzikdIjqCEY%2BPO3VZzI1HRjFWxW5yto03ExF2IcO%2Ff5pQlGgl6%2F8lh3Gr4afKk%2FztSpDVWqcWkO3dBigSkOvqA11wlfVqqZyXws%2F5BaHM%2FEn8u6Ps96KFuXYWgRv6c1LpOV8SarI%2FOHlyZtA3nnejynoffSfBNGICBQBRElsJref%2FblL3hKRw6P9%2BCCA%2FcAl%2FfHA96cJzLku9%2Fnjb94gl%2FsnXe7XeC5BORonXu1n1g3SFZXhap8v0Ds%2FfktAJ1f7f5FRngKW5O0TZ73av2A4sPoqaCTK7WTPLQMjCeJM33ipz5BL%2FdQj8ym4rOVc6eftvxf8Sj%2FiewRAiwOg5OL8py%2FOCUX4LEX4CHgV5zKfIczlfJf5x9%2B7QC7zT7rMT1%2Bd03Tjkj%2FxSv%2FwsqqorjQnKcWlfoFe%2B0CYCrnU%2F6U4fnzy%2FWnAPOOlfnttBI%2FlS51hU2gOmxd5%2BWXWhmavdYw5ADkMhXZLsqW%2BcVGAvKrgnfQz9Zw3aTM5LOGbs898FmrJmwqKHcHJCkPpVxh%2BC4U82o88mMsHteIsDZC3E5xxaeD4CwLI0sBJSwM1PnnTYa12%2Bi0A9PGaSrEwUKCXE%2FyWqE4WBv4irTwFLknW%2FHPfA6BbzmEn5duu7EmG%2FPR2fxpkueylfaN82%2F0FSpBPsJJcjBfkYpywgRO2%2B%2BM4VZzLd5IM%2F4yX78fTzZPL95Mu3zMX3Y3%2FsrOfrKtOlfECvkDJ7gkpIRfwvxSyj0%2B%2BPw2YZ7yAvzeW9tZ4c7N%2BsraXif2QH9zNr5Nr%2FvRufgqZqznb%2BXT5tvN%2FeY690odtsoJQ%2BhWE38Ibj%2Fcjjm0ZJCvOGkBBszh%2BEaVBJrRtN35hh%2BaHhOIRCP8%2F%3C%2Fdiagram%3E%3C%2Fmxfile%3E)\)_
### Semantically Searching Tools
> **Problem 3:**
> As we support federated tools with ease of integration, the number of tools available to Parker could easily increase. This will result in a significant amount of the FM context window getting used, especially if tools have verbose descriptions, over which we have no control.Instead of calling `tools/list` for every message, or even calling it once and caching the response, we can leverage semantic search offered by MCP Gateway to fetch the list of available tools. Gateway offers an internal search tool called `x\_amz\_bedrock\_agentcore\_search`, which is powered by a vector embeddings database that stores all the Gateway tools available along with their descriptions. The tool then runs a semantic vector search when a tool search is required.
So instead of invoking `tools/list`, we can have a single tool spec in the `toolConfig` - `x\_amz\_bedrock\_agentcore\_search`. So if the FM is unable to respond to the user’s query based on the KB chunks alone, it will make one tool call to get the list of tools, and then actually invoke the required tool.
**Pros:**
* General queries that can be answered based on the KB will not have the response quality affected by verbose tool specs.
* Even in case of tool invocation, only semantically relevant tools will be fed to the FM, not all.
* Potentially lower latency if we have the `x\_amz\_bedrock\_agentcore\_search` tool spec hardcoded.
**Cons**
* One additional intermediate step and response added within a turn before a tool can be invoked. But this could be improved with chain-of-thought prompting in the future.  
For example, a conversation could look something like:

```
user:      'what is the status of the Banyan launch for the MX marketplace?'  
assistant: 'I am not able to answer that question with the available information. Let me check if I have any available tools. '  
assistant: 'I will help you check the launch summary for Banyan in the MX marketplace.'  
(Lambda triggers the tool invocation, and receives a response)  
user:      (backend generated message with JSON content from toolResult, mimicking a user message. This data is not streamed to the frontend)  
assistant: 'The Banyan launch is currently ongoing, with the tasks X, Y and Z in progress.'
```
## [💬](#comment-9)Open Questions/Hotly Debated Topics
* Are there access control use cases not accounted for in this documented?
* Would we need to enable **SSESpecification**, i.e. our own AWS managed encryption key, for the `ConversationDatabase` table in order to store JWTs in it? Or is the default AWS-owned key sufficient?
## Next Steps
* Review existing JWTs, to see if any changes are needed to support tool authz.
* Enable JWTs in prod.
## Appendix
### Appendix 1: References
* Amazon Bedrock AgentCore Gateway [AWS docs: gateway]
 * Supported Gateway Targets [AWS docs: gateway-supported-targets]
 * Gateway Interceptors [AWS docs: gateway-interceptors]
* Blog post: fine-grained access control using gateway interceptors [internal link removed: aws]
 * [Corresponding GitHub Repo](https://github.com/awslabs/amazon-bedrock-agentcore-samples/blob/main/01-tutorials/02-AgentCore-gateway/09-fine-grained-access-control/01-fine-grained-access-control-using-custom-scopes.ipynb)
* Digital Central Chatbot Implementation Strategy [Quip doc c1GxANM1bn4B]
 * Appendix 3: Model Context Protocol \(MCP\): Digital Central Chatbot Implementation Strategy [Quip doc c1GxANM1bn4B]
* DC Access Control - Server Side Authorization LLD [Quip doc BPe4Ay4coRg1]
* AWS Account: [internal link removed: iad.merlon]
* [POC Asana Task](https://app.asana.com/1/8442528107068/project/1213088562382517/task/1212399711070295)
### Appendix 2: MCP Gateway Proof-of-concept
The purpose of the POC was to explore the following:
#### Setting up the MCP Gateway
Bedrock AgentCore provides CDK constructs to set up MCP Gateways. A gateway has the following components:
* `AgentCoreGateway`. The actual gateway configuration, where we specify the authorizer, protocol (MCP), enable semantic search etc.   
By default, Gateways can have an AWS IAM or Custom JWT authorizer. For the purpose of this POC, we are using the IAM authorizer.   
**Note:** Gateways need to be created with semantic search enabled _**before**_ targets are configured.
* `AgentCoreGatewayTarget`: The target defines the APIs or Lambda function that a Gateway will provide as tools to an agent.
 * Targets can be Lambda functions, OpenAPI specifications, Smithy models, or other tool definitions. You can find the list of supported targets [AWS docs: gateway-supported-targets].  
For this POC, we are using a lambda target.
 * While configuring the target, we need to provide the list of tool schemas supported by it. These are provided as a part of the `targetConfiguration` when defining the gateway target. This is the response provided to the client when `tools/list` is invoked.   
Gateway follows the naming convention `{target_name}__{tool_name}` . So when a single lambda is handling multiple tools, the handler needs to parse the tool name from the context correctly, before executing the appropriate tool.
 * Each target can have a single resource tied to it, i.e. you can have a single Lambda tied to a target, which can in turn handle multiple tools.. Currently, we have the following limits, as per the service quotas [AWS docs: bedrock-agentcore-limits]:
  * Number of gateways per account: 1000
  * Number of targets per gateway: 100
  * Number of tools per target: 1000
  * tool-call/tool-list rate at gateway level: 50 concurrent connections
  * tool-call/tool-list rate at account level: 50 concurrent connections
 * IAM roles are configured at the gateway level, not target. To effectively federate the tools, a single IAM role would need to be configured correctly when defining the gateway.
 * The targets need to return responses adhering to the output schema defined in the tool spec, or a human readable error message.
* **Interceptors:** They allow us to run custom code during the invocation of the Gateway. There are two types of interceptors:
 * `REQUEST` Interceptor: Interceptor lambdas triggered before a Gateway target/tool is invoked, in order to validate and/or transform the request.
 * `RESPONSE` Interceptor: Interceptor lambdas triggered after a Gateway target/tool is invoked, in order to sanitize and/or transform the response.
Here is how the gateway has been configured for the POC: code ref [package DCAgentCoreDemoCDK], code ref [package DCAgentCoreDemoTool]
​
Note that by default, MCP Gateways don’t come with logging enabled. We need to enable application logs for the Gateway using CloudTrail. Using Advanced Event Selectors, we’d need to filter `Data` events for the resource type `AWS::BedrockAgentCore::Gateway`. These events would then be logged to S3 and CloudWatch, as configured. Refer to the POC setup [package DCAgentCoreDemoCDK, file lib/agentCoreGatewayStack.ts L192-L235].
#### Authorization for the MCP Tools
To implement fine grained access control for the tools vended by the Gateway, we can use the aforementioned interceptors. The interceptors work similar to lambda authorizers for API Gateway, with one difference:
* Lambda authorizers for API Gateway returned a policy document in the response that authorized a request.
* Request/Response interceptors for MCP Gateway MUST transform the payload provided, and return the resulting content. i.e. request interceptors must return `transformedGatewayRequest` and response interceptors must return `transformedGatewayResponse`.
Given that this Gateway will be used within Digital Central, we have the following use cases for access control:
* For tools vending business-specific information, tool invocation should only be allowed if a user has permissions to said business. Example: launch summary information.
* For tools that are tied to specific native applications, access should be tied to tenant level permissions. (Example?)
Since the interceptors need to be lightweight, we can send authorization information from the client in the form of headers that contain JWTs. The interceptor can verify the token, and transform the payload as required.
​
Some observations:
* [💬](#comment-10)If a `tools/call` request isn’t authorized, the interceptor can’t prevent the request from being relayed to the target. It can only add some metadata that is used by the target or the response interceptor to return a soft-landing error message.   
**Proposal:** Introduce a new custom header that flags the request as unauthorized, and have the response interceptor check for this header. We could also add a `\_meta` field in the `transformedGatewayRequest` and have the error message come from the target. But this might not be ideal keeping federation in mind.
* We can have tools that vend information, or take actions. If its the former, we can use the response interceptor to return an error message. But if it’s the latter, the user should not even see the tool as an option via `tools/list`.   
**Proposal:** Perform tools filtering using the response interceptor.
* The request and response interceptor will be invoked for every request to the gateway. If the logic is executed every time, latency would be affected, and we can run into unexpected errors.    
**Proposal:** Have the interceptors act as pass-throughs for `initialize`, and `notifications/initialize` requests. Payload will only be transformed for `tools/list` and `tools/call` requests.
#### Federation
We can federate tools using Gateway targets. Each target can be owned by a different team, with the Gateway IAM role have permissions to invoke their lambdas/APIs. Teams can build their lambdas adhering to the MCP specification, and have a one-time low-effort integration with the Gateway via CDK. We can achieve this in two ways:
|Option|Pros|Cons|
|---|---|---|
|Partner teams make away-team changes to our CDK package that defines the gateway.|Minimal away team code, and none outside of CDK.|Changes, and hence approvals, required every time the tool schema needs to be updated.|
|Partner teams own lightweight CDK libraries with:   
  
1. Tool spec schemas  
2. CDK constructs wrapped around `AgentCoreGatewayTarget`  
3. Hardcoded constants for ARNs and account IDs used to configure our Gateway|No away team changes required after initial CR. Teams own their own targets completely.|We would need to provide guidance and/or templates that teams use to create their libraries. Addiditonal effort.|

### Appendix 3: Meeting Notes
* The tool filtering use case might need some thinking. It might not be a scalable solution.
* We can verify exactly how the JWTs would be persisted through to the gateway by setting up the Gateway stack in Beta.
### Appendix 4: Authorization Leveraging `\_meta` Fields
As a part of the initial design doc for federating tools via the MCP Gateway, the proposal was to persist the JWTs sent from the frontend through to the Gateway in the form of custom headers. This can be done during the creation of the ClientSession used to integrate the websocket handler with the MCP Gateway. But this approach has a major drawback from an implementation POV:
​
Headers are passed through when we initiate the `ClientSession` using SigV4 authorization. The session is ideally created once within the `\_\_**init\_\_**` method of the websocket handler. That means that the session's lifetime is the same as the websocket handler's, which is the lifetime of the lambda container. This is a problem because each request handled by the lambda can belong to different conversations, so they can't have the same JWTs as custom headers. To pass them as headers, we'd have to initiate a `ClientSession` for every request which would have an impact on performance. And given that the `tool-call`/`tool-list` rate at the Gateway level has a limit of 50 concurrent connections, this implementation wouldn't scale.
​
To address this, we will leverage the `\_meta` field [supported by the Model Context Protocol \(MCP\)](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/47339c03c143bb4ec01a26e721a1b8fe66634ebe/docs/specification/draft/basic/index.mdx#_meta). In MCP, `\_meta` is an optional field on requests and notifications that carries arbitrary metadata outside the core payload. It's defined at the JSON-RPC request level, not inside tool specs or tool results specifically.
#### How `\_meta` fields work
* On requests (client → server), _meta is part of the params object:

```
json  
{  
  "jsonrpc": "2.0",  
  "method": "tools/call",  
  "params": {  
    "name": "LaunchAcceleration___getLaunchStatusInfo",  
    "arguments": {"business": "Prime"},  
    "_meta": {  
      "userAlias": "nitsekar",  
      "progressToken": "abc123"  
    }  
  }  
}  

```
* On responses (server → client), _meta can appear in the result:

```
json  
{  
  "jsonrpc": "2.0",  
  "result": {  
    "content": [{"type": "text", "text": "..."}],  
    "_meta": {  
      "processingTimeMs": 250  
    }  
  }  
}
```
MCP has certain reserved `\_meta` fields that have the `modelcontextprotocol` or `mcp` prefixes. Everything else in `\_meta` is custom/application-defined.
#### How would we use `\_meta`
[💬](#comment-11)We can use `\_meta` fields in three ways:
* **Auth based on Business Permissions: **For each `tools/call` request, we will include the `dc-bops-token` in `\_meta`. Every tool that requires business based authorization should have a `business` field. T[💬](#comment-12)he request interceptor would verify the JWT and check if the business from the input payload exists as an authorized business within the JWT.
* **Auth based on Application Permissions: **For tools that need to be tied to a business, we can add static `\_meta` fields to the tool spec containing the application name that a user must have permissions to, and we can have the response interceptor filter tools out if the application from the `\_meta` field doesn't exist in the `dc-uops-token`.
* **Gating tools based on weblab treatments: **Using the static `\_meta` fields in tool specs, we can also gate them behind weblabs. This can be done at the lambda handler, or response interceptor, where we'd match the weblab treatment (recorded as a static `\_meta` field) with the treatments received from the frontend.
Beyond gating and authorization, we will also use the `\_meta` fields to replace the current `metadata` fields we use to render the references [package DigitalCentralGenAIAssistant, file src/digital_central_gen_ai_assistant/websocket_handler/utils/response_metadata.py L11-L120] and action buttons accompanying Parker’s responses. This is the only way we can let tools dictate the CX tied to their responses, without feeding the metadata to the foundation model.
#### Proposal: Standardized `\_meta` fields to be used by tools

```
# _meta fields used for gating purposes  
"weblabTreatment":       Treatment used to gate new tools. Format: WEBLAB_NAME=TREATMENT  
"scopedToDCApplication": DC tenant application name that a user should have access to  
                         in order to access this tool.  
                         (Optional, in case the use case arises)  
"scopedToDCBizLine":     DC business line that a user should have access to  
                         in order to access this tool.  
                         (Optional, in case the use case arises)  
[💬](#comment-13)# _meta fields used for CX purposes  
"deepLink":              The URL/route that an Action/Reference button would redirect to.  
                         The button would be rendered below Parker\'s response.  
"title":                 Text to be rendered on the button.  
"redirectType":          INTERNAL (DC route) or EXTERNAL (external URL)
```
​


## Comments

### Comment Thread 1 {#comment-1}

> takes anywhere between 1-3 months.

Prashant Brahme: Can we double down on why the effort is so high, and what part will be eliminated?

Nitish Sekar: Right now, the effort is high because teams have to do away team work to implement their tool within the Parker websocket lambda, which then makes cross-account calls to their API. Not a scalable situation. Example for this was Amplify AI last year, where their intern took 1-2 months to integrate the tool with Parker and test it.

The higher end of the estimate was from the DCI example, where they forked the stack to conduct their POC of integrating a tool with Parker. With the new setup, teams will be able to implement their tools as lambdas and do a 1-time integration via our CDK package. Irrespective of whether it's for a POC or a new feature

### Comment Thread 2 {#comment-2}

> strands

Prashant Brahme: Is this a tech constraint?

Nitish Sekar: Nope. I just called this out as it was the prevalent implementation used by teams. I can phrase this generically.

### Comment Thread 3 {#comment-3}

> Bedrock AgentCore MCP Gateway

Prashant Brahme: Is this what DigiCon is also using currently?

Nitish Sekar: AFAIK DigiCon isn't using a gateway. They use a package containing scripts for their agentic experience: [package DigitalOrderingKnowledgeBaseAndTools]

### Comment Thread 4 {#comment-4}

> Target

Daniel Saw: How much control do we have with lambda function targets? Assuming that Smithy, OpenAPIs, and MCP, are just protocol wrappers, can we send any custom event to lambda targets?

Nitish Sekar: Could you elaborate on custom event?

Daniel Saw: For example, for Coral REST APIs from smithy, we expect request context like headers, body, params.

For lambda targets, if we want request context (or any other context), how do we pass it?

And if we want to add on context, lets say JWT payloads

Use case example - Business Permission JWT payload contains list of allowed businesses user has permissions to. 

The tool needs the list of allowed businesses to query.

Nitish Sekar: Per my understanding, we could relay headers and other context to the target. But ideally, we want to restrict targets to only act on the tool invocation payload. Any usage of JWTs must be within the interceptors, as I've mentioned.

This will also help with federation.

### Comment Thread 5 {#comment-5}

> a single lambda

Prashant Brahme: Does this mean we would have a single lambda for BRD & Launch summary tools?

Nitish Sekar: Probably, but not necessarily.

### Comment Thread 6 {#comment-6}

> we can migrate the existing launch summary tool

Phyllis Jin: curious on the strategy to make this decisions. Seems like we are able to have one Lambda target but connect to many tools, which one is preferred? Shall we have one target for LA to maintain multiple tools?

Nitish Sekar: We'd ideally have one target for LA-specific tools, yes. This decision is forced by technical limitations of AgentCore gateway, as well as a view of keeping target proliferation down.

### Comment Thread 7 {#comment-7}

> This can be done by either adding a custom header to the transformed response, or a _meta field to the transformed response payload

Phyllis Jin: If the request is not authorized, we are not going to call any targets right? Just return the error response?

Nitish Sekar: No the request interceptor can't prevent the request from reaching the target. We can override the response we get from the target at the response interceptor. 

This should be fine for tools that fetch data, but not tools that perform actions. Those should be filtered out by the interceptors during `tools/list`.

### Comment Thread 8 {#comment-8}

> As a pre-requisite, we can have targets follow the naming pattern {DCApplicationName}__{toolName}. When tools/list is invoked, the response interceptor will have the list of tool specs. It can filter the list by checking if the {DCApplicationName} prefix is present in the JWT scope or not. If not, the tool is filtered out.

Phyllis Jin: Are we assuming that each tool only used by a single app? I may miss some context, but using AppName as the key sounds not very scalable to me.

Nitish Sekar: The assumption I'm making here is that certain tools might be restricted to users of specific applications. If we need to enforce that, a clean way would be to follow a naming scheme such as this. 

But this is where I'm open to feedback. Do we envisage supporting such tools in DC?

### Comment Thread 9 {#comment-9}

> Open Questions/Hotly Debated Topics

Rainy Jain: One more direction to consider and explore : In long term should we explore [AWS docs: gateway-core-concepts] What is the diff between DC JWT and the expectataion here, can DC expose a JWKS discovery endpoint and use this. I can imagine this working but we may need more deep dive on pros/cons. Something to take a quick glance on

### Comment Thread 10 {#comment-10}

> If a tools/call request isn’t authorized, the interceptor can’t prevent the request from being relayed to the target. It can only add some metadata that is used by the target or the response interceptor to return a soft-landing error message.

Rainy Jain: As per [AWS docs: gateway-interceptors-types] if the interceptor output contains a transformedGatewayResponse the gateway will respond with that content immediately. The request interceptor can return a 403 directly to never invoke the target. Similar https://github.com/awslabs/amazon-bedrock-agentcore-samples/blob/main/01-tutorials/02-AgentCore-gateway/09-fine-grained-access-control/01-fine-grained-access-control-using-custom-scopes.ipynb

Nitish Sekar: Sync'd offline. The request interceptor can't return a transformedGatewayResponse. That would cause the Gateway to close the connection, and not simply prevent the target from being called. I tested this during the POC phase. Currently, request interceptors can only return transformedGatewayRequest.

### Comment Thread 11 {#comment-11}

> We can use _meta fields in three ways:

Rainy Jain: If any tools need region scoped access, should we also include bprp token in _meta

Nitish Sekar: Ya we can extend the same pattern for such use cases, but let's not scope bprp until we have a use case.

### Comment Thread 12 {#comment-12}

> he request interceptor would verify the JWT and check if the business from the input payload exists as an authorized business within the JWT.

Rainy Jain: Can we re use cookie authorization logic here [package DigitalCentralConsoleAuthorizerLambda, file src/auth/impl/jwtCookieAuthorizer.ts]

Nitish Sekar: Sync'd offline. The lambda authorizer can't be reused here because:

1. TS vs python

2. Lambda authorizers return policy documents, whereas gateway interceptors need to transform payloads.

### Comment Thread 13 {#comment-13}

> # _meta fields used for CX purposes

Nitish Sekar: I'm making the assumption that a response from Parker requiring tool use would have one button max. If we want to support multiple buttons, we'd just serialize these fields within a single object, and have a new field with a list of such objects.


### Other Comments

> Thread 1

Rainy Jain: Consider adding namespace enforcement for tool names like team_tool or domain_tool to formalize

Maybe also something to do schema validation

Nitish Sekar: I've already implemented a build script to validate tool schemas: [package DigitalCentralMCPGatewayCommonsCDK, file lib/commons/scripts/validate-tool-schema.sh]

We can always add more logic to this, such as validating _meta fields.

As for namespace enforcement, I initially wanted to use the pattern used by MCP Gateway - `{target_name}___{tool_name}` - to identify tools belonging to specific teams/apps. But there was feedback on this doc that that might not be scalable. We can use `_meta` fields for namespace enforcement as well.

## Links found

| Kind | ID or name |
|---|---|
| Quip doc | vZ6mAQNmFzm6 |
| Quip doc | c1GxANM1bn4B |
| Quip doc | BPe4Ay4coRg1 |
| Package | DCAgentCoreDemoCDK |
| Package | DCAgentCoreDemoTool |
| Package | DigitalCentralGenAIAssistant |
| Package | DigitalOrderingKnowledgeBaseAndTools |
| Package | DigitalCentralConsoleAuthorizerLambda |
| Package | DigitalCentralMCPGatewayCommonsCDK |
