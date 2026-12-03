#### Hop 6. Translate the components into form inputs (shared form engine)

The configuration step builds the form once with a memo: when the list is non-empty it calls the form builder, otherwise the form is undefined.

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 25 | Form builder. Runs the whole translation | Component list | Sections and default values | Order: translate, attach required groups, seed defaults |
| 26 | Section translator. Groups the fields | Components | Sections keyed by each component's section (empty string when none) | None |
| 27 | Field translator. Turns one component into one form input | One component | One form input, or nothing | Picks the input type from a map of component ids. An unknown id returns nothing and the field is dropped with no error. Children are translated recursively and marked conditional. A keyless group gets a made-up key from its header so React keys do not clash; a keyless group with no children is dropped; a collection with no collection definition is dropped |
| 28 | Required-group attacher (added October 28, 2026) | Checkboxes marked as one required group | An at-least-one-ticked rule and one group error under the last member | Applies only to checkboxes in a required group |
| 29 | Seeder (config defaults added October 14, 2026) | Sections | Default values | A group recurses; a collection seeds an empty list; a multi-select seeds its default or an empty list; a toggle and a checkbox seed false; anything else seeds an empty string. A config default wins when present |

The engine has 17 component ids in its id map (toggle, checkbox, text, textarea, number, radio, select, multi-select, group, section, collection, string translations, allowed devices, payment methods, payment method selector, unique constraints, tenant profile). When drawing, the switch has 15 cases: group, checkbox, toggle, select, multi-select, text, textarea, radio, collection, string translations, allowed devices, payment methods, payment method selector, unique constraints and tenant profile. How the number and section ids map onto those cases is not recorded. The figure 14 for input types, given by another source, is not reproduced by the code; see section 22.

What the field translator does with each JSON field:

| JSON field | Becomes |
|---|---|
| component id | The control type, from the id map |
| launch input key | The field name and the key the answer is saved under |
| header, label, description | The text on screen; the description can hold markdown |
| input options | The choices; an option with the non-standard marker gets a "Non-standard" tag |
| option layout | Radios side by side or stacked |
| validation rules | React Hook Form rules from a rule builder: required, min and max length, min and max value, a pattern, and named validators, plus an error-message getter |
| dependent-on or visible-when | One visibility node. Visible-when wins when both exist. An equals-only map is also derived for the radio renderer |
| children | Nested fields drawn inside the parent's box |
| props: default value | The starting value |
| props: hide-from-form | Kept in the form and saved, never drawn (the check is on the string "true") |
| other props | A tag, textarea height, hint text, a disclaimer note, an exception for wave sections and a message block |
| is-disabled | A read-only control |
| collection | A table of rows the client can add to |

A radio's "other" text box comes from its child: the child's dependent-on becomes "show this box only while 'other' is picked" and is drawn next to the options.

#### Hop 7. Draw the inputs

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 30 | Configuration step. Draws one form block per section and a "Save and continue" button | Built form, loading and error flags | A loader while loading; an alert ("We couldn't load this configuration. Please refresh and try again.") on error; an alert ("Unable to load the feature configuration...") with a console warning when the built form is undefined | One state at a time |
| 31 | Form step block. Wraps the dynamic form | Inputs | Inputs, plus the compliance component as children | The compliance children are added only when a compliance definition is passed in (the launch BRD does this) |
| 32 | Dynamic form. Loops over the inputs | Form context (watch, set value, clear errors), optional title and description | One drawn input per entry, keyed by launch input key or "field-" plus the index | None |
| 33 | The switch. Decides whether to draw and which control | One input | A control, or nothing | Skips a hidden input. With a visibility node it watches the fields the rule uses and evaluates it; otherwise every dependent-on pair must match (compared as strings; an unanswered field counts as false). Then it switches on the input type; an unknown type returns null. This step decides that a field is hidden |
| 34 | Group and toggle containers | A group or toggle input | A box with heading and description; each child goes back through the same switch, so nesting works at any depth | A toggle's children are visible only while it is on. An effect stashes and clears the hidden children when it is turned off and restores them when it is turned on |
| 35 | Leaf controls and design-system bindings | One leaf input | A design-system control bound to the form by name = launch input key | See the control table below |

Controls and their bindings (each wrapper uses the controller hook and the form context):

| Control | Design-system control | Value in | Value out | Error and disabled rule |
|---|---|---|---|---|
| Radio | Radio button group (with descriptions: radio buttons plus an "other" text input) | Option value string | Option value string | Disabled when the component is disabled |
| Checkbox | Checkbox | Boolean | Boolean, saved as "true" or "false" | Group error shown once under the last member of a required group |
| Toggle | Toggle | Boolean | Boolean, saved as "true" or "false" | Children shown only while on |
| Text | Input | String | String | Error text from the rule builder |
| Textarea | Textarea | String | String | Row count from a prop |
| Select | Searchable select | Option value string | String | Error text from the rule builder |
| Multi-select | Select with several values | Serialized list string | Serialized list string | Parsed from stored text on load |

A new control type needs three engine changes: map the id, add a switch case and control, and make save convert its value. If the control also comes from the config store, the config schema and the back-end mapping need it too.

Collection sub-flow (a table of rows):

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| a | Seeder. Starts the list empty | Collection input | An empty list in the form | A collection without its definition is dropped at translation |
| b | Collection control. Draws one row of inputs (input, textarea or select) with an add button and a delete button | The list | Rows | The add button inserts a row after the clicked row; the first row's delete button is shown only when configured |
| c | Validation | Row values | Errors per input | Same rule builder as other inputs |
| d | Save-payload builder. Has its own collection builder | The list | One string (the serialized list) under the launch input key | Saved as a single string |
| e | Hydrate step. Parses the string back | Saved string | The list | A parse failure is not recorded |

Design reasons: the portal already used React Hook Form in the launch platform and in shared controls, it has built-in rules (required, pattern), and its watch function gives live show and hide. The JSON is the API's shape and the form input is the shape the controls need, so one translation step keeps the controls simple and lets a static list and the API list share the same controls.

#### Hop 8. The client edits

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 36 | React Hook Form. Holds all values | Typed answers | Updated values | Each field re-reads its gate through watch, so a follow-up question appears when its parent answer matches (free trial = yes shows the days question; days = other shows a text box) |
| 37 | Dependent-on rule (used by config records today) | Parent key and value | Show or hide | Equals only. Compared as strings. An unanswered parent counts as false |
| 38 | Visible-when rule (supported by the shared engine since August 2026; not mapped from config records) | A tree of conditions | Show or hide | AND/OR nodes with the operators equals, not equals, in and greater than |
| 39 | Toggle stash | Toggle turned off or on | Children cleared and kept aside, or restored | The stash lives in the form state of the page |
| 40 | Checkbox group hooks | Checkbox changes | A revalidation and the required-group error | Shows the required-group error once per group |

#### Hop 9. Save

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| 41 | Configuration step, Save. Validates | The form | Stops with the first error focused, or continues | Triggers every rule at once (required, lengths, pattern, named validators, required group). Hidden fields are not drawn, so they are not checked |
| 42 | Save-payload builder (commons library). Walks the same component tree with the current values | Components, values | A partial map of launch input key to string | A field's visibility is its explicit gate, else its parent's (a toggle or checkbox reveals children only when on). A hidden keyed field is saved as the "marked for delete" value only if the form holds a value for that key and no stored values were passed. Boolean ids are saved as "true" or "false". A multi-select and a collection save a serialized list. Everything else saves as a string |
| 43 | Update hook and facade. Send the call | Launch id, version (URL version or "1.0"), answers | PATCH update-launch-input with a launch-id header | All values are stringified. A validation error handler maps errors. The hook throws on a null or failure status |
| 44 | Gateway and console activity (as hop 3b) | The PATCH with the launch-id header | Calls the shared update handler | The launch id must be in the header because the authorizer cannot read the body |
| 45 | Update handler. Routes the request | The request | The single-launch processor | Exactly one of launch id or wave id must be present, not both; a launch id needs a version; a wave version is valid only with a wave id. Any other mix is an invalid-input error. A wave id goes to the multi-country processor |
| 46 | Single-launch update processor. Reads the record and validates | Launch id, version, answers | The existing record and a validation verdict | A bad id or version is an invalid-input error. The validator compares each answer with the stored value: unchanged answers are skipped, answers marked for delete are skipped, changed answers go to a set of registered validators that run in parallel on the inputs they apply to. Any failed validator throws a client-input-validation error carrying the error map |
| 47 | Update data-access step. Merges and writes | The record and the answers (also task outputs, documents, acceptance-test inputs, audit inputs, selected tasks) | The record written back whole to the launch-input table | A changed answer overwrites the stored one; an answer equal to the stored one is ignored; an answer marked for delete removes the key. Selected tasks replace the stored value instead of merging. Documents must have no negative version and no duplicate type and version. Any failure is a dependency-failure error |
| 48 | Update processor. Answers | Write result | Status SUCCESS | The record version does not change on update |
| 49 | Write-through cache (browser) | Sent answers | The cached get-launch-input entry rewritten with the new answers and a refreshed TTL; marked keys deleted from the cache | A filter runs twice: the first pass lists the keys sent, the second removes protected sentinels. Without this a reload would show pre-save answers |
| 50 | Advance | Save result | Optimistic "feature requirements complete" status; navigation to select systems | On error a warning toast appears and the answers stay |

Save is a partial update, so repeating it is safe.

Select-systems step (a second page-components call):

| # | Part and job | Input | Output | Rule or condition |
|---|---|---|---|---|
| a | Select-systems step. Fetches its page | The select-systems page id, launch id, launch version | A component list | Uses a local data hook with its own 10-minute TTL and sends no BRD version |
| b | Select-systems provider (back end). Returns the list of systems | The aggregated launch map | One component whose props carry the task list | The task list is the first component's props (positional, as in the launch BRD) |
| c | Select-systems step, Save. Saves the chosen tasks | The chosen systems | An update-launch-input call with selected tasks and the selective-system flag | The update replaces the stored selected tasks. After save the page moves to review. The exact answer keys are not recorded |

