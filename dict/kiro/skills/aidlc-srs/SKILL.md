---
name: aidlc-srs
version: 1.1.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Generate SRS (Software Requirements Specification) documents for individual
  screens or features. This skill activates when users need to write SRS,
  functional specifications, screen descriptions, functional requirements, or
  software specifications. SRS is generated following a standardized template,
  applicable to any domain.
---

# aidlc-srs (generate SRS for individual screen / feature)

## Purpose

Generate an SRS document describing in detail **one specific screen or feature** — not the entire system. Output follows the standardized template at `templates/srs.md`.

## Scope

- **Input:** URD, mockup/wireframe, user story, ticket, or business description from user.
- **Output:** Markdown SRS file for 1 screen/feature, saved at user-specified location.
- **Unit:** Each skill run = 1 SRS file for 1 screen/feature.

## Supporting Flow Files

This skill has 3 supporting flow files, **read when needed**:

| File | Purpose | Trigger condition |
|------|---------|-------------------|
| `./elicit-flow.md` | Elicitation techniques + context ledger for STEP 0-1 | **Always read** — enriches STEP 0 and STEP 1 |
| `./data-model-flow.md` | Detailed data modeling | Screen has ≥ 3 complex entities, has state machine, or user requests |
| `./nfr-flow.md` | Detailed NFR writing with metrics | Domain requires compliance, screen is critical path, or user requests |

**Usage rules:**
- `elicit-flow.md` always applies — mandatory extension of STEP 0 + STEP 1
- `data-model-flow.md` and `nfr-flow.md` are optional — only activate when trigger conditions are met

## Output location

```
docs/srs/{spec-name}/
└── srs.md
```

- Directory `docs/srs/{spec-name}/` is at **workspace root**. Create if not exists.
- `{spec-name}` = kebab-case slug of screen/feature name (e.g., `login-screen`, `payment-transfer`).

## DOCX Export

When user requests `.doc` or `.docx` output format:

1. Complete the SRS workflow normally (create `srs.md` first).
2. Run export script:

```bash
python3 <skill-dir>/scripts/generate_doc.py docs/srs/{spec-name}/srs.md [output.docx]
```

- `<skill-dir>` = path to skill directory `aidlc-srs` (containing this SKILL.md file).
- If `output.docx` not specified, docx file will be created in same directory as `.md` file (e.g., `docs/srs/{spec-name}/srs.docx`).
- Script requires `python-docx` package. If not installed → run `pip install python-docx` first.

## Template

Use template at `./templates/srs.md` (relative path from SKILL.md) in this skill directory.

### Frontmatter

When creating output file, replace placeholders in frontmatter:

| Placeholder | Value |
|-------------|-------|
| `{tên ..., kebab-case}` in `name:` | Output name, kebab-case format, following the pattern in the template (e.g., `srs-login-screen`) |
| `{Tóm tắt 1 câu ...}` in `description:` | 1-sentence summary of the scope/purpose of this specific output (e.g., "SRS specifying the login screen feature") |
| `{Document path / URL}` in `based-on:` | Input file path or source document URL |
| `{username}` in `author:` | Determine by priority: `git config user.name` → OS username (`whoami` / `$USER`) → name from context |
| `{YYYY-MM-DD}` in `created-at:` | Current date (format `YYYY-MM-DD`) |
| `version:` | **Create (new):** inherit the `version` value from the template at generation time (helps trace which template version was used). Do not change it. **Update (existing):** bump version per Semantic Versioning — Patch (`x.y.Z`): typo fix, minor formatting; Minor (`x.Y.0`): add/modify sections, change logic, add new sections; Major (`X.0.0`): major structural changes, output format changes, breaking changes. Version only increments, never decrements. |
| `reviewer:` / `reviewed-at:` | Leave empty (reviewer will fill in) |
| `{username}` | Determine by priority: `git config user.name` → OS username → name from context |
| `{YYYY-MM-DD}` | Current date |
| `version:` | Keep as-is from template |
| `reviewer:` / `reviewed-at:` | Leave empty |

---

## Auto-detect mode — DO NOT ASK user

When skill is activated, **automatically** determine mode based on file system state:

1. Determine `{spec-name}` (kebab-case slug) from screen/feature name.
2. Check whether directory `docs/srs/{spec-name}/` exists.
   - If **not exists** → **Create mode** → start 4-step workflow (STEP 0 → STEP 3)
   - If **already exists** (has `srs.md` or variant) → **Edit mode** → switch to Edit Mode (see end of file)

DO NOT ASK user "create new or edit". Auto-detect. If user explicitly requests a specific mode (e.g., "recreate from scratch") → follow user's request.

---

## Red Flags — STOP IMMEDIATELY if violated

If you are doing ANY of the following → **STOP. Go back to the skipped step.**

- Asking user "create new or edit SRS" — must auto-detect by checking if `docs/srs/{spec-name}/` exists
- Writing SRS content without completing STEP 0 + STEP 1 (screen/feature name not determined, no brainstorm)
- Asking user about domain or scope — these 2 items are always self-determined via detect/default/assumption, never ask
- Asking user about each unclear point in STEP 1 instead of adding to Open Questions — only ask when input is so insufficient that no business logic can be inferred
- Skipping brainstorm because "input seems clear enough"
- Filling in information user hasn't provided without marking `[ASSUMPTION]`
- Writing FR with only 1 description line, no Main Flow numbered steps
- Writing BR/NFR that are vague without specific conditions or metrics
- Skipping error/alternative paths for FR
- UI Component without Behavior referencing FR-ID
- Validation without Error Message ID
- Output not matching the 7-section template structure
- Using banned phrases (anti-slop) without replacing with specific descriptions
- Combining multiple screens/features into 1 SRS file
- Skipping section 7 (Open Questions) when unclear points remain
- Overwriting old SRS file without notifying user (in Edit Mode, must specify which version is being updated)
- Writing FR containing implementation details (framework names, "use React", "query MySQL", "call function X")
- UI field has range/limit but no corresponding validation in Validations section
- BR or FR without Source (unknown where requirement came from)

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

### STEP 0: Receive input & Determine context

> **MANDATORY.** Cannot proceed to STEP 1 when screen/feature name is not determined.
> **Principle:** Only ask user when truly needed (screen/feature name cannot be determined). Domain and scope are self-determined via detect/default/assumption — never ask.
> **Reference:** Read `./elicit-flow.md` Phase 1 for structured context extraction.

1. Read input documents (URD, mockup, user story, ticket...).
2. **Classify input richness** (per elicit-flow Phase 1.1):
   - Rich / Medium / Lean / Insufficient → decide appropriate inference level.
3. **Screen/feature name:**
   - If clearly determinable from input → use it directly, just inform user, no confirmation needed.
   - If **cannot** be determined (input doesn't indicate name, or too ambiguous to infer) → this is the **ONLY question** that must be asked before proceeding.
4. **Domain:**
   - Attempt to detect domain from input (finance, healthcare, retail, education, logistics, agriculture, automotive, government, productivity).
   - If detected → inform: "I identified the domain as [X], applying corresponding NFR defaults." (inform only, DO NOT ask for confirmation)
   - If **not** detected or doesn't match any listed domain → **automatically use domain `general`**. DO NOT ASK user about domain under any circumstances.
5. **Scope — System Boundary (simplified):**
   - Infer boundaries (start/end of feature) from input.
   - Clearly identify: **in scope** (this screen specifies) vs **out of scope** (only interacts, mark `[CROSS-REF]`).
   - If clear → use directly. If ambiguous → mark `[ASSUMPTION]`, add to Open Questions (STEP 2 section 7) for user review later. DO NOT ask user at this step.
6. **Initialize Context Ledger** (per elicit-flow Phase 1.2):
   - Create trace table: Source → Decision → Target IDs → Status → Risk
   - Each requirements decision (BR, FR, UI, VAL) gets 1 row
   - Ledger is internal; feed trace info into `Source` field of BR/FR in SRS output

**GATE 0:** Screen/feature name determined (clear from input, or user answered the single question in step 3). Domain uses detection result or default `general`. Scope uses inference/assumption. Context ledger initialized. → No need to wait for user to confirm domain/scope before proceeding.

---

### STEP 1: Brainstorm & Clarify

> **MANDATORY.** Cannot skip this analysis step even if input "seems clear enough". But DO NOT ask user about each unclear point — self-infer and add to Open Questions.
> **Reference:** Read `./elicit-flow.md` Phase 2 for structured analysis.

1. **Actor Classification** (per elicit-flow Phase 2.1):
   - List all actors: Primary / Secondary / External system / Timer
   - Document specific role of actor with this screen
   - Source traceability for each actor

2. **Entity & Data Identification** (per elicit-flow Phase 2.2):
   - Identify entities this screen processes
   - Document key attributes + CRUD behavior
   - **If entities are complex (≥ 3, has state machine):** activate `./data-model-flow.md`

3. **Uncertainty Classification** (per elicit-flow Phase 2.3):
   - Classify all unclear points: `assumption` / `provisional` / `missing`
   - `assumption` → AI has reasonable basis to infer → `[ASSUMPTION]` in SRS + OQ
   - `provisional` → use default value → `[PROVISIONAL]` in SRS + OQ
   - `missing` → insufficient data → placeholder `Missing - OI-###` + mandatory OQ

4. **Glossary Building** (per elicit-flow Phase 2.4):
   - Build business glossary (domain-specific terminology for screen/feature)
   - Feed directly into SRS section 1.3 Definitions

5. **Update Context Ledger:**
   - Add new rows from analysis results
   - Verify each SRS section to be written has ≥ 1 row in ledger

6. **Pre-generation Checklist** (per elicit-flow Phase 3):
   - Verify sufficient conditions to proceed to STEP 2
   - If lacking → supplement via inference + mark accordingly

7. **Rare exception:** If input is so insufficient that no business logic can be inferred (e.g., only 1 generic sentence, no mockup, no flow) → may ask user for more information. This is an exception, not default behavior.

**GATE 1:** Actors, entities, glossary identified (via direct analysis or assumption). Context ledger complete. Uncertainty classified. Pre-generation checklist passed. No need to wait for user to confirm each point before generating — all assumptions/provisionals will be listed in Open Questions in STEP 2.

---

### STEP 2: Generate SRS

> **MANDATORY.** Output MUST match template structure. Template = CONTRACT. If output ≠ template structure → not complete.

Read template `./templates/srs.md` → generate content following the exact 7-section structure:

#### Section 1 — Overview
- Product Perspective: Where does this screen fit in the system?
- Product Functions: list function names (no detail)
- Definitions: glossary from Step 1
- Navigation: URL, menu path, screen flow
- Access Control: authentication + authorization
- References: links to related documents

#### Section 2 — Business Rules
- Each rule has ID (`BR-NNN`), Rule description, Note
- Rule must be **testable** — has specific, measurable conditions
- Reference from input + brainstorm
- **Source:** specify rule origin (URD section X, ticket #Y, user request, or `[ASSUMPTION]`)

#### Section 3 — UI Specification
- **Wireframe:** WF-NN, desc, version, reference/image
- **UI Components:** UI-NN with all: Label, Value, Control type, Format, Behavior (→ FR-ID), Note
- **Validations:** VAL-NN with all: UI Components, Trigger, Condition, Error Message (→ ERR-ID), Note
- **Error Messages:** ERR-NNN with Message + Note

#### Section 4 — Functional Requirements
- FR-NN with: Trigger, Main Flow (numbered steps), Note
- Main Flow references BR-ID when relevant
- Each FR must have at least 1 alternative/error path OR explicitly state "No exceptions"
- UI Component Behavior (UI-NN) must reference corresponding FR-ID
- **Source:** specify requirement origin (URD section X, ticket #Y, user request, or `[ASSUMPTION]`)
- **WHAT not HOW:** FR describes system behavior (system shall...), MUST NOT contain implementation details (framework names, specific algorithms, database engines, library names). If tech constraint is mandatory → write in Note, not in Main Flow.

#### Section 5 — Non-functional Requirements (optional)
- Only write when there are specific requirements or domain mandates
- If domain detected → read `./references/domains/{domain}.md` → inject relevant items with tag `[DOMAIN-DEFAULT]`
- **If screen is critical path or domain requires special compliance:** activate `./nfr-flow.md` for detailed NFR with metrics
- Each NFR must have specific metric (ms, %, count...)
- NFR without metric → **do not write in section 5**, convert to OQ
- Categories: Performance, Security, Logging & Auditing, Monitoring & Alerting, Availability, Compatibility
- Hide category if no content

#### Section 6 — Appendix
- Always include this section. Leave empty if no content.

#### Section 7 — Open Questions
- List of unanswered questions + proposals needing user confirmation.
- Each item has: ID (`OQ-NN`), question/proposal content, reference to related section (BR-xx, FR-xx, UI-xx...).
- **Sources of Open Questions:**
  - Missing information from input that AI cannot infer
  - `[ASSUMPTION]` needing user confirmation
  - UX, logic, or edge case improvement proposals AI discovered
  - NFR without specific metrics
  - Ambiguous business rules needing stakeholder clarification
- SRS **is not considered complete** while Open Questions remain unresolved.
- When user answers → update corresponding SRS content + remove or mark OQ as resolved.

**GATE 2:** Content quality checklist passed (see Quality Gates section below).

---

### STEP 3: Verify & Review

> **MANDATORY.** Cannot present output to user without passing all checks. If issues → fix first.

Run Output Quality Gate (criteria 13–19):

1. **Template match** — output matches all 7 sections?
2. **No placeholders remaining** — no `[TODO]`, `«...»`, `[TBD]`?
3. **Cross-ref integrity** — all referenced IDs exist?
4. **Readability** — tables not too wide, sentences not exceeding 40 words?
5. **Domain compliance** — if domain requires, are mandatory NFRs present?
6. **Anti-slop** — no generic AI phrases?
7. **Open Questions populated** — all assumptions and unclear points have OQ items?

If issues → fix → re-run check.
If PASS → present output to user.

**GATE 3:** User approved.

---

## Quality Gates — Details

### Group 1: Input Quality Gate (GATE 0 + GATE 1)

| # | Criterion |
|---|-----------|
| 1 | **Screen/feature name determined** — clear from input, or user answered the single question when inference was impossible |
| 2 | **Domain determined** — via detection from input or default `general`, never ask user |
| 3 | **Input thoroughly read** — URD/mockup/wireframe analyzed, ambiguous points listed |
| 4 | **Assumptions clearly marked** — All unconfirmed assumptions (including scope) tagged `[ASSUMPTION]` and present in Open Questions |
| 5 | **Business glossary ready** — Domain terminology defined before writing |

### Group 2: Content Quality Gate (GATE 2)

| # | Criterion |
|---|-----------|
| 5 | **Each UI Component has:** Label, Control type, Value source, Behavior (→ FR-ID) |
| 6 | **Each Validation has:** Trigger, Condition, Error Message ID |
| 7 | **Each FR has:** Trigger + Main Flow (numbered steps), BR reference when needed |
| 8 | **Business Rule testable** — has specific conditions, no vague words |
| 9 | **Cross-reference consistent** — FR↔BR, VAL↔ERR, UI Behavior↔FR |
| 10 | **ID format consistent** — BR-NNN, WF-NN, UI-NN, VAL-NN, ERR-NNN, FR-NN, PERF-NN, SEC-NN, LOG-NN, MON-NN, AVL-NN, CMP-NN |
| 11 | **Error handling complete** — Each FR has alternative/error path or states "No exceptions" |
| 12 | **NFR has specific metric** — Each NFR has measurable number (ms, %, count...) |
| 12a | **Open Questions complete** — All `[ASSUMPTION]` and unclear points have corresponding OQ |
| 12b | **Source traceability** — Each BR and FR must have Source field specifying origin (URD, ticket, user request, or `[ASSUMPTION]`) |
| 12c | **WHAT not HOW** — FR/BR describe system behavior, contain no implementation details (framework names, algorithms, DB engines, libraries) |

### Group 3: Output Quality Gate (GATE 3)

| # | Criterion |
|---|-----------|
| 13 | **Template match** — Output matches exact 7-section structure (Overview → BR → UI → FR → NFR → Appendix → Open Questions) |
| 14 | **No placeholders remaining** — No `[TODO]`, `«...»`, `[TBD]` in final output |
| 15 | **Cross-ref integrity** — All referenced IDs exist, no orphan IDs |
| 16 | **Readability** — Tables don't scroll horizontally. Sentences ≤ 40 words |
| 17 | **Domain compliance** — If domain requires, mandatory NFRs are present |
| 18 | **Anti-slop** — No generic AI phrases. Every sentence carries specific information |
| 19 | **Open Questions populated** — All `[ASSUMPTION]` and unclear points have corresponding OQ in section 7 |

---

## Anti-slop — Banned Phrases

Do not use the following phrases in SRS output:

- "to ensure", "for the purpose of"
- "optimize the experience"
- "enhance efficiency"
- "ensure security"
- "the system will handle appropriately"
- "quickly", "promptly" (without metric)
- "appropriate", "corresponding" (without specifying what)
- "ensure seamless", "leverage", "robust", "scalable" (without metric)

**Replace with:** specific description of behavior, conditions, numbers.

---

## Domain Knowledge — Injection mechanism

When domain is detected at STEP 0:

1. Read file `./references/domains/{domain}.md`
2. Inject default NFR/BR into output with tag `[DOMAIN-DEFAULT]`
3. User reviews → keep / remove / edit `[DOMAIN-DEFAULT]` items

Domain files available in `./references/domains/`:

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

## Requirement Language — Convention

| Word | Meaning | Example |
|------|---------|---------|
| **shall** | Mandatory | "The system shall display error message ERR-001" |
| **should** | Recommended | "The system should cache results for 5 minutes" |
| **may** | Optional | "The system may support dark mode" |

Do not use vague words: "fast", "efficient", "user-friendly", "reasonable", "appropriate".

---

## ID Convention

| Type | Format | Example |
|------|--------|---------|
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

1. **Do not generate SRS from 1 vague sentence.** If input is too little to infer any business logic → ask clarification at STEP 1 (rare exception). If input is sufficient to infer → self-infer + mark `[ASSUMPTION]` + add to Open Questions, do not ask.
2. **Assumptions must be transparent.** Every `[ASSUMPTION]` must explain the reasoning.
3. **Each run = 1 screen/feature.** Do not combine multiple screens into 1 SRS file.
4. **Output file versioning:** If file `docs/srs/{spec-name}/srs.md` already exists → automatically switch to Edit Mode (update existing content). Do not ask user. If user explicitly requests "recreate from scratch" → overwrite.
5. **Cross-reference between SRS:** When referencing another screen/feature → write `[CROSS-REF: {screen name}]`.

---

## Anti-rationalization — Unacceptable justifications

| Justification | Reality |
|---------------|---------|
| "Input is clear, no brainstorm needed" | Brainstorm discovers gaps that skimming misses. ALWAYS perform STEP 1. |
| "Simple feature, no error path needed" | Every FR can fail. Explicitly state "No exceptions" if truly none. |
| "User wants speed, skip verify" | Skipping verify = late-discovered bugs = double rework. DO NOT skip STEP 3. |
| "NFR doesn't need metric, no benchmark yet" | Write estimated number + add to Open Questions for user to confirm. Do not leave blank. |
| "Only 1 field changed, no cross-ref check needed" | 1 field change can affect VAL, FR, ERR. ALWAYS check cross-ref. |
| "Template too detailed for this feature" | Template = CONTRACT. Output MUST match structure. Sections not applicable → write N/A. |
| "I can infer this, no need to ask user" | Inference = assumption. MUST mark `[ASSUMPTION]` + add to Open Questions. |
| "General domain, no NFR needed" | General domain still has defaults (logging, availability, security). Read `general.md`. |
| "Writing specific API endpoint in FR for clarity" | FR describes WHAT (behavior), not HOW (implementation). API path goes in Note or separate tech spec. |
| "This requirement is obvious, no source needed" | No source = no audit trail. ALWAYS write origin. |

---

## Examples — Good vs Bad

### Business Rule

❌ **Bad:**
```
### BR-001
- **Rule:** The system shall handle login securely and appropriately
- **Note:**
```

✅ **Good:**
```
### BR-001
- **Rule:** If user enters wrong password 5 consecutive times → lock account for 30 minutes. Counter resets on successful login.
- **Source:** URD section 3.2 "Security Requirements"
- **Note:** Applies to both login form and API authentication.
```

### Functional Requirement

❌ **Bad:**
```
### FR-01
- **Trigger:** User submits form
- **Main Flow:** System processes data and returns result
- **Alternative / Error:** No exceptions
- **Note:**
```

✅ **Good:**
```
### FR-01
- **Trigger:** User clicks "Register" button (UI-05)
- **Main Flow:**
  1. Validate all fields per VAL-01 → VAL-04
  2. Send account creation request with payload: email, password (hashed), full_name
  3. If creation successful → display "Registration Successful" screen
  4. Send confirmation email to registered email (per BR-003)
- **Alternative / Error:**
  - Email already exists → display ERR-002
  - Server error → display ERR-003, log error (LOG-01)
  - Network timeout > 10s → display ERR-004, allow retry
- **Source:** URD section 2.1 "User Registration"
- **Note:** Password hash: bcrypt, cost factor = 12 (mandatory tech constraint from security team)
```

### UI Component

❌ **Bad:**
```
### UI-01
- **Desc:** Email input
- **Label:** Email
- **Value:** user email
- **Control type:** input
- **Format:**
- **Behavior:** submit form
- **Note:**
```

✅ **Good:**
```
### UI-01
- **Desc:** Registration email address input field
- **Label:** Email
- **Value:** Empty on load. User-entered value. If from invite link → pre-fill from query param `?email=`
- **Control type:** input (type="email")
- **Format:** RFC 5322 email format
- **Behavior:** FR-01 (registration form submit). On blur → VAL-01 (format validation)
- **Note:** Autofocus on page load
```

### NFR

❌ **Bad:**
```
### PERF-01
- **Scenario:** System must be fast
- **Requirement:** Respond promptly
- **Note:**
```

✅ **Good:**
```
### PERF-01
- **Scenario:** User submits registration form (FR-01) during peak hours (100 concurrent users)
- **Requirement:** API response time ≤ 500ms at P95. UI feedback (loading indicator) displays within ≤ 100ms after click.
- **Note:** Measured on production environment, excluding client-side network latency.
```

---

## Edit Mode — Modify existing SRS

When skill detects `docs/srs/{spec-name}/srs.md` already exists, or user requests SRS edit/update:

### Edit Process

1. **Read current SRS** — load file `docs/srs/{spec-name}/srs.md`
2. **Determine edit scope** — from user request or new input (changed URD, new mockup...), self-determine which parts need updating. If user specifies which part → prioritize that. If not → compare new input with current SRS to find diff.
3. **Analyze impact:**
   - Edit BR → check which FR references that BR → does FR need update?
   - Edit UI → check related VAL and FR
   - Edit FR → check UI Behavior pointing to that FR
   - Add/remove field → update corresponding UI + VAL + ERR
4. **Perform edit** — only modify relevant parts, keep unchanged parts intact
5. **Verify cross-ref** — after edit, re-run cross-ref integrity check
6. **Report changes** — list: sections modified, sections impacted, sections needing user review

### Edit Rules

- **Update directly** in existing file (overwrite in-place). Do not create new version unless user explicitly requests.
- **DO NOT modify unrelated sections** — only touch parts within scope.
- **MUST check impact** — 1 change can cascade to multiple sections.
- **MUST update Open Questions** — if edit creates new unclear points → add OQ.
- **MUST preserve IDs** — do not change IDs of existing items. New additions → continue numbering.
