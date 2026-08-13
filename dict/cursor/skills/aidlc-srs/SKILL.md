---
name: aidlc-srs
version: 1.1.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Generates SRS (Software Requirements Specification) documents for a specific
  screen or feature. This skill activates when the user needs to write an SRS,
  a functional spec, a screen description, functional requirements, or a
  software specification. The SRS is produced from a standardized template
  that applies to any domain.
---

# aidlc-srs (generate SRS for a single screen / feature)

## Purpose

Generate an SRS document that describes **one specific screen or feature** in detail — not the entire system. The output follows the standard template at `templates/srs.md`.

## Scope

- **Input:** URD, mockup/wireframe, user story, ticket, or a business description from the user.
- **Output:** A markdown SRS file for 1 screen/feature, saved at the location specified by the user.
- **Unit:** Each skill run = 1 SRS file for 1 screen/feature.

## Supporting Flow Files

This skill has 3 supporting flow files for deeper analysis, **read when needed**:

| File | Purpose | Triggered when |
|------|----------|---------------|
| `./elicit-flow.md` | Elicitation techniques + context ledger for STEP 0-1 | **Always read** — enriches STEP 0 and STEP 1 |
| `./data-model-flow.md` | Detailed data modeling | The screen has ≥ 3 complex entities, a state machine, or the user requests it |
| `./nfr-flow.md` | Writing detailed NFRs with metrics | The domain requires compliance, the screen is on a critical path, or the user requests it |

**Usage rules:**
- `elicit-flow.md` always applies — it's a mandatory extension of STEP 0 + STEP 1
- `data-model-flow.md` and `nfr-flow.md` are optional — activate only when trigger conditions are met

## Output location

```
docs/srs/{spec-name}/
└── srs.md
```

- The `docs/srs/{spec-name}/` folder sits at the **workspace root**. Create it if it doesn't exist.
- `{spec-name}` = kebab-case slug of the screen/feature name (e.g., `login-screen`, `payment-transfer`).

## DOCX export

When the user requests `.doc` or `.docx` output:

1. Complete the normal SRS workflow first (create the `srs.md` file first).
2. Run the export script:

```bash
python3 <skill-dir>/scripts/generate_doc.py docs/srs/{spec-name}/srs.md [output.docx]
```

- `<skill-dir>` = path to the `aidlc-srs` skill directory (containing this SKILL.md file).
- If `output.docx` isn't specified, the docx file is created in the same folder as the `.md` file (e.g., `docs/srs/{spec-name}/srs.docx`).
- The script requires the `python-docx` package. If it's not installed → run `pip install python-docx` first.

## Template

Use the template at `./templates/srs.md` (relative path from SKILL.md) in this skill's directory.

### Frontmatter

When creating the output file, replace the placeholders in the frontmatter:

| Placeholder | Value |
|-------------|---------|
| `{name ..., kebab-case}` in `name:` | Output name, kebab-case format, following the existing pattern in the template (e.g., `srs-login-screen`) |
| `{One-sentence summary ...}` in `description:` | A short one-sentence description of this specific output's scope/purpose (e.g., "SRS specifying the system login feature") |
| `{Document path / URL}` in `based-on:` | Path or URL of the source input document |
| `{username}` in `author:` | Determined in order: `git config user.name` → OS username (`whoami` / `$USER`) → name from context |
| `{YYYY-MM-DD}` in `created-at:` | Current date (format `YYYY-MM-DD`) |
| `version:` | **Create (new):** inherit the exact `version` value from the template at generation time (helps trace which template version was used). Do not change it yourself. **Update (edit):** bump the version following Semantic Versioning — Patch (`x.y.Z`): typo fixes, minor formatting; Minor (`x.Y.0`): adding/editing items, logic changes, new sections; Major (`X.0.0`): major structural changes, output format changes, breaking changes. Version only increases, never decreases. |
| `reviewer:` / `reviewed-at:` | Leave blank (the reviewer fills these in) |

---

## Automatic mode detection — DO NOT ASK the user

When the skill activates, **automatically** determine the mode based on the file system state:

1. Determine `{spec-name}` (kebab-case slug) from the screen/feature name.
2. Check whether the `docs/srs/{spec-name}/` folder exists.
   - If it **doesn't exist** → **Create** mode → start the 4-step workflow (STEP 0 → STEP 3)
   - If it **already exists** (has an `srs.md` file or variant) → **Edit** mode → switch to Edit Mode (see end of file)

DO NOT ASK the user "create new or edit". Auto-detect. If the user explicitly requests a specific mode (e.g., "recreate from scratch") → follow the user's request.

---

## Red Flags — STOP IMMEDIATELY if violated

If you're doing ANY of the following → **STOP. Go back to the skipped step.**

- Asking the user "create new SRS or edit" — must auto-detect by checking whether `docs/srs/{spec-name}/` exists
- Writing SRS content before completing STEP 0 + STEP 1 (screen/feature name not yet determined, brainstorm not done)
- Asking the user about domain or scope — these two items are always auto-determined via detect/default/assumption, never asked
- Asking the user about each unclear point in STEP 1 instead of putting it in Open Questions — only ask when the input is so insufficient that no business logic can be inferred at all
- Skipping brainstorm because "the input is already clear enough"
- Filling in information the user hasn't provided without marking it `[ASSUMPTION]`
- Writing an FR with only a 1-line description, no numbered Main Flow steps
- Writing a vague BR/NFR with no specific condition or metric
- Skipping the error/alternative path for an FR
- A UI Component whose Behavior doesn't point back to an FR-ID
- A Validation without an Error Message ID
- Output that doesn't match the template's 7-section structure
- Using banned phrases (anti-slop) instead of replacing them with concrete descriptions
- Combining multiple screens/features into 1 SRS file
- Skipping section 7 (Open Questions) when unclear points remain
- Overwriting an existing SRS file without notifying the user (in Edit Mode, must clearly state which version is being updated)
- Writing an FR that contains implementation detail (framework name, "use React", "query MySQL", "call function X")
- A UI field has a range/limit but no corresponding validation in the Validations section
- A BR or FR has no Source (unknown where the requirement came from)

---

## Workflow — 4 steps

```
STEP 0 ──→ STEP 1 ──→ STEP 2 ──→ STEP 3
  │           │           │           │
GATE 0     GATE 1     GATE 2     GATE 3
(context)  (under-    (content   (output
            standing)  quality)   quality)
```

---

### STEP 0: Receive input & determine context

> **MANDATORY.** Do not move to STEP 1 until the screen/feature name has been determined.
> **Principle:** Only ask the user when truly necessary (the screen/feature name cannot be determined). Domain and scope are auto-determined via detect/default/assumption — never ask.
> **Reference:** Read `./elicit-flow.md` Phase 1 to perform structured context extraction.

1. Read the input document (URD, mockup, user story, ticket...).
2. **Classify the input richness level** (per elicit-flow Phase 1.1):
   - Rich / Medium / Lean / Insufficient → decide the appropriate level of inference.
3. **Screen / feature name:**
   - If clearly determinable from the input → use it directly, just inform the user, no need to ask for confirmation.
   - If it **cannot** be determined (input doesn't state a name, or is too vague to infer) → this is the **ONLY question** mandatory to ask before proceeding.
4. **Domain:**
   - Try to detect the domain from the input (finance, healthcare, retail, education, logistics, agriculture, automotive, government, productivity).
   - If detected → inform: "I've identified the domain as [X] and will apply the corresponding NFR defaults." (inform only, DO NOT ask for confirmation)
   - If it **cannot** be detected or doesn't match any domain in the list → **automatically use domain `general`**. DO NOT ASK the user about domain under any circumstances.
5. **Scope — System Boundary (simplified):**
   - Infer the boundary (start/end of the feature) from the input.
   - Clearly identify: **in scope** (this screen specifies) vs **out of scope** (only interacts, mark `[CROSS-REF]`).
   - If clear → use it directly. If there's an ambiguous point → mark `[ASSUMPTION]`, put it in the Open Questions section (STEP 2 section 7) for the user to review later. DO NOT ask the user at this step.
6. **Initialize the Context Ledger** (per elicit-flow Phase 1.2):
   - Create a trace table: Source → Decision → Target IDs → Status → Risk
   - Each requirements decision (BR, FR, UI, VAL) gets 1 row
   - The ledger is used internally, feeding trace information into the `Source` field of BR/FR in the SRS output

**GATE 0:** Screen/feature name determined (clear from input, or the user has answered the single question in step 3). Domain uses the detected result or defaults to `general`. Scope uses inference/assumption. Context ledger initialized. → No need to wait for the user to confirm domain/scope before proceeding.

---

### STEP 1: Brainstorm & Clarify

> **MANDATORY.** Do not skip this analysis step even if the input "seems clear enough". But DO NOT ask the user about each unclear point — infer it yourself and put it in Open Questions.
> **Reference:** Read `./elicit-flow.md` Phase 2 to perform structured analysis.

1. **Actor Classification** (per elicit-flow Phase 2.1):
   - List every actor: Primary / Secondary / External system / Timer
   - Note the actor's specific role with this screen
   - Source traceability for each actor

2. **Entity & Data Identification** (per elicit-flow Phase 2.2):
   - Identify entities that this screen processes
   - Note key attributes + CRUD behavior
   - **If entities are complex (≥ 3, with a state machine):** activate `./data-model-flow.md`

3. **Uncertainty Classification** (per elicit-flow Phase 2.3):
   - Classify every unclear point: `assumption` / `provisional` / `missing`
   - `assumption` → AI has a basis to infer → `[ASSUMPTION]` in SRS + OQ
   - `provisional` → use a default value → `[PROVISIONAL]` in SRS + OQ
   - `missing` → insufficient data → placeholder `Missing - OI-###` + mandatory OQ

4. **Glossary Building** (per elicit-flow Phase 2.4):
   - Build a business glossary (terms specific to this screen/feature)
   - Feed directly into SRS section 1.3 Definitions

5. **Update the Context Ledger:**
   - Add new rows from the analysis results
   - Verify each SRS section to be written has ≥ 1 row in the ledger

6. **Pre-generation Checklist** (per elicit-flow Phase 3):
   - Verify conditions are met to move to STEP 2
   - If something is missing → fill in via inference + mark it

7. **Rare exception:** If the input is so insufficient that no business logic can be inferred at all (e.g., only 1 generic sentence, no mockup, no flow) → it's acceptable to ask the user for more information. This is an exception, not default behavior.

**GATE 1:** Actors, entities, and glossary have been determined (through direct analysis or assumption). Context ledger is complete. Uncertainty has been classified. Pre-generation checklist passed. No need to wait for the user to confirm each point before generating — every assumption/provisional will be listed in Open Questions at STEP 2.

---

### STEP 2: Generate SRS

> **MANDATORY.** Output MUST match the template structure. Template = CONTRACT. If output ≠ template structure → not yet complete.

Read the template `./templates/srs.md` → generate content following the exact 7-section structure:

#### Section 1 — Overview
- Product Perspective: where does this screen sit within the system?
- Product Functions: list feature names (no detail)
- Definitions: glossary from Step 1
- Navigation: URL, menu path, screen flow
- Access Control: authentication + authorization
- References: links to related documents

#### Section 2 — Business Rules
- Each rule has an ID (`BR-NNN`), Rule description, Note
- Rules must be **testable** — specific, measurable conditions
- Referenced from input + brainstorm
- **Source:** clearly note the rule's origin (URD section X, ticket #Y, user request, or `[ASSUMPTION]`)

#### Section 3 — UI Specification
- **Wireframe:** WF-NN, desc, version, reference/image
- **UI Components:** UI-NN with: Label, Value, Control type, Format, Behavior (→ FR-ID), Note
- **Validations:** VAL-NN with: UI Components, Trigger, Condition, Error Message (→ ERR-ID), Note
- **Error Messages:** ERR-NNN with Message + Note

#### Section 4 — Functional Requirements
- FR-NN with: Trigger, Main Flow (numbered steps), Note
- Main Flow references BR-ID when relevant
- Each FR must have at least 1 alternative/error path OR clearly state "No exception"
- UI Component Behavior (UI-NN) must point back to the corresponding FR-ID
- **Source:** clearly note the requirement's origin (URD section X, ticket #Y, user request, or `[ASSUMPTION]`)
- **WHAT not HOW:** FR describes system behavior (system shall...), and must NOT contain implementation detail (framework name, specific algorithm, database engine, library name). If a tech constraint is mandatory → put it in the Note, not the Main Flow.

#### Section 5 — Non-functional Requirements (optional)
- Only write when there's a specific requirement or the domain requires it
- If a domain was detected → read `./references/domains/{domain}.md` → inject relevant items with tag `[DOMAIN-DEFAULT]`
- **If the screen is on a critical path or the domain requires special compliance:** activate `./nfr-flow.md` to write detailed NFRs with metrics
- Every NFR must have a specific metric (ms, %, count...)
- An NFR with no metric → **do not write it in section 5** — turn it into an OQ instead
- Categories: Performance, Security, Logging & Auditing, Monitoring & Alerting, Availability, Compatibility
- Hide a category if it has no content

#### Section 6 — Appendix
- Always include this section. Leave empty if there's no content.

#### Section 7 — Open Questions
- List of unresolved questions + proposals requiring user confirmation.
- Each item has: ID (`OQ-NN`), the question/proposal content, a reference to the related section (BR-xx, FR-xx, UI-xx...).
- **Field names are always in English:** `Question / Proposal`, `Related to`, `Answer`.
- **Sources of Open Questions:**
  - Missing information from the input that the AI cannot infer
  - `[ASSUMPTION]` requiring user confirmation
  - UX, logic, or edge-case improvement suggestions discovered by the AI
  - NFRs without a specific metric yet
  - Ambiguous business rules that need stakeholder clarification
- The SRS is **not considered complete** while Open Questions remain unanswered.
- When the user answers → update the corresponding SRS content + remove or mark the OQ as resolved.

**GATE 2:** Content quality checklist passed (see Quality Gates section below).

---

### STEP 3: Verify & Review

> **MANDATORY.** Do not present the output to the user until all checks pass. If there's an issue → fix it first.

Run the Output Quality Gate (criteria 13–19):

1. **Template match** — does the output match the exact 7 sections?
2. **No placeholders remain** — no `[TODO]`, `«...»`, `[TBD]`?
3. **Cross-ref integrity** — do all referenced IDs exist?
4. **Readability** — tables aren't too wide, sentences aren't over 40 words?
5. **Domain compliance** — if the domain requires it, are all mandatory NFRs present?
6. **Anti-slop** — no generic AI phrases?
7. **Open Questions populated** — does every assumption and unclear point have an OQ item?

If there are issues → fix → re-run the check.
If PASS → present the output to the user.

**GATE 3:** User approved.

---

## Quality Gates — Detail

### Group 1: Input Quality Gate (GATE 0 + GATE 1)

| # | Criterion |
|---|----------|
| 1 | **Screen/feature name determined** — clear from input, or the user has answered the single question when it couldn't be inferred |
| 2 | **Domain determined** — via detection from input or default `general`, without asking the user |
| 3 | **Input carefully read** — URD/mockup/wireframe analyzed, ambiguous points listed |
| 4 | **Assumptions clearly marked** — every unconfirmed assumption (including scope) tagged `[ASSUMPTION]` and present in Open Questions |
| 5 | **Business glossary available** — domain terms defined before writing |

### Group 2: Content Quality Gate (GATE 2)

| # | Criterion |
|---|----------|
| 5 | **Each UI Component has:** Label, Control type, Value source, Behavior (→ FR-ID) |
| 6 | **Each Validation has:** Trigger, Condition, Error Message ID |
| 7 | **Each FR has:** Trigger + Main Flow (numbered steps), referencing BR when needed |
| 8 | **Business Rule is testable** — has a specific condition, no vague wording |
| 9 | **Cross-reference is consistent** — FR↔BR, VAL↔ERR, UI Behavior↔FR |
| 10 | **Consistent ID format** — BR-NNN, WF-NN, UI-NN, VAL-NN, ERR-NNN, FR-NN, PERF-NN, SEC-NN, LOG-NN, MON-NN, AVL-NN, CMP-NN |
| 11 | **Complete error handling** — Each FR has an alternative/error path or states "No exception" |
| 12 | **NFR has a specific metric** — Each NFR has a measurable number (ms, %, count...) |
| 12a | **Open Questions complete** — Every `[ASSUMPTION]` and unclear point must have a corresponding OQ |
| 12b | **Source traceability** — Each BR and FR must have a Source field clearly noting its origin (URD, ticket, user request, or `[ASSUMPTION]`) |
| 12c | **WHAT not HOW** — FR/BR describes system behavior, not implementation detail (framework name, algorithm, DB engine, library) |

### Group 3: Output Quality Gate (GATE 3)

| # | Criterion |
|---|----------|
| 13 | **Template match** — Output matches the exact 7-section structure (Overview → BR → UI → FR → NFR → Appendix → Open Questions) |
| 14 | **No placeholders remain** — No `[TODO]`, `«...»`, `[TBD]` in the final output |
| 15 | **Cross-ref integrity** — Every referenced ID exists, no "orphaned" IDs |
| 16 | **Readability** — Tables don't scroll horizontally. Sentences aren't over 40 words |
| 17 | **Domain compliance** — If the domain requires it, all mandatory NFRs are present |
| 18 | **Anti-slop** — No generic AI phrases. Every sentence carries specific information |
| 19 | **Open Questions populated** — Every `[ASSUMPTION]` and unclear point has a corresponding OQ in section 7 |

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

Available domain files in `./references/domains/`:

| Domain | File | Content |
|--------|------|----------|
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

## Requirement Language — Convention

| Word | Meaning | Example |
|----|----------|-------|
| **shall** | Mandatory | "The system shall display error message ERR-001" |
| **should** | Recommended | "The system should cache results for 5 minutes" |
| **may** | Optional | "The system may support dark mode" |

Do not use vague words: "fast", "efficient", "friendly", "reasonable", "appropriate".

---

## ID Convention

| Type | Format | Example |
|------|--------|-------|
| Business Rule | `BR-NNN` | BR-001, BR-002 |
| Wireframe | `WF-NN` | WF-01, WF-02 |
| UI Component | `UI-NN` | UI-01, UI-02 |
| Validation | `VAL-NN` | VAL-01, VAL-02 |
| Error Message | `ERR-NNN` | ERR-001, ERR-002 |
| Functional Requirement | `FR-NN` | FR-01, FR-02 |
| Performance | `PERF-NN` | PERF-01 |
| Security | `SEC-NN` | SEC-01 |
| Logging | `LOG-NN` | LOG-01 |
| Monitoring | `MON-NN` | MON-01 |
| Availability | `AVL-NN` | AVL-01 |
| Compatibility | `CMP-NN` | CMP-01 |

---

## Additional Rules

1. **Do not generate an SRS from a single vague sentence.** If the input is too sparse to infer any business logic → ask for clarification at STEP 1 (rare exception). If the input is sufficient to infer from → infer it yourself + mark `[ASSUMPTION]` + put it in Open Questions, without asking.
2. **Assumptions must be transparent.** Every `[ASSUMPTION]` must explain the reasoning behind it.
3. **Each run = 1 screen/feature.** Do not combine multiple screens into 1 SRS file.
4. **Output file versioning:** If the file `docs/srs/{spec-name}/srs.md` already exists → automatically switch to Edit Mode (update the existing content). Do not ask the user. If the user explicitly requests "recreate from scratch" → overwrite.
5. **Cross-reference between SRS files:** When referencing another screen/feature → note `[CROSS-REF: {screen name}]`.

---

## Anti-rationalization — Justifications that are NOT acceptable

| Justification | Reality |
|----------------|---------|
| "The input is clear, no need to brainstorm" | Brainstorming catches gaps that a quick read misses. ALWAYS perform STEP 1. |
| "The feature is simple so it doesn't need an error path" | Every FR can fail. Explicitly state "No exception" if there truly is none. |
| "The user wants speed, skip the verify step" | Skipping verify = late-discovered bugs = double the fix cost. DO NOT skip STEP 3. |
| "NFR doesn't need a metric because there's no benchmark yet" | Write an estimated number + put it in Open Questions for user confirmation. Don't leave it blank. |
| "Only 1 field changed, no need to check cross-ref" | A 1-field change can affect VAL, FR, ERR. ALWAYS check cross-ref. |
| "The template is too detailed for this feature" | Template = CONTRACT. Output MUST match the structure. Mark non-applicable sections as N/A. |
| "I can infer this myself, no need to ask the user" | Inference = assumption. MUST mark `[ASSUMPTION]` + put it in Open Questions. |
| "It's the general domain so no NFR is needed" | The general domain still has defaults (logging, availability, security). Read `general.md`. |
| "Write the specific API endpoint name in the FR for clarity" | FR describes WHAT (behavior), not HOW (implementation). API path belongs in the Note or a separate tech spec. |
| "Everyone knows this requirement, no need to note the source" | No source = not auditable. ALWAYS note the origin. |

---

## Examples — Good vs Bad

### Business Rule

❌ **Bad:**
```
### BR-001
- **Rule:** The system shall handle login in a safe and reasonable way
- **Note:**
```

✅ **Good:**
```
### BR-001
- **Rule:** If the user enters the wrong password 5 times in a row → lock the account for 30 minutes. The counter resets on successful login.
- **Source:** URD section 3.2 "Security Requirements"
- **Note:** Applies to both the login form and API authentication.
```

### Functional Requirement

❌ **Bad:**
```
### FR-01
- **Trigger:** User submits form
- **Main Flow:** The system processes the data and returns a result
- **Alternative / Error:** No exception
- **Note:**
```

✅ **Good:**
```
### FR-01
- **Trigger:** User clicks the "Register" button (UI-05)
- **Main Flow:**
  1. Validate all fields per VAL-01 → VAL-04
  2. Send an account creation request with payload: email, password (hashed), full_name
  3. If creation succeeds → show the "Registration successful" screen
  4. Send a confirmation email to the registered email address (per BR-003)
- **Alternative / Error:**
  - Email already exists → show ERR-002
  - Server error → show ERR-003, log the error (LOG-01)
  - Network timeout > 10s → show ERR-004, allow retry
- **Source:** URD section 2.1 "User Registration"
- **Note:** Password hash: bcrypt, cost factor = 12 (mandatory tech constraint from the security team)
```

### UI Component

❌ **Bad:**
```
### UI-01
- **Desc:** Email input field
- **Label:** Email
- **Value:** user's email
- **Control type:** input
- **Format:**
- **Behavior:** submit form
- **Note:**
```

✅ **Good:**
```
### UI-01
- **Desc:** Field for entering the registration email address
- **Label:** Email
- **Value:** Empty on load. Value entered by the user. If arriving from an invite link → pre-fill from the query param `?email=`
- **Control type:** input (type="email")
- **Format:** RFC 5322 email format
- **Behavior:** FR-01 (submit registration form). On blur → VAL-01 (validate format)
- **Note:** Autofocus on page load
```

### NFR

❌ **Bad:**
```
### PERF-01
- **Scenario:** The system shall be fast
- **Requirement:** Respond promptly
- **Note:**
```

✅ **Good:**
```
### PERF-01
- **Scenario:** User submits the registration form (FR-01) during peak hours (100 concurrent users)
- **Requirement:** API response time ≤ 500ms at P95. UI feedback (loading indicator) shown within ≤ 100ms after click.
- **Note:** Measured on the production environment, excluding client-side network latency.
```

---

## Edit Mode — Modifying an existing SRS

When the skill detects that `docs/srs/{spec-name}/srs.md` already exists, or the user requests editing/updating the SRS:

### Edit Process

1. **Read the current SRS** — load the file `docs/srs/{spec-name}/srs.md`
2. **Determine the edit scope** — from the user's request or new input (a changed URD, a new mockup...), determine which parts need updating. If the user specifies the part to edit → prioritize that. If not → compare the new input against the current SRS to find the diff.
3. **Analyze impact:**
   - Editing a BR → check which FRs reference that BR → does the FR need updating?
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
