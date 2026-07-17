# aidlc-testcase

A skill that helps the AI automatically generate professional test cases from requirement documents (requirements/specs).

---

## Input

### Required

| Type | Description |
|------|-------------|
| Spec/feature name | The feature name for test case generation. If missing → the AI will ask |
| Requirement source | At least 1 of: requirements.md file, BRD, user story, Excel/CSV file, markdown/docx/pdf file |

### Optional (not required)

- Screenshots, wireframes, mockups
- Prototype URL (live mockup)
- Existing test case file (when adding cases for a bug fix)
- `docs/test/perspective.md` file (project-wide test perspective)

---

## Output

A markdown file at: `docs/test/cases/{spec_name}.md`

Contents include:

| Section | Description |
|---------|-------------|
| Requirement Summary | Brief list of requirements |
| Gap Analysis | Requirements vs mockup comparison (if available) |
| Test Cases | Complete test case list, grouped by: Navigation, UI, API, Data Flow, Performance, Security, Impact |
| Traceability Matrix | Requirement ↔ test case mapping |
| Quality Gate | Quality check results |

Additionally, an **Excel (.xlsx)** file can be exported on request.

---

## Activation & Usage

### Activation

**Method 1 (primary):** Type `/aidlc-testcase` to activate the skill directly, then describe your request:

```text
/aidlc-testcase
Write test cases for the login feature, detail requirements in these files: {path to files}, ...
```

**Method 2:** Prompt directly — if the content contains trigger keywords (like "write test cases", "generate test cases", "add test cases"), the `aidlc-testcase-trigger` rule will automatically detect and invoke the skill:

```
Write test cases for the login feature
Create test cases for spec user-management
Add test cases for bug fix: email validation not working
```

### Step 1: Prepare

Place requirement documents in the correct location:
- Requirements file: `context/specs/{spec_name}/requirements.md`
- Or prepare BRD, user story, mockup images to send along

### Step 2: Prompt the AI

Use one of the two activation methods above.

### Step 3: Answer questions (if any)

The AI may ask follow-up questions when:
- Important information is missing
- Requirements conflict with each other

→ Answer normally, and the AI will continue.

### Step 4: Receive results

- Test case file is created at `docs/test/cases/{spec_name}.md`
- To export Excel: type `Export Excel file for test cases {spec_name}`

---

## Tips

- Attach **screenshots** so the AI can detect additional cases from the actual UI
- Attach a **prototype URL** so the AI can browse and compare against requirements
- When fixing a bug, describe the bug clearly → the AI will only **append** new cases, not edit existing ones
- No technical knowledge required — just describe the feature
