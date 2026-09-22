---
name: aidlc-testcase
version: 3.1.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Generate professional test cases from requirement/spec: apply 4 design methods
  (EP/BVA/ST/EG) following an 8-group structured flow, bidirectional requirement ↔ test case
  traceability, self-checking quality gate, deduplication, and Excel export (with or without template).
  Accepts diverse inputs: spec markdown, spreadsheet, mockup URL, screenshot, wireframe, or
  direct prompt input. Always use this skill when the user mentions: writing test cases,
  creating tests, generating test scenarios, feature QA, supplementing tests for a bug fix,
  creating a test plan, exporting test cases to Excel — even when the user says
  only "create tests for X", "gen test case", "write tests", or "QA this".
---

# aidlc test case

## Path Configuration

Read `aidlc.config.yml` at the project root (if it exists) and map config keys to variables used throughout this skill:

| Key | Default | Variable |
|-----|---------|----------|
| `aidlc-testcase.cases_dir` | `docs/test/cases` | `{cases_dir}` — output directory |
| `aidlc-testcase.test_dir` | `docs/test` | `{test_dir}` — perspective.md & template.xlsx |
| `aidlc-workflow.specs_dir` | `context/specs` | `{workflow_specs_dir}` — requirements.md source |
| `aidlc-spec.specs_dir` | `docs/specs` | `{spec_specs_dir}` — SRS.md, BD.md source |

If `aidlc.config.yml` does not exist or a key is missing, use the default values shown above.

---

## Scope

Generate test cases for each spec/feature, output at:

```
{cases_dir}/{spec}/{spec}-{version}.md
```

- `{spec}` — feature name, kebab-case (e.g.: `payment-checkout`)
- `{version}` — semver inherited from template when creating new (e.g.: `1.0.0`), incremented on update

**When updating:** new file is created with new version; old file is **not automatically deleted** — by default left for user to manage. If user wants to replace old file → ask for confirmation before deleting.

## Input

### Required

- Spec/feature name — inferred from file name, requirement content, or user context. **Only ask again if cannot be determined.**
- Requirement source (at least 1 of the following forms):
  - SRS, Basic Design, BRD, user story, acceptance criteria, high-level requirement, or any input containing requirements
  - If user enters only spec name → prioritize searching in `{spec_specs_dir}/{spec}/` and `{workflow_specs_dir}/{spec}/`

### Optional

- `{test_dir}/perspective.md` — project-wide test perspective; apply additionally but **personalize for current spec** (don't copy verbatim; if conflict with requirement → requirement wins)
- Live mockup/prototype URL, screenshot, wireframe, UI mockup (image)

## Core Principles

### Independent from Code

Test perspective **must be independent of implementation**. Test cases are based on requirement and expected behavior, not on how code is written. Code may be wrong — test cases are the measure of right/wrong based on spec.

*(Do not apply this principle if user says generate test cases based on code.)*

### Gap Policy — applies to all input types

When a gap is detected in **any input source** (requirement, spec, user story, mockup, screenshot, prompt):

**Small, isolated gap** (does not affect other parts) → record in `## Open Questions`, continue generating test cases for remaining parts.

**Large or widespread gap** (affects many requirements, scope unclear) → stop, report user complete list of gaps in one go, don't save file until clarified.

After user answers → continue, record remaining open items in `## Open Questions`.

**Gap includes:** unclear requirements, conflict between sources, insufficient information to write test case, unconfirmed sub-requirement.

### Interaction Control

- Only ask when gap or blocking issue prevents continuing
- Combine all questions in one ask, avoid asking one-by-one
- Gaps user cannot answer → record in `## Open Questions`, don't write test cases for those parts

## Role of 4 Design Methods

| Method | Question Answered | Output |
|--------|-------------------|--------|
| **EP** | *"What input classes does this requirement have?"* | List of valid + invalid classes (requirement-specific) |
| **BVA** | *"At each class boundary, what specific values need testing?"* | Boundary points: min-1, min, max, max+1 |
| **ST** | *"What flows will real users actually go through?"* | Step-by-step scenario: precondition → steps → expected |
| **EG** | *"Based on experience, where is prone to break that 3 methods above didn't think of?"* | Supplementary cases outside EP/BVA/ST |

**Principles:**
- EP and BVA are a pair: EP determines boundary → BVA tests points at that boundary
- EP and ST are a pair: EP counts valid classes → ST writes scenario for each class
- EG **does not replace** EP/BVA/ST — only supplements after 3 methods are run

## Test Case Contract

Each test case must follow this format:

```markdown
### [P{0-3}] TC-{MODULE}-{NNN}: {Title}

- **Platform:** {Optional — omit if spec doesn't require multi-platform}
- **Category:** {Test case classification — see Category rules below}
- **Test Type:** {1 of 12 types}
- **Design Method:** {EP|BVA|ST|EG or combination}
- **Requirement:** {Reference to source requirement — see Requirement ID rules}
- **Precondition:** {prerequisite condition, or "None"}
- **Test Steps:**
  1. {Step 1}
  2. {Step 2}
  ...
- **Test Data:** {concrete data, no placeholders}
- **Expected Results:**
  1. {Expected result for step 1}
  2. {Expected result for step 2}
  ...
- **Notes:** {Source tag, assumption, dependency}
- **Status:** Not Run
- **Actual Result:**
- **Tester:**
```

### Test Type (12 Types)

Functional · Negative · Boundary · Validation · UI · Permission · Workflow · Security · Performance · Compatibility · Usability · Data Persistence

### Category (Test Case Classification)

Category is used to group related test cases by function/area, making review and test execution easier.

**Structure:** `{Level 1} > {Level 2} > {Level 3}` (separated by `>`)
- Level 1 (required): Main functional group (e.g.: Login Form, Shopping Cart)
- Level 2 (optional): More detailed subgroup (e.g.: Email Field, Save Button)
- Level 3 (optional): Use only when Level 2 group has >10 cases and needs smaller divisions for easier review

**Assignment rules:**
1. Group by function/UI component that the test case checks
2. Consistent within same spec — same component must use same Category
3. Name in **English**, concise, Title Case
4. Each test case has **exactly 1 Category**
5. Category must group **≥2 test cases** — if only 1 case → merge to parent level
6. Don't repeat test case title content — Category is group, title is specific description
7. **Level 1 must not duplicate test group names** (Navigation, Permission, UI, State/Flow, Logic, Performance, Security, Impact) — these are technical group names, not functional names

**Cross-category** (test case involving multiple components): assign by **primary purpose (action under test)**.
- e.g.: "Enter invalid email + short password + click Save → 3 errors" → `Login Form > Form Submission`
- e.g.: "Enter invalid email format" → `Login Form > Email Field`

**Order in output:**
1. Same Category placed adjacent
2. Within same Category: main case → variation → by frequency → by natural flow
3. Child category placed right after parent category
4. Order between Level 1 categories follows natural usage flow

### Writing Rules

- **Title**: Specific behavior. Forbidden vague terms: "correct", "normal", "valid" without details
- **Test Steps**: Each step has 1 action. Forbidden combining ("enter username and click login" → split into 2 steps). Step contains only action, not "verify/check"
- **Expected Results**: Must be observable + verifiable. Forbidden "system processes correctly", "displays normally"
- **Test Data**: Concrete data (e.g.: `email: test@example.com`). Forbidden `{email}`, `{username}`. For data dependent on other sources (e.g.: account for login) → clearly specify data type needed (e.g.: admin role account)
- **Numbering**: Steps and Expected Results numbered from 1, consecutive, equal quantity

### Execution Fields

| Field | Default when generating | Tester fills |
|-------|--------------------------|--------------|
| **Status** | `Not Run` | Update based on actual results |
| **Actual Result** | _(empty)_ | Record observed actual result |
| **Tester** | _(empty)_ | Name/ID of test executor |

**Status values:**

| Status | Meaning | When to use |
|--------|---------|------------|
| `Not Run` | Not executed | Default when generating test cases |
| `Passed` | Passed | Actual result matches expected |
| `Failed` | Failed | Actual result differs from expected |
| `Blocked` | Blocked | Cannot execute (dependency/environment not ready) |
| `Skipped` | Skipped | Don't need to test this time (out of scope, deprioritized) |
| `In Progress` | In progress | Tester is testing, conclusion pending |

## Requirement ↔ Test Case Traceability

### Bidirectional Traceability

- **Requirement → Test Cases**: each requirement ID maps to list of test case IDs
- **Test Case → Requirement**: each test case clearly states which requirement it covers

### Requirement ID

| Case | Format | Example |
|------|--------|---------|
| Document has clear code | Use directly | `FR-001`, `BR-001` |
| Document has no code | `"Document name" > "Category"` | `"Payment Spec" > "Checkout Rules"` |
| Category too large | Add line reference | `"Payment Spec" > "Checkout Rules" > Line 45` |
| User input directly in prompt | `[Prompt] > "Requirement summary"` | `[Prompt] > "Cart max 99 items"` |
| High-level requirement | `[High-level] > "Feature" > "Sub-req"` | `[High-level] > "Checkout" > "Validate payment"` |

Sub-requirement from high-level not confirmed by user → add to **Open Questions**.

**Coverage target: ≥ 95%** — Uncovered requirement → add to Open Questions.

## Metadata Header

Each test case file must have YAML frontmatter at start:

```markdown
---
name: test-cases-{spec name, kebab-case}
version: {version from template}
description: {One-sentence summary of which spec/feature is being tested}
based-on: {Document path / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# Test Cases: {Spec Name}
```

- **version**: create new → inherit from template; update → increment semver (Patch/Minor/Major)
- **author**: prioritize `git config user.name` → OS username → name from AI context
- **based-on**: requirement file path, URL, or `user prompt` if user entered directly
- **created-at**: current date (YYYY-MM-DD)

## Output Versioning

The `version` field in frontmatter follows semver (`MAJOR.MINOR.PATCH`):
- **Create new**: inherit as-is from template — don't change
- **Update**: Patch (typo/formatting) → Minor (add/modify cases, new coverage) → Major (structure change, breaking change). Version only increases, never decreases.

## Output Structure

See full template at `templates/test.md`.

Every test case file is generated in this order:

1. YAML frontmatter
2. `# Test Cases: {Spec Name}`
3. `## Requirement Summary`
4. `## Open Questions` — **only when** there are unclear requirements, missing information, or unconfirmed sub-requirements. Each item clearly states: question + related requirement + why test case can't be written. Don't write test cases for requirements in Open Questions.
5. `## Conventions & Terminology` — required for new files; take structure from `templates/test.md`, **translate all content to same language as test case**. Place before Test Cases so readers understand conventions before seeing tests.
6. `## Test Coverage Strategy`
7. `## Test Cases` (subsections by coverage area + category)

## Workflow

### Preparation — Read input and context

Perform before generating any test cases:

1. Determine `{spec}` from context (file name, content, or user input)
2. Read requirements in priority order:
   `{workflow_specs_dir}/{spec}/requirements.md` → `{spec_specs_dir}/{spec}/SRS.md` → `{spec_specs_dir}/{spec}/BD.md` → direct user input
3. If `{test_dir}/perspective.md` exists → read and remember to apply additionally
4. If mockup URL / screenshot / wireframe exists → review to understand UI flow and screen states
5. Apply Gap Policy: classify small gaps (record Open Questions, continue) vs large gaps (stop, ask user)

---

### Phase 1 — Generate test cases (following 8-group order)

**Step 0 — Read `references/writing-principles.md` (once before writing any cases)**

Apply throughout Phase 1.

Test cases are generated and organized in this order:

```
1. Navigation          (if applicable)
2. Permission          (if applicable)
3. UI                  (if applicable)
4. State / Flow        (if applicable)
5. Logic
   ├─ Invalid cases    (invalid classes + boundary cases + exception cases)
   ├─ Error cases      (blocking / flow-breaking errors)
   └─ Happy cases      (combination of valid input, full flow)
6. Performance         (if applicable)
7. Security            (if applicable)
8. Impact              (if applicable)
```

Each group only applies when spec is relevant — clearly state reason if skipping.

---

#### 1. Navigation

Refer to `references/navigation-cases.md` — select cases matching spec's navigation structure (menu, tab, breadcrumb, deep link, routing).

---

#### 2. Permission

Refer to `references/permission-cases.md` — select cases by spec's role/workflow (authentication, role-based access, workflow stage permission, resource-level permission).

---

#### 3. UI

**1 test case / (element × state)** — each state or variation of 1 element is a separate test case.

- **Test step**: open screen / trigger correct state → observe element
- **Expected result**: list each applicable item: type, text/default value, style, state, animation, display condition, hint/tooltip, datalist, responsive

---

#### 4. State / Flow

Read requirement/mockup, determine:
- State before/after each action (e.g.: select radio "Yes" → additional input appears; "No" → hidden)
- Transition between states (e.g.: Submit button only enabled when form valid; status Draft → Pending → Approved)
- Data retention/reset when changing state or returning to previous step

No suggestion file — entirely depends on requirement's business flow.

---

#### 5. Logic

##### Invalid cases

**Step 1 — EP: determine invalid classes (requirement-specific)**

For each input field, classify:
- Empty / missing (if required)
- Wrong data type
- Wrong format (email, phone, date...)
- Outside allowed range (< min or > max)
- Violates specific business rule of requirement

Each invalid class → 1 separate test case (isolate root cause).

**Step 2 — Suggestion file as completeness check**

After EP, compare with `references/invalid-cases.md`: "Any common invalid type that EP didn't catch?" → Supplement if missing, skip if already covered.

**Step 3 — BVA: boundary cases for each range-having class**

Get boundary values from `references/boundary-cases.md` by field type → 4 points: min-1, min, max, max+1:
- min-1 and max+1 → Invalid boundary cases
- min and max → Happy cases (valid)

**Step 4 — EG: exception cases**

Supplement after EP+BVA, only cases experience knows break easily: injection (SQL, XSS), unicode/emoji, extremely long string, precision errors, overflow. Refer to "Exception cases" section in `references/invalid-cases.md`.

---

##### Error cases

Refer to `references/abnormal-cases.md`. Classify cases:

- **ST exception flow** (clear step order): refresh/back mid-form, session timeout, slow network, skip workflow step, invalid transition
- **EG single trigger** (no sequential steps): double-click submit, concurrent edit, disable JavaScript

---

##### Happy cases

**Step 1 — EP: determine valid classes for each flow**

Determine flow — each flow is different input set:
- Flow 1 (basic): standard input set
- Flow 2 (alternate): replace ≥1 input with different choice (if requirement has branches)

For each flow, for each input, determine valid classes: representative class, special class still valid, min boundary, max boundary.

EP result: list of combinations (valid class₁ × valid class₂ × ...). Each combination = 1 happy case.

**Step 2 — ST: write scenario for each happy case**

Each happy case is complete scenario:
- Precondition: initial state
- Steps: enter inputs with values representing chosen valid class
- Expected result: verify result per test scope (UI, DB, API response...)

If multiple happy cases only change 1 field value → only record field change, don't repeat other fields.

---

#### 6. Performance

Refer to `references/performance-cases.md` — load time, response time, concurrent users, large dataset.

---

#### 7. Security

Refer to `references/security-cases.md` — authentication, injection, XSS, CSRF, IDOR, data exposure.

---

#### 8. Impact

Refer to `references/impact-cases.md` — data propagation, permission propagation, config & cache, side effects.

---

### Phase 2 — Priority Assignment

Load `references/test-priority.md` (once after all cases generated), assign P0/P1/P2/P3 to all cases in one pass.

Default priority by method:
- ST basic flow → P0
- EP valid core → P0/P1
- BVA (min, max valid) → P1; ST alternate flow → P1
- ST/EP invalid class → P1/P2; BVA (min-1, max+1 invalid) → P1/P2
- ST exception flow → P2; EG common → P2
- EG edge → P3

Check distribution: P0 10–15%, P1 30–40%, P2 30–40%, P3 10–15%.

### Phase 3 — Deduplication

Don't scan all — only check at **3 known intersection areas**:

- **Area 1 — EP ↔ BVA** (within Logic > Invalid cases): EP "class outside range" vs BVA "min-1/max+1" for same field → if duplicate: keep BVA (has concrete value), drop EP generic class
- **Area 2 — Permission ↔ Security**: session expired/IDOR appears in both groups → check angle (Permission = valid user denied; Security = attacker tries bypass) → if angle different: keep both; if same: merge
- **Area 3 — Happy case ↔ Impact**: "save success → display correct on result screen" vs "save success → module B reflects new data" → different scope → usually keep both; only merge if expected result identical

After handling 3 areas, apply Quality Check 5 questions to all remaining cases (see `references/deduplication-rules.md`).

### Phase 4 — Quality Gate (internal — not recorded in output)

Run complete checklist at `references/quality-gate.md`. If issues found → fix before output.

### Output

1. Save file `{cases_dir}/{spec}/{spec}-{version}.md` per Output Structure
2. Display summary to user
3. **If Open Questions exist** → notify user; when user answers → supplement corresponding test cases

### Excel Export (when user requests)

1. Identify source markdown file: `{cases_dir}/{spec}/{spec}-{version}.md`
2. **Check template**: does `{test_dir}/template.xlsx` exist

   **Case A — TEMPLATE EXISTS**:
   ```bash
   python3 scripts/export_xls_with_template.py \
     --input "{cases_dir}/{spec}/{spec}-{version}.md" \
     --template "{test_dir}/template.xlsx" \
     --output "{cases_dir}/{spec}/{spec}-{version}.xlsx"
   ```

   **Case B — NO TEMPLATE**:
   ```bash
   python3 scripts/export_xls.py \
     --input "{cases_dir}/{spec}/{spec}-{version}.md" \
     --output "{cases_dir}/{spec}/{spec}-{version}.xlsx"
   ```

3. Excel file has **2 sheets**:
   - **Overview**: Requirement Summary, Open Questions, Test Coverage Strategy, Conventions & Terminology
   - **Testcases**: Test case table with all columns

4. Special formatting:
   - "Status" column has **dropdown**: `Not Run`, `Passed`, `Failed`, `Blocked`, `Skipped`, `In Progress`
   - Markdown styles → corresponding font style: `**bold**`, `*italic*`, `__underline__`, `~~strikethrough~~`
   - Tables (Traceability Matrix) → bordered table, header bold + centered
   - Priority cell background color: P0=red, P1=orange, P2=green, P3=blue

See details at `docs/excel-template-guide.md`.

## Reference Documents

> **Don't read by default** — only read per instructions in each Workflow phase.

| File | Used in Phase | Purpose |
|------|---------------|---------| 
| `references/writing-principles.md` | **Start Phase 1 — once** | Test case writing principles, apply throughout |
| `references/test-design-methods.md` | Phase 1 as needed | Definition + detailed examples of 4 methods |
| `references/navigation-cases.md` | Phase 1 (group 1) | Navigation cases |
| `references/permission-cases.md` | Phase 1 (group 2) | Permission cases |
| `references/invalid-cases.md` | Phase 1 (Logic > Invalid cases) | Completeness check EP + EG exception |
| `references/boundary-cases.md` | Phase 1 (Logic > Invalid cases) | Value lookup for BVA by field type |
| `references/abnormal-cases.md` | Phase 1 (Logic > Error cases) | Suggestion cases for Logic > Error cases |
| `references/performance-cases.md` | Phase 1 (group 6) | Performance cases |
| `references/security-cases.md` | Phase 1 (group 7) | Security cases |
| `references/impact-cases.md` | Phase 1 (group 8) | Impact cross-module cases |
| `references/test-priority.md` | Phase 2 | Assign priority P0–P3 |
| `references/deduplication-rules.md` | Phase 3 | Deduplication rules + 5-question quality check |
| `references/quality-gate.md` | Phase 4 | Quality gate checklist |
| `templates/test.md` | Before Output | Template output file for test cases |
| `scripts/export_xls.py` | Excel Export | Generate Excel with default layout |
| `scripts/export_xls_with_template.py` | Excel Export | Generate Excel using custom template |
| `docs/excel-template-guide.md` | Excel Export | Guide to creating Excel template |
