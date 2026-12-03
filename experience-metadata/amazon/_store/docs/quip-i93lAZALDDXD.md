# Principles for Federated System Development \(unless you know better ones\)

| Field | Value |
|---|---|
| Type | Quip document |
| ID | i93lAZALDDXD |
| Project | RAGAS gate (linked) |
| Words | 6309 |
| Depth | 2 |
| Found from | linked from xsClAQoLZfuw |

## Outline

- Appendix 1: FAQS
- Appendix 2: Glossary
- Appendix 3: Rationale
- Appendix 4: Cookbook (Under Construction)
- Appendix 5: Case Studies \(Under Construction\)
  - Delivery Promise
  - Buying Option Ranking - DPX / FMA / MBOS / FOS \(#1\)
  - LMS - Datapath / Twister
  - Price
  - DPX \(#3\)
  - AAPI Product v1 → v2 \(#4\)
  - Slate \(#4a\)
  - Offer Service V4 Tunneled Fields
- Comments
  - Other Comments

## Content

The purpose of this doc is to succinctly describe the principles behind the XA Architecture so that the hundreds of engineers implementing it have a rubric for making good decisions when they need to resolve conflicts.
* **Each piece of business logic MUST live in exactly one place.** The code and the corresponding business decisions MUST be owned by the same team. That team MUST be able to deploy changes to the business and presentation logic independently of other teams.
* **Persistent undifferentiated heavy lifting [internal link removed: aws] SHOULD be combined and centralized until it becomes differentiated.**
* **Monoliths slow us down**. To remove friction and decrease inter-team coupling, granularity of code artifacts must match the granularity of the teams that own them. These artifacts MUST be independently deployed, rolled back and attributed.
* **The durability of a contract is more important than the durability of an implementation**. Take shortcuts in implementation before taking shortcuts in contract design. Keep contracts simple, complexity can be added but not removed.
* **The Federated System MUST be easier to extend using its hardened interfaces than through Away Team contributions**. When this isn’t true, it’s time for a refactoring.
* **Remove unnecessary intermediaries.** Our systems should be designed so that the person having requirement for a change can make the change, rather than having to ask somebody else to do it for them.
* **Validation should be done at the system level, not only at the service level.** When validating a graph of services, ensure that assertions remain true throughout the service graph. This includes non-functional requirements such as IMR and latency. Make transitive costs transparent. Ensure that developers have debugging tools that allow them to determine where data originated and who owns that data.
## Appendix 1: FAQS
* How does this interact with other rules and best practices for building services.
 * There are many other best practices for services but almost none (that I know of) of them are aimed at scaling the number of businesses that add business logic to a particular service. The one exception is the Away Team Tenets [wiki: Away_Teams / TenetsAndFAQs]. These tenets differ from the Away Team Tenets in that the Away Team Tenets specify how to gate (or not gate) changes to a host teams code, regardless of how that code was designed on the other hand, these tenets aim to remove the need for Away Teams from the vast majority of cases and, where Away Teams are necessary, to use them as an indication that the host team’s design needs improvement.
* What ideas have people suggested for additional tenets?
 * Have metrics on feature use, to help full life-cycle
 * **1st party equals 3rd party.** Every service created internally should be developed with the expectation that it may be exposed external to Amazon and therefore subject to all appropriate requirements.
 * Ensure (or respect) end to end sanity (for impacting entities). A change in subresource, just works fine for Search page for which it was intended, but breaks detail page!
  * When validating a graph of services, ensure that assertions remain true throughout the service graph.
 * Ensure performance efficient (IMR, latency). examples:
  * Do not execute everywhere, when data is not needed. If data is needed for IN marketplace, have that checked and short circuit early (need to think from all client perspective, caching in intermediaries like AAPI layer).
  * Do not keep the data ready which user may never access. Example, when user clicks on a link on detail page it opens a pop up with details. Evaluate if that data needs to be ready at the page load or retrieved via ajax. Both have pro and cons.
  * Create guardrails at each level in the service graph to ensure that non-functional requirements such as IMR & Latency are maintained.
 * Ensure to not to cause ops load to the page experience
  * Have proper attribution mechanism. For example DpDebug gives rule based evaluation, which helps support engineer to re-route the tickets to the right team rather than engineer trying to debug the exact location and then figure out which team to own. If federated team had built a rule in DpDebug, it would directly go from support engineer without any debugging by engineer.
 * **We maintain N-1 backwards compatibility. **Do we want to have a N-1 backwards compatibility for services tenet?
## Appendix 2: Glossary
Frontend: Applications that generate CX for Customers directly. Not backend services like CASE or FMA.
## Appendix 3: Rationale
* **Each piece of business logic MUST live in exactly one place.** The code and the corresponding business decisions MUST be owned by the same team. That team MUST be able to deploy changes to the business and presentation logic independently of other teams.
 * Its common for a team adding business logic to an experience (e.g. given a specific delivery promise, how to describe it to the customer) in the experiences that interact directly with the customer (e.g. a page experience). By doing this, it means that each experience that depends on the business logic has to replicate it. This adds to the developer burden when adding existing functionality to new experiences, leads to divergent experiences for Customers and produces a long-term ops burden for teams that need to maintain the business logic over time.
* **Persistent undifferentiated heavy lifting [internal link removed: aws][internal link removed: aws] should be combined and centralized until it becomes differentiated.**
 * Amazon values a bias for action. This often means allowing small teams autonomy to implement solutions to business problems in the most expedient way possible. This results in higher throughput of the organization because of the decreased coupling of teams but also generates ops burden to maintain these diverse and often duplicative systems. This tenet allows decoupling in initial implementations but provides a mechanism and a rubric for eventually combining these duplicative systems and reducing long-term cost of ownership.
* **Monoliths slow us down**. To remove friction and decrease inter-team coupling, granularity of code artifacts must match the granularity of the teams that own them. These artifacts MUST be independently deployed, rolled back and attributed.
 * Ownership is fleeting. Smaller artifacts are easier to transition.
 * Large artifacts lead to coupling as multiple teams end up sharing ownership. Smaller artifacts make it easy to separate ownership and support.
* **The durability of a contract is more important than the durability of an implementation**. Take shortcuts in implementation before taking shortcuts in contract design. Keep contracts simple, complexity can be added but not removed.
 * Durability is post-experimentation.
 * You can't have safe/scalable independent deployments without contracts enabling backwards compatibility practices.
 * A contract that can’t persist through multiple implementation changes, doesn’t generate much value.
* **The Federated System MUST be easier to extend using its hardened interfaces than through Away Team contributions**. When this isn’t true, it’s time for a refactoring.   
Any heavily used system will have contributions from hundreds of teams, during design and development focus on mechanisms for allowing contributions. Ignoring extension points will yield a fragile system that is difficult to extend, slowing down development velocity in the long-run.
* **Remove unnecessary intermediaries.** Our systems should be designed so that the person wanting a change can make the change, rather than having to ask somebody else to do it for them.  
Business logic owners should not require other teams to deploy their changes. Designer’s shouldn’t need to get SDEs to add, modify or remove components from customer workflows.
* **Validation should be done at the system level, not only at the service level.** When validating a graph of services, ensure that assertions remain true throughout the service graph. This includes non-functional requirements such as IMR and latency. Make transitive costs transparent. Ensure that developers have debugging tools that allow them to determine where data originated and who owns that data. [Split?]
## Appendix 4: Cookbook (Under Construction)
* **Each piece of business logic MUST live in exactly one place.** The code and the corresponding business decisions MUST be owned by the same team. That team MUST be able to deploy changes to the business and presentation logic independently of other teams.
 * Move logic from page/experience layer to datapath views
 * ​
* **Persistent undifferentiated heavy lifting [internal link removed: aws] should be combined and centralized until it becomes differentiated.**
 * ​
* **Monoliths slow us down**. To remove friction and decrease inter-team coupling, granularity of code artifacts must match the granularity of the teams that own them. These artifacts MUST be independently deployed, rolled back and attributed. [ Ownership is fleeting. Smaller artifacts are easier to transition. ]
 * For example a brazil package should contain code owned by one team, not multiple.
 * A Themis rule should be owned by a single team.
* **The durability of a contract is more important than the durability of an implementation**. Take shortcuts in implementation before taking shortcuts in contract design. Keep contracts simple, complexity can be added but not removed. [Durability is post-experimentation.]
 * When data needs to be passed through layers of the system, encapsulate the data into an **opaque** object and pass that object.  
 Requiring each layer to understand the contracts between other layers can lead to unexpected failures and also makes it difficult to change the contract between the interested parties.
 * As a corollary, if 2 services need to communicate sensitive information between them, with 1 or more intermediaries, the intermediaries should not have access to the critical and restricted information and thus do not need to be certified for handling that restricted data.
 * For each layer that unpacks the data, it must not assume that the data has been properly validated at the upstream layer, especially if it involves frontend/arbitrary/customer input. Unless the API contract attests to any of the following properties, the downstream layer must syntactically and semantically validate the data, while performing appropriate encoding, decoding or filtering.
* **The Federated System MUST be easier to extend using its hardened interfaces than through Away Team contributions**. When this isn’t true, it’s time for a refactoring.
* **Remove unnecessary intermediaries.** Our systems should be designed so that the person wanting a change can make the change, rather than having to ask somebody else to do it for them.  
Business logic owners should not require other teams to deploy their changes. Designer’s shouldn’t need to get SDEs to add, modify or remove components from customer workflows.
* **Validation should be done at the system level, not only at the service level.** When validating a graph of services, ensure that assertions remain true throughout the service graph. This includes non-functional requirements such as IMR and latency. Make transitive costs transparent. Ensure that developers have debugging tools that allow them to determine where data originated and who owns that data.
## Appendix 5: Case Studies \(Under Construction\)
* **Each piece of business logic MUST live in exactly one place.** The code and the corresponding business decisions MUST be owned by the same team. That team MUST be able to deploy changes to the business and presentation logic independently of other teams. [Owning team should have the charter for the business logic.]
 * Put examples here: cards, DEX, buying option ranking/FMA
* **Persistent undifferentiated heavy lifting [internal link removed: aws] should be combined and centralized until it becomes differentiated.**
 * ​
* **Monoliths slow us down**. To remove friction and decrease inter-team coupling, granularity of code artifacts must match the granularity of the teams that own them. These artifacts MUST be independently deployed, rolled back and attributed. [ Ownership is fleeting. Smaller artifacts are easier to transition. ]
 * ​
* **The durability of a contract is more important than the durability of an implementation**. Take shortcuts in implementation before taking shortcuts in contract design. Keep contracts simple, complexity can be added but not removed. [Durability is post-experimentation.]
 * ​
* **The Federated System MUST be easier to extend using its hardened interfaces than through Away Team contributions**. When this isn’t true, it’s time for a refactoring.
 * ​
* **Remove unnecessary intermediaries.** Our systems should be designed so that the person wanting a change can make the change, rather than having to ask somebody else to do it for them.
 * ​
* **Validation should be done at the system level, not only at the service level.** When validating a graph of services, ensure that assertions remain true throughout the service graph. This includes non-functional requirements such as IMR and latency. Make transitive costs transparent. Ensure that developers have debugging tools that allow them to determine where data originated and who owns that data.
 * For example calls to delivery sub-resources should surface PDEX costs.
 * DPDebug example
 * Hazardous Groceries Example
### Delivery Promise
### Buying Option Ranking - DPX / FMA / MBOS / FOS \(#1\)
### LMS - Datapath / Twister
### Price
### DPX \(#3\)
### AAPI Product v1 → v2 \(#4\)
### Slate \(#4a\)
### Offer Service V4 Tunneled Fields


## Comments


### Other Comments

> Thread 1

Kevin Chirls: oops nm, they are in the same tenet. read this wrong. ignore and will resolve.

---

> Thread 2

Kevin Chirls: How'd you pick this number? Should we use host commits versus away team commits in code as grounded metric?

Mike Wexler: I was referring to the Pareto Principle (https://en.wikipedia.org/wiki/Pareto_principle).

The first 80% of the use cases takes only about 20% of the effort that covering 100% takes.

I think using host vs away team commits would be a good way (but perhaps not the only way) of measuring adherence to this tenet.

---

> Thread 3

Kevin Chirls: This tenet is the first mention of designers (non-SDEs). Does the addition of non-tech controls/federation introduce additional complexity to these tenets? If not considering fully, are we missing tenets? Should we separate?

Mike Wexler: The designers are part of an example rather than the tenet itself. Rewrote so that the tenet doesn't talk about specific functional roles. This tenet is broad enough to encompass self-service (adding a painter to percui should be done by the painter writer, rather than by the perc UI team), allowing designers to update CX and having business logic owners being able to deploy their own changes.

---

> Thread 4

Mike Wexler: What I'd like to do is have a concise document with just the tenets. A somewhat longer document with the Tenets and the rationale for each. A longer document with examples. And a POA talk or other video artifact that expands on the longer document. Thoughts? Does the Tenet need elaboration for the Tenet doc? Or more for one of the other more verbose artifacts?

Kevin Chirls: My opinion, but open to otherwise: Given the ambiguity of this space (we're talking about software development :)), I think that examples directly in the tenets is okay. It also ensures that the reader doesn't have to hop around and read in different places in order to fully understand the tenet before moving on to the next one.

Mike Wexler: I understand your point. Perhaps publish them on a wiki with the examples included but collapsed. I'd like to have a succinct statement of the tenets that can be read quickly with some way of digging deeper as necessary.

Kevin Chirls: i like the collapsed idea. even if the examples are in small font rather than collapsed, would still work i believe. allows the reader to skip to the tenets directly, but still stop if interested in the examples.

---

> Thread 5

Mike Wexler: Added a couple. would love better ones.

Nate Reid: I think we need a related tenet around modularity in the front-end. I don't see any tenets here to drive towards functional modularization of client side components, which is the path to a lightweight federated delivery. Even if AUI owns every shared component, they would still need to be highly modularized.

The break-away from monoliths alone is actually negatively impacting the FE space, as the architecture does not yet support healthy FE modularization.

It would also be rare that code modularized to a single purpose would cross multiple ownership boundaries. This leads me to think the tenet should be towards functional modularization with grouping based on ownership where efficient.

Not focusing on enabling functional modularization is the reason we end up with sticky monoliths that are not easy to refactor and regroup.

Mike Wexler: I've intended (but perhaps not succeeded) in making the tenets agnostic to frontend vs backend. While I agree that AUI, for example, needs to be modularized, I would think both the first tenet and the monolith tenet, if followed would address your concern, am I missing something?

---

> Thread 6

Mike Wexler: Actually I think this is a duplicate of #8. Or perhaps the rationale for #8. I'm going to combine them, turning number 8 into #7.

---

> Thread 7

Mike Wexler: Try the updated version.

Amanda Doerr: I think this could result in picking up a lot of work.

Devin Howard (郝得文): 1. i don't understand what this means - is there a link to a definition of "undifferentiated work" somewhere?

2. How does this interface with quickfire experimentation? E.g. we sometimes run small experiments on the cart page as a way to justify backend changes in Ordering systems

Mike Wexler: 1) Changed to "undifferniated heavy lifting." See [internal link removed: aws]. 2) I strongly believe in doing quick experiments and fast prototypes. I don't believe these should be launched to 100% production (except in exceptional cases). The default pattern I think of is build an experiment in a week or two (or less) try it on 1-10% of the population. If the results look promising build it out for full production. That being said, this pattern will often lead to to less work even for a simple experiment. Being able to create services without provisioning servers (e.g. datapath views) reduces work to experiment rather than increases it. Similarly being able to build a Card and deploy it to production without having to set up a fleet or wait for a central page owner to deploy your changes can speed up experimentation.

Devin Howard (郝得文): thanks! that link might be helpful to embed in the tenet as an example or link if anyone else is ignorant like me :D

i think my experimentation concern may be more relevant to item #4 about durable contracts than this one, since this one should lead to simpler experiments in the long run

Mike Wexler: Added. I actually didn't know the term came from AWS and Verner Vogels until you asked. For me its just been part of the Zeitgeist. And agree that the experimentation concern applies more to durable contracts. One should definitely not spend 6 months iterating on a contract for an experiment that has a high chance of failing in 1 week.

---

> Thread 8

Mike Wexler: Everyone Please review new Tenet.

Kevin Chirls: Having a tough time with the first sentence. I think this is essentially getting to the following?: Costs must be transparent from top to bottom and bottom to top: IMR, latency, debugging, etc. (When that is the case, I believe it solves for the full service graph as you describe it.)

Mike Wexler: Yes, but costs are only a piece of this. Lets say I have a card that calls Amazon API to get the "Add To Cart Call To Action". AAPI calls the buying option rest binding in datapath, which calls MBOS which calls FMA and Offer Service and a bunch of other things. One of them is for hazardous substance handling. And Hazardous Substance handling requires an "isDetailPage" parameter to be either true or false. But if called from an experience that doesn't set this parameter (AAPI parameters are always optional) the Hazardous substance view returns no solution, which makes the views all the way up the stack return "no solution" and "Add To Cart" is suppressed. Not because the item is hazardous but because the aAPI call didn't say whether it was detail page or not. This is saying that Hazardous Substances could assert that isDetailPage is always true or false and if you called AAPI without specifying it would get an error, because the assertion isn't true all the way up the stack. Or alternatively, that when you wrote this code it would say in use case X, isDetailPage isn't set and your view doesn't handle that use case.

---

> Thread 9

Nate Reid: Does "deploy" here have any constraints? Does this indicate full control of release timing, testing, gradual dial up, and rollback?

Unfortunately in many of these systems we are inventing the concept of a "deployment", but in the patterns of binary/executable distribution and version election.

Mike Wexler: We don't have any cases of "full control". There are always constraints based on CR restricted days, etc. The primary distinctions are 1) They don't have to wait for another team to get around to doing their deployment, 2) There changes aren't mixed in with changes to other team's components.

Mansi Goel: Should we have business logic in frontend code at all?

Mike Wexler: If you consider which widgets to display when (e.g. Themis Rules) yes. https://quip.com/OSX9EAvcPzN

Nate Reid: Tenet statement also says "That team MUST be able to deploy changes to the business and *presentation* logic independently of other teams." (not sure if this was edited to address this comment stream, or was there already)

Devin Howard (郝得文): product API and Ubercart both duplicate the price logic present in CASE. Is that something we expect to refactor or is that an exception case to this tenet?

Note the logic is *slightly* different because Ordering systems employ price protection to guarantee prices won't go up 2 hours after the customer adds an item to cart, but that's a pretty rare difference to justify so much triplicated logic

I suppose this is solvable by 1) moving all logic we can into offer service and 2) moving any remaining logic into some Datapath view that is called by product API, the Ubercart EDH, and the CASE plugin. so maybe this isn't a real edge case
👍 1

Nate Reid: https://quip.com/TO6ZAkAF5VEz is another long-term mechanism for this, where all Kata and client assets may be federated as needed.

Kristina Nordstrom: how realistic and/or controversial is this tenet? are there common examples today where this would not be met?

Mike Wexler: Its fundamental to the design of AAPI. I can come up with hundreds of counter-examples where people don't follow it, even when creating AAPI resources. I think its one of things that people would agree on in principle but quickly abandon when they have a deadline.

Reena Agarwal: (1) how does this scale over time? what is one piece of business logic today may need to become multiple over time, or impact multiple presentation components over time. (2) what are guardrails that can enforce this if we have a hard time even defining this?

Mike Wexler: Declarative cards are one guardrail ;-) As far as scaling, software development is like gardening. One needs to pull the weeds (refactor) regularly.

Devin Howard (郝得文): most items documented here are examples of this https://quip.com/QrYjAXlV9CnS

Mike Wexler: https://quip.com/cSE9EASYSxV we need to develop best practices for scaling over time. Let me give a concrete example. With AAPI resources, each resource (e.g. Product Title) is owned by a single team (BuyX Product Info). But often other teams own logic associated with a specific use case (e.g. the books team has a different data source for titles). So we have the books team create a datapath view for book titles and the pinfo team modifies their view, so that if the wdg==books, it gets the data from the books view. A similar example at the cards/AUI components level would be DEX and delivery promises. They vend delivery promises for many programs (AFN, MFN, UFG, etc). They provide a single interface for vending promise view-models (MIP) and one for rendering them (MIR). But each of these delegates certain aspects of the business logic to the delivery team that owns the particular delivery method.

---

> Thread 10

Nate Reid: We should also callout that contracts enable backwards compatibility modeling in a federated deployment landscape. You can't have safe/scalable independent deployments without contracts enabling backwards compatibility practices.

A big part of Cards was unifying contract modeling and backwards compat expectations across server and client side development.

Mike Wexler: ✅

---

> Thread 11

Abraham Ray: Why are we scoping these tenets to "frontend" only?
👍 1

Mike Wexler: I was trying to be humble and not overgeneralize. Does it apply to robotics? Analytics?

Prasanth Sri Kara: Federated Platform Tenets?

---

> Thread 12

Abraham Ray: Suggest adding this tenet.

Mike Wexler: While in general, I think its useful, what bearing does this have on federated development?

Abraham Ray: It encourages the appropriate federated development mindset in that every service is a "hardened" service complete with all of the ~14 attributes expected.

Mike Wexler: But it can also encourage over-engineering. For example, the cards architectre of having the server.ts run in separate Kubernetes containers was originally driven by the expectation that we would need to support 3rd party cards. doing this level of isolation is very expensive and has prompted the need for declarative cards which don't have the same level of isolation. I think explicitly referring ot the 14 attributes would be a better bet.

---

> Thread 13

Abraham Ray: ?

Mike Wexler: Removed highly. Thanks.

---

> Thread 14

Leonardo Maia: im wondering how this tenet fairs against:

1- LBG that lives as a library in DRAM -- although we own the code we dont own the deployment of it

2- all dpx features that flow into master. these partner teams own their code but they only own deploying into master and not into prod

Alex Koturanov: I'd re-phrase it as "Shared ownership of systems slows us down".

A system owned by a team "must fit in the head" of the engineers of the team.

Former Employee - Data Depersonalized: https://quip.com/CJM9EAY522X +1

---

> Thread 15

Prasanth Sri Kara: Is the intended meaning this - "Complexity can be added when necessary. It is tougher to remove it once added. Hence add only when you must"?

---

> Thread 16

Leonardo Maia: i really like this one and i personally feel it should be higher. for example, the piece of business logic living in just one place or the one that talks about each individual code artifact being separately owned and deployed, to achieve those we need robust contracts

Devin Howard (郝得文): should there be a corollary here about edge case poisoning (https://buttondown.email/hillelwayne/archive/edge-case-poisoning/)?
👍 1

Mike Wexler: I think that essay would be useful in a rationale document that I would like to write to go with this. To example why to keep contracts simple. Not sure quite what the corollary is that you are proposing.

Devin Howard (郝得文): Maybe something like "if a contract is too complicated, it isn't durable anymore, because people will work around it or not use it"

(see: offer service v4 tunneled fields)

Mike Wexler: While I have a bit of familiarity with Offer Service v4 tunneled fields, could you elaborate on this example. In addition to rationale and cookbook, I plan to have an appendix with historical case studies.

Devin Howard (郝得文): hmm, to be fair, i wasn't involved in the design of osv5 nor the design/retros about v4, but my *impression* is that osv4 had a "durable contract" of fields, but then everyone worked around that by cramming new fields into tunneled fields because it was easier to add stuff there. so implicitly the "durable contract" became... an untyped JSON blob

this may be a bad example though, since i'm personally more worried about the opposite problem, where every single field you might add becomes part of the top-level contract. UbercartV1 had this problem: if you compare the output of the "View Cart" button here [internal link removed: development]

you see a LOT of fields that aren't under the "keyValuePairList", but are top-level model fields. UberCartV2 fixed this by having a really tight interface for "item", and then a slighlty larger set of fields for "itemData", and then they put everything else into "extraData". I think this becomes much easier to deal with (notwithstanding other reservation si have about the v2 model's usage of json ;) ) here's a sample ubercartv2 document for comparison [internal link removed: paste]

i know ubercartv1 (and admittedly ubercartv2 as well) are troublesome for clients because of the volume of people wanting a "simpler API" via Amazon API - hence we as a frontend team have built the items,addItems,and modifyItems through Amazon API that are much simpler (and I hope stay that way...).

so there are two possible errors I see:

1. contract is too durable/hard to change, so people work around it

2. in an attempt to be durable, contract is too permissive, and covers too many edge cases, so people get confused.
👍 1

---

> Thread 17

Mansi Goel: What do we mean by restricted information? Do we mean information that is not needed by the intermediate system? We can be consistent with Amazon data classification and say - Critical(Our most sensitive data and information), Restricted, Highly Confidential etc.

Devin Howard (郝得文): probably for the purposes of a tenet it's better to decouple entirely from the data classification catalog; at least in theory, these tenets should be able to outlive changes to data classification terminology (such as "red data" becoming a deprecated term)

Mike Wexler: Agreed that it doesn't belong in the tenet. I'm thinking that the corollary here could be part of a "cookbook." Then tenets can be printed on posters in 40 pt type without all the other text. But the cookbook talks about how to use the Tenets at Amazon. And this case of having each step of a multi-hop service request depend on both the shape and data classification of each sub-component, even if all it does is pass on the sub-component, is a common anti-pattern.

---

> Thread 18

Mansi Goel: I think this applies to both upstream and downstream layers. Eg. XSS validations on client side

---

> Thread 19

Abraham Ray: Not sure I would know what to do with this tenet? language seems ambiguous. Perhaps an example might be helpful here.

Mike Wexler: The cookbook is going to have examples, but I would like to understand where you see the ambiguity?

Alex Koturanov: Who should be owning that task in federated environment? There is a big chunk of "glue work" that is usually falls into a team owning the integration of multiple sub-systems.

Randolph Shackelford: Is it clear where the line of undifferentiated is? Is that debated?

---

> Thread 20

Amanda Doerr: I find it interesting that a lot of these are just general good development practices vs. specific to federation. maybe that's the tenet for making it into the tenets (that it's fed system dev specific)

Mike Wexler: Are you talking about the items in FAQ #2 or do you think that some of the tenets are not speicfic to federation?

---

> Thread 21

Abraham Ray: Is this just "we value self-service"?

Mike Wexler: That is roughly accurate, but we have a lot of instances where we insist on using either a host team or SDEs in general as intermediaries, because we don't trust others to have free reign. This is even true when the host team or SDEs aren't particular suited for making the types of value judgements needed. Its often seen as using general friction to slow down the pace of change, which will get rid of some bad things.

Randolph Shackelford: Haven't we phrased this as 'complexity isn't a guardrail' previously?

---

> Thread 22

Russ Andrews: Is it possible to abstract this from org structure tenets? I.e. independent business logic must be able to be deployed independently.

Mike Wexler: That covers part of it. But even if the owning team can deploy independently, then could still replicate the business logic. Imagine, DEX for example creating dozens of cards that display delivery promise, each of which copies the logic, rather than putting the logic behind an AAPI resource.

---

> Thread 23

Kristina Nordstrom: not sure I understand how these tenets could remove the need for away teams... perhaps if sentence is re-written or broken apart it would flow better.

Mike Wexler: Will work on wordsmithing the sentence. The general idea, is if each team owns a small, independently deployable unit with their business logic in it. When they change the business logic, they don't need to away team into somebody elses code. If the their business logic is mixed in with others teams business logic, then each change becomes an away team engagement.

Kristina Nordstrom: 👍

---

> Thread 24

Abraham Ray: I love this! Would love to put a score associated with designs to rank good vs. poor designs/implementations based upon # of away team's that had to modify the implementation to fit their use case..shows lack of extensibility.

Mike Wexler: SI is working on exactly that.

---

> Thread 25

Former Employee - Data Depersonalized: Putting myself on the aways team shoes of an Away Team owning a component in a Federated Development System (like Datapath) sometimes involves overhead which is used as an argument to do Away Team work and modify others team code rather than extend. We need to think of a tenet that promotes a small ownership overhead for tenants of a Federated System.

Mike Wexler: Need to think about this one.

---

> Thread 26

Abraham Ray: Are there learnings from TOPS/OE initiative, which we can turn into helpful tenets to avoid / reduce pages and fatals?

---

> Thread 27

Kristina Nordstrom: I like this tenet a lot

---

> Thread 28

Kevin Chirls: I don't have a good answer to this, but are some of these tenets too abstract or not specific enough? Do they lose their value then? The audience of this is as stated: hundreds of engineers. So, for example, let's take your most common set of engineers (L4 and L5s): Will they be able to take these tenets and apply them practically to their day-to-day work? Will they understand them and be able to apply them to their decisions? Is there too much wrapped into each of these? Another way of looking at this I guess: Are these really for the hundreds of engineers, or just for the senior engineers?

Mike Wexler: The rationale, cookbook and case studies are intended to address the high-level nature and give L4s/L5s the guidance they need, while still having a succint set of tenets that we can easily agree on/put on posters.

Alex Koturanov: One way to make developers think and follow these tenets is to require a check list of these tenets on every design and code review.
👍 1

Can you "replay" these tenets/principles against the past interactions between teams to verify them?

Mike Wexler: Yes. That is the intent of the use case appendix.

Kristina Nordstrom: are these tenets or principles? (why use "principles" when tenets is such a widely accepted term at amazon?)

Mike Wexler: I changed from Tenets to Principles because there was a bunch of feedback that there wasn't enough "tension" in these to be Tenets. I'm happy with either and will point out that we have historical use of both terms (e.g. Leadership Princples).

---

> Thread 29

Abraham Ray: now that I read the rationale, the tenet above makes more sense...suggest adding this rationale to the tenet to better explain in.

Kristina Nordstrom: +1 - i think that is why it resonated with me in this section vs. when I read it above without the supporting text.

---

> Thread 30

Former Employee - Data Depersonalized: We should think of a tenet that promotes good OE ownership across the tenants of a Federated System. It is very common that OE burden falls in teams owning aggregators of middle-ware.

---

> Thread 31

Alex Koturanov: It sounds great but it doesn't provide a path for engineers to implement durable interfaces. Should we follow industry standard of versioning using alpha (can change), beta (won't change) and GA?

---

> Thread 32

Alex Koturanov: Refactoring of contracts?

---

> Thread 33

Mike Wexler: How do we create connected experiences when they are built out of components and lgoic owned by many teams.

Nate Reid: [wiki: CommonCore] was one such past proposal in Java space. Formally separating interface and implementation boundaries to enable independent release to independent classloaders.

Cards Lite implicitly had this by putting common services in Java and features in Nashorn.

Cards continued the pattern be separating commons services as capabilities into both the base Card Runtime on client and server. These base services don't quite have independent deployment because they go through the base runtime. Fern would enable independent deployment for these services, which have already committed to durable interfaces. This includes all AUI 3.x controls today.

---

> Thread 34

Devin Howard (郝得文): I think I was trying to create tenet #1 this year, but never got consensus. I gathered some examples from Cart team here https://quip.com/A8heAjNSS7bi that you can use if you like

https://quip.com/UXV9EALhL5c also had collected some checkout issues where logic that should live in CASE had bubbled into the frontend [wiki: Janickb / FrontendValidatesBusinessRules]

I was planning to collect issues as I found them here [wiki: Cart-and-Checkout / Internal / Guide / WhereShouldMyLogicGo] too, as a sort of "cookbook"

## Links found

| Kind | ID or name |
|---|---|
| Wiki page | Away_Teams/TenetsAndFAQs/ |
| Wiki page | CommonCore/ |
| Wiki page | Janickb/FrontendValidatesBusinessRules |
| Wiki page | Cart-and-Checkout/Internal/Guide/WhereShouldMyLogicGo/ |
