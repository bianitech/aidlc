# SRS Flow — SRS Creation and Update Workflow

> This file contains the complete SRS process. Read by `SKILL.md` when routing into SRS mode.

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
   - If it **doesn't exist** → **Create** mode → start the 4-step workflow (STEP 0 → STEP 3)
   - If it **already exists** → **Edit** mode → switch to Edit Mode (see end of file)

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

**B — Content:**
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
- Overwriting an existing SRS file without notifying the user
- Writing an FR that contains implementation detail (framework name, "use React", "query MySQL", "call function X")
- A UI field has a range/limit but no corresponding validation in the Validations section
- Grouping multiple sub-elements (e.g., thumbnail, title, date) into the Value of a single UI-NN instead of creating separate UI-NNs for each element with its own Desc/Format/Behavior
- The Format field contains CSS/visual style (colors, padding, border-radius...) — Format is for data format only; style goes in Note
- A BR or FR has no Source

**C — Files & IDs:**
- `Reference / Image` for a Wireframe is not a markdown link/image pointing to the file already copied into `docs/specs/{spec-name}/`
- Wireframe HTML was provided but the AI did not inject `data-component-id` and did not run `mark_component_ids.py`
- Copying the original HTML wireframe file to `docs/specs/{spec-name}/` — only `{wireframe}_marked.html` is allowed there
- UI Component IDs are not sequential — must be assigned top-to-bottom, left-to-right, in one pass, before injecting into HTML

---

## Marking UI Component IDs in Wireframes

When the user provides a wireframe file, the skill **processes it automatically** — no confirmation needed:

1. **HTML:** AI injects `data-component-id` → runs `mark_component_ids.py` → **only copies the `{name}_marked.html` file** into `docs/specs/{spec-name}/`. The original HTML file is not copied.
2. **Other formats:** Copy the original file into `docs/specs/{spec-name}/`, show a manual marking guide.
3. **`Reference / Image`** in the Wireframe section always points to the copied file, using the correct markdown syntax:
   - Images (png, jpg, gif, svg, webp): `![Desc](filename.ext)`
   - HTML: `[{name}_marked.html]({name}_marked.html)`
   - Other formats (pdf…): `[filename.ext](filename.ext)`

### HTML wireframe — Automated process

**Step 1 — Assign UI Component IDs first:**

Before injecting into HTML, the AI must complete the UI Components list in the SRS with all IDs fully assigned. Numbering rules:
- Traverse the wireframe **top-to-bottom, left-to-right** (document order).
- Assign `UI-NN` sequentially — no gaps, no reusing old numbers.
- Only one pass; **do not add IDs after the list is finalized**.

**Step 2 — Inject `data-component-id` into the original HTML:**

The AI reads the HTML file at its original location, adds the `data-component-id="UI-NN"` attribute to each matching element, then **overwrites the original file**. **Do not copy the original file to `docs/specs/{spec-name}/`.**

```html
<input  data-component-id="UI-01" type="email" placeholder="Email" />
<button data-component-id="UI-05">Register</button>
<div    data-component-id="UI-03" class="avatar">...</div>
```

**Step 3 — Run the marking script:**

```bash
python3 <skill-dir>/scripts/mark_component_ids.py \
  {original-wireframe-path}/{wireframe}.html \
  docs/specs/{spec-name}/{wireframe}_marked.html
```

- Requires: `pip install beautifulsoup4`
- Result: **only `{wireframe}_marked.html`** exists in `docs/specs/{spec-name}/`.

### Other wireframe formats (IMAGE, Figma, PDF…)

Copy the file to the output directory, then show the message:

> ⚠️ **Wireframe is not HTML — manual marking required**
>
> Please mark UI Component IDs directly on the wireframe:
> - **Figma:** Use annotations or sticky notes, label `UI-NN` on each component.
> - **IMAGE:** Use an image editor (Preview, Canva, Photoshop…) to add a text label `UI-NN`.
> - **PDF:** Use Adobe Acrobat or a PDF annotation tool to add `UI-NN` annotations.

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

> **MANDATORY.** Read `./references/srs-extended-flows/elicit-flow.md` Phase 1 to perform structured context extraction.

- Read and classify the input (Rich / Medium / Lean / Insufficient — see elicit-flow Phase 1.1).
- **Screen/feature name:** Infer from input → inform the user. If it cannot be determined → this is the **ONLY question** permitted.
- **Domain:** Detect from input → inform only, do not ask for confirmation. If not detected → use `general`.
- **Scope:** Infer the in/out-of-scope boundary. Ambiguous points → `[ASSUMPTION]` + OQ. Do not ask the user.
- **Context Ledger:** Initialize the trace table per elicit-flow Phase 1.2. Feed into the `Source` field of BR/FR.

**GATE 0:** Screen/feature name determined. Domain = detected or `general`. Scope = inferred. Ledger initialized.

---

### STEP 1: Brainstorm & Clarify

> **MANDATORY.** Do not skip even if the input "seems clear enough". Read `./references/srs-extended-flows/elicit-flow.md` Phase 2 to perform structured analysis.

- **Actors** (Phase 2.1): Classify Primary / Secondary / External system / Timer + source traceability.
- **Entities & Data** (Phase 2.2): CRUD behavior per entity. If ≥ 3 entities with a state machine → activate `./references/srs-extended-flows/data-model-flow.md`.
- **Uncertainty** (Phase 2.3): Classify `assumption` / `provisional` / `missing`. Tag `[ASSUMPTION]`/`[PROVISIONAL]`. `missing` → placeholder `Missing - OI-###` + mandatory OQ.
- **Glossary** (Phase 2.4): Feed directly into SRS section 1.3 Definitions.
- **Pre-generation Checklist** (Phase 3): Verify conditions met → fill gaps via inference if needed.
- **Rare exception:** If the input is so insufficient that no business logic can be inferred at all → ask for clarification.

**GATE 1:** Actors, entities, glossary determined. Uncertainty classified. Checklist passed.

---

### STEP 2: Generate SRS

> **MANDATORY.** Output MUST match the template structure. Template = CONTRACT.

Read template `./templates/SRS.md` → generate content following the exact 7-section structure:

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
- **Source:** clearly note the rule's origin (URD section X, ticket #Y, user request, or `[ASSUMPTION]`)

#### Section 3 — UI Specification
- **Wireframe:** WF-NN, desc, version. Copy the wireframe file to `docs/specs/{spec-name}/` when writing this section. HTML → AI auto-injects `data-component-id` then runs `mark_component_ids.py`. `Reference / Image` must be a markdown link/image pointing to the copied file.
- **UI Components:** UI-NN with: Label, Value, Control type, Format, Behavior (→ FR-ID), Note
  - **Granularity:** Each sub-element with its own Desc/Format/Behavior → must be a separate UI-NN.
  - **Format:** Only describes **data** format. Do not write CSS/visual style — style goes in Note.
- **Validations:** VAL-NN with: UI Components, Trigger, Condition, Error Message (→ ERR-ID), Note
- **Error Messages:** ERR-NNN with Message + Note

#### Section 4 — Functional Requirements
- FR-NN with: Trigger, Main Flow (numbered steps), Note
- Main Flow references BR-ID when relevant
- Each FR must have at least 1 alternative/error path OR clearly state "No exception"
- **Source:** clearly note the requirement's origin
- **WHAT not HOW:** FR describes system behavior, must NOT contain implementation detail

#### Section 5 — Non-functional Requirements (optional)
- Only write when there's a specific requirement or the domain requires it
- If a domain was detected → read `./references/domains/{domain}.md` → inject relevant items with tag `[DOMAIN-DEFAULT]`
- **Critical path or domain compliance:** activate `./references/srs-extended-flows/nfr-flow.md`
- Every NFR must have a specific metric (ms, %, count...)
- An NFR with no metric → **do not write it in section 5** — turn it into an OQ instead

#### Section 6 — Appendix
- Always include this section. Leave empty if there's no content.

#### Section 7 — Open Questions
- List of unresolved questions + proposals requiring user confirmation.
- Each item has: ID (`OQ-NN`), the question/proposal content, a reference to the related section.
- **Field names are always in English:** `Question / Proposal`, `Related to`, `Answer`.
- The SRS is **not considered complete** while Open Questions remain unanswered.

**GATE 2:** Content quality checklist passed (see Quality Gates section below).

---

### STEP 3: Verify & Review

> **MANDATORY.** Do not present the output to the user until all checks pass.

Run the Output Quality Gate (criteria 19–25):

1. **Template match** — does the output match the exact 7 sections?
2. **No placeholders remain** — no `[TODO]`, `«...»`, `[TBD]`?
3. **Cross-ref integrity** — do all referenced IDs exist?
4. **Readability** — tables aren't too wide, sentences aren't over 40 words?
5. **Domain compliance** — if the domain requires it, are all mandatory NFRs present?
6. **Anti-slop** — no generic AI phrases?
7. **Open Questions populated** — does every assumption and unclear point have an OQ item?

If there are issues → fix → re-run the check. If PASS → present the output to the user.

**GATE 3:** User approved.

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

### Group 2: Content Quality Gate (GATE 2)

| # | Criterion |
|---|-----------|
| 6 | **Each UI Component has:** Label, Control type, Value source, Behavior (→ FR-ID) |
| 7 | **UI Granularity:** Sub-elements with their own Desc/Format/Behavior → must be separate UI-NNs |
| 8 | **UI Format is data-only:** Format contains only data format, not CSS/visual style — style goes in Note |
| 9 | **Each Validation has:** Trigger, Condition, Error Message ID |
| 10 | **Each FR has:** Trigger + Main Flow (numbered steps), referencing BR when needed |
| 11 | **Business Rule is testable** — has a specific condition, no vague wording |
| 12 | **Cross-reference is consistent** — FR↔BR, VAL↔ERR, UI Behavior↔FR |
| 13 | **Consistent ID format** — BR-NNN, WF-NN, UI-NN, VAL-NN, ERR-NNN, FR-NN, PERF-NN, SEC-NN, LOG-NN, MON-NN, AVL-NN, CMP-NN |
| 14 | **Complete error handling** — Each FR has an alternative/error path or states "No exception" |
| 15 | **NFR has a specific metric** — Each NFR has a measurable number (ms, %, count...) |
| 16 | **Open Questions complete** — Every `[ASSUMPTION]` and unclear point must have a corresponding OQ |
| 17 | **Source traceability** — Each BR and FR must have a Source field clearly noting its origin |
| 18 | **WHAT not HOW** — FR/BR describes system behavior, not implementation detail |

### Group 3: Output Quality Gate (GATE 3)

| # | Criterion |
|---|-----------|
| 19 | **Template match** — Output matches the exact 7-section structure |
| 20 | **No placeholders remain** — No `[TODO]`, `«...»`, `[TBD]` in the final output |
| 21 | **Cross-ref integrity** — Every referenced ID exists, no "orphaned" IDs |
| 22 | **Readability** — Tables don't scroll horizontally. Sentences aren't over 40 words |
| 23 | **Domain compliance** — If the domain requires it, all mandatory NFRs are present |
| 24 | **Anti-slop** — No generic AI phrases. Every sentence carries specific information |
| 25 | **Open Questions populated** — Every `[ASSUMPTION]` and unclear point has a corresponding OQ in section 7 |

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
| "The user wants speed, skip the verify step" | Skipping verify = late-discovered bugs = double the fix cost. DO NOT skip STEP 3. |
| "NFR doesn't need a metric because there's no benchmark yet" | Write an estimated number + put it in Open Questions for user confirmation. |
| "Only 1 field changed, no need to check cross-ref" | A 1-field change can affect VAL, FR, ERR. ALWAYS check cross-ref. |
| "The template is too detailed for this feature" | Template = CONTRACT. Output MUST match the structure. Mark non-applicable sections as N/A. |
| "I can infer this myself, no need to ask the user" | Inference = assumption. MUST mark `[ASSUMPTION]` + put it in Open Questions. |
| "It's the general domain so no NFR is needed" | The general domain still has defaults (logging, availability, security). Read `general.md`. |
| "Write the specific API endpoint name in the FR for clarity" | FR describes WHAT (behavior), not HOW (implementation). API path belongs in the Note or a separate tech spec. |
| "Everyone knows this requirement, no need to note the source" | No source = not auditable. ALWAYS note the origin. |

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
