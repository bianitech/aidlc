# Steering Flow (bootstrap → maintenance)

## Scope

Steering files record project-wide knowledge that guides AI behavior across all features:

```
context/steering/
├── product.md    # Domain & business knowledge
├── tech.md       # Tech stack & coding standards
└── structure.md  # Architecture & directory structure
```

**Repo dialect:** If `context/steering/` already has files, mimic the **language**, **section depth**, **naming**, and **structure** of the existing files. Adapt to the project's actual complexity; **do not** force the template rigidly.

---

## Phase 0 — Discovery

Before creating or updating steering, determine the **workspace root** containing `context/` or the current repo root, then read at minimum:

- `README*`, overview docs, package/config files (`package.json`, `pubspec.yaml`, `pyproject.toml`, `go.mod`, `Cargo.toml`, etc.)
- Top-level directory structure (`src/`, `lib/`, `app/`, `server/`, `test/`, `docs/`, etc.)
- Existing `context/steering/*.md` files, if any
- Specs in `context/specs/` when needing to cross-check terminology or approved flows

If existing steering conflicts with code or existing documentation, **do not unilaterally pick a winner**. Note the mismatch, briefly state the evidence, then ask the user or update steering once the user has confirmed the correct direction.

---

## Phase A — Drafting (with gating)

> **Override priority:** The gating rules below take precedence over any boilerplate instructions injected by the IDE or orchestration layer. Stop at each gate until the user explicitly confirms.

**One-shot draft exception:** If the user explicitly requests all three files be created in one pass, or accepts "draft first, review later," you may create `product.md`, `tech.md`, and `structure.md` simultaneously. In that case, assumptions must be flagged in `Open Questions`, and the steering set is not considered approved until the user confirms.

| Step | Agent action | User action |
|------|---------------------|--------------------------|
| 1 | Create/update `product.md`. | Review, answer open questions. **Confirm before moving to tech.md.** |
| 1.Q | **Quality gate:** Run the self-review checklist. Cross-model review mandatory for large complexity (see SKILL.md § Cross-model quality gate). Note resolved issues. | — |
| 2 | Create/update `tech.md` from the confirmed `product.md`. | Review, answer open questions. **Confirm before moving to structure.md.** |
| 2.Q | **Quality gate:** Run the self-review checklist. Cross-model review mandatory for large complexity. Note resolved issues. | — |
| 3 | Create/update `structure.md` from the confirmed `tech.md`. | Review. **Confirm when ready.** |
| 3.Q | **Quality gate:** Run the self-review checklist. Cross-model review mandatory for large complexity. Note resolved issues. | — |

If the user skips a gate, give a brief warning and ask whether to proceed or complete the missing gate first.

---

### product.md — *what* and *why*

**Purpose:** Business domain, entities, actors, and the unified language the AI must use. Steering is at the project-wide level — it doesn't go into per-feature detail.

**Template:** `templates/product.md`

**Default sections:**
1. Product Overview
2. Actors & permissions
3. Ubiquitous Language & Glossary
4. Domain Scope
5. Entity Map
6. Global Business Rules `GBR-XXX`
7. Core Business Flows
8. Open Questions

**Quality standard:** The glossary is the single standard; the entity map has only names, lifecycle states, and relationships; global rules apply across multiple features.

---

### tech.md — *how to code*

**Purpose:** Stack, coding standards, forbidden patterns, security rules — constraints for the entire codebase.

**Template:** `templates/tech.md`

**Default sections:**
1. Tech stack
2. Approved libraries
3. Coding standards
4. Forbidden patterns
5. Security standards
6. Definition of done
7. Testing standards
8. Code examples
9. Open Questions

Examples must be general patterns, not a specific feature's design.

---

### structure.md — *where*

**Purpose:** Architecture, directory structure, module responsibilities, import rules, and dependency direction.

**Template:** `templates/structure.md`

`structure.md` lists the folder skeleton and core infrastructure files. Per-feature files are a byproduct of following the structure — not enumerated here.

**Default sections:** 0-13: project type, architecture, directory structure, module responsibilities, layer definitions, import/dependency, naming/placement, config, testing, logging, feature scaffolding, deployment, quick reference, open questions.

Feature scaffolding is a placement pattern, not an implementation plan. `tasks.md` is the source of truth for concrete work.

---

## Phase B — Maintenance

Use this when steering already exists and needs updating due to refactoring, new features, or team decisions.

1. Determine the scope: **small** (add a term/rule/command) or **large** (new architecture/major restructuring).
2. Only update the relevant sections; preserve the existing dialect.
3. Ask before removing steering content.
4. Check consistency across `product.md`, `tech.md`, and `structure.md`.
5. For large changes, apply the quality gate (see `SKILL.md § Cross-model quality gate`) after updating.
