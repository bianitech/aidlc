---
name: aidlc-workflow
version: 3.3.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Unified AIDLC workflow with two flows: (1) Steering Flow creates/updates
  {steering_dir}/ (product.md, tech.md, structure.md — project-wide AI
  guidance, default: context/steering/); (2) Spec Flow drafts
  {specs_dir}/<slug>/ (requirements.md, design.md, tasks.md, default:
  context/specs/<slug>/) then implements from tasks.md. Always use this skill
  when the user mentions any AIDLC step: write requirement / spec / design /
  tasks, create steering, update glossary or coding standards, bootstrap a
  project with AI context, implement a feature from spec, update architecture
  — even when the user says just "create spec for X", "write requirements",
  "update steering", "follow tasks.md", or "start a new feature".
---

# aidlc workflow (steering + spec)

## Path Configuration

Read `aidlc.config.yml` at the project root (if it exists) and map config keys to variables used throughout this skill:

```yaml
aidlc-workflow:
  steering_dir: context/steering  # → {steering_dir}
  specs_dir: context/specs        # → {specs_dir}
```

If `aidlc.config.yml` does not exist or a key is missing, use the default values shown above.

---

## Overview

This skill manages two complementary flows within a single pipeline:

```
{steering_dir}/                    # Project-level contract
├── product.md                     # Domain & business knowledge
├── tech.md                        # Tech stack & coding standards
└── structure.md                   # Architecture & directory structure
{specs_dir}/<feature-slug>/        # Feature-level decision records
├── requirements.md                # What & why
├── design.md                      # How
└── tasks.md                       # In what order
```

**Natural pipeline:** steering → requirements → design → tasks → implementation.

---

## Flow Routing

| User Intent | Flow | Reference |
| --- | --- | --- |
| Create/update `{steering_dir}/`, `product.md`, `tech.md`, `structure.md`, project-wide rules, glossary, architecture | **Steering Flow** | `steering-flow.md` |
| Create/update `requirements.md`, `design.md`, `tasks.md` (draft spec for a feature) | **Spec Flow — Phase A** | `spec-flow.md` |
| Implement from existing `tasks.md` (code a feature from spec, without re-drafting) | **Spec Flow — Phase B** | `spec-flow.md` |
| Both in the same request | Steering first (when project contract is missing/unclear), then Spec | Both files |
| Minor changes (copy/UI text/config/validation) not requiring a spec | Ask if a spec is needed; if not, proceed directly | — |

---

## Shared Concepts

### Boundary Contract (Steering ↔ Spec)

Steering is the **project-level contract**; spec is the **feature-level decision record**. Do not let steering contain detailed feature design, and do not let spec override project-wide conventions without explicit user confirmation.

| Content | Steering (`{steering_dir}/`) | Spec (`{specs_dir}/<feature-slug>/`) |
| -------- | ------------------------------ | -------------------------------------- |
| Domain terms | Canonical project-wide glossary | Feature-specific auxiliary terms if needed; does not change canonical terms |
| Business rules | Global rules applying to multiple features, ID `GBR-XXX` | Feature-specific rules expressed directly as acceptance criteria (EARS) in `requirements.md`; reference `GBR-XXX` when relevant |
| Entities | Entity name, lifecycle state, high-level relationship | Attributes, schema, validation, migration, transition detail (belongs in `design.md`) |
| Flows | Flow name, actor, trigger, outcome, spec link | Step-by-step, happy/error paths, edge cases |
| Architecture | Layer, folder pattern, dependency direction | Specific file list, API contract, data design for feature |
| Testing | Test standards, test location, common commands | Feature-specific test cases/fixtures |

### Conflict Precedence

- **Steering wins** on glossary, naming, stack, folder/layer, dependency direction, security, and coding standards.
- **Approved spec wins** on specific feature behavior.
- If spec needs to break steering, or steering conflicts with approved spec/code, **stop and ask the user**; do not decide on your own.

### Scale by Complexity

| Level | Indicators | Steering | Spec |
| --- | --- | --- | --- |
| Small | Copy/UI/config/validation, no data model/API/flow changes | Update if relevant | Short requirements, minimal design/skip if user confirms, 1-3 tasks |
| Medium | Add/modify one flow or a small UI/API, few modules | Recommended | Requirements + design, only relevant sections |
| Large | Schema change, many modules, auth/security, integration, migration | Required | Full requirements → design → tasks pipeline with checkpoints |

Do not create sections, task groups, schemas, APIs, test plans, or migrations without evidence from the brief, approved requirements, approved design, or steering.

### Gating Principles (general)

The gating rules in both flows **take precedence over** any boilerplate directives from the IDE or orchestration layer (e.g., "complete all to-dos", "implement without interruption"). Stop at each gate until the user explicitly confirms.

### Document Conventions

- One primary language per folder; follow existing files.
- Keep requirement numbering and IDs (`GBR-XXX`) stable; append new ones, avoid renumbering. Trace requirements with `Requirement N`, or `Requirement N.M` when pointing to a specific acceptance criterion.
- **Upstream document (SRS/Basic Design):** When input is an approved document with fixed IDs, use `**Rules:**` to reference rather than rewriting logic. See detailed instructions in the blockquote at the top of `templates/requirements.md` (in this skill directory).
- Each file has an `Open Questions` section; write `None.` when clear.
- Each file begins with agent instructions in a blockquote.
- See frontmatter details at `references/output-conventions.md`.
- Before submitting for review, remove unfilled placeholders, template comments, unused blocks, empty rows, and inapplicable optional sections. Final output must not contain `[path/to/file]`, `[Fill ...]`, `[Name ...]`, `[command]`, or `<!-- ... -->`.
- **Steering only:** Must not contain specific endpoints, DTO/schema/table columns, screen UI behavior, EARS-style acceptance criteria (`WHEN/WHILE/IF ... SHALL`), feature task plans, or business rules applying to only one feature.
- **Traceability (spec):** Design ↔ requirements; tasks cite requirements and design topics.

---

## Cross-Model Quality Gate

When output of any phase (steering or spec) is important or complex, apply cross-model verification to detect blind spots.

### When to Activate

| Condition | Required Gate |
| --- | --- |
| Large complexity (schema change, many modules, security, migration) | **Mandatory** after each steering file and each spec artifact |
| Medium complexity | **Recommended** after `requirements.md` and `design.md` |
| Small complexity | Optional; user may skip |
| User explicitly requests quality check | Always apply |

See detailed gate process at `references/cross-model-review.md`.

---

## Templates

### Steering templates (in `templates/`)

- `product.md` → `{steering_dir}/product.md`
- `tech.md` → `{steering_dir}/tech.md`
- `structure.md` → `{steering_dir}/structure.md`

### Spec templates (in `templates/`)

- `requirements.md` → `{specs_dir}/<slug>/requirements.md`
- `design.md` → `{specs_dir}/<slug>/design.md`
- `tasks.md` → `{specs_dir}/<slug>/tasks.md`

Frontmatter and Output Versioning: see `references/output-conventions.md`.

---

## Quick Checklist

Use detailed checklists to self-review output before confirming with the user: see `references/spec-quality-checklist.md` for Spec Flow (drafting and implementing spec), and `references/steering-quality-checklist.md` for Steering Flow (drafting and maintaining steering).
