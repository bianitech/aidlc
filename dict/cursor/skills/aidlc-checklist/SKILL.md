---
name: aidlc-checklist
version: 1.0.1
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Create review checklist files in the checklists directory when the AI agent
  generates steering files, spec files, or implements code. Checklists help
  developers verify output quality before accepting.
---

# aidlc checklist (create review checklist)

## Purpose

Create a corresponding checklist file so developers can self-review before accepting AI-generated output (steering, spec, or code).

## Checklist location

```
checklists/
├── steering-{YYMMDD}.md      # Review steering files
├── spec-{name}-{YYMMDD}.md   # Review spec files
└── code-{name}-{YYMMDD}.md   # Review code implementation
```

- The `checklists/` directory is located at the **workspace root**.
- `{YYMMDD}` = current date, 2-digit format (e.g., `260710` for 10/07/2026).
- `{name}` = feature slug (lowercase, hyphen-separated), matching the spec directory name.

## Checklist types and templates

| Type | Output file | Template used |
|------|-------------|---------------|
| Steering | `checklists/steering-{YYMMDD}.md` | `steering-{YYMMDD}.md` in this skill directory |
| Spec | `checklists/spec-{name}-{YYMMDD}.md` | `spec-{name}-{YYMMDD}.md` in this skill directory |
| Code | `checklists/code-{name}-{YYMMDD}.md` | `code-{name}-{YYMMDD}.md` in this skill directory |

## Execution rules

1. **Create the checklist after completing the main output.** The checklist is the final step before presenting results for user review.

2. **One checklist file per execution per day.** If the same feature is re-run on the same day, overwrite the existing file (same name).

3. **Copy verbatim from template — do not modify content.** Read the corresponding template file located in the same directory as this SKILL.md (relative paths from SKILL.md):
   - `./steering-{YYMMDD}.md`
   - `./spec-{name}-{YYMMDD}.md`
   - `./code-{name}-{YYMMDD}.md`

   Copy the entire template content into the output file. Do not add, remove, or edit any items.

   **Only exception:** Replace metadata header with actual values:
   - `{YYYY-MM-DD}` in `> Generated:` → current date (format `YYYY-MM-DD`)
   - `{username}` in `> Author:` → user name from user prompt
   - `> Reviewed:` and `> Reviewer:` → leave blank (reviewer will fill in)

4. **Keep all checkboxes in unchecked state `- [ ]`.** The developer will tick them during review.

5. **Replace placeholders in the file name:**
   - `{YYMMDD}` → current date (e.g., `260710`)
   - `{name}` → feature slug (e.g., `user-auth`, `payment-flow`)

6. **Create the `checklists/` directory if it does not exist.**

7. **Do not block the main workflow.** If checklist creation encounters an error, log it and continue.
