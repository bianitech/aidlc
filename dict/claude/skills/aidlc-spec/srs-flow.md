# SRS Flow — SRS Creation and Update Workflow

> This file contains the complete SRS process. Read by `SKILL.md` when routing into SRS mode.

---

## Core Principles — SRS is a product specification with a reading flow

**Invariant throughout the entire SRS:**

> SRS describes WHAT the product provides for users and HOW users experience it.
> Source / Technical Appendix describes WHERE/WHY in the code for traceability.

**SRS is not a collection of independent tables.** SRS is a product specification with a reading flow that explains from business need to user experience and system behavior. The reader must be able to follow a requirement from Customer Request → Scope → Product Function → BR → UI → FR without needing to jump back to multiple sections.

### Standard reading flow

SRS is organized from overview to detail, allowing readers to answer questions in natural order:

```
Customer Request        ← What does the customer want?
      ↓
Scope / Impact          ← What is affected?
      ↓
Main Product Functions  ← What are the main functions?
      ↓
Supporting Information  ← How to access and background conditions?
(Navigation, Auth, Definitions...)
      ↓
Business Rules          ← What business rules govern?
      ↓
UI Specification        ← How is the UI presented?
      ↓
Functional Requirements ← How does the system process it?
      ↓
Additional Notes / NFR / Open Questions
```

### Required content partitioning

**User-facing sections** — Rule / Main Flow / Behavior / Value / Desc / Note / Expected Result / Acceptance Criteria / Definitions
→ Describes only product behavior, business meaning, and information users need to understand.

**Traceability sections** — Source / Code Reference / Technical Appendix / Message Catalog / Resource Mapping
→ May contain code references, resource keys, API names, implementation details for developers.

**Mandatory rule:** Code references may only appear in the `Source` field and technical appendices. All other user-facing fields must be clean of implementation detail.

### Rules when reverse-engineering

When extracting information from source code, the mandatory internal process is:

```
implementation → behavior → user-facing requirement
```

Do not copy directly:

| Implementation detail | Convert to |
|----------------------|------------|
| Class / method / variable / constant name | Observable behavior or user-visible result |
| Internal enum / state (`ON_AIR`, `ACTIVE`...) | Actual label/state displayed in the UI |
| Data field name (`userId`, `roomName`...) | Data meaning (User ID, Room Name) |
| Technical term (`debounce`, `FIFO`, `cache`...) | Observable behavior ("only processes after the user stops interacting") |
| Config value (`afterglowBuffer`, timeout...) | Actual value if it affects behavior ("10 minutes") |
| Analytics event / API endpoint / config key name | Business purpose, or omit |

**8 steps when writing a requirement from source code:**

1. Read implementation → identify actual behavior (do not assume)
2. Identify the trigger condition for that behavior
3. Identify the user-observable result
4. Remove all implementation detail
5. Write the requirement in user-facing language
6. Place class/method references in the `Source` field
7. Verify: all fields except `Source` are free of code terminology
8. If behavior cannot be determined from code → mark `[PROVISIONAL]` + OQ, do not fabricate

### "Can the user understand this?" check

Before inserting information into a user-facing field, ask:

> "Can an ordinary user understand this sentence?"
> "Can the user see, know about, or infer this concept from the product?"

If no → translate it into observable behavior or user-visible result, or remove if unnecessary.

---

## Scope

- **Input:** URD, mockup/wireframe, user story, ticket, or a business description from the user.
- **Output:** File `docs/specs/{spec-name}/SRS.md` for 1 screen/feature.
- **Unit:** Each skill run = 1 SRS file for 1 screen/feature.

## Supporting Flow Files

This skill has 3 supporting flow files for deeper analysis, **read when needed**:

| File | Purpose | Triggered when |
|------|---------|----------------|
| `./references/srs-extended-flows/elicit-flow.md` | Elicitation techniques + context ledger for STEP 0-1 | **Always read** — enriches STEP 0 and STEP 1 |
| `./references/srs-extended-flows/data-model-flow.md` | Detailed data modeling | The screen has ≥ 3 complex entities, a state machine, or the user requests it |
| `./references/srs-extended-flows/nfr-flow.md` | Writing detailed NFRs with metrics | The domain requires compliance, the screen is on a critical path, or the user requests it |

**Usage rules:**
- `elicit-flow.md` always applies — it's a mandatory extension of STEP 0 + STEP 1
- `data-model-flow.md` and `nfr-flow.md` are optional — activate only when trigger conditions are met

---

## Template

Use the template at `./templates/SRS.md` (relative path from SKILL.md) in this skill's directory.

### Frontmatter

When creating the output file, replace the placeholders in the frontmatter:

| Placeholder | Value |
|-------------|-------|
| `{screen / feature name, kebab-case}` in `name:` | Output name, kebab-case format, following the existing pattern in the template (e.g., `srs-login-screen`) |
| `{One-sentence summary...}` in `description:` | A short one-sentence description of this specific output's scope/purpose |
| `{Document path / URL}` in `based-on:` | Path or URL of the source input document |
| `{username}` in `author:` | Determined in order: `git config user.name` → OS username (`whoami` / `$USER`) → name from context |
| `{YYYY-MM-DD}` in `created-at:` | Current date (format `YYYY-MM-DD`) |
| `version:` | **Create (new):** inherit the exact `version` value from the template. **Update (edit):** bump per Semantic Versioning — Patch: typo/formatting; Minor: adding/editing items; Major: major structural changes. |
| `reviewer:` / `reviewed-at:` | Leave blank (the reviewer fills these in) |

---

## Automatic mode detection — DO NOT ASK the user

When SRS mode activates, **automatically** determine create vs edit:

1. Determine `{spec-name}` (kebab-case slug) from the screen/feature name.
2. Check whether `docs/specs/{spec-name}/SRS.md` exists.
   - If it **doesn't exist** → **Create** mode → start the 5-step workflow (STEP 0 → STEP 4)
   - If it **already exists** → **⚠️ EDIT MODE — STOP. Read the "Edit Mode" section at the end of this file immediately. Do not continue with the 5-step workflow.**

DO NOT ASK the user "create new or edit". Auto-detect. If the user explicitly requests (e.g., "recreate from scratch") → follow their request.

---

## Red Flags — STOP IMMEDIATELY if violated

If you're doing ANY of the following → **STOP. Go back to the skipped step.**

**A — Process:**
- Asking the user "create new SRS or edit" — must auto-detect by checking the file system
- Writing SRS content before completing STEP 0 + STEP 1
- Asking the user about domain or scope — auto-determine via detect/default/assumption
- Asking the user about each unclear point in STEP 1 instead of putting it in Open Questions
- Skipping brainstorm because "the input is already clear enough"
- Creating a BR before performing Requirement Consolidation (STEP 1B)
- Skipping STEP 2 — SRS Flow Design — and writing SRS directly from STEP 1

**B — Content:**
- Filling in information the user hasn't provided without marking it `[ASSUMPTION]`
- Writing an FR with only a 1-line description, no numbered Main Flow steps
- Writing a vague BR/NFR with no specific condition or metric
- Skipping the error/alternative path for an FR
- A UI Component whose Behavior doesn't point back to an FR-ID
- A Validation without an Error Message ID
- Output that doesn't match the template's 8-section structure
- Using banned phrases (anti-slop) instead of replacing them with concrete descriptions
- Combining multiple screens/features into 1 SRS file
- Skipping section 7 (Open Questions) when unclear points remain
- Overwriting an existing SRS file without notifying the user
- Writing an FR that contains implementation detail (framework name, "use React", "query MySQL", "call function X")
- A UI field has a range/limit but no corresponding validation in the Validations section
- Grouping multiple sub-elements (e.g., thumbnail, title, date) into the Value of a single UI-NN instead of creating separate UI-NNs for each element with its own Desc/Format/Behavior
- The Format field contains CSS/visual style (colors, padding, border-radius...) — Format is for data format only
- A BR or FR has no Source
- A user-facing field (Rule, Behavior, Desc, Value, Note, Main Flow) contains class/method/variable/constant/enum/internal state names, API/service names, config keys, or implementation mechanisms
- Value describes data using a technical field name (`userId`, `roomName`, `artistName`...) instead of business meaning (User ID, Room Name, Artist Name)
- Internal enum/state used as a business term in a requirement (e.g., state = `ON_AIR`) instead of the actual label/state users see (e.g., "on air")
- A timeout/threshold/limit value that affects user behavior is described by variable name instead of the actual value
- An NFR contains internal metrics users don't perceive (e.g., "timer runs every 200ms", "audience count updates every 60 seconds")
- Platform difference describes how implementation differs instead of how user experience differs
- Code reference appears in fields other than Source (in Main Flow, Rule, Behavior, Desc, Value...)
- An error/message ID (ERR-NNN, MSG-xxx...) uses an internal enum/constant name instead of user-facing language (e.g., `NOT_PREMIUM_USER` instead of "Account does not meet Premium requirements")
- UI text replaced by a resource key name (e.g., `STATUS_ON_AIR` instead of "NOW ON AIR")
- Security/logging/analytics described by implementation mechanism instead of business purpose
- An element visible in the wireframe but not yet implemented is explained by an implementation gap ("code is commented out") instead of describing the actual state ("not shown in this phase")
- Converting implementation detail into a requirement without evidence of actual behavior
- BR is tightly coupled to a single event/UI/FR/flow, or created solely to have a reference ID
- BR lists all detailed cases or contains specific triggers/events from an FR
- **BR split into multiple BRs solely because of multiple options, states, or cases of the same business requirement**
- **Not performing Requirement Grouping (STEP 1B) before creating BRs**
- **Repeating a requirement in multiple sections instead of placing it in the correct section and referencing it**
- **Placing supporting information (navigation, auth, definitions) into BR or FR**
- **Placing detailed FRs into the Product Functions section instead of listing only high-level functions**
- FR only states "process according to BR-xxx" without describing the case and specific behavior
- Definitions contains business logic, FR, processing conditions, or validation rules instead of term definitions
- Definitions substitutes, translates, or renames a keyword from the input without clear justification
- Screen Flow describes UI interactions within a screen (clicking buttons, selecting dropdowns, entering data) instead of navigation between screens/pages
- Screen Flow duplicates content that belongs in UI > Behavior

**C — Files & IDs:**
- `Reference / Image` for a Wireframe is not a markdown link/image pointing to the file already copied into `docs/specs/{spec-name}/wireframes/`
- Wireframe HTML was provided but the AI did not inject `data-component-id` and did not run `mark_component_ids.py`
- Copying the original HTML wireframe file to `docs/specs/{spec-name}/wireframes/` — only `{wireframe}_marked.html` is allowed there
- UI Component IDs are not sequential — must be assigned top-to-bottom, left-to-right, in one pass
- Deleting a requirement/item with an ID without updating cross-references that point to that ID — do not leave "orphan" IDs

---

## Marking UI Component IDs in Wireframes

When the user provides a wireframe file, the skill **processes it automatically** — no confirmation needed:

1. **HTML:** AI injects `data-component-id` → runs `mark_component_ids.py` → **only copies the `{name}_marked.html` file** into `docs/specs/{spec-name}/wireframes/`. The original HTML file is not copied.
2. **Other formats:** Copy the original file into `docs/specs/{spec-name}/wireframes/`, show a manual marking guide.
3. **`Reference / Image`** in the Wireframe section always points to the copied file, using the correct markdown syntax:
   - Images (png, jpg, gif, svg, webp): `![Desc](wireframes/filename.ext)`
   - HTML: `[{name}_marked.html](wireframes/{name}_marked.html)`
   - Other formats (pdf…): `[filename.ext](wireframes/filename.ext)`

### HTML wireframe — Automated process

**Step 1 — Assign UI Component IDs first:**

Before injecting into HTML, the AI must complete the UI Components list in the SRS with all IDs fully assigned. Numbering rules:
- Traverse the wireframe **top-to-bottom, left-to-right** (document order).
- Assign `UI-NN` sequentially — no gaps, no reusing old numbers.
- Only one pass; **do not add IDs after the list is finalized**.

**Step 2 — Inject `data-component-id` into the original HTML:**

The AI reads the HTML file at its original location, adds the `data-component-id="UI-NN"` attribute to each matching element, then **overwrites the original file**. **Do not copy the original file to `docs/specs/{spec-name}/wireframes/`.**

```html
<input  data-component-id="UI-01" type="email" placeholder="Email" />
<button data-component-id="UI-05">Register</button>
<div    data-component-id="UI-03" class="avatar">...</div>
```

**Step 3 — Run the marking script:**

```bash
python3 <skill-dir>/scripts/mark_component_ids.py \
  {original-wireframe-path}/{wireframe}.html \
  docs/specs/{spec-name}/wireframes/{wireframe}_marked.html
```

- Requires: `pip install beautifulsoup4`

### Other wireframe formats (IMAGE, Figma, PDF…)

Copy the file to the output directory, then show the message:

> ⚠️ **Wireframe is not HTML — manual marking required**
>
> Please mark UI Component IDs directly on the wireframe:
> - **Figma:** Use annotations or sticky notes, label `UI-NN` on each component.
> - **IMAGE:** Use an image editor (Preview, Canva, Photoshop…) to add a text label `UI-NN`.
> - **PDF:** Use Adobe Acrobat or a PDF annotation tool to add `UI-NN` annotations.

---

## Workflow — 5 steps

```
STEP 0 ──→ STEP 1 ──────────────→ STEP 2 ──→ STEP 3 ──→ STEP 4
  │           │                      │           │           │
GATE 0     GATE 1                 GATE 2     GATE 3     GATE 4
(context + (brainstorm +          (outline   (content   (output
 customer    req.consol.)          ready)     quality)   quality)
 req.)
```

---

### STEP 0: Receive input & determine context

> **MANDATORY.** Read `./references/srs-extended-flows/elicit-flow.md` Phase 1 to perform structured context extraction.

- Read and classify the input (Rich / Medium / Lean / Insufficient — see elicit-flow Phase 1.1).
- **Screen/feature name:** Infer from input → inform the user. If it cannot be determined → this is the **ONLY question** permitted.
- **Domain:** Detect from input → inform only, do not ask for confirmation. If not detected → use `general`.
- **Scope:** Infer the in/out-of-scope boundary. Ambiguous points → `[ASSUMPTION]` + OQ. Do not ask the user.
- **Customer Request:** Identify the core need or change the customer is requesting. Use business language — not implementation detail.
- **Requirement Candidates:** Create a preliminary list of main requirements from the input. **Do not classify BR/FR at this step** — only list what is requested.
- **Source conflict:** When source code, wireframe, design, and documentation conflict → determine the source of truth based on project context. If not determinable → prioritize behavior evidenced by multiple sources, mark `[PROVISIONAL]`, add to OQ. Do not automatically prioritize source code just because you're reverse-engineering.
- **Context Ledger:** Initialize the trace table per elicit-flow Phase 1.2. Feed into the `Source` field of BR/FR.

**GATE 0:** Screen/feature name determined. Domain = detected or `general`. Customer Request clear. Requirement Candidates present. Scope = inferred. Ledger initialized.

---

### STEP 1: Brainstorm, Clarify & Requirement Consolidation

> **MANDATORY.** Do not skip even if the input "seems clear enough". Read `./references/srs-extended-flows/elicit-flow.md` Phase 2.

#### 1A — Structured analysis

- **Actors** (Phase 2.1): Classify Primary / Secondary / External system / Timer + source traceability.
- **Entities & Data** (Phase 2.2): CRUD behavior per entity. If ≥ 3 entities with a state machine → activate `./references/srs-extended-flows/data-model-flow.md`.
- **Uncertainty** (Phase 2.3): Classify `assumption` / `provisional` / `missing`. Tag `[ASSUMPTION]`/`[PROVISIONAL]`. `missing` → placeholder `Missing - OI-###` + mandatory OQ.
- **Glossary** (Phase 2.4): Feed directly into SRS section 1.5 Definitions. Write terms in the language of the SRS being created; preserve actual UI text even if in a different language than the SRS. Do not mechanically translate if it makes terms harder to understand. A business concept uses only one name throughout the document.
- **Pre-generation Checklist** (Phase 3): Verify conditions met → fill gaps via inference if needed.
- **Rare exception:** If the input is so insufficient that no business logic can be inferred at all → ask for clarification.

#### 1B — Requirement Consolidation

**Mandatory before writing any BR.** Collect and group all requirement candidates from STEP 0:

1. Collect all requirements from user request, URD, ticket, mockup, and related sources.
2. Identify the main business goal or change each requirement represents.
3. Group details that serve the same goal into the same requirement group.
4. Identify options, states, cases, and conditions belonging to each requirement group.
5. Identify which details need to be specified in FR, UI, or Validation.
6. Only create a separate requirement group when it is truly an independent business requirement.

**Internal output (do not write into SRS):**

| Requirement Group | Main Goal | Included Details | Will go to |
|-------------------|-----------|------------------|------------|
| RG-001 | | (options, cases, states) | FR/UI/Val |

**Principles:**
- Multiple requirements serving the same goal → 1 group → 1 BR.
- Multiple options/states of the same setting → 1 group, details go to FR.
- Only split when there is a genuinely distinct business goal.

> Perform internally — do not present the Requirement Group table to the user. Proceed to STEP 2 once groups are determined.

**GATE 1:** Actors, entities, glossary determined. Uncertainty classified. Requirement Groups defined. No main requirement has been split into multiple groups without justification. Checklist passed.

---

### STEP 2: SRS Flow Design

**Mandatory.** Build an SRS outline before writing content. Purpose: ensure a coherent reading flow and no content duplication between sections.

Create an outline following the standard flow:

1. **Customer Request** — Core need or change (1-3 sentences).
2. **Scope / Impact** — Affected screens/modules/data.
3. **Main Product Functions** — High-level functions (not detailed cases).
4. **Supporting Information** — Necessary navigation, auth, definitions.
5. **Business Rules (preliminary)** — Each Requirement Group → 1 anticipated BR.
6. **UI Specification (scope)** — What needs to be specified in the UI.
7. **Functional Requirements (preliminary)** — Main cases and flows for each BR.
8. **Notes / NFR / OQ** — Unclear points and constraints.

Check the outline before moving to STEP 3:
- Each Requirement Group has exactly 1 anticipated BR.
- No information is anticipated to appear in multiple sections.
- The Customer Request → BR → FR flow has no gaps.

> Perform internally — do not present the outline to the user. Proceed directly to STEP 3 once the outline is complete.

**GATE 2:** Outline complete. Preliminary traceability map Customer Request → BR → FR built.

---

## Business Rules — Grouping

> Read this section before writing any BR in STEP 3.

### Unit of a BR

**One BR corresponds to one main business requirement, one change goal, or one business capability with independent meaning.**

Do not create a new BR solely because:
- There are multiple options of the same setting.
- There are multiple ON/OFF, Yes/No values of the same attribute.
- There are multiple processing cases belonging to the same requirement.
- There are multiple states of the same function.
- There are multiple UI steps to complete one goal.
- There are multiple FRs implementing the same requirement.
- There are multiple conditions or branches of a single business rule.

### Only create a separate BR when

At least one of the following conditions is met:
- Has a distinct business goal.
- Has an independent policy or business principle.
- Has an independent scope of application.
- Can be changed or approved independently.
- Merging into another BR loses meaning or makes traceability difficult.

### Distinguishing BR from FR

| Criterion | BR | FR |
|-----------|----|----|
| Purpose | Main business requirement or business principle | Detailed specification of how the system meets the requirement |
| Unit | One independent business requirement | One flow, case, or specific behavior |
| Level | General, meaningful, and testable | Detailed, with trigger and processing steps |
| ON/OFF options | Belong in the same BR if part of one setting | Can be split into cases in FR |
| UI trigger | Not the focus | Clearly described |
| Error/Alternative | Does not list all cases | Describes corresponding cases |
| Count | Does not increase just because there are more cases | Can have multiple FRs for one BR |

### Example — BR Grouping

**Input:** "Add Public setting with 2 options: On and Off."

**Wrong:**

| ID | Rule | Source | Note |
|----|------|--------|------|
| BR-001 | Add Public setting | ... | |
| BR-002 | Public On allows... | ... | |
| BR-003 | Public Off does not allow... | ... | |

**Correct:**

| ID | Rule | Source | Note |
|----|------|--------|------|
| BR-001 | Users can configure Public mode with two options: On and Off. The system applies behavior corresponding to the configured selection. | User request | On/Off cases are specified in the related FRs. |

**FRs refining BR-001 (example):**
- FR-001: Display and change the Public setting.
- FR-002: Handle when the user selects On.
- FR-003: Handle when the user selects Off.
- FR-004: Save or apply the Public configuration.

Multiple FRs does not mean multiple BRs.

---

### STEP 3: Generate SRS

> **MANDATORY.** Output MUST match the template structure. Template = CONTRACT.

Read template `./templates/SRS.md` → generate content following the exact 8-section structure:

#### Section 1 — Overview

**1.1 Customer Request:**
- The core desire or change that the customer is requesting.
- The business problem or goal to be solved.
- The audience or function affected.
- Use business language, understandable to non-technical readers.
- Do not turn individual UI details or processing cases into separate customer requests.
- **Do not repeat this content in every subsequent section** — only reference when truly needed.

**1.2 Scope / Impact:**
- Screens, functions, or modules affected.
- Related data objects or user groups.
- Existing functions to adjust; new functions to add.
- Content outside scope, if needed for clarity.
- Describe scope and impact only — do not write processing details here.

**1.3 Product Perspective:**
- Where does this screen sit within the system? Which modules/systems does it interact with?

**1.4 Product Functions:**
- List the **main, high-level functions** of the screen/feature.
- Do not list individual cases, sub-steps, or discrete operations — those belong in FR, BR, or UI > Behavior.
- If there is only 1 function already fully described in Product Perspective → may omit this section.

**1.5 Definitions:**
- Define only terms, keywords, abbreviations that need explanation.
- Do not include business logic, FR, processing conditions, or validation rules in Definitions.
- Preserve keywords from input — do not substitute, translate, or rename without clear justification.
- Only create a Definition when truly needed; do not define common words.

**1.6 Navigation:**
- URL (for web), menu path.
- **Screen Flow:** describe only navigation between screens/pages — not UI interactions within the screen.

**1.7 Access Control:**
- Authentication + authorization. Describe access conditions only — do not repeat detailed business logic.

**1.8 References:**
- Links to related documents.

#### Section 2 — Business Rules

Render as a **markdown table**: `ID | Rule | Source | Note`

Writing rules (see **Business Rules — Grouping** section above):
- Each BR corresponds to one Requirement Group identified in STEP 1B.
- BR describes a **general business principle** — applicable to multiple FRs/flows.
- BR does not contain detailed cases, specific triggers, or UI events.
- One BR can cover multiple options, states, and cases — details belong in FR.
- Source: clearly note the rule's origin (URD section X, ticket #Y, user request, or `[ASSUMPTION]`).
- If logic only applies to 1 FR → describe it in the FR, do not create a separate BR.

#### Section 3 — UI Specification

- **Wireframe:** `ID | Desc | Version | Format | Reference / Image | Note`
- **UI Components:** `ID | Desc | Label | Value | Control type | Format | Behavior | Note`
  - Granularity: Sub-elements with their own Desc/Format/Behavior → must be separate UI-NN rows.
  - Format: Describes **data** format only. Do not write CSS/visual style.
- **Validations:** `ID | UI Components | Trigger | Condition | Error Message | Note`
- **Error Messages:** `ID | Message | Note`

#### Section 4 — Functional Requirements

Render as a **markdown table**: `ID | Trigger | Main Flow | Alternative / Error | Source | Note`

- Main Flow column uses `<br>` between numbered steps.
- Main Flow references BR-ID when relevant.
- Each FR must have at least 1 alternative/error path OR clearly state "No exception".
- FR refines BR but **does not create a copy of BR**.
- WHAT not HOW — must NOT contain implementation detail.

#### Section 5 — Non-functional Requirements (optional)

- Only write when there is a specific requirement or the domain requires it.
- If a domain was detected → read `./references/domains/{domain}.md` → inject with tag `[DOMAIN-DEFAULT]`.
- Critical path or domain compliance → activate `./references/srs-extended-flows/nfr-flow.md`.
- Every NFR must have a specific metric (ms, %, count...). NFR with no metric → put in OQ.
- Render: Performance, Security, Logging & Auditing, Monitoring & Alerting, Availability, Compatibility.

#### Section 6 — Appendix

- Only include genuinely supplementary information: supplementary reference, mapping, Technical Appendix.
- **Do not repeat, re-interpret, or copy BR/FR already fully described in the main sections.**
- May be omitted if there is no genuinely supplementary content.

#### Section 7 — Open Questions

- List of unresolved questions + proposals requiring user confirmation.
- Each item: `ID | Question / Proposal | Related to | Answer`
- The SRS is **not considered complete** while Open Questions remain unanswered.

**GATE 3:** Content quality checklist passed (see Quality Gates section below).

---

### STEP 4: Verify & Review

> **MANDATORY.** Do not present the output to the user until all checks pass.

Run the Output Quality Gate:

1. **Template match** — does the output match the exact 8 sections?
2. **No placeholders remain** — no `[TODO]`, `«...»`, `[TBD]`?
3. **Cross-ref integrity** — do all referenced IDs exist?
4. **Readability** — tables aren't too wide, sentences aren't over 40 words?
5. **Domain compliance** — if the domain requires it, are all mandatory NFRs present?
6. **Anti-slop** — no generic AI phrases?
7. **Open Questions populated** — does every assumption and unclear point have an OQ item?
8. **User-facing cleanliness** — no implementation terminology in any fields outside Source?
9. **Requirement Grouping** — no BR has been unnecessarily split from the same business requirement?
10. **Content Ownership** — each piece of content is in its correct section, not repeated elsewhere?
11. **Flow Coherence** — can a non-technical reader follow from Customer Request to FR without jumping back?

**Flow Coherence Audit — ask yourself:**
- Can the reader understand what the customer wants?
- Can they see the scope of impact before reading the details?
- Can they understand the main functions before going into BRs?
- Do they know how to access the feature?
- Can they follow from BR to UI and FR?
- Do they need to jump back to multiple sections to understand a simple requirement?

If there are issues → fix → re-run the check. If PASS → present the output to the user.

**GATE 4:** User approved.

---

## Content Partitioning — Single Source of Truth

Each piece of information must have one primary location in the SRS. Other sections may only reference or use that information when truly necessary.

**Before writing content, determine:** "Is this about purpose, scope, business rules, UI, processing, or supplementary info?" → Place it in the correct section.

### Partitioning matrix

| Content | Primary location | Do NOT repeat in |
|---------|-----------------|------------------|
| Customer's desire | 1.1 Customer Request | Every BR, UI, FR |
| Scope of impact | 1.2 Scope / Impact | Details in each FR |
| High-level functions | 1.4 Product Functions | Listing all cases again |
| Navigation between screens | 1.6 Navigation / Screen Flow | UI Behavior |
| Login conditions, access rights | 1.7 Access Control | Repeating in every FR if not needed |
| Terms | 1.5 Definitions | Repeating definitions in each section |
| Main business requirement | 2. Business Rules | Creating a copy in UI and FR |
| How it appears in the UI | 3. UI Specification | Repeating all UI in BR |
| Detailed processing flow | 4. Functional Requirements | Copying verbatim into BR |
| Validation of a control | Validations | Repeating in Main Flow if not needed |
| Error message | Error Messages | Copying it multiple times instead of referencing the ID |
| Technical mapping | Source / Technical Appendix | User-facing fields |
| Unclear points | 7. Open Questions | Scattering assumptions without a system |

### Reference rules

When connecting between sections, use explicit IDs:
- BR → FR (BR-ID referenced in FR Main Flow)
- UI Behavior → FR (FR-ID)
- Validation → UI Component (UI-ID) and Error Message (ERR-ID)
- FR → BR when applying a general business principle
- OQ → related BR, FR, or UI

A reference does not replace the mandatory content of an FR. FR must still describe the case and behavior clearly enough to read independently.

---

## Quality Gates — Detail

### Group 1: Input Quality Gate (GATE 0 + GATE 1)

| # | Criterion |
|---|-----------|
| 1 | **Screen/feature name determined** — clear from input, or the user has answered the single question when it couldn't be inferred |
| 2 | **Domain determined** — via detection from input or default `general`, without asking the user |
| 3 | **Input carefully read** — URD/mockup/wireframe analyzed, ambiguous points listed |
| 4 | **Assumptions clearly marked** — every unconfirmed assumption tagged `[ASSUMPTION]` and present in Open Questions |
| 5 | **Business glossary available** — domain terms defined before writing |
| 5a | **Customer Request determined** — core need/change is written clearly in business language |
| 5b | **Requirement Consolidation complete** — all requirement candidates grouped; no BR draft has bypassed STEP 1B |

### Group 2: Outline Quality Gate (GATE 2)

| # | Criterion |
|---|-----------|
| G2-01 | **Outline complete** — all 8 parts of the outline have preliminary content |
| G2-02 | **1 group → 1 BR** — each Requirement Group from STEP 1B has exactly 1 anticipated BR |
| G2-03 | **No duplicate content** — no information is anticipated to appear in multiple sections |
| G2-04 | **Traceability map** — Customer Request → BR → FR preliminary map has no gaps |

### Group 3: Content Quality Gate (GATE 3)

**3A — Artifact Quality**

| # | Criterion |
|---|-----------|
| 6 | **Each UI Component has:** Label, Control type, Value source, Behavior (→ FR-ID) |
| 7 | **UI Granularity:** Sub-elements with their own Desc/Format/Behavior → separate UI-NN rows |
| 8 | **UI Format is data-only:** Format contains only data format, not CSS/visual style |
| 9 | **Each Validation has:** Trigger, Condition, Error Message ID |
| 10 | **Each FR has:** Trigger + Main Flow (numbered steps), referencing BR when needed |
| 11 | **Requirement testable from UI** — Every FR/BR/Behavior can be tested by a UI action and observation. QA can answer "what do I do and what do I see to know this requirement is correct?" |
| 12 | **Cross-reference is consistent** — FR↔BR, VAL↔ERR, UI Behavior↔FR |
| 13 | **Consistent ID format** — BR-NNN, WF-NN, UI-NN, VAL-NN, ERR-NNN, FR-NN, PERF-NN, SEC-NN, LOG-NN, MON-NN, AVL-NN, CMP-NN |
| 14 | **Complete error handling** — Each FR has an alternative/error path or states "No exception" |
| 15 | **NFR has a specific metric** — Each NFR has a measurable number (ms, %, count...) |
| 16 | **Open Questions complete** — Every `[ASSUMPTION]` and unclear point must have a corresponding OQ |
| 17 | **Source traceability** — Each BR and FR must have a Source field clearly noting its origin |
| 18 | **WHAT not HOW** — FR/BR describes system behavior, not implementation detail |
| 18a | **User-facing cleanliness** — No class/method/variable/enum/internal state names in Rule/Behavior/Value/Desc/Note/Main Flow. Technical field names → business meaning. |
| 18b | **Code reference partitioning** — Code references only appear in the `Source` field. |
| 18c | **Config values and metrics** — Timeout/threshold/limit values affecting behavior expressed as actual values. NFR contains only user-perceivable metrics. |
| 18d | **Product Functions scope** — Lists only high-level functions, not sub-steps or individual operations. |
| 18e | **Definitions purity** — Contains only term/keyword/abbreviation definitions. No business logic or validation rules. |
| 18f | **Screen Flow scope** — Describes only navigation between screens/pages. No UI interactions within a screen. |
| 18g | **Appendix non-redundancy** — Appendix does not repeat or re-interpret FR/BR from the main sections. |
| 18h | **BR generality** — Each BR is applicable to multiple FRs/flows. Logic that only applies to 1 FR → belongs in that FR. FR is clear enough to read independently. |

**3B — Requirement Grouping Quality**

| # | Criterion |
|---|-----------|
| RG-01 | **Requirement grouping** — Each main requirement is consolidated into a requirement group before creating a BR. |
| RG-02 | **BR not split** — A BR is not split into multiple BRs solely because of multiple options, states, or cases. |
| RG-03 | **BR has independent goal** — Each BR has an independent business goal, not representing only a UI event or FR. |
| RG-04 | **Detailed cases in correct location** — Detailed cases of a BR are in FR, UI, or Validation as appropriate. |
| RG-05 | **SRS has a reading flow** — SRS flows from Customer Request → Scope → Functions → Supporting Info → BR → UI → FR. |
| RG-06 | **Clear section ownership** — Each section has clear ownership; no requirement fully specified elsewhere is repeated. |
| RG-07 | **Meaningful cross-references** — Sections are linked through meaningful IDs and references. |
| RG-08 | **Low-tech readable** — A non-technical reader can understand the goal, scope, functions, and product behavior. |
| RG-09 | **FR refines BR** — FR refines BR but does not create a copy of BR. |
| RG-10 | **No duplicate-meaning BRs** — No BR has the same meaning as another, or was created solely to fill an ID count. |

### Group 4: Output Quality Gate (GATE 4)

| # | Criterion |
|---|-----------|
| 19 | **Template match** — Output matches the exact 8-section structure |
| 20 | **No placeholders remain** — No `[TODO]`, `«...»`, `[TBD]` in the final output |
| 21 | **Cross-ref integrity** — Every referenced ID exists, no "orphaned" IDs |
| 22 | **Readability** — Tables don't scroll horizontally; Main Flow column uses `<br>`. Sentences aren't over 40 words |
| 23 | **Domain compliance** — If the domain requires it, all mandatory NFRs are present |
| 24 | **Anti-slop** — No generic AI phrases. Every sentence carries specific information |
| 25 | **Open Questions populated** — Every `[ASSUMPTION]` and unclear point has a corresponding OQ in section 7 |
| 26 | **User-facing cleanliness audit** — All user-facing fields are clean of implementation detail. Code references only in `Source`. |
| 27 | **Flow coherence** — A non-technical reader can follow from Customer Request to FR without jumping back to multiple sections |
| 28 | **Requirement grouping audit** — No BR has been unnecessarily split from the same business requirement |

---

## Anti-slop — Banned Phrases

Do not use the following phrases in SRS output:

- "to ensure", "for the purpose of"
- "optimize the user experience"
- "improve efficiency"
- "ensure security"
- "the system will handle it reasonably"
- "quickly", "promptly" (without a metric)
- "appropriate", "corresponding" (without specifying what)
- "ensure seamless", "leverage", "robust", "scalable" (without a metric)

**Replace with:** specific descriptions of behavior, conditions, and numbers.

---

## Domain Knowledge — Injection mechanism

When the domain is detected at STEP 0:

1. Read the file `./references/domains/{domain}.md`
2. Inject the default NFRs/BRs into the output with tag `[DOMAIN-DEFAULT]`
3. User reviews → keep / remove / edit the `[DOMAIN-DEFAULT]` items

| Domain | File | Content |
|--------|------|---------|
| General | `general.md` | Common defaults: logging, availability, security baseline |
| Finance | `finance.md` | PCI-DSS, SOX, AML, audit trail, transaction atomicity |
| Healthcare | `healthcare.md` | HIPAA, PHI handling, consent, audit logging |
| Retail | `retail.md` | PCI, inventory, POS, consumer data, checkout performance |
| Education | `education.md` | FERPA, COPPA, accessibility, student data |
| Logistics | `logistics.md` | DOT, ISO 28000, tracking, dangerous goods, chain of custody |
| Agriculture | `agriculture.md` | EUDR, GlobalGAP, offline-first, GPS farm data, traceability |
| Automotive | `automotive.md` | OBD-II, VIN, workshop ops, photo evidence, e-invoicing |
| Government | `government.md` | FISMA, NIST, FedRAMP, zero trust, Section 508, data sovereignty |
| Productivity | `productivity.md` | Local-first, WCAG 2.2 AA, privacy-tiered AI, offline operation |

---

## Additional Rules

1. **Do not generate an SRS from a single vague sentence.** If the input is too sparse → ask for clarification at STEP 1 (rare exception). If sufficient → infer + mark `[ASSUMPTION]` + put it in Open Questions.
2. **Assumptions must be transparent.** Every `[ASSUMPTION]` must explain the reasoning behind it.
3. **Each run = 1 screen/feature.** Do not combine multiple screens into 1 SRS file.
4. **Output file versioning:** If `docs/specs/{spec-name}/SRS.md` already exists → automatically switch to Edit Mode. If the user requests "recreate from scratch" → overwrite.
5. **Cross-reference between SRS files:** When referencing another screen/feature → note `[CROSS-REF: {screen name}]`.

---

## Anti-rationalization — Justifications that are NOT acceptable

| Justification | Reality |
|---------------|---------|
| "The input is clear, no need to brainstorm" | Brainstorming catches gaps that a quick read misses. ALWAYS perform STEP 1. |
| "The feature is simple so it doesn't need an error path" | Every FR can fail. Explicitly state "No exception" if there truly is none. |
| "The user wants speed, skip the verify step" | Skipping verify = late-discovered bugs = double the fix cost. DO NOT skip STEP 4. |
| "NFR doesn't need a metric because there's no benchmark yet" | Write an estimated number + put it in Open Questions for user confirmation. |
| "Only 1 field changed, no need to check cross-ref" | A 1-field change can affect VAL, FR, ERR. ALWAYS check cross-ref. |
| "The template is too detailed for this feature" | Template = CONTRACT. Output MUST match the structure. Mark non-applicable sections as N/A. |
| "I can infer this myself, no need to ask the user" | Inference = assumption. MUST mark `[ASSUMPTION]` + put it in Open Questions. |
| "It's the general domain so no NFR is needed" | The general domain still has defaults (logging, availability, security). Read `general.md`. |
| "Write the specific API endpoint name in the FR for clarity" | FR describes WHAT (behavior), not HOW (implementation). API path belongs in Note or a separate tech spec. |
| "Everyone knows this requirement, no need to note the source" | No source = not auditable. ALWAYS note the origin. |
| "I'm just copying the variable name from code into Value for convenience" | Value must describe the data meaning in language users understand. Technical field names belong in Source or Technical Appendix. |
| "This enum is universally understood, no need to convert" | Internal enums are not business language. Convert to the actual label/state users see in the UI. |
| "Writing technical metrics in NFR for developer reference" | NFR is for QA to test from the user's perspective — only write metrics users can perceive. |
| "Writing platform differences as implementation for clarity" | Platform differences must answer: what do users on this platform see differently? Not: how does the code run differently. |
| "I'm reverse-engineering so I must write function names for clarity" | Reverse-engineering doesn't mean copying code into SRS. Process: implementation → behavior → user-facing. Function names go in Source. |
| "There are 3 options so there must be 3 BRs" | BR count does not increase with option count. 3 options of the same setting = 1 BR + 3 FR cases. |
| "Each important processing case must have its own BR" | Processing cases belong in FR. BR is a business principle, not a case. |
| "No need for Customer Request since everyone knows the context" | Customer Request is a mandatory section — clarifies purpose for new readers and non-technical stakeholders. |
| "I can repeat BR in FR for convenience" | Single Source of Truth. Repetition creates divergence when BR is edited. Reference BR-ID instead of copying. |
| "STEP 2 outline takes too long for a small feature" | A 5-minute outline saves 30 minutes fixing duplicate BRs. ALWAYS perform STEP 2 — even if short. |

---

## Examples — Good vs Bad

See file `./references/srs-examples.md` for full examples for BR, FR, UI Component, and NFR.

Read when: checking output format, or unsure about the correct format for a type of artifact.

---

## Edit Mode — Modifying an existing SRS

When the skill detects that `docs/specs/{spec-name}/SRS.md` already exists, or the user requests editing/updating the SRS:

### Edit Process

1. **Read the current SRS** — load the file `docs/specs/{spec-name}/SRS.md`
2. **Determine the edit scope** — from the user's request or new input. Compare new input against the current SRS to find the diff.
3. **Analyze impact:**
   - Editing a BR → check which FRs reference that BR
   - Editing UI → check related VAL and FR
   - Editing FR → check which UI Behavior points to that FR
   - Adding/removing a field → update the corresponding UI + VAL + ERR
4. **Perform the edit** — only touch the relevant parts, leave unchanged parts as-is
5. **Verify cross-ref** — after editing, re-run the cross-ref integrity check
6. **Report changes** — list: sections edited, sections affected, sections needing user review

### Edit Rules

- **Update the current file directly** (overwrite in-place). Do not create a new version unless the user explicitly requests it.
- **DO NOT edit unrelated sections** — only touch parts within scope.
- **MUST check impact** — 1 change can cascade to multiple sections.
- **MUST update Open Questions** — if an edit creates a new unclear point → add an OQ.
- **MUST preserve IDs** — do not change the ID of an existing item. New items → continue the numbering.
- **Deleting an item with an ID** → delete all cross-references pointing to that ID and re-check traceability. Do not leave "orphaned" IDs.
