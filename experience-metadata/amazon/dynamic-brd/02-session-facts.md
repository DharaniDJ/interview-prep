# Dynamic BRD: session facts

Written 2026-12-02. Sources: the user's pinned session `dynamic-brd.md` (2026-11-04), `portfolio.md`, the Dynamic BRD section of `memory/projects.md`, dated notes in `memory/history/`, and the prep doc `dynamic-brd.md`.

## 1 Confirmed by the user

| Date | Session | Fact |
|---|---|---|
| 2026-11-04 | dynamic-brd | The project topic is "Dynamic BRD". The user asked to read the CoreComponents package and the DigitalCentralFeatureHubWebsite package, the ACS config and GetPageComponents, and the commits of nvchinta, sawdan, khshort and vibhuvt |
| 2026-11-04 | dynamic-brd | AWS work is read-only, using role `IibsAdminAccess-DO-NOT-DELETE`; do not update, edit, modify or delete |
| 2026-11-04 | dynamic-brd | Rendering walkthrough: explain each part of turning the GetPageComponents JSON into the screen; do not name teammates, say "we worked on it and reviewed it with the team" |
| 2026-11-04 | dynamic-brd | Item 1: the team is DigitalCentral / LaunchAcceleration / ClientX; that team owns the Feature Hub prod plan |
| 2026-11-04 | dynamic-brd | Item 2: the deadline is the end of November 2026 |
| 2026-11-04 | dynamic-brd | Item 3: ACS CR approval is enabled |
| 2026-11-04 | dynamic-brd | Item 4: the prod query-space pin to ANY will come when devo is synced with prod |
| 2026-11-04 | dynamic-brd | Item 5: the user authored the ACS BRD records; the config details came from the feature owners |
| 2026-11-04 | dynamic-brd | Item 7: LA 2.1 still fetches `brd-inputs` from LADMS. My 2026-12-02 code read of branch 2.1 disagrees (see section 6) |
| 2026-11-04 | dynamic-brd | Items 6, 8 and 9 (IAD outage action, Core Components 2.0 in prod, where the ownership check runs): "not important" |
| 2026-11-02 | memory history | The user decided LADMS must send `ANY` as the country before the query space is cleaned up, because the offline client has no hierarchical fallback |
| 2026-11-05 | memory history | The user asked to rewrite the resume bullet around P99 latency; asked for the prod ANY pin to be applied |
| 2026-11-20 | memory history | The user merged CR-322592380 (Prod stage for the Feature Hub pipeline); prod deployed and the prod pages loaded after about 10 minutes |

## 2 Corrections made during prep (wrong, then right)

| Wrong | Right | Found by |
|---|---|---|
| The user pins each ORCA run at workflow start | The user did this in June (CR-282482648). In August saichinu replaced the start side with the approved-version registry (CR-298718599). The user's part that still runs is the edit-side reuse | Round 1 fact-check |
| The user saves the BRD version per launch | saichinu added the slot in the workflow record; the user connected it to ACS (CR-293542477) | Round 1 |
| The user wrote the 3-layer form seeding | siyizhan wrote it; the user made the shared engine honor config defaults (CR-313155363) | Round 1 |
| The user wrote the confirm hook | Rainy wrote it; the user added the edit path and the edit and confirm gates | Round 1 |
| The user wrote the edit clone | Deepika wrote the backend clone; the user wrote the frontend edit flow | Round 1 |
| Old-version read path is "not wired yet" (no cause) | The user's own CR-307160550 removed `brdVersion` from URLs 8 days after CR-304967694 added it | Round 1 |
| "We met in the middle" on the static fallback (Q66) | The user defended it twice, then agreed with Phyllis | Round 1 |
| Q70 "outside my scope": the ANY change | The marketplace-id bug and the query space came from the user's own July code. Q70 now uses `requiredGroup` | Round 1, round 2 |
| ORCA pinning "worked cleanly" | It broke prod launch starts in IAD (gateway not there yet); vibhuvt fixed it Jul 3 (CR-286560484) | Round 1 |
| "Beta 1 to 2 seconds" was the Feature Hub API | It was the LA BRD (1,334 ms p50); feature pages are 7 ms p50 | Metrics audit |
| The query space was the ACS team's problem | It came from the user's July design (country lookups with ANY fallback, CR-292765628) | Round 2 |
| The user pinned the prod query space | Only devo was pinned (CR-318867696, CR-318867776); the prod pin is pending | User item 4 |
| "Prod ACS has 1 BRD config" | True on 2026-11-04. The prod snapshot `AcsFeatureBrdConfig-9` of 2026-11-18 lists 23 | Package file `ACSFeatureBrdConfigOfflineClient`, this pass |
| "Feature Hub pipeline has no prod stage" | True on 2026-11-04; the Prod stage deployed on 2026-11-20 | Memory history 2026-11-20 |
| "16 wire component ids" | 17 ids in `COMPONENT_ID_TO_INPUT_TYPE` on Core Components origin/2.0 789bc00 (adds `multiSelect`, among others) | Code read, this pass |
| "The brdVersion URL threading was removed" | The writing was removed. The dashboard and standalone review still read a `brdVersion` URL param and default to "1.0" | Code read, this pass |
| "Hidden fields are saved as MARKED_FOR_DELETE" | Only when the form holds a value for that key and no stored values were passed (`values[key] !== undefined`) | Code read, this pass |

## 3 Ownership facts

| Piece | Owner | Basis |
|---|---|---|
| GetPageComponents first version | Felipe Diaz (May to Jun 2025) | Prep doc |
| LA dynamic BRD: LLD and website side | Daniel Saw (sawdan) | Quip gjLrAGBjPcQN |
| LA dynamic BRD: backend provider | Hankai Xing (hankaizy) | Prep doc |
| Shared dynamic-form engine | Kyle Short (khshort) | Prep doc |
| Feature Hub dynamic configuration: LLD, ACS provider, version read at start, routing, page, lock, edit and confirm gates, Select Systems, defaultValue, requiredGroup, ANY | The user (nvchinta) | LLD signoffs, 23 merged CRs |
| ACS BRD records | The user authored them; feature owners supplied the details | User, 2026-11-04 |
| Clone replicator | Deepika (dbalam) | Prep doc, store |
| Confirm hook and review step | Rainy | Prep doc |
| Form seeding, review rendering, ACS props mapping | Siyi (siyizhan) | Prep doc |
| Approved-version registry, version slot | Sai (saichinu) | CR-298110525, CR-298718599 |
| D+P Bundle onboarding, IAD fix | Vaibhav (vibhuvt) | CR-286560484 |
| Post-launch feature adoption design | Rushikesh (rushinal) | Quip ioTvAPbu7W80 |
| Feature Hub prod plan | The user's team (DigitalCentral / LaunchAcceleration / ClientX) | User, 2026-11-04 |
| Feature Hub prod stage and prod account | The user (CR-322592380; account 391924457028) | Memory history 2026-11-16, 11-20 |

## 4 Numbers the user gave or approved

| Number | Given or approved | Note |
|---|---|---|
| End of November 2026 | Given, 2026-11-04 | Deadline for Feature Hub |
| About 7,500 feature form loads across 13 features; 7 ms p50 and 35 ms p90; about 540 test launches across 15 features; 16 features and 21 configs; about 251x | Final in prep doc v4; the user did not dispute them in the session | Approval statement: not found. The user continued to section 8 answers |
| P99 461 ms (4,053 requests, 30 days, beta) | The user asked for a P99 metric on 2026-11-05; the assistant proposed 461 ms in a resume bullet | Whether the user adopted the bullet: not found |
| 499K prod GetPageComponents calls | Prep doc; the user did not dispute | Mostly the LA BRD, not the Feature Hub page |
| 23 devo records synced to prod, 272 devo registry records | Memory history 2026-11-18/19 | |

Proposed resume bullets (prep doc, choose one): bullet 1 about config-driven BRD forms (16 features, 21 configs, about 7.5K loads, 7 ms p50); bullet 2 about versioning, edits and the ANY change. The 2026-11-05 rewrite: "Engineered a config-driven BRD rendering platform for Digital Central Feature Hub, translating Amazon Config Store schemas into versioned React forms tied to ORCA workflows, and onboarded 16 features with zero per-feature UI code at sub-500 ms P99 server latency."

## 5 Open questions still unanswered

CONFIRM items 10 to 18 from the prep doc, checked against later sessions and memory history:

| # | Question | Answer found |
|---|---|---|
| 10 | Can two confirms on the same version publish SNS twice? | Not found. Code note: `SingleSubmitLaunchInputProcessor` reads the record by version and publishes after the update; no idempotency check in the lines I read |
| 11 | Was a JSON Schema or form library discussed? | Not found |
| 12 | Was an accessibility check done on the dynamic form? | Not found |
| 13 | Did the user present the LLD on 2026-07-09? | Not found (the LLD lists attendees "ClientX Team" and signoffs rushinal, jinzhaof) |
| 14 | Team size and manager's name | Not found |
| 15 | Can the user re-run the latency analysis (compliance jump)? | Not found |
| 16 | One real disagreement or conflict the user held and committed to | Not found. The prep doc says not to invent one |
| 17 | Did beta feature launch creates fail between the devo pin (Nov 2) and the Commons fix (Nov 3)? | Partly: yes. Memory history 2026-11-03 records a beta `create-launch-input` failure for pause_and_resume / BR at 19:17:42-45 ("No workflow name in ACS ... countryCode=BR"), before CR-319209174 was live. How many and for how long: not found |
| 18 | Did the user consider a Feature Hub-only check before putting `requiredGroup` in the shared engine? | Not found |
| New | Which LA website branch serves prod BRD traffic, and does it fetch `brd-inputs`? Branch 2.1 mounts `ComponentConfigProvider` without a `pageId` on the standard dashboard and review (code read 2026-12-02); the user said yes to "LA 2.1 still fetches brd-inputs" on 2026-11-04 | Conflict; ask the user |
| New | Did the prod ANY pin CRs (CR-319956037, CR-319956126) merge, and is the Nov 10 LADMS code with ANY live in prod? | Not found |
| New | Is the `DIGITAL_CENTRAL_FEATURE_HUB` weblab dialed up in prod, and did the MCM for the Feature Hub and LA prod CRs get submitted? | Not found (draft MCM-164133830 exists, not submitted as of 2026-11-19) |

## 6 Session log

| Date | Asked | Produced |
|---|---|---|
| 2026-11-04 17:42 | Full explanation of "Dynamic BRD" as an interview speech with STAR, lessons, all question types, tech notes, critic reviews, metrics from CloudWatch, global memory of all links | Research with helper agents; draft 1; three critic rounds; prep doc `dynamic-brd.md` v3 final; memory index in `projects.md` |
| 2026-11-04 19:42 | Explain rendering from the GetPageComponents JSON, part by part, no teammate names; answers to items 1-9 | Section 4.5 (9 parts, picture, JSON example, error table, follow-ups R1-R6); section 8 answers recorded; doc v4 |
| 2026-11-02 (history) | Draft acknowledgement for ticket D571469421; send ANY before cleanup | LADMS change in a new workspace; SAM local checks; CR-318864182; devo pins |
| 2026-11-03 (history) | Debug beta create-launch-input failure (BR) | Read-only CloudWatch scan; confirmed all 13 workflow-name rows are under ANY; SAM local steps for CR-319209174 |
| 2026-11-05 (history) | P99 resume bullet; ANY pin in prod; prod CR review | Bullet with 461 ms P99; prod CRs CR-319956037 and CR-319956126 raised, waiting on approval |
| 2026-11-06 (history) | Split pause_and_resume FeatureBrdConfig into section cards | 5 mock cards, every field unchanged; local-only wiring in the dev desktop Feature Hub package |
| 2026-11-16 to 11-20 (history) | Prod account and Prod stage for the Feature Hub pipeline; gameday `onboarding_blocked` ACS flag; MCM draft | CR-322592380 merged and prod deployed 2026-11-20; ACS schema and records; CR-324135217, CR-324142860; draft MCM-164133830 |
| 2026-12-02 | This metadata pass | `00-overview.md`, `01-flows.md`, `02-session-facts.md` |
