# CR Template

| Field | Value |
|---|---|
| Type | Quip document |
| ID | rScVAgYDk8aQ |
| Project | Dynamic BRD (linked) |
| Words | 612 |
| Depth | 1 |
| Found from | linked from CR-317419728 |

## Outline

- [💬](#comment-1)Template
  - Overview
  - References
  - Testing Checklist
- Rules to be Enforced
- Comments
  - Comment Thread 1 {#comment-1}
  - Comment Thread 2 {#comment-2}
  - Comment Thread 3 {#comment-3}

## Content

## [💬](#comment-1)Template

```
### Overview  
* Description:             // 1-2 line description  
* Major Version/Branch:   // Optional field for frontend and utility packages  
                            
#### What is the solution/approach?  
                          // TL;DR, what does your change actually do.   
  
#### What is the scope risk/impact of the change?  
                           // 1-2 line description of the risk and impact.   
                          // eg: LADMS is isolated, but access control has a large blast radius.  
                          // CR reviewers must be aware of the severity of the change.  
                            
#### What are the dependencies for this changes? (Optional)  
                          // List pre-requisite changes with CR links, and call out  
                          // Subsequent changes.  
                            
#### What is the gating mechanism for this change?  
                          // Link weblab doc here.                     
                            
  
### References  
* Asana Link:             // Required  
* Figma Link:             // Required for frontend changes, especially new features   
                          // Not required, or optional, for backend changes and bug fixes  
* Design doc:             // Required for all changes, as applicable.  
                          // If possible, link to the exact section pertaining to the change  
  
### Testing Checklist  
[ ] All the changes have been unit tested. `brazil-build release` results:  
```  
Add test coverage here. Highlight the coverage for the classes/components   
touched by your change.   
Also, bb release, not just bb. We need checkstyle/lint to be enforced.   
```  
[ ] The changes have been tested locally.  
```  
For frontend core components, provide storybook results and images.  
For backend changes, describe how the changes were tested using SAM CLI.  
For CDK changes, provide the output for bb cdk diff and pipeline diff (as applicable).  
```  
[ ] [💬](#comment-2)The changes have been tested end-to-end.  
```  
[💬](#comment-3)For frontend changes, describe how the changes were tested using bb mons-server, with   
before and after images.  
For backend changes, if SAM CLI is not sufficient, describe how personal stacks were   
used to test the changes E2E.  
For CDK changes, provide the result of bb cdk deploy.  
```
```
## Rules to be Enforced
* **No paginated CRs.** Every change should be a single page. If not, justification must be provided for why such a large CR could not be avoided.
* CR authors must **add SMEs and/or primary design reviewers as “required” CR reviewers. **
 * This ties into the new action item of adding a section for explicit sign offs in design docs. We can verify if the person approving the design doc is a reviewer for relevant CRs or not.
 * If the SME or design reviewer is unavailable, the CR should get 2 ship-its.
* **CRs should never have auto-merge enabled. ** We have seen CRs be merged with a single ship-it, when issues were flagged by the SME later on. Give CRs time to get the SMEs approval, or two ship-its.
* **Resolve all comments prior to merging a change.**
* Apply the template to all packages at the bindle level.
* Configure branch protection for frontend packages that requires major version updates. For example, branches `2.0` and `2.1` within `LaunchAccelerationApplicationWebsite`.


## Comments

### Comment Thread 1 {#comment-1}

> Template

Sarath Patlolla: We can also add cdk diff as a checklist for infra changes
👍 1

### Comment Thread 2 {#comment-2}

> The changes have been tested end-to-end

Nitish Sekar: Consolidate the end to end testing instructions in a quip and link it in the template.

### Comment Thread 3 {#comment-3}

> For frontend cha

Aaron Lin: I just want to emphasize this part. I think as our unit testing becomes more AI generated, we have to be more diligent in our functional E2E testing to verify accuracy of code. So keeping a high bar in the CR description for describing testing is very important
👍 2

Nitish Sekar: Agreed. The goal is to have all CRs provide this information in detail, and put the onus on reviewers to enforce this level of testing before approving a CR.

## Links found

_No links found._
