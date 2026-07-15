---
name: aidlc-steering-workflow
version: 1.0.1
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  End-to-end aidlc steering workflow for creating and maintaining project
  steering files under context/steering (product.md, tech.md, structure.md).
  These files define domain knowledge, tech stack, and architecture to guide AI
  agents. Use when the user wants to create/update steering files, initialize
  project steering docs, or manage project-wide AI guidance.
---

# aidlc steering workflow (initialization → maintenance)

## Scope

Steering files capture project-wide knowledge used to guide AI behavior across all features:

```text
context/steering/
├── product.md    # Domain and business knowledge
├── tech.md       # Tech stack and coding standards
└── structure.md  # Architecture and directory structure
```

If steering already exists, follow its language, section depth, naming, and structure. Adapt to project complexity; do not force the template rigidly.

## Boundary Contract with Feature Specs

Steering is the **project-level contract**; specs under `context/specs/<feature-slug>/` are **feature-level decision records**.

| Topic | Steering (`context/steering/`) | Spec (`context/specs/<feature-slug>/`) |
| ----- | ------------------------------ | -------------------------------------- |
| Domain terms | Canonical project glossary | Feature-local terms if needed, without changing canonical terms |
| Business rules | Global rules across features, ID `GBR-XXX` | Feature-specific rules, ID `BR-XXX`; reference `GBR-XXX` |
| Entities | Entity names, lifecycle states, high-level relationships | Attributes, schema, validation, migrations, transition details |
| Flows | Flow name, actor, trigger, outcome, spec link | Step-by-step, happy/error paths, edge cases |
| Architecture | Layers, folder patterns, dependency direction | Concrete file list, API contract, feature data design |
| Testing | Test standards, test locations, shared commands | Feature-specific test cases and fixtures |

**Conflict precedence:**

- Steering wins for glossary, naming, stack, folder/layer, dependency direction, security, and coding standards.
- An approved spec wins for behavior specific to that feature.
- If a spec needs to break steering, or steering conflicts with approved spec/code, stop and ask the user.

## Templates

- `product-template.md` for `product.md`
- `tech-template.md` for `tech.md`
- `structure-template.md` for `structure.md`

Keep the template intent: actionable agent guidance, required/optional sections, examples where useful, and clear enforcement rules. Remove optional sections that do not apply.

## Phase 0 — Discovery

Before creating/updating steering, identify the workspace root and read at least:

- `README*`, overview docs, package/config files (`package.json`, `pubspec.yaml`, `pyproject.toml`, `go.mod`, `Cargo.toml`, etc.).
- Top-level structure (`src/`, `lib/`, `app/`, `server/`, `test/`, `docs/`, etc.).
- Existing `context/steering/*.md`, if present.
- Existing `context/specs/` when needed to align terminology or approved flows.

If existing steering conflicts with code or docs, do not pick a winner silently. Record the mismatch, cite brief evidence, and ask the user or update steering only after confirmation.

---

## Phase A — Authoring (gated)

The review gates below override boilerplate instructions such as "finish all todos" or "continue without interruption". Stop at each gate until the user explicitly confirms.

**One-shot draft exception:** If the user explicitly asks to draft all three files at once or accepts "draft first, review later", create `product.md`, `tech.md`, and `structure.md` together. Mark assumptions and uncertainties in `Open Questions`; do not treat the steering set as approved until the user confirms.

| Step | Agent action | User action |
| ---- | ------------ | ----------- |
| 1 | Create/update `product.md`. | Review, answer open questions, confirm before `tech.md`. |
| 2 | Create/update `tech.md` from approved `product.md`. | Review, answer open questions, confirm before `structure.md`. |
| 3 | Create/update `structure.md` from approved `tech.md`. | Review and confirm when ready. |

If the user skips a gate, warn briefly and ask whether to proceed anyway or complete the missing gate.

### product.md — what and why

Purpose: project-wide business domain, entities, actors, and canonical language. Do not include feature-specific implementation details.

Default sections:

1. Product overview
2. Actors
3. Ubiquitous language and glossary
4. Domain scope
5. Entity map
6. Global business rules `GBR-XXX`
7. Core business flows
8. Open Questions

Quality bar: glossary is the naming source of truth; entity map stays high-level; global rules apply across multiple features.

### tech.md — how to code

Purpose: stack, libraries, coding standards, forbidden patterns, security, testing, and examples that apply project-wide.

Default sections:

1. Tech stack
2. Approved libraries
3. Coding standards
4. Forbidden patterns
5. Security standards
6. Definition of done
7. Testing standards
8. Code examples
9. Open Questions

Examples must be generic patterns, not feature designs.

### structure.md — where things live

Purpose: architecture, directory structure, module responsibilities, import rules, and dependency direction.

`structure.md` lists folder skeletons and core infrastructure files only. Feature-specific files are produced by following the structure and belong in feature specs.

Default sections are 0-13: project type, architecture, directory structure, modules, layers, imports/dependencies, naming/placement, config, testing, logging, feature scaffolding, deployment, quick reference, and open questions.

Feature scaffolding is a placement pattern, not an implementation plan. `tasks.md` remains the source of truth for concrete feature work.

### Documentation Conventions

- Use one primary language per steering folder.
- Follow template structure unless existing steering has a clear established dialect.
- Every file has `Open Questions`; write `None.` when resolved.
- Every file starts with agent instructions in a blockquote.
- Cleanup final output: remove unfilled placeholders, template comments, empty rows, unused project-type blocks, and optional sections that do not apply.
- Do not include feature-specific endpoints, DTOs, schemas, table columns, screen behavior, `GIVEN/WHEN/THEN` acceptance criteria, feature task plans, or feature-only business rules.

---

## Phase B — Maintenance

Use this when steering exists and needs updates due to refactor, new features, or team decisions.

1. Identify whether the change is small (single term/rule/command) or large (new architecture/major restructure).
2. Update only the relevant sections and preserve existing dialect.
3. Ask before deleting steering content.
4. Check consistency across `product.md`, `tech.md`, and `structure.md`.

## Quick Checklist

**Authoring**

- [ ] Discovery was completed.
- [ ] `context/steering/` contains `product.md`, `tech.md`, `structure.md`.
- [ ] Required sections are filled; non-applicable optional sections are removed.
- [ ] Steering/spec boundary is respected; global rules use `GBR-XXX`.
- [ ] Final output has no placeholders or template comments.
- [ ] User confirmed before moving to the next file.

**Maintenance**

- [ ] Scope was classified as small vs large.
- [ ] Only relevant sections were updated.
- [ ] Cross-file consistency was checked.
- [ ] User confirmed the update.
