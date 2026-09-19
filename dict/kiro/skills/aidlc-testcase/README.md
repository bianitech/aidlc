# aidlc-testcase

Skill to generate professional test cases from requirement documents (requirements/specs), applying 4 design methods (EP/BVA/ST/EG) following an 8-group structured flow.

---

## Input (Inputs)

### Required

| Type | Description |
|------|--------|
| Spec/feature name | AI determines from context; if unclear → ask |
| Requirement source | At least 1 of: `requirements.md`, `design.md`, BRD, user story, markdown/docx/pdf file |

### Optional

- `context/specs/{spec}/perspective.md` — project-wide test perspective
- Screenshots, wireframes, mockups
- Prototype URL

---

## Output (Outputs)

Markdown file at: `docs/test/cases/{spec}/{spec}-{version}.md`

| Section | Description | When Present |
|---------|--------|-----------|
| Requirement Summary | 3–6 bullet summary of main requirements | Always present |
| Open Questions | Gaps/unconfirmed questions — no TC generated for these | Only when gaps exist |
| Conventions & Terminology | Design Method, Priority, Status table | Always present (static) |
| Test Coverage Strategy | Covered groups, methods used, priority distribution | Always present |
| Test Cases | TC list grouped by 8 groups below | Always present |

**8 test case groups:**

| # | Group | Content |
|---|------|----------|
| 1 | Navigation | Navigation, entry points, redirects |
| 2 | Permission | Access permissions by role |
| 3 | UI | Display, validation, responsive |
| 4 | State / Flow | Business flow, screen states |
| 5 | Logic | Invalid cases, error cases, happy cases |
| 6 | Performance | Response time, large data loading |
| 7 | Security | Authentication, API permissions, injection |
| 8 | Impact | Effects on related modules/features |

Also can export **Excel (.xlsx)** when requested — see [Export Excel](#export-excel).

---

## How to Activate

**Method 1 — Call directly:**

```text
/aidlc-testcase
Generate test cases for login feature, requirement at: context/specs/login/requirements.md
```

**Method 2 — Auto-trigger** via rule `aidlc-testcase-trigger` when prompt contains keywords:
`test case`, `write test`, `generate test`, `create test`, `QA`, `test plan`, `export test`

```text
Generate test cases for login feature
Create test cases for user-management spec
```

---

## Workflow Overview

```
Preparation → Phase 1 (Generate TC) → Phase 2 (Priority) → Phase 3 (Dedup) → Phase 4 (Quality Gate) → Output
```

1. **Preparation** — Read requirements in priority order, view mockups, apply Gap Policy
2. **Phase 1** — Generate TC across 8 groups using 4 design methods (EP/BVA/ST/EG)
3. **Phase 2** — Assign priority P0–P3 by impact and frequency
4. **Phase 3** — Remove duplicates, check 5 quality questions
5. **Phase 4** — Quality gate checklist before exporting file

---

## Export Excel

```bash
# Default layout
python scripts/export_xls.py \
    --input "docs/test/cases/{spec}/{spec}-{version}.md" \
    --output "docs/test/cases/{spec}/{spec}-{version}.xlsx"

# Using custom template
python scripts/export_xls_with_template.py \
    --input "docs/test/cases/{spec}/{spec}-{version}.md" \
    --template "docs/test/template.xlsx" \
    --output "docs/test/cases/{spec}/{spec}-{version}.xlsx"
```

See guide for creating template at `docs/excel-template-guide.md`.

---

## Usage Tips

- Attach **mockup image** so AI can detect additional cases from actual UI
- If large gaps in requirement → AI will stop and ask before continuing
- File versioning uses semver — old file not auto-deleted when creating new version
