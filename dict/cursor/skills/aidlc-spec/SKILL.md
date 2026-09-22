---
name: aidlc-spec
version: 4.0.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Creates or updates technical specification documents (SRS and BD) for a specific
  screen or feature. Activates when the user needs to: write an SRS, write a BD,
  specify a feature, document a screen, write functional requirements, write a basic
  design, write a technical spec, update/edit an existing SRS or BD. Also activates
  when the user provides a wireframe, mockup, or Figma and wants to specify it as a
  structured SRS. Output follows standardized templates applicable to any domain and
  application type.
---

# aidlc-spec (SRS + BD for a single screen / feature)

## Path Configuration

Read `aidlc.config.yml` at the project root (if it exists) and map config keys to variables used throughout this skill:

```yaml
aidlc-spec:
  specs_dir: docs/specs  # → {specs_dir}
```

If `aidlc.config.yml` does not exist or the key is missing, use the default value shown above.

---

## Purpose

This skill handles **two types of specification documents** in the AIDLC pipeline:

| Document | Answers | Flow file |
|----------|---------|-----------|
| **SRS** — Software Requirements Specification | What does the customer want? | `./srs-flow.md` |
| **BD** — Basic Design | What technical solution does the dev propose? | `./bd-flow.md` |

## Routing — Auto-detect document type

When the skill activates, **automatically** determine the document type:

1. User explicitly requests "write BD" / "basic design" / "design" → **BD mode** → read `./bd-flow.md`
2. `{specs_dir}/{spec-name}/SRS.md` already exists and user requests "write BD for {spec-name}" → **BD mode**
3. All other cases (SRS, spec, requirements, wireframe...) → **SRS mode** → read `./srs-flow.md`

**DO NOT ASK** the user "do you want SRS or BD". Auto-detect. If the user specifies → follow their request.

---

## Output location

```
{specs_dir}/{spec-name}/
├── SRS.md           ← SRS
├── SRS.docx         ← DOCX export (when requested)
├── BD.md            ← BD (same directory as SRS)
├── BD.docx          ← DOCX export (when requested)
└── wireframes/      ← All wireframes (marked HTML, images, PDFs…)
    └── {name}_marked.html
```

- The `{specs_dir}/{spec-name}/` folder sits at the **workspace root**. Create it if it doesn't exist.
- `{spec-name}` = kebab-case slug of the screen/feature name (e.g., `login-screen`, `payment-transfer`).

---

## DOCX Export

When the user requests `.doc` or `.docx` output:

1. Complete the SRS/BD workflow normally (create the `.md` file first).
2. Run the export script:

```bash
python3 <skill-dir>/scripts/export_doc.py {specs_dir}/{spec-name}/SRS.md [output.docx]
python3 <skill-dir>/scripts/export_doc.py {specs_dir}/{spec-name}/BD.md  [output.docx]
```

- `<skill-dir>` = path to the `aidlc-spec` skill directory (containing this SKILL.md file).
- If `output.docx` isn't specified, the docx file is created in the same folder as the `.md` file.
- The script requires the `python-docx` package. If not installed → run `pip install python-docx` first.

---

## ID Convention — Shared for SRS and BD

### SRS IDs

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

### BD IDs (prefix `BD-`)

| Type | Format | Example |
|------|--------|---------|
| Interface | `BD-IF-NN` | BD-IF-01, BD-IF-02 |
| Risk | `BD-RISK-NN` | BD-RISK-01, BD-RISK-02 |
| Open Issue | `BD-OI-NN` | BD-OI-01, BD-OI-02 |

- BD **references SRS** → use the SRS ID as-is (FR-NN, BR-NNN, SEC-NN...).
- BD **references another BD** → note `[CROSS-REF: {spec-name}/BD.md]`.

---

## Requirement Language — Shared

| Word | Meaning | Example |
|------|---------|---------|
| **shall** | Mandatory | "The system shall display error message ERR-001" |
| **should** | Recommended | "The system should cache results for 5 minutes" |
| **may** | Optional | "The system may support dark mode" |

Do not use vague words: "fast", "efficient", "friendly", "reasonable", "appropriate".
