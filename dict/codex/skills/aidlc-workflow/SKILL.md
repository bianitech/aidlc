---
name: aidlc-workflow
version: 3.0.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Unified aidlc workflow: project-level steering (context/steering/) and
  feature-level spec (context/specs/). Automatically routes to the right flow
  based on user intent. Steering produces product.md, tech.md, structure.md
  that guide the AI across the whole project. Spec produces requirements.md,
  design.md, tasks.md for feature implementation. Use when the user wants to
  create/update steering or spec, bootstrap a project, manage AI guidance, or
  implement a feature.
---

# aidlc workflow (steering + spec)

## Overview

This skill manages two complementary flows within a single pipeline:

```
context/
├── steering/                  # Project-level contract
│   ├── product.md             # Domain & business knowledge
│   ├── tech.md                # Tech stack & coding standards
│   └── structure.md           # Architecture & directory structure
└── specs/<feature-slug>/      # Feature-level decision records
    ├── requirements.md        # What & why
    ├── design.md              # How
    └── tasks.md               # In what order
```

**Natural pipeline:** steering → requirements → design → tasks → implementation.

---

## Flow Routing

| User Intent | Flow | Reference |
| --- | --- | --- |
| Create/update `context/steering/`, `product.md`, `tech.md`, `structure.md`, project-wide rules, glossary, architecture | **Steering Flow** | `steering-flow.md` |
| Create/update `context/specs/`, `requirements.md`, `design.md`, `tasks.md`, implement feature tasks | **Spec Flow** | `spec-flow.md` |
| Both in the same request | Steering first (when project contract is missing/unclear), then Spec | Both files |
| Minor changes (copy/UI text/config/validation) not requiring a spec | Ask if a spec is needed; if not, proceed directly | — |

---

## Shared Concepts

### Boundary Contract (Steering ↔ Spec)

Steering is the **project-level contract**; spec is the **feature-level decision record**. Do not let steering contain detailed feature design, and do not let spec override project-wide conventions without explicit user confirmation.

| Content | Steering (`context/steering/`) | Spec (`context/specs/<feature-slug>/`) |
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
- **Upstream document (SRS/Basic Design):** When `requirements.md` is created from an approved/stable document with fixed IDs (SRS from skill `aidlc-srs`, Basic Design), each requirement uses a `**Rules:**` line pointing to the source document IDs (e.g., `SRS:FR-03`, `SRS:BR-002`, `SRS:VAL-01`). Content already fully specified in the source document **is not rewritten** into acceptance criteria — only referenced; acceptance criteria only supplement what the source document does not cover. Input in the form of tickets/notes without review should omit the `Rules` line entirely — write full acceptance criteria as usual. See the blockquote at the top of `templates/requirements.md` for details.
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

- `product.md` → `context/steering/product.md`
- `tech.md` → `context/steering/tech.md`
- `structure.md` → `context/steering/structure.md`

### Spec templates (in `templates/`)

- `requirements.md` → `context/specs/<slug>/requirements.md`
- `design.md` → `context/specs/<slug>/design.md`
- `tasks.md` → `context/specs/<slug>/tasks.md`

Output Versioning rules: see `references/output-conventions.md`.

---

## Quick Checklist

Use detailed checklists to self-review output before confirming with the user: see `references/spec-quality-checklist.md` for Spec Flow (drafting and implementing spec), and `references/steering-quality-checklist.md` for Steering Flow (drafting and maintaining steering).
