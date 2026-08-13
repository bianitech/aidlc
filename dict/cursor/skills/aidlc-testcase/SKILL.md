---
name: aidlc-testcase
version: 1.3.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Generate professional test cases from requirements/specs. Applies 4 design
  methods (EP/BVA/ST/EG), bidirectional requirement ↔ test case traceability,
  self-check quality gates, deduplication, and diverse inputs (markdown,
  spreadsheet, mockup URL, screenshot, wireframe). Use when the user wants to
  create new test cases, add test cases for a bug fix, or mentions testing/QA
  for a spec/feature.
---

# aidlc test case

## Scope

Generate test cases per spec/feature, output at:

```
docs/test/cases/{spec_name}.md
```

## Input

### Required

- Spec/feature name for test case generation. **If not provided → ask the user.**
- Requirement source (at least 1 of the following):
  - `context/specs/{spec_name}/requirements.md` (highest priority if it exists)
  - BRD, user story, acceptance criteria, ticket text
  - Spreadsheet (.xlsx, .csv)
  - Markdown/docx/pdf file

### Optional

- `docs/test/perspective.md` — project-wide test perspective (if exists, apply as supplement for the current spec)
- Live mockup/prototype URL
- Screenshot, wireframe, UI mockup (image)
- Existing test case template
- Previous test cases (`docs/test/cases/{spec_name}.md`) — when adding cases for a bug fix

### Fix bug flow

When the user requests test cases for a bug fix:
1. Identify which spec/feature the bug belongs to
2. Read existing test cases at `docs/test/cases/{spec_name}.md`
3. Append new cases at end of file, do not delete/edit existing cases
4. Mark new cases with comment `<!-- Added for bug fix: {short description} -->`

## Core Principles

### Independent from code

Test perspective **must be independent from implementation**. Test cases are based on requirements and expected behavior, not on how code is written. Code can be wrong — test cases measure correctness based on spec.

### Conflict resolution

When requirements, mockup/prototype, and other sources conflict:
- **Ask the user for clarification** — record in `Clarifications Needed` section
- Only ask when conflict affects P0/P1 test cases
- Minor conflicts (P2/P3): make an assumption, document clearly in `Assumptions`
- Do not ask when unnecessary — continue automatically when OK

### Interaction control

- Ask only when: required information is missing, serious conflict, or ambiguity affecting P0/P1
- Do not ask when: enough information to self-decide, only P2/P3 edge cases
- Batch multiple questions together, avoid asking one at a time

## 4 Test Design Methods (applied systematically)

Apply sequentially, each method supplements the previous:

```
EP (Equivalence Partitioning) → Partition equivalent classes
    ↓
BVA (Boundary Value Analysis) → Analyze boundary values
    ↓
ST (Scenario Testing) → Scenario-based testing
    ↓
EG (Error Guessing) → Experience-based error prediction
```

See `references/test-design-methods.md` for details on each method.

## Mandatory Test Coverage Areas

Depending on the feature/screen, **must** cover at minimum these groups (skip groups that do not apply but document the reason):

| Group | Description | When to apply |
|-------|-------------|---------------|
| **Navigation** | Routing, breadcrumb, menu, tab, deep link | Has UI navigation |
| **UI** | Style, type, display conditions, value, hint, label/text, placeholder, tooltip, validation, events | Has a user interface |
| **Response (API)** | Status code, response body, error response, timeout, retry | Has API calls |
| **Data Flow** | User input → API request → DB storage → Display on result screen | Has data flow |
| **Performance** | Load time, response time, concurrent users, large dataset | Feature has performance requirements or high traffic |
| **Security** | Authentication, authorization, injection, XSS, CSRF, data exposure | Handles sensitive data or access control |
| **Impact** | Effects on other modules/features when changed | Feature has dependencies with other modules |

### Test data for each case

For each input field/parameter, test these scenarios:

| Type | Description |
|------|-------------|
| **Valid** | Valid data, happy path |
| **Invalid** | Invalid data (format, type, logic) |
| **Boundary** | Values at boundary (min, max, min-1, max+1) |
| **Special** | Null, empty, special chars, unicode, emoji, SQL injection, XSS, extremely long, concurrent |

See `references/boundary-edge-case-checklist.md` for detailed boundary/edge cases.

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

### Target distribution

| Priority | Ratio | Primary source |
|----------|-------|----------------|
| **P0** | 10–15% | Basic flow (ST) + core valid class (EP) |
| **P1** | 30–40% | Alternate flow + BVA + main invalid class |
| **P2** | 30–40% | Exception flow + common EG + negative cases |
| **P3** | 10–15% | Edge EG + compatibility + minor UX |

### Priority assignment rules

1. Determine case type → assign default priority
2. Increase condition (+1): relates to money, security, high frequency, history of defects
3. Decrease condition (-1): rarely used, has fallback, UX-only
4. Clamp within [P0, P3]

See `references/test-priority.md` for details.

## Quality Gate (self-check before output)

Before outputting results, **must** pass all criteria:

```
□ Coverage ≥ 95% — each requirement has ≥1 test case
□ P0 within 10–15%
□ P1 within 30–40%
□ Each requirement covered by ≥1 design method
□ 7 mandatory coverage areas reviewed (present or reason documented for skipping)
□ No test cases "invented" outside requirements
□ No semantically duplicate test cases
□ No placeholders ({username}, {password}, ...) — must use concrete data
□ Number of steps = Number of expected results
□ Each case has exactly 1 clear purpose
□ Each test case has a valid Category (not empty, correct multi-level format)
□ Test cases with the same Category are placed adjacent to each other in output
```

If any criterion fails → self-fix → re-check → only output when all pass.

## Deduplication Rules

Apply before output. See `references/deduplication-rules.md` for details.

### Detecting duplicates

Two cases are considered duplicates when **all** of the following are identical:
- Module/feature
- Role/permission context
- Preconditions
- Action under test
- Input category (not specific values)
- Expected result

### Handling

- **Merge**: combine test data into 1 case when only specific values differ
- **Keep separate**: when role, workflow stage, validation rule, error message, severity, or UI vs backend behavior differ

### State variant dedup

- If 1 rule is already verified by 1 specific case, **do not** create additional variants that only differ in data state
- Remove cases with "simultaneously", "mixed", "coexisting" modifiers if they verify the same objective

## Requirement ↔ Test Case Traceability

### Bidirectional tracing

- **Requirement → Test Cases**: each requirement ID maps to a list of test case IDs
- **Test Case → Requirement**: each test case documents which requirement it covers

### Requirement ID

Determine the requirement reference based on the source document:

1. **Source has explicit requirement IDs** → use them directly
   - Examples: `FR-001`, `BR-001`, `GBR-001`, `REQ-001`, `US-001`
2. **Source has NO explicit IDs** → use format: `"Document short name" > "Category"`
   - Examples: `"Payment Spec" > "Checkout Rules"`, `"User Story #42" > "Validation"`
3. **Category is too large (many requirements under same category)** → append line/row reference
   - Examples: `"Payment Spec" > "Checkout Rules" > Line 45`, `"BRD v2" > "Security" > Row 12`
4. **User provides requirement directly in prompt** (no source document) → use format: `[Prompt] > "Brief summary of the requirement"`
   - Examples: `[Prompt] > "Login must support 2FA"`, `[Prompt] > "Cart max 99 items"`
5. **User provides only high-level requirement** (general description, not detailed) → AI decomposes into sub-requirements, use format: `[High-level] > "Feature" > "Sub-requirement"`
   - Examples: `[High-level] > "Checkout" > "Validate payment method"`, `[High-level] > "Checkout" > "Calculate shipping fee"`
   - Document in the **Assumptions** section that these are AI-decomposed sub-requirements, not yet confirmed by user

### Coverage target: ≥ 95%

- Uncovered requirements → warning in output
- Write Traceability Matrix at end of output file

## Live Mockup / Prototype URL Review

When the user provides a URL:

1. Open URL, record page title and load status
2. Navigate through pages/tabs/menus/buttons
3. Open dropdowns, modals, filters (non-destructive only)
4. Record all UI elements, states, fields, controls
5. Compare with requirements → Gap Analysis
6. Do not submit destructive actions unless the user explicitly permits

When access fails (login required, broken, blank) → document limitation, continue with requirements + screenshots.

## Gap Analysis (Requirement vs Mockup)

When both requirement and mockup/screenshot/URL are available:

| Gap type | Description |
|----------|-------------|
| ✅ Requirement present in mockup | UI implemented correctly |
| ⚠️ Requirement missing from mockup | UI not yet implemented |
| 🆕 Mockup has extra | UI has features beyond spec |
| ❌ Conflict | Requirement says one thing, mockup shows another |
| ❓ Needs clarification | Not enough information to conclude |

## Test Case Contract

Each test case must follow this format:

```markdown
### [P{0-3}] TC-{MODULE}-{NNN}: {Title}

- **Category:** {Test case classification — see Category rules below}
- **Test Type:** {1 of 12 types}
- **Design Method:** {EP|BVA|ST|EG or combination}
- **Requirement:** {Source requirement reference — see Requirement ID rules}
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

### Category (Test case classification)

Category is used to group related test cases by the same function/area, making review and test execution easier.

#### Category structure

Category supports **multiple levels** (hierarchical), separated by `>`:

```
{Level 1} > {Level 2} > {Level 3}
```

- **Level 1** (required): Main functional group (e.g., Login Form, User Profile, Shopping Cart)
- **Level 2** (optional): More specific subgroup (e.g., Email Field, Save Button, Filter Panel)
- **Level 3** (optional): Grandchild group if needed (e.g., Format Validation, Click Event)

Examples:
- `Login Form > Email Field > Format Validation`
- `Login Form > Save Button`
- `Checkout > Payment Method > Credit Card`
- `User Profile > Avatar Upload`

#### Category assignment rules

1. **Based on function/UI component**: Group by the UI component or business function the test case verifies
2. **Consistent within same spec**: Test cases verifying the same component/function must share the same Category
3. **Appropriate granularity**: Not too broad (entire feature = 1 category) nor too specific (each case = 1 category)
4. **Category names use English**, concise, easy to understand, use Title Case
5. **Each test case has exactly 1 Category** — Category is an organization/grouping tool, not a tagging system

#### Cross-category (test cases involving multiple components)

When a test case interacts with multiple inputs/components simultaneously (e.g., submit form with multiple invalid fields at once), assign Category based on the **primary purpose (action under test)**, not each individual input:

- Determine: what behavior is this test case **verifying?** → that is the Category
- Examples:
  - "Enter invalid email + short password + click Save → 3 errors" → `Login Form > Form Submission` (purpose: verify submit behavior)
  - "Click Save when form is empty" → `Login Form > Form Submission`
  - "Enter incorrectly formatted email" → `Login Form > Email Field` (purpose: verify email validation)
- **Do not** create multiple Categories for 1 case, **do not** duplicate a case into multiple groups

#### Granularity principles for Category

- A Category must **group ≥2 test cases**. If a category contains only 1 case → merge into parent level
- **Do not repeat test case title content** — Category is a group, title is a specific description
- Typically **2 levels** are sufficient. Only use level 3 when level 2 group has >10 cases and needs further splitting for easier review
- Good example: `Login Form > Email Field` (groups 5 different email validation cases)
- Bad example: `Login Form > Email Field > Format Validation` (too specific, overlaps with title)

#### Ordering rules by Category

In output, test cases **must be grouped by Category** and ordered:

1. Same Category placed adjacent
2. Within same Category, order by Priority (P0 → P3)
3. Child Category placed immediately after parent Category
4. Order between Level 1 Categories follows natural usage flow (navigation flow) or importance level

#### Category display in output

In the markdown output file, add headings for each Category group:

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

### Execution Fields (tester fills when executing)

| Field | Default when generated | Tester fills |
|-------|------------------------|--------------|
| **Status** | `Not Run` | Update based on actual result |
| **Actual Result** | _(empty)_ | Record actual observed result |
| **Tester** | _(empty)_ | Name/ID of the person executing |

### Status values

| Status | Meaning | When to use |
|--------|---------|-------------|
| `Not Run` | Not yet executed | Default when test case is generated |
| `Passed` | Pass | Actual result matches expected |
| `Failed` | Fail | Actual result differs from expected |
| `Blocked` | Blocked | Cannot execute (dependency/environment not ready) |
| `Skipped` | Skipped | Not needed this round (out of scope, deprioritized) |
| `In Progress` | In progress | Tester is testing, not yet concluded |

### Metadata Header

Every test case file (markdown) must have YAML frontmatter at the start of the file (before the title):

```markdown
---
name: test-cases-{spec name, kebab-case}
version: {version from template}
description: {1-sentence summary of what spec/feature is being tested}
based-on: {Đường dẫn tài liệu / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# Test Cases: {Spec Name}
```

- **name**: output name, kebab-case format, following the pattern in the template (e.g., `test-cases-payment-checkout`)
- **version**: handle by case:
  - **Create (new):** inherit the `version` value from the template at generation time. Do not change it.
  - **Update (existing):** bump version per semver rules in the [Output Versioning](#output-versioning) section. Version only increments, never decrements.
- **description**: 1-sentence summary of what spec/feature is being tested — do not repeat Requirement Summary content (e.g., "Test cases for order payment checkout feature")
- **based-on**: path to the source requirement file (e.g., `context/specs/payment/requirements.md`) or URL. If the user writes requirements directly in the prompt (no document) → use value `user prompt`
- **author**: user name, determined by priority:
  1. `git config user.name` (if available in workspace)
  2. OS username (`whoami` / `$USER`)
  3. User name from AI assistant context/prompt (last fallback)
- **created-at**: file creation date, AI auto-fills with current date (format `YYYY-MM-DD`)
- **reviewer**: left blank, reviewer fills in their name
- **reviewed-at**: left blank, reviewer fills in review date

For Excel files: metadata header only appears in the **Overview sheet**, immediately below the doc title.

### Writing rules

- **Title**: Specific behavior. Forbidden vague words: "correct", "normal", "valid" without details
- **Test Steps**: Each step has only 1 action. Forbidden combining ("enter username and click login" → split into 2 steps). Steps contain only actions, not "verify/check"
- **Expected Results**: Must be observable + verifiable. Forbidden "system processes correctly", "displays normally"
- **Test Data**: Concrete data (e.g., `email: test@example.com`). Forbidden `{email}`, `{username}`
- **Numbering**: Steps and Expected Results numbered from 1, consecutive, equal count

## Output Versioning

Each output file has a `version` field in its YAML frontmatter, following Semantic Versioning (semver):

```
version: MAJOR.MINOR.PATCH
```

**Handling `version` by case:**

- **Create (new):** inherit the `version` value from the template at generation time (helps trace which template version was used). Do not change it.
- **Update (existing output file):** bump `version` in frontmatter according to the degree of content change:

| Change type | Bump | Example |
| --- | --- | --- |
| Typo fix, minor formatting | **Patch** (`x.y.Z`) | `1.0.0` → `1.0.1` |
| Add/modify sections, change output logic, add new coverage areas | **Minor** (`x.Y.0`) | `1.0.1` → `1.1.0` |
| Major structural changes, output format changes, breaking changes making old test case files incompatible | **Major** (`X.0.0`) | `1.1.0` → `2.0.0` |

- Version only increments, never decrements.

## Output Structure

See full template at `templates/test.md`.

### Required sections in output

All generated test case files **must** contain all of the following sections (in exact order):

1. YAML frontmatter (metadata header)
2. `# Test Cases: {Spec Name}`
3. `## Requirement Summary`
4. `## Live Mockup Observation Summary` (only when URL provided)
5. `## Requirement vs Mockup Gap Analysis` (only when mockup available)
6. `## Assumptions`
7. `## Clarifications Needed`
8. `## Test Coverage Strategy`
9. `## Test Cases` (with coverage area + category subsections)
10. `## Traceability Matrix`
11. `## Quality Gate Results`
12. `## Conventions & Terminology` — **mandatory**, copy verbatim from template, helps the reader understand notation without needing external documentation
13. `## Missing/Unclear Requirements`
14. `## Suggested Improvements`

No required section may be omitted. Sections that do not apply should state "None" or "Not applicable".

## Workflow

### Phase 1: Intake & Context

1. Identify spec/feature name (ask if missing)
2. Read `context/specs/{spec_name}/requirements.md` if it exists
3. Read `docs/test/perspective.md` if it exists (project-wide test perspective)
4. Read existing test cases `docs/test/cases/{spec_name}.md` if it exists (for bug fix)
5. Accept additional inputs: spreadsheet, mockup, URL, screenshot

### Phase 2: Requirement Analysis

1. Extract features, modules, screens, fields, actions, business rules
2. Assign requirement references:
   - If source has explicit IDs (FR-xxx, BR-xxx, etc.) → use them
   - If no IDs → use `"Document short name" > "Category"`
   - If category too large → add line/row: `"Doc" > "Category" > Line N`
   - If user provides requirement directly in prompt → `[Prompt] > "Brief summary"`
   - If user provides only high-level requirement → AI decomposes: `[High-level] > "Feature" > "Sub-requirement"`
3. Classify requirements by module/area
4. Identify ambiguity → only ask for P0/P1 critical issues, self-decide the rest

### Phase 3: Mockup/Prototype Review (if available)

1. Open URL or read screenshot/wireframe
2. Record UI elements, states, flows
3. Compare with requirements → Gap Analysis
4. Record conflicts needing clarification

### Phase 4: Test Design

Apply sequentially EP → BVA → ST → EG for each requirement:

1. **EP**: Partition equivalent classes for all inputs (valid/invalid)
2. **BVA**: Test boundaries for each equivalence class
3. **ST**: Build basic/alternate/exception flow scenarios
4. **EG**: Add cases based on experience + risk

Ensure coverage of 7 mandatory areas (Navigation, UI, Response, Data Flow, Performance, Security, Impact).

### Phase 5: Quality Gate

1. Check coverage ≥ 95%
2. Check priority distribution
3. Check deduplication
4. Check format contract (no placeholders, steps = expected count)
5. If fail → self-fix → re-check

### Phase 6: Output

1. Generate file `docs/test/cases/{spec_name}.md` following the Output Structure
2. If bug fix: append new cases to existing file
3. Display summary to user
4. **If there are "Missing/Unclear Requirements"** → notify user to review:
   - List the missing/unclear items
   - Ask: _"There are {N} unclear requirements. Would you like to review/answer now or later?"_
   - If user answers → update corresponding test cases
   - If user skips → keep section as is, note "Pending clarification"

### Phase 7: Excel Export (when user requests)

When the user requests an Excel file (including exporting existing test cases from `docs/test/cases/`):

1. Identify source markdown file: `docs/test/cases/{spec_name}.md`
2. **Check template**: Check whether `docs/test/template.xlsx` exists
3. **Run the appropriate script**:

   **Case A — Template EXISTS** (`docs/test/template.xlsx` exists):
   ```bash
   python3 scripts/generate_excel_from_template.py \
     --input "docs/test/cases/{spec_name}.md" \
     --template "docs/test/template.xlsx" \
     --output "docs/test/cases/{spec_name}.xlsx"
   ```
   - Script reads the template, finds shortcodes in the "Testcases" sheet, duplicates the template row for each test case
   - If template has an "Overview" sheet → replace shortcodes within it
   - If template has no "Overview" sheet → auto-create a default Overview sheet
   - Preserves all styles/formatting from template

   **Case B — NO template**:
   ```bash
   python3 scripts/generate_excel.py \
     --input "docs/test/cases/{spec_name}.md" \
     --output "docs/test/cases/{spec_name}.xlsx"
   ```

4. The Excel file contains **2 sheets**:
   - **Overview**: All content EXCEPT the test case list (Requirement Summary, Gap Analysis, Assumptions, Clarifications, Coverage Strategy, Traceability Matrix, Quality Gate Results, Missing/Unclear Requirements, Suggested Improvements)
   - **Testcases**: Test case table with all columns
5. Special formatting:
   - Title "Missing/Unclear Requirements" in the overview sheet uses **red font**
   - "Status" column in testcases sheet has a **dropdown** with values: `Not Run`, `Passed`, `Failed`, `Blocked`, `Skipped`, `In Progress`
   - Markdown styles are converted to corresponding font styles in Excel: `**bold**` → **bold**, `*italic*` → *italic*, `__underline__` → underline, `~~strikethrough~~` → strikethrough
   - Table sections (Traceability Matrix, Quality Gate Results) are rendered as **bordered tables** with bold + centered headers
   - Priority cells are auto-colored (P0=red, P1=orange, P2=green, P3=blue)

See `docs/excel-template-guide.md` for details on creating templates.

## Perspective File

If `docs/test/perspective.md` exists, it contains the project-wide test perspective. Apply as a supplement but **must personalize for the current spec**:

- Do not copy verbatim — adjust according to the context of the feature being tested
- General perspective + specific requirements = specific test cases
- If perspective conflicts with requirements → requirements win

## Compatibility

This skill works on all AI coding assistant platforms:
- **Claude Code**: located at `.claude/skills/aidlc-testcase/`
- **Cursor**: located at `.cursor/skills/aidlc-testcase/`
- **Kiro**: located at `.kiro/skills/aidlc-testcase/`
- **Codex**: located at `.codex/skills/aidlc-testcase/`

## References

- `references/test-design-methods.md` — 4 test design methods in detail
- `references/test-priority.md` — Priority rules and distribution
- `references/boundary-edge-case-checklist.md` — Boundary/edge case checklist
- `references/deduplication-rules.md` — Deduplication rules
- `references/coverage-checklist.md` — QA coverage checklist
- `templates/test.md` — Output file template for test cases
- `scripts/generate_excel.py` — Script to generate Excel file from test case markdown (default layout)
- `scripts/generate_excel_from_template.py` — Script to generate Excel file from custom template
- `docs/excel-template-guide.md` — Guide for creating Excel templates with shortcode list
