# aidlc-testcase

A skill that helps the AI automatically generate professional test cases from requirement documents (requirements/specs).

---

## Input

### Required

| Type | Description |
|------|--------|
| Spec/feature name | Name of the feature to write test cases for. If missing → the AI will ask |
| Requirement source | At least 1 of: a requirements.md file, BRD, user story, Excel/CSV file, markdown/docx/pdf file |

### Optional (not required)

- Screenshots, wireframes, mockups
- Prototype URL (live mockup)
- Old test case file (when adding cases for a bug fix)
- `docs/test/perspective.md` file (the project's general test perspective)

---

## Output

Markdown file at: `docs/test/cases/{spec_name}.md`

Content includes:

| Section | Description |
|------|--------|
| Requirement Summary | A concise list of requirements |
| Gap Analysis | Comparison of requirements vs mockup (if available) |
| Test Cases | The full list of test cases, grouped by: Navigation, UI, API, Data Flow, Performance, Security, Impact |
| Traceability Matrix | Table linking requirements ↔ test cases |
| Quality Gate | Quality check results |

You can also export an **Excel (.xlsx)** file when requested.

---

## Activation & Usage

### Activation

**Way 1 (primary):** Type `/aidlc-testcase` to activate the skill directly, then describe your request:

```text
/aidlc-testcase
Write test cases for the login feature, requirement details are in these files: {file paths}, ...
```

**Way 2:** Prompt directly — if the content contains trigger keywords (like "write test cases", "generate test cases", "add test cases"), the `aidlc-testcase-trigger` rule will automatically detect it and invoke the skill:

```
Write test cases for the login feature
Create test cases for the user-management spec
Add test cases for the bug fix: email validation not working
```

### Step 1: Prepare

Place the requirement document in the correct location:
- Requirements file: `context/specs/{spec_name}/requirements.md`
- Or prepare a BRD file, user story, or mockup images to attach

### Step 2: Invoke the AI

Use one of the two activation methods above.

### Step 3: Answer questions (if any)

The AI may ask follow-up questions when:
- Important information is missing
- Requirements conflict with each other

→ Answer normally, and the AI will continue.

### Step 4: Get the result

- The test case file is created at `docs/test/cases/{spec_name}.md`
- To export to Excel: type `Export Excel file for test case {spec_name}`

---

## Usage Tips

- Attach **screenshots** so the AI can detect additional cases from the actual UI
- Attach a **prototype URL** so the AI can browse it and compare against the requirements
- When fixing a bug, clearly describe the bug → the AI will only **add** new cases, without modifying old ones
- No technical knowledge required — simply describing the feature is enough
