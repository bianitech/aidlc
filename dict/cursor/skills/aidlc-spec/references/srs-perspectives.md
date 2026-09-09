# 1. Core principle: SRS is a product specification, not a code specification

An SRS must describe **the product that users experience**, not how developers implement the product.

Prioritize describing:

* What users see.
* What users can do.
* How the system responds from the user's point of view.
* What content, states, and messages are displayed.
* What conditions cause the UI to change.
* Different behaviors users can observe.
* Limits or rules that directly affect the experience.

Do not include implementation details in the SRS if they don't change behavior that users can observe.

This is the most important principle when reverse-engineering from source code: **do not mechanically convert source code into SRS language**.

All information taken from code must be transformed from:

> implementation → behavior → user-facing requirement

rather than:

> implementation → copied directly into the SRS.

---

# 2. The "can the user understand this?" check

Before inserting a sentence into the main content sections of the SRS, ask yourself:

> "Can an ordinary user understand this sentence?"
>
> "Can the user see, know about, or infer this concept from the product?"

If the answer is no:

* Do not put the term into the SRS as-is.
* Convert it into a description of behavior or result that users can see.
* If it cannot be converted into user-facing behavior and is not necessary for the requirement, remove it.

The SRS must prioritize **readability, conciseness, and directness**.

If a requirement can be expressed in one simple sentence without losing any meaning, do not expand it into a complex paragraph.

Do not add technical explanations just to show how the system is implemented.

---

# 3. Boundary between user-facing content and internal implementation

Fields that describe requirements/behavior such as:

* Rule
* Main Flow
* Behavior
* Value
* Desc
* Note
* Expected Result
* Preconditions
* Postconditions
* Acceptance Criteria
* Definitions

must be written from the product/user perspective.

Do not use in these fields:

* class names
* method/function names
* variable names
* constant names
* internal enum/value names
* internal state names
* config key names
* resource key names
* internal API/service names
* analytics event names
* database field names
* implementation mechanism names
* internal component/framework names

General example:

Wrong:

> Value: `userStatus`

Correct:

> Value: Account status

Wrong:

> When `status = ACTIVE`, call `refreshData()`.

Correct:

> When the account is active, the screen displays the full corresponding information.

Wrong:

> Use `debounce` to avoid sending too many requests.

Correct:

> When the user interacts continuously, the system only processes after the user stops.

---

# 4. Do not copy state/enum names from code

When source code has internal state/enum/value, it must be converted to the **label or state that users actually see**.

Example:

Wrong:

> When state is `ON_AIR`.

Correct:

> When the program is broadcasting, display the "NOW ON AIR" status.

If users don't see the enum value, that enum value must not be used as a business term in the SRS.

If the UI has an actual label, prefer to use that UI label.

---

# 5. Do not use data field names as Value / Desc

The SRS describes **the meaning of data**, not the field name.

Wrong:

* `title`
* `nickname`
* `artistName`
* `userId`
* `roomName`

Correct:

* Song name
* Username
* Artist name
* User ID
* Room name

This rule applies to all data fields, even when the field name is very clear to developers.

---

# 6. Convert config values and technical values to actual values

If source code has:

* timeout
* threshold
* buffer
* limit
* interval
* retry count
* duration
* maximum/minimum
* number of items
* time period

and that value affects user behavior, the SRS must describe the **actual value**.

Example:

Wrong:

> Maintains the state in `afterglowBuffer`.

Correct:

> Maintains the state for 10 minutes.

If the value can be configured by business/user/admin/artist, it can be written as:

> Maintains the state for 10 minutes (configurable).

No need to include the config variable name or describe which code layer is responsible for configuration.

The goal is for the SRS reader to know **how the product behaves**, not **where the code gets that value from**.

---

# 7. Technical terms must be converted to observable behavior

Do not use implementation terminology when that term is unnecessary for the SRS reader.

Examples:

* `debounce` → "Only processes after the user stops interacting."
* `optimistic update` → "The change is shown immediately after the user acts."
* `FIFO` → "When the limit is exceeded, the oldest item is removed first."
* `force refresh` → "Data is reloaded immediately."
* `parse` → "The system reads and displays the data."
* `cache` → "Previously loaded information is shown again faster." — only if this is actually behavior users notice.
* `retry` → "If the action hasn't succeeded, the system automatically tries again." — only if users can observe or are affected.
* `pagination` → "Users can load more data."

Only retain technical terminology if:

1. Users/business actually know or need to know the term; or
2. It is common technical terminology necessary to specify the requirement; or
3. The term has been clearly defined in Definitions.

Do not use technical terminology just because the source code uses it.

---

# 8. Code references must be separated from SRS content

Reverse-engineering requires traceability, but traceability must not pollute the requirement.

Apply the mandatory rule:

> **Code references may only appear in the Source field and reference appendices. All other fields must be clean of implementation detail.**

The `Source` field is allowed to contain:

* class names
* method names
* module names
* resource names
* component names
* file paths
* code references

But Source should be concise — just enough for a developer to trace back.

Do not copy an entire method signature or long source code into the SRS.

Example:

> Source: `OnAirViewModel`

rather than:

> Source: `fun updateOnAirState(currentTime: Long, ...) { ... }`

---

# 9. Technical Appendix is allowed to contain code references

Sections serving developers/localization/traceability may keep technical information.

Examples:

* Source of Truth
* Code References
* Message Catalog
* Resource Key Mapping
* Resource Key ↔ UI Text
* API Reference
* Technical Mapping
* Traceability Matrix

These sections must be clearly identified as **technical reference documents**, not behavior description sections for users.

Example:

> Message Catalog: `MSG_LOGIN_001` → "Please log in."

is allowed in an appendix.

But in Behavior you must not write:

> Display `MSG_LOGIN_001`.

You must write:

> Display the message "Please log in."

---

# 10. Internal IDs and Error Codes

Traceability IDs are allowed to be kept as-is:

* E-code
* MSG-xxx
* Requirement ID
* Screen ID
* Rule ID
* Internal reference ID

However, **the description accompanying the ID must be in user-facing/business-facing language**.

Wrong:

> E0202 → `NOT_PREMIUM_USER`

Correct:

> E0202 → Displayed when the account does not meet Premium requirements.

IDs are just lookup codes; internal codes must not replace behavior descriptions.

---

# 11. The UI is the source of display language

When the SRS describes text, labels, states, or content displayed in the UI:

* Prefer the actual text shown in the UI.
* Do not arbitrarily translate or change wording if the requirement must reflect the current UI.
* The original language (English/Japanese/Korean/...) may be kept if that is the actual display text.
* Do not replace UI text with resource key names.

Example:

Wrong:

> Display `STATUS_ON_AIR`.

Correct:

> Display "NOW ON AIR".

---

# 12. Consistent language

The SRS must prioritize the language of the SRS being created, natural and easy to understand.

If there is an English term but a clear way to express it in the SRS's language, use the target language.

Examples:

* player card → music player
* bottom sheet → options panel / selection sheet
* audience → viewers / audience

However:

* Keep the actual text displayed in the UI.
* Technical terms in common use may be kept if necessary.
* Retained terms should be defined in Definitions if they have business meaning or could cause confusion.

Do not mechanically translate if it makes terminology harder to understand.

---

# 13. Do not describe mechanisms when describing Platform Differences

When there are differences between iOS, Android, Web, or other platforms, only describe **differences that users can observe**.

Wrong:

> Android uses removeAt(0), iOS appends to the array.

Correct:

> Android displays up to 1,000 comments; when the limit is exceeded, the oldest comment is removed.

Platform-specific requirements must answer:

> "What do users on this platform see differently?"

not:

> "How is the code implemented differently on this platform?"

---

# 14. Do not add implementation details to NFR if users can't perceive them

NFR is not a place to dump every metric extracted from source code.

Only keep an NFR if:

1. Users directly perceive it; or
2. It affects the quality of the experience; or
3. It is a genuine business/compliance/security requirement that needs to be specified.

Example:

Wrong:

> Timer runs every 200ms.

Correct:

> The progress bar updates smoothly, with no perceived jitter or lag.

Wrong:

> Audience count is updated every 60 seconds.

If users actually need to know:

> Viewer count is updated periodically.

If the 60-second frequency is not a requirement and doesn't create behavior that needs testing, it doesn't need to be in the SRS.

---

# 15. Security, logging, analytics must be described by purpose

Do not add security/logging/analytics implementation details to the SRS if users don't need to know them.

Wrong:

> The request must include the X-Signature header and use the SHA-256 algorithm.

Correct:

> Only authorized applications can access the data.

Wrong:

> Send the `screen_view` event to analytics.

If this is not a product requirement, remove it from the SRS.

If analytics has a business purpose that needs to be specified, describe the purpose instead of the implementation:

> The system records feature usage to support reporting.

---

# 16. Distinguish "doesn't exist", "not yet implemented", and "exists"

When analyzing source code + wireframes + requirements, clearly distinguish:

* Exists in design and exists in implementation.
* Exists in design but not yet implemented.
* Exists in implementation but not in design.
* Does not exist.

If an element appears in the wireframe but hasn't been implemented, say it directly:

> Present in the wireframe but not shown in this phase.

Do not explain using implementation details such as:

* code is commented out
* method not yet called
* field doesn't exist
* component not yet injected
* API hasn't returned the field

That information should only appear in Source/Technical Appendix if traceability is truly needed.

Do not turn an implementation gap into a fictitious behavior.

---

# 17. Do not infer behavior from code without sufficient evidence

Reverse-engineering must distinguish:

* Confirmed behavior.
* Behavior inferred from multiple sources.
* Undetermined behavior.

Do not convert an implementation detail into a requirement without evidence that it is a product behavior.

If source code, UI, and documentation conflict:

1. Prioritize the source designated as the source of truth.
2. If not yet determined, keep the requirement at the level of behavior that has evidence.
3. Mark the unclear point as needing confirmation.
4. Do not fabricate behavior to fill gaps.

---

# 18. Separate "what" from "how"

A good requirement should answer:

> What does the product do?

not:

> How does the code do it?

Example:

Not good:

> When the `onPlaybackStateChanged()` callback is called, the ViewModel updates the state and notifies the observer.

Good:

> When the playback state changes, the UI updates to reflect the new state.

Not good:

> Data is fetched via API X then parsed into model Y.

Good:

> When the screen opens, the system loads information and displays it to the user.

Only describe "how" when the method of implementation **is itself a requirement** or directly affects behavior that needs to be tested.

---

# 19. Every requirement must be testable from the product perspective

When writing Rule/Behavior/Acceptance Criteria, prefer sentences that can be verified by a UI action and observation.

Good:

> When the user taps "Send", the comment content appears in the list.

Good:

> When more than 100 characters are entered, the user cannot enter any more characters.

Not good:

> The `sendComment()` method returns success then appends the item to the list.

A requirement should help QA answer:

> "What do I need to do and observe to know this requirement is correct?"

---

# 20. Do not over-explain

The SRS must be complete but not verbose.

When a behavior can be written as:

> "When X, the system displays Y."

prefer that form.

Do not expand it into multiple sentences explaining:

* implementation reasons
* architecture
* lifecycle
* data flow
* object relationships
* framework behavior

unless these are genuinely requirements.

Goal:

> **As short as possible, without losing information needed to understand and test the behavior.**

---

# 21. Prefer consistent business terminology

If the same concept appears in multiple places, use the same name.

Do not let the same concept be called:

* organizer
* host
* broadcaster
* streamer

unless they are actually different concepts.

Once a standard business term is established, use it consistently throughout the entire SRS.

Definitions must be the place where the meaning of important business terms is established.

---

# 22. Rules for handling Source when reverse-engineering

When a requirement is inferred from source code, the internal process should be:

1. Read the implementation.
2. Identify the actual behavior.
3. Identify the trigger condition for that behavior.
4. Identify the result that users can observe.
5. Remove implementation details.
6. Write the requirement in user-facing language.
7. Put code references in the Source field separately.
8. Verify that all fields except Source no longer contain code terminology.

Do not directly copy the source code structure into the requirement structure.

---

# 23. Final rule: User-facing Cleanliness

Before finalizing the SRS, perform one full audit of all content.

Check user-facing fields for any remaining:

* class names
* method names
* variable names
* constant names
* internal enum/value names
* config key names
* resource key names
* API names
* service names
* framework/component names
* implementation mechanism names
* unnecessary technical terminology
* internal metrics that don't create an experience
* architecture/code explanations
* data field names in place of data meaning

If any are found:

> Convert them to behavior/values that users can understand, or remove them if unnecessary.

Also verify:

* Is the sentence as concise as possible?
* Can a user who doesn't know the code understand it?
* Can QA test the behavior from the UI?
* Are config values expressed as actual values?
* Are states described with the label/state users see?
* Are platform differences described in terms of experience?
* Does the NFR actually create an effect users can perceive?
* Have technical contents been moved to Source/Technical Appendix?

---

# 24. Mandatory rule on content partitioning

Apply the following rule throughout the entire skill:

**User-facing sections**

Rule / Main Flow / Behavior / Value / Desc / Note / Expected Result / Acceptance Criteria / Definitions

→ Describes only product behavior, business meaning, and information users need to understand.

**Traceability / Technical sections**

Source / Code Reference / Technical Appendix / Message Catalog / Resource Mapping / Traceability Matrix

→ May contain code references, resource keys, API references, or technical information necessary for developers.

Mandatory rule:

> **Code references may only appear in the Source field and reference appendices. All other user-facing fields must be clean of implementation detail.**

---

# 25. Rules for updating IDs and Cross-references

If removing a requirement/item with an ID:

1. Remove that item from the SRS.
2. Renumber IDs if the document's convention requires sequential IDs.
3. Update all cross-references pointing to the old ID.
4. Re-check all mapping tables, dependencies, and traceability.
5. Do not leave "orphaned" IDs or references to deleted items.

ID updates must be applied consistently throughout the entire document.

---

# 26. Priority rules when sources conflict

When source code, wireframes, designs, requirements, or other documents provide conflicting information:

* Do not automatically prioritize source code just because you're reverse-engineering.
* Determine the source of truth based on the project context.
* Clearly distinguish "intended design" from "behavior currently being implemented".
* If the SRS is describing current behavior, reflect the actual behavior.
* If the SRS is describing target requirements, reflect the target requirement.
* If there is insufficient information to determine, do not infer and mark the ambiguity as needing confirmation.

---

# 27. Output quality standard

An SRS meets requirements when:

* Users/business can read and understand it without knowing the code.
* QA can use the SRS to identify behavior to test.
* Developers can still trace requirements back to source through Source/Technical Appendix.
* No implementation terminology appears in user-facing sections.
* Values and states are described in a way users understand.
* Limits, timeouts, thresholds... are expressed as actual values when they affect behavior.
* Platform differences are described in terms of experience.
* NFRs focus on actual user impact rather than internal metrics.
* Content is concise, direct, and not over-explained.
* Business terminology is consistent.
* No requirements are inferred without evidence.

Treat the following as the **invariant throughout the entire skill**:

> **The SRS describes WHAT the product provides for users and HOW users experience it; the Source/Technical Appendix describes WHERE/WHY in the code for traceability.**
