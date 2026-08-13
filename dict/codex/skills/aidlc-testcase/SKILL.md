---
name: aidlc-testcase
version: 1.3.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Generates professional test cases from requirements/specs. Applies 4 design methods
  (EP/BVA/ST/EG), bidirectional requirement ↔ test case traceability, self-checking quality gate,
  deduplication, and diverse input support (markdown, spreadsheet, mockup URL, screenshot, wireframe).
  Use when the user wants to create new test cases, add test cases for a bug fix, or mentions
  testing/QA for a spec/feature.
---

# aidlc test case

## Scope

Generates test cases for each spec/feature, with output at:

```
docs/test/cases/{spec_name}.md
```

## Input

### Required

- Name of the spec/feature to generate test cases for. **If missing → ask the user.**
- Requirement source (at least 1 of the following forms):
  - `context/specs/{spec_name}/requirements.md` (highest priority if it exists)
  - BRD, user story, acceptance criteria, ticket text
  - Spreadsheet (.xlsx, .csv)
  - Markdown/docx/pdf file

### Optional

- `docs/test/perspective.md` — the project's general test perspective (if it exists, applied as an addition to the current spec)
- Live mockup/prototype URL
- Screenshot, wireframe, UI mockup (image)
- An existing test case template
- Old test cases (`docs/test/cases/{spec_name}.md`) — when adding cases for a bug fix

### Bug fix flow

When the user requests test case generation for a bug fix:
1. Identify which spec/feature the bug belongs to
2. Read the existing test cases at `docs/test/cases/{spec_name}.md`
3. Append new cases to the end of the file — do not delete/modify existing cases
4. Mark new cases with the comment `<!-- Added for bug fix: {short description} -->`

## Core Principles

### Independent from code

The test perspective **must be independent from the implementation**. Test cases are based on requirements and expected behavior, not on how the code is written. Code can be wrong — the test case is the yardstick for right/wrong based on the spec.

### Conflict resolution

When requirements, mockup/prototype, and other sources conflict with each other:
- **Ask the user to clarify** — record it in the `Clarifications Needed` section
- Only ask when the conflict affects P0/P1 test cases
- Minor conflicts (P2/P3): make your own assumption, and note it clearly in `Assumptions`
- Don't ask when it's not necessary — proceed automatically when things are fine

### Interaction control

- Only ask when: required information is missing, there's a serious conflict, or ambiguity affects P0/P1
- Don't ask when: there's enough information to decide independently, or it's only a P2/P3 edge case
- Batch multiple questions together in a single ask — avoid asking one at a time

## 4 Test Design Methods (applied systematically)

Apply sequentially, each method building on the previous one:

```
EP (Equivalence Partitioning)
    ↓
BVA (Boundary Value Analysis)
    ↓
ST (Scenario Testing)
    ↓
EG (Error Guessing)
```

See `references/test-design-methods.md` for details on each method.

## Mandatory Test Coverage Areas

Depending on the feature/screen, you **must** cover at least the following groups (a group can be skipped if not applicable, but the reason must be documented):

| Group | Description | When it applies |
|------|--------|-----------------|
| **Navigation** | Navigation, routing, breadcrumb, menu, tab, deep link | Has UI navigation |
| **UI** | Style, type, display conditions, value, hint, label/text, placeholder, tooltip, validation, events | Has a UI |
| **Response (API)** | Status code, response body, error response, timeout, retry | Has API calls |
| **Data Flow** | User input → API request → DB storage → Display on the result screen | Has a data flow |
| **Performance** | Load time, response time, concurrent users, large dataset | Feature has performance requirements or high traffic |
| **Security** | Authentication, authorization, injection, XSS, CSRF, data exposure | Handles sensitive data or access control |
| **Impact** | Effect on other modules/features when changed | Feature has dependencies on other modules |

### Test data for each case

For each input field/parameter, test the following cases:

| Type | Description |
|------|--------|
| **Valid** | Valid data, happy path |
| **Invalid** | Invalid data (format, type, logic) |
| **Boundary** | Values at the boundary (min, max, min-1, max+1) |
| **Special** | Null, empty, special chars, unicode, emoji, SQL injection, XSS, extremely long, concurrent |

See `references/boundary-edge-case-checklist.md` for details on boundary/edge cases.

## Test Type

Each test case must be assigned 1 of 12 types:

- Functional
- Negative
- Boundary
- Validation
- UI
- Permission
- Workflow
- Security
- Performance
- Compatibility
- Usability
- Data Persistence

## Priority & Distribution

### Target distribution ratio

| Priority | Ratio | Primary source |
|----------|--------|-------------|
| **P0** | 10–15% | Basic flow (ST) + core valid class (EP) |
| **P1** | 30–40% | Alternate flow + BVA + main invalid class |
| **P2** | 30–40% | Exception flow + common EG + negative cases |
| **P3** | 10–15% | Edge EG + compatibility + minor UX |

### Priority assignment rules

1. Determine the case type → assign a default priority
2. Increase condition (+1): related to money, security, high frequency, defect history
3. Decrease condition (-1): rarely used, has a fallback, UX-only
4. Clamp within [P0, P3]

See `references/test-priority.md` for details.

## Quality Gate (self-check before output)

Before producing the output, you **must** pass all of the following criteria:

```
□ Coverage ≥ 95% — each requirement has ≥1 test case
□ P0 within 10–15%
□ P1 within 30–40%
□ Each requirement is covered by ≥1 design method
□ 7 mandatory coverage areas have been reviewed (either covered or the reason for skipping is documented)
□ No "invented" test case outside the requirements
□ No semantically duplicate test cases
□ No placeholders ({username}, {password}, ...) — must use concrete data
□ Number of Test Steps = Number of expected results
□ Each case has exactly 1 clear purpose
□ Each test case has a valid Category (not empty, correct multi-level format)
□ Test cases in the same Category are placed adjacent to each other in the output
```

If any criterion fails → fix it yourself → re-check → only output once everything passes.

## Deduplication Rules

Apply before output. See `references/deduplication-rules.md` for details.

### Detecting duplicates

Two cases are considered duplicates when **all** of the following elements are the same:
- Module/feature
- Role/permission context
- Preconditions
- Action under test
- Input category (not the specific value)
- Expected result

### Handling

- **Merge**: combine test data into 1 case when only the specific value differs
- **Keep separate**: when role, workflow stage, validation rule, error message, severity, or UI vs backend behavior differs

### State variant dedup

- If a rule has already been verified by a specific case, **do not** create an additional variant that only differs in data state
- Remove additional cases such as "when simultaneous", "when mixed", "when coexisting" if they verify the same objective

## Requirement ↔ Test Case Traceability

### Bidirectional traceability

- **Requirement → Test Cases**: each requirement ID maps to a list of test case IDs
- **Test Case → Requirement**: each test case clearly states which requirement it covers

### Requirement ID

Determine the requirement reference based on the source document:

1. **Source document HAS a clear requirement code** → use it directly
   - Example: `FR-001`, `BR-001`, `GBR-001`, `REQ-001`, `US-001`
2. **Source document has NO code** → use the format: `"Short document name" > "Category"`
   - Example: `"Payment Spec" > "Checkout Rules"`, `"User Story #42" > "Validation"`
3. **Category too large (many requirements in the same category)** → add a line/row reference
   - Example: `"Payment Spec" > "Checkout Rules" > Line 45`, `"BRD v2" > "Security" > Row 12`
4. **User enters the requirement directly in the prompt** (no document) → use the format: `[Prompt] > "Brief summary of the requirement"`
   - Example: `[Prompt] > "Login must support 2FA"`, `[Prompt] > "Cart max 99 items"`
5. **User only provides a high-level requirement** (general description, not yet detailed) → the AI decomposes it into sub-requirements, using the format: `[High-level] > "Feature" > "Sub-requirement"`
   - Example: `[High-level] > "Checkout" > "Validate payment method"`, `[High-level] > "Checkout" > "Calculate shipping fee"`
   - Clearly note in the **Assumptions** section that this is an AI-decomposed sub-requirement not yet confirmed by the user

### Coverage target: ≥ 95%

- Uncovered requirements → flag a warning in the output
- Record the Traceability Matrix at the end of the output file

## Live Mockup / Prototype URL Review

When the user provides a URL:

1. Open the URL, note the page title and load status
2. Navigate through pages/tabs/menus/buttons
3. Open dropdowns, modals, filters (non-destructive only)
4. Record every UI element, state, field, and control
5. Compare against requirements → Gap Analysis
6. Do not submit destructive actions unless the user explicitly allows it

When the site is inaccessible (login required, broken, blank) → record the limitation and continue with requirements + screenshots.

## Gap Analysis (Requirement vs Mockup)

When both requirements and mockup/screenshot/URL are available:

| Gap type | Description |
|----------|--------|
| ✅ Requirement present in mockup | UI correctly implemented |
| ⚠️ Requirement missing from mockup | UI not yet implemented |
| 🆕 Mockup has extra | UI has a feature outside the spec |
| ❌ Conflict | Requirement says something different from the mockup |
| ❓ Needs clarification | Not enough information to conclude |

## Test Case Contract

Each test case must follow this format:

```markdown
### [P{0-3}] TC-{MODULE}-{NNN}: {Title}

- **Category:** {Test case classification — see the Category rules below}
- **Test Type:** {1 of 12 types}
- **Design Method:** {EP|BVA|ST|EG or a combination}
- **Requirement:** {Reference to the source requirement — see Requirement ID rules}
- **Precondition:** {precondition, or "None"}
- **Test Steps:**
  1. {Step 1}
  2. {Step 2}
  ...
- **Test Data:** {concrete data, no placeholders}
- **Expected Results:**
  1. {Result corresponding to step 1}
  2. {Result corresponding to step 2}
  ...
- **Notes:** {Source tag, assumption, dependency}
- **Status:** Not Run
- **Actual Result:**
- **Tester:**
```

### Category (test case classification)

Category is used to group related test cases by function/area, making review and test execution easier.

#### Category structure

Category supports **multiple levels** (hierarchical), separated by `>`:

```
{Level 1} > {Level 2} > {Level 3}
```

- **Level 1** (required): Main functional group (e.g., Login Form, User Profile, Shopping Cart)
- **Level 2** (optional): More detailed sub-group (e.g., Email Field, Save Button, Filter Panel)
- **Level 3** (optional): Sub-sub-group if needed (e.g., Format Validation, Click Event)

Examples:
- `Login Form > Email Field > Format Validation`
- `Login Form > Save Button`
- `Checkout > Payment Method > Credit Card`
- `User Profile > Avatar Upload`

#### Category assignment rules

1. **Based on function/UI component**: Group by the UI component or business function that the test case checks
2. **Consistent within the same spec**: Test cases that check the same component/function must use the same Category
3. **Appropriate granularity**: Not too generic (the whole feature is 1 category) and not too detailed (each case is its own category)
4. **Category names in English**, concise, easy to understand, using Title Case
5. **Each test case has exactly 1 Category** — Category is an organization/grouping tool, not a tagging system

#### Cross-category (test case involving multiple components)

When a test case operates on multiple inputs/components at once (e.g., submitting a form with multiple invalid fields simultaneously), assign the Category based on the **primary purpose (action under test)**, not on each individual input:

- Determine: **what behavior is this test case checking?** → that is the Category
- Example:
  - "Enter invalid email + short password + click Save → 3 errors" → `Login Form > Form Submission` (purpose: check submit behavior)
  - "Click Save when the form is empty" → `Login Form > Form Submission`
  - "Enter email with wrong format" → `Login Form > Email Field` (purpose: check email validation)
- **Do not** create multiple Categories for 1 case, **do not** duplicate a case across multiple groups

#### Granularity principles for Category

- A Category must be able to **group ≥2 test cases**. If a category only contains 1 case → merge it up to the parent level
- **Do not repeat the test case title's content** — Category is the grouping, title is the specific description
- Usually **2 levels** is enough. Only use a 3rd level when a level-2 group has >10 cases and needs to be split further for easier review
- Good example: `Login Form > Email Field` (groups 5 different email validation cases)
- Bad example: `Login Form > Email Field > Format Validation` (too detailed, overlaps with the title)

#### Category ordering rules

In the output, test cases **must be grouped by Category** and sorted as follows:

1. Same Category placed adjacent to each other
2. Within the same Category, sort by Priority (P0 → P3)
3. Child Category placed right after the parent Category
4. Order among level-1 Categories follows the natural usage flow (navigation flow) or level of importance

#### Displaying Category in the output

In the output markdown file, add a heading for each Category group:

```markdown
## Test Cases

### Navigation

#### Login Form > Email Field

##### [P0] TC-LOGIN-001: ...
##### [P1] TC-LOGIN-002: ...

#### Login Form > Submit Button

##### [P1] TC-LOGIN-003: ...

### UI

#### User Profile > Avatar Upload

##### [P1] TC-PROF-001: ...
```

Note: Category headings use a heading level lower than the coverage area heading.

### Execution Fields (filled in by the tester during execution)

| Field | Default when generated | Filled in by tester |
|-------|-------------------|-------------|
| **Status** | `Not Run` | Update based on the actual result |
| **Actual Result** | _(empty)_ | Record the actually observed result |
| **Tester** | _(empty)_ | Name/ID of the person who performed the test |

### Status values

| Status | Meaning | When to use |
|--------|----------|--------------|
| `Not Run` | Not yet executed | Default when generating test cases |
| `Passed` | Passed | Actual result matches the expected result |
| `Failed` | Failed | Actual result differs from the expected result |
| `Blocked` | Blocked | Cannot be executed (dependency/environment not ready) |
| `Skipped` | Skipped | Not needed for this round (out of scope, deprioritized) |
| `In Progress` | In progress | Tester is currently testing, no conclusion yet |

### Metadata Header

Each test case (markdown) file must have YAML frontmatter at the very top of the file (before the title):

```markdown
---
name: test-cases-{spec name, kebab-case}
version: {version from the template}
description: {1-sentence summary of which spec/feature is being tested}
based-on: {Document path / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# Test Cases: {Spec Name}
```

- **name**: output name, kebab-case format, following the pattern in the template (e.g., `test-cases-payment-checkout`)
- **version**: handled based on the case:
  - **Create (new):** inherit the `version` value from the template as-is at the time of generation. Do not change it automatically.
  - **Update:** increment the version according to the semver rules in the [Output Versioning](#output-versioning) section. Version only increases, never decreases.
- **description**: a 1-sentence short description of which spec/feature is being tested — do not repeat the content of the Requirement Summary (e.g., "Test cases for the order payment feature")
- **based-on**: path to the source requirement file (e.g., `context/specs/payment/requirements.md`) or a URL. If the user wrote the requirement directly in the prompt (no document) → use the value `user prompt`
- **author**: the user's name, determined in this priority order:
  1. `git config user.name` (if available in the workspace)
  2. OS username (`whoami` / `$USER`)
  3. The user's name from the AI assistant's context/prompt (final fallback)
- **created-at**: the file creation date, filled in automatically by the AI with the current date (format `YYYY-MM-DD`)
- **reviewer**: leave empty, the reviewer will fill in their name
- **reviewed-at**: leave empty, the reviewer will fill in the review date

For Excel files: the metadata header only appears on the **Overview sheet**, right below the doc title.

### Writing rules

- **Title**: Specific behavior. Vague words are forbidden: "correct", "normal", "valid" without accompanying detail
- **Test Steps**: Each step is exactly 1 action. Combining steps is forbidden ("enter username and click login" → split into 2 steps). A step contains only the action, not "verify/check"
- **Expected Results**: Must be observable + verifiable. "the system processes correctly", "displays normally" are forbidden
- **Test Data**: Concrete data (e.g., `email: test@example.com`). `{email}`, `{username}` are forbidden
- **Numbering**: Steps and Expected Results are numbered starting from 1, consecutively, with equal counts

## Output Versioning

Each output file has a `version` field in the YAML frontmatter, following Semantic Versioning (semver):

```
version: MAJOR.MINOR.PATCH
```

**Handling `version` by case:**

- **Create (new):** inherit the `version` value from the template as-is at the time of generation (helps trace which template version was used). Do not change it automatically.
- **Update an existing output file:** increment `version` in the frontmatter based on the degree of content change:

| Change type | Increment | Example |
| --- | --- | --- |
| Fix typos, minor formatting | **Patch** (`x.y.Z`) | `1.0.0` → `1.0.1` |
| Add/edit sections, change output logic, add a new coverage area | **Minor** (`x.Y.0`) | `1.0.1` → `1.1.0` |
| Major structural change, change output format, breaking change that makes the old test case file incompatible | **Major** (`X.0.0`) | `1.1.0` → `2.0.0` |

- Version only increases, never decreases.

## Output Structure

See the full template at `templates/test.md`.

### Mandatory sections in the output

Every generated test case file **must** contain all of the following sections (in this exact order):

1. YAML frontmatter (metadata header)
2. `# Test Cases: {Spec Name}`
3. `## Requirement Summary`
4. `## Live Mockup Observation Summary` (only when there is a URL)
5. `## Requirement vs Mockup Gap Analysis` (only when there is a mockup)
6. `## Assumptions`
7. `## Clarifications Needed`
8. `## Test Coverage Strategy`
9. `## Test Cases` (with coverage area + category subsections)
10. `## Traceability Matrix`
11. `## Quality Gate Results`
12. `## Conventions & Terminology` — **mandatory**, copy exactly from the template, helps the reader understand the notation without needing external documentation
13. `## Missing/Unclear Requirements`
14. `## Suggested Improvements`

None of the mandatory sections may be omitted. If a section doesn't apply, write "None" or "Not applicable".

## Workflow

### Phase 1: Intake & Context

1. Determine the spec/feature name (ask if missing)
2. Read `context/specs/{spec_name}/requirements.md` if it exists
3. Read `docs/test/perspective.md` if it exists (the project's general test perspective)
4. Read the old test cases at `docs/test/cases/{spec_name}.md` if it exists (for bug fixes)
5. Take in additional inputs: spreadsheet, mockup, URL, screenshot

### Phase 2: Requirement Analysis

1. Extract features, modules, screens, fields, actions, business rules
2. Assign requirement references:
   - If the source has a clear code (FR-xxx, BR-xxx, ...) → use it directly
   - If there's no code → use `"Short document name" > "Category"`
   - If the category is too large → add a line/row reference: `"Doc" > "Category" > Line N`
   - If the user entered it directly in the prompt → `[Prompt] > "Requirement summary"`
   - If the user only provided a high-level requirement → the AI decomposes it: `[High-level] > "Feature" > "Sub-requirement"`
3. Classify requirements by module/area
4. Identify ambiguity → only ask about P0/P1 critical items, self-decide the rest

### Phase 3: Mockup/Prototype Review (if available)

1. Open the URL or read the screenshot/wireframe
2. Record UI elements, states, flows
3. Compare against requirements → Gap Analysis
4. Record conflicts that need clarification

### Phase 4: Test Design

Apply EP → BVA → ST → EG sequentially for each requirement:

1. **EP**: Equivalence partitioning for every input (valid/invalid)
2. **BVA**: Boundary testing for each equivalence class
3. **ST**: Build basic/alternate/exception flow scenarios
4. **EG**: Add cases based on experience + risk

Make sure to cover the 7 mandatory areas (Navigation, UI, Response, Data Flow, Performance, Security, Impact).

### Phase 5: Quality Gate

1. Check coverage ≥ 95%
2. Check priority distribution
3. Check deduplication
4. Check the format contract (no placeholder, steps = expected count)
5. If failing → fix it yourself → re-check

### Phase 6: Output

1. Generate the `docs/test/cases/{spec_name}.md` file according to the Output Structure
2. If it's a bug fix: append new cases to the old file
3. Show a summary to the user
4. **If there are "Missing/Unclear Requirements"** → notify the user to review:
   - List the missing/unclear items
   - Ask: _"There are {N} unclear requirements. Would you like to review/answer now or later?"_
   - If the user answers → update the corresponding test cases
   - If the user skips → keep the section as-is, note "Pending clarification"

### Phase 7: Excel Export (when requested by the user)

When the user requests creating an Excel file (including exporting an already-existing test case in `docs/test/cases/`):

1. Determine the source markdown file: `docs/test/cases/{spec_name}.md`
2. **Check for a template**: check whether the file `docs/test/template.xlsx` exists
3. **Run the appropriate script**:

   **Case A — WITH a template** (`docs/test/template.xlsx` exists):
   ```bash
   python3 scripts/generate_excel_from_template.py \
     --input "docs/test/cases/{spec_name}.md" \
     --template "docs/test/template.xlsx" \
     --output "docs/test/cases/{spec_name}.xlsx"
   ```
   - The script reads the template, finds shortcodes in the "Testcases" sheet, and duplicates the template row for each test case
   - If the template has an "Overview" sheet → replace the shortcodes within it
   - If the template has no "Overview" sheet → automatically create a default Overview sheet
   - Keeps all style/formatting from the template intact

   **Case B — WITHOUT a template**:
   ```bash
   python3 scripts/generate_excel.py \
     --input "docs/test/cases/{spec_name}.md" \
     --output "docs/test/cases/{spec_name}.xlsx"
   ```

4. The Excel file contains **2 sheets**:
   - **Overview**: Contains all content EXCEPT the test case list (Requirement Summary, Gap Analysis, Assumptions, Clarifications, Coverage Strategy, Traceability Matrix, Quality Gate Results, Missing/Unclear Requirements, Suggested Improvements)
   - **Testcases**: The test case table with all columns
5. Special formatting:
   - The "Missing/Unclear Requirements" title in the overview sheet is highlighted in **red font**
   - The "Status" column in the testcases sheet has a **dropdown** with the values: `Not Run`, `Passed`, `Failed`, `Blocked`, `Skipped`, `In Progress`
   - Markdown styles are converted to the corresponding font style in Excel: `**bold**` → **bold**, `*italic*` → *italic*, `__underline__` → underline, `~~strikethrough~~` → strikethrough
   - Table-like items (Traceability Matrix, Quality Gate Results) are rendered as a **table with borders**, header bold + centered
   - The Priority cell automatically has a background color (P0=red, P1=orange, P2=green, P3=blue)

See `docs/excel-template-guide.md` for details on how to create the template.

## Perspective File

If `docs/test/perspective.md` exists, it contains the project's general test perspective. Apply it as an addition but **it must be tailored to the current spec**:

- Do not copy it verbatim — adjust it based on the context of the feature under test
- General perspective + specific requirement = specific test case
- If the perspective conflicts with the requirement → the requirement wins

## Compatibility

This skill works across every AI coding assistant platform:
- **Claude Code**: place at `.claude/skills/aidlc-test-case/`
- **Cursor**: place at `.cursor/skills/aidlc-test-case/` or `.cursorrules`
- **Kiro**: place at `.kiro/skills/aidlc-test-case/`
- **Codex**: place at `.codex/skills/aidlc-test-case/`

## Reference Documents

- `references/test-design-methods.md` — Details on the 4 test design methods
- `references/test-priority.md` — Priority and distribution rules
- `references/boundary-edge-case-checklist.md` — Boundary/edge case checklist
- `references/deduplication-rules.md` — Duplicate removal rules
- `references/coverage-checklist.md` — QA coverage checklist
- `templates/test.md` — Output template for the test case file
- `scripts/generate_excel.py` — Script to generate an Excel file from the markdown test cases (default layout)
- `scripts/generate_excel_from_template.py` — Script to generate an Excel file using a custom template
- `docs/excel-template-guide.md` — Guide for creating an Excel template file with the shortcode list
