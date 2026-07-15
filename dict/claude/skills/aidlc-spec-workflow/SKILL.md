---
name: aidlc-spec-workflow
version: 1.0.1
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  End-to-end aidlc workflow for creating, maintaining, and implementing feature
  specs under context/specs (requirements.md, design.md, tasks.md). Use when the
  user wants a new aidlc spec, wants to continue the spec pipeline, mentions
  aidlc or context/specs, or asks to run/implement/complete tasks for a feature
  slug.
---

# aidlc spec workflow (authoring → implementation)

## Scope

Each feature lives under:

```text
context/specs/<feature-slug>/
├── requirements.md
├── design.md
└── tasks.md
```

If `context/specs/` already contains specs, match the language, headings, numbering, and traceability style of sibling specs. Do not assume a stack; adapt depth to the actual work.

## Templates

Prefer the bundled templates when creating or regenerating spec files:

- `requirements-template.md` for `requirements.md`
- `design-template.md` for `design.md`
- `tasks-template.md` for `tasks.md`

Keep stable IDs (`US-XXX`, `FR-XXX`, `BR-XXX`, `GBR-XXX`), testable `GIVEN/WHEN/THEN` acceptance criteria, and traceability from requirements → design → tasks. Remove optional sections when they do not apply.

## Scale by Complexity

Adjust document depth to real blast radius:

- **Small:** copy/UI text, small config, small validation, no data model/API/core-flow change. Use short requirements, minimal design or skip design if the user confirms, and 1-3 tasks.
- **Medium:** one flow or one small UI/API change, limited modules. Use requirements and design, but keep only relevant sections.
- **Large:** schema changes, multiple modules, auth/security, integration, migration, or important business flow. Use the full requirements → design → tasks pipeline with checkpoints.

Do not create sections, task groups, schemas, APIs, test plans, or migrations without evidence from the brief, approved requirements, approved design, or steering.

## Boundary Contract with Steering

Specs are **feature-level decision records**; `context/steering/` is the **project-level contract**.

- `GBR-XXX` is a global business rule from `product.md`; specs reference it but do not duplicate it.
- `BR-XXX` is a feature-specific business rule in `requirements.md`.
- Steering wins for glossary, naming, stack, folder/layer, dependency direction, security, and coding standards.
- An approved spec wins for behavior specific to that feature.
- If a feature needs to break steering, or steering/spec conflict, stop and ask the user; do not decide silently.

## Phase A — Authoring (strict review gates)

The review gates below override boilerplate instructions such as "finish all todos" or "continue without interruption". Stop at each gate until the user explicitly confirms.

Only move to the next artifact when the current artifact has `Status: Approved` or the user explicitly confirms it in chat. If the file is still Draft/Reviewed and there is no clear confirmation, stop and ask.

| Step | Agent action | User action |
| ---- | ------------ | ----------- |
| 1 | Create or update `requirements.md` from the high-level request. | Review, answer open questions, confirm before design. |
| 2 | Create or update `design.md` from approved requirements and steering. | Review, answer open questions, confirm before tasks. |
| 3 | Create or update `tasks.md` from approved design. | Review and confirm when ready to implement. |

If the user skips a step (for example asks for `tasks.md` before design exists), warn briefly and ask whether to continue anyway or complete the missing gate.

### requirements.md — what and why

Purpose: executable feature intent, enough to derive tests and implementation traceability.

Default template: `requirements-template.md`. Feature rules use `BR-XXX`; global steering rules are referenced as `GBR-XXX`. Acceptance criteria use `GIVEN/WHEN/THEN`.

Quality bar: every acceptance criterion is verifiable without guessing; terminology follows `product.md`; scope and out-of-scope are explicit.

### design.md — how

Purpose: a feature design traceable to approved requirements and steering.

Default template: `design-template.md`. Every technical decision traces to `FR-XXX`, `BR-XXX`, or `GBR-XXX`. Do not add scope absent from approved requirements.

Quality bar: clear interfaces over vague prose; explicit MUST/SHOULD; migration and rollback ordering when persistence is involved.

### tasks.md — in what order

Purpose: ordered implementation checklist tied to requirements/design.

Default template: `tasks-template.md`. Each leaf task includes `File`, `What`, `Refs`, and `Verify`.

Quality bar: prerequisites are clear; leaf tasks are small; verification commands are concrete when the repo has standard commands.

### Documentation Conventions

- **Language:** Use one primary language per spec folder; follow sibling specs.
- **Numbering:** Keep requirement IDs stable; avoid renumbering.
- **Open Questions:** End requirements/design with `Open Questions`; write `None.` when resolved.
- **Traceability:** Design references requirements; tasks reference requirements/design.
- **Cleanup:** Before review, remove unfilled placeholders, template comments, unused project-type blocks, empty rows, non-applicable task groups, and non-applicable optional sections. Final output must not contain `[path/to/file]`, `[Fill ...]`, `[Name ...]`, `[command]`, or `<!-- ... -->`.

### Feature slug

Lowercase kebab-case, for example `user-auth` or `dynamic-response-templating`. Match existing `context/specs/` naming.

---

## Phase B — Implementation (from `tasks.md`)

Use this phase when the goal is to execute the checklist, not author specs.

### Context

1. Identify the workspace root.
2. Read all `context/steering/*.md` before coding. Steering is authoritative for stack, layout, and conventions.
3. Open `context/specs/<slug>/`; ask for the slug if missing.
4. If the spec requires breaking steering, or steering/spec conflict, stop and ask before changing code.

### Read Spec in Order

1. `requirements.md` — intent, criteria, glossary.
2. `design.md` — architecture, contracts, traceability.
3. `tasks.md` — source of truth for order and checkboxes.

### Execute

- Follow `tasks.md` top to bottom; reorder only for required dependencies and state why.
- Make minimal changes in scope; follow `_Requirements:_` / `_Design:_` task references when present.
- Mark each completed leaf task with `- [x]`.
- At checkpoints, run verification from the task or steering. Stop and ask when required by the task or when requirements are unclear.

### Finish

- After substantive edits, run normal lint/test commands from steering and fix regressions caused by this work.
- Do not expand scope beyond the spec unless the user asks.

## Quick Checklist

**Authoring**

- [ ] Requirements are numbered and testable; `GBR-XXX` only references global rules, `BR-XXX` only describes feature-specific rules.
- [ ] Design traces to requirements/GBR; tasks are ordered and traceable.
- [ ] Depth matches complexity; no unsupported sections/tasks were generated.
- [ ] Final output has no template placeholders/comments.
- [ ] User confirmed before each next artifact.

**Implementation**

- [ ] Steering was read and followed.
- [ ] Requirements and design were consulted; `tasks.md` controls order.
- [ ] Checkboxes were updated; checkpoints/final verification were run.
