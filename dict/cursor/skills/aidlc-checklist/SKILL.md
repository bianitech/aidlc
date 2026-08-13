---
name: aidlc-checklist
version: 1.2.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Create review checklist files in the checklists directory when the AI agent
  generates steering files, spec files, implements code, or generates test cases.
  Checklists help developers verify output quality before accepting.
---

# aidlc checklist (create review checklist)

## Purpose

Create a corresponding checklist file so developers can self-review before accepting AI-generated output (steering, spec, code, or test cases).

## Checklist location

```
checklists/
├── steering-{YYMMDD}.md              # Review steering files (at root)
└── {feature}/
    ├── spec-{YYMMDD}.md             # Review spec files
    ├── code-{YYMMDD}.md             # Review code implementation
    └── test-{YYMMDD}.md             # Review test cases (from aidlc-testcase)
```

- The `checklists/` directory is located at the **workspace root**.
- Checklists for **Spec, Code, Test cases** are stored per feature: `checklists/{feature}/`.
- Checklists for **Steering** are stored directly in `checklists/` (not per feature).
- `{YYMMDD}` = current date, 2-digit format (e.g., `260710` for 10/07/2026).
- `{feature}` = feature slug (lowercase, hyphen-separated), matching the spec directory name.

## Checklist types and templates

| Type | Output file | Template used |
|------|-------------|---------------|
| Steering | `checklists/steering-{YYMMDD}.md` | `steering-{YYMMDD}.md` in this skill directory |
| Spec | `checklists/{feature}/spec-{YYMMDD}.md` | `spec-{YYMMDD}.md` in this skill directory |
| Code | `checklists/{feature}/code-{YYMMDD}.md` | `code-{YYMMDD}.md` in this skill directory |
| Test | `checklists/{feature}/test-{YYMMDD}.md` | `test-{YYMMDD}.md` in this skill directory |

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
| Add/modify checklist items, change check logic, add new sections | **Minor** (`x.Y.0`) | `1.0.1` → `1.1.0` |
| Major structural changes, output format changes, breaking changes making old checklists incompatible | **Major** (`X.0.0`) | `1.1.0` → `2.0.0` |

- Version only increments, never decrements.

## Execution rules

1. **Checklist creation timing:**
   - **Steering, Spec:** Create the checklist **as soon as the first file** of that type is created. Do not wait for all output to complete.
   - **Code, Test:** Create the checklist **after completing** the main output. The checklist is the final step before presenting results for user review.

2. **One checklist file per execution per day.** If the same feature is re-run on the same day, overwrite the existing file (same name).

3. **Copy verbatim from template — do not modify content.** Read the corresponding template file located in the same directory as this SKILL.md (relative paths from SKILL.md):
   - `./steering-{YYMMDD}.md`
   - `./spec-{YYMMDD}.md`
   - `./code-{YYMMDD}.md`
   - `./test-{YYMMDD}.md`

   Copy the entire template content into the output file. Do not add, remove, or edit any items.

   **Only exception:** Replace metadata in frontmatter with actual values:
   - `{tên chức năng}` in title → name of the feature/function being implemented
   - `{tên ..., kebab-case}` in `name:` → output name, kebab-case format, following the pattern in the template (e.g., `checklist-code-user-auth`)
   - `{Tóm tắt 1 câu ...}` in `description:` → 1-sentence summary of the scope/purpose of this specific output (e.g., "Review code implementation for user registration feature")
   - `{Đường dẫn tài liệu / URL}` in `based-on:` → path to the main output file or related URL
   - `{YYYY-MM-DD}` in `created-at:` → current date (format `YYYY-MM-DD`)
   - `{username}` in `author:` → user name, determined by priority:
     1. `git config user.name` (if available in workspace)
     2. OS username (`whoami` / `$USER`)
     3. User name from AI assistant context/prompt (last fallback)
   - `version:` → handle by case:
     - **Create (new):** inherit the `version` value from the template at generation time. Do not change it.
     - **Update (existing):** bump version per semver rules in the [Output Versioning](#output-versioning) section. Version only increments, never decrements.
   - `reviewed-at:` and `reviewer:` → leave blank (reviewer will fill in)

4. **Keep all checkboxes in unchecked state `- [ ]`.** The developer will tick them during review.

5. **Replace placeholders in the file name:**
   - `{YYMMDD}` → current date (e.g., `260710`)
   - `{feature}` → feature slug (e.g., `user-auth`, `payment-flow`)

6. **Create the `checklists/` and `checklists/{feature}/` directories if they do not exist.**

7. **Do not block the main workflow.** If checklist creation encounters an error, log it and continue.
