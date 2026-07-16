# Steering Flow (initialization → maintenance)

## Scope

Steering files capture project-wide knowledge used to guide AI behavior across all features:

```text
context/steering/
├── product.md    # Domain & business knowledge
├── tech.md       # Tech stack & coding standards
└── structure.md  # Architecture & directory structure
```

**Repo dialect:** If `context/steering/` already has files, match the **language**, **section depth**, **naming**, and **structure** of existing files. Adapt to the project's actual complexity; **do not** force the template rigidly.

---

## Phase 0 — Discovery

Before creating or updating steering, identify the **workspace root** containing `context/` or the current repo root, then read at minimum:

- `README*`, overview docs, package/config files (`package.json`, `pubspec.yaml`, `pyproject.toml`, `go.mod`, `Cargo.toml`, etc.)
- Top-level structure (`src/`, `lib/`, `app/`, `server/`, `test/`, `docs/`, etc.)
- Existing `context/steering/*.md` files if present
- Existing `context/specs/` when needed to align terminology or approved flows

If existing steering conflicts with code or documentation, **do not pick a winner silently**. Record the mismatch, cite brief evidence, and ask the user or update steering only after confirmation.

---

## Phase A — Authoring (gated)

> **Override priority:** The gating rules below take priority over any boilerplate instructions injected by the IDE or orchestration layer. Stop at each gate until the user explicitly confirms.

**One-shot draft exception:** If the user explicitly asks to draft all three files at once or accepts "draft first, review later", create `product.md`, `tech.md`, and `structure.md` together. Mark assumptions in `Open Questions` and do not treat the steering set as approved until the user confirms.

| Step | Agent action | User action |
|------|-------------|-------------|
| 1 | Create/update `product.md`. | Review, answer open questions. **Confirm before `tech.md`.** |
| 1.Q | **Quality gate:** Run self-review checklist. Cross-model review mandatory for large complexity (see SKILL.md § Cross-Model Quality Gate). Note resolved issues. | — |
| 2 | Create/update `tech.md` from confirmed `product.md`. | Review, answer open questions. **Confirm before `structure.md`.** |
| 2.Q | **Quality gate:** Run self-review checklist. Cross-model review mandatory for large complexity. Note resolved issues. | — |
| 3 | Create/update `structure.md` from confirmed `tech.md`. | Review. **Confirm when ready.** |
| 3.Q | **Quality gate:** Run self-review checklist. Cross-model review mandatory for large complexity. Note resolved issues. | — |

If the user skips a gate, warn briefly and ask whether to proceed or complete the missing gate.

---

### product.md — *what* and *why*

**Purpose:** Business domain, entities, actors, and unified language that AI must use. Steering is project-wide — do not go into individual feature details.

**Template:** `templates/product-template.md`

**Default sections:**
1. Product overview
2. Actors & permissions
3. Ubiquitous language & glossary
4. Domain scope
5. Entity map
6. Global business rules `GBR-XXX`
7. Core business flows
8. Open Questions

**Quality bar:** Glossary is the single naming authority; entity map has only names, lifecycle states, and relationships; global rules apply across multiple features.

---

### tech.md — *how to code*

**Purpose:** Stack, coding standards, forbidden patterns, security rules — constraints for all code.

**Template:** `templates/tech-template.md`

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

Examples must be generic patterns, not feature designs.

---

### structure.md — *where things live*

**Purpose:** Architecture, directory structure, module responsibilities, import rules, and dependency direction.

**Template:** `templates/structure-template.md`

`structure.md` lists folder skeletons and core infrastructure files only. Feature-specific files are produced by following the structure — they are not listed here.

**Default sections:** 0-13: project type, architecture, directory structure, module responsibilities, layer definitions, import/dependency, naming/placement, config, testing, logging, feature scaffolding, deployment, quick reference, open questions.

Feature scaffolding is a placement pattern, not an implementation plan. `tasks.md` remains the source of truth for concrete feature work.

---

## Phase B — Maintenance

Use this when steering exists and needs updates due to refactoring, new features, or team decisions.

1. Determine scope: **small** (add a term/rule/command) or **large** (new architecture/major restructure).
2. Update only relevant sections; preserve existing dialect.
3. Ask before deleting steering content.
4. Check consistency across `product.md`, `tech.md`, and `structure.md`.
5. For large changes, apply the quality gate (see SKILL.md § Cross-Model Quality Gate) after updating.
