---
name: aidlc-checklist
version: 1.2.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Creates a review checklist file in the checklists directory whenever the AI
  agent creates steering files, spec files, implements code, or generates
  test cases. The checklist helps developers verify output quality before
  accepting it.
---

# aidlc checklist (review checklist generation)

## Purpose

Generate a corresponding checklist file so developers can self-review before accepting AI-generated output (steering, spec, code, or test cases).

## Checklist storage location

```
checklists/
├── steering-{YYMMDD}.md              # Review steering files (at root)
└── {feature}/
    ├── spec-{YYMMDD}.md             # Review spec files
    ├── code-{YYMMDD}.md             # Review code implementation
    └── test-{YYMMDD}.md             # Review test cases (from aidlc-testcase)
```

- The `checklists/` directory sits at the **workspace root**.
- Checklists for **Spec, Code, and Test case** are stored per feature: `checklists/{feature}/`.
- Checklists for **Steering** are stored directly under `checklists/` (not per feature).
- `{YYMMDD}` = current date, 2-digit format (e.g. `260710` for 10/07/2026).
- `{feature}` = feature slug (lowercase, hyphen-separated), matching the spec directory name.

## Checklist types and templates

| Type | Output file | Template used |
|------|-------------|---------------|
| Steering | `checklists/steering-{YYMMDD}.md` | `templates/steering-{YYMMDD}.md` in this skill directory |
| Spec | `checklists/{feature}/spec-{YYMMDD}.md` | `templates/spec-{YYMMDD}.md` in this skill directory |
| Code | `checklists/{feature}/code-{YYMMDD}.md` | `templates/code-{YYMMDD}.md` in this skill directory |
| Test | `checklists/{feature}/test-{YYMMDD}.md` | `templates/test-{YYMMDD}.md` in this skill directory |

## Output Versioning

Each output file has a `version` field in the YAML frontmatter, following Semantic Versioning (semver):

```
version: MAJOR.MINOR.PATCH
```

**Handling `version` by case:**

- **Create (new):** inherit the `version` value from the template as-is at generation time (this helps trace which template version was used). Do not change it.
- **Update an existing output file:** bump `version` in the frontmatter based on the extent of the content change:

| Change type | Bump | Example |
| --- | --- | --- |
| Typo fixes, minor formatting | **Patch** (`x.y.Z`) | `1.0.0` → `1.0.1` |
| Adding/editing checklist items, changing check logic, adding new sections | **Minor** (`x.Y.0`) | `1.0.1` → `1.1.0` |
| Major structural change, output format change, breaking change that makes old checklists incompatible | **Major** (`X.0.0`) | `1.1.0` → `2.0.0` |

- Version only increases, never decreases.

## Execution rules

1. **When to create the checklist:**
   - **Steering, Spec:** Create the checklist **as soon as the first file** of that type is created. Do not wait for the entire output to be complete.
   - **Code, Test:** Create the checklist **after the entire main output is complete**. The checklist is the final step before presenting results to the user for review.

2. **One checklist file per run per day.** If the same feature is run again on the same day, overwrite the previous file (same name).

3. **Copy verbatim from the template — do not modify the content.** Read the corresponding template file in the `templates/` directory (relative path from SKILL.md):
   - `./templates/steering-{YYMMDD}.md`
   - `./templates/spec-{YYMMDD}.md`
   - `./templates/code-{YYMMDD}.md`
   - `./templates/test-{YYMMDD}.md`

   Copy the entire template content into the output file. Do not add, remove, or modify any item.

   **The only exception:** Replace the metadata in the frontmatter with actual values:
   - `{feature name}` in the title → the name of the feature/function currently being worked on
   - `{name ..., kebab-case}` in `name:` → output name, kebab-case format, following the existing pattern in the template (e.g. `checklist-code-user-auth`)
   - `{One-sentence summary ...}` in `description:` → a short one-sentence description of this specific output's scope/purpose (e.g. "Review code implementation for the user registration feature")
   - `{Document path / URL}` in `based-on:` → path to the main output file or related URL
   - `{YYYY-MM-DD}` in `created-at:` → current date (format `YYYY-MM-DD`)
   - `{username}` in `author:` → the user's name, determined in this order of priority:
     1. `git config user.name` (if available in the workspace)
     2. OS username (`whoami` / `$USER`)
     3. User name from the AI assistant's context/prompt (final fallback)
   - `version:` → handled by case:
     - **Create (new):** inherit the `version` value from the template as-is at generation time. Do not change it.
     - **Update:** bump the version following the semver rules in [Output Versioning](#output-versioning). Version only increases, never decreases.
   - `reviewed-at:` and `reviewer:` → leave blank (the reviewer will fill these in)

4. **Keep all checkboxes unchecked `- [ ]`.** The developer will tick them during review.

5. **Replace placeholders in the file name:**
   - `{YYMMDD}` → current date (e.g. `260710`)
   - `{feature}` → feature slug (e.g. `user-auth`, `payment-flow`)

6. **Create the `checklists/` and `checklists/{feature}/` directories if they don't already exist.**

7. **Do not block the main workflow.** If checklist creation fails, log it and continue.
