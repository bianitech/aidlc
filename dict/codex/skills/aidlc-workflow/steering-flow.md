# Steering Flow (bootstrap → maintenance)

> **Paths:** `{steering_dir}` and `{specs_dir}` are read from `aidlc.config.yml` (see SKILL.md § Path Configuration).

## Scope

Steering files capture project-wide knowledge to guide AI behavior across all features:

```
{steering_dir}/
├── product.md    # Domain & business knowledge
├── tech.md       # Tech stack & coding standards
└── structure.md  # Architecture & directory structure
```

**Repo dialect:** If `{steering_dir}/` already has files, mimic the **language**, **section depth**, **naming**, and **structure** from existing files. Adapt to the actual project complexity; **do not** rigidly impose a template.

---

## Phase 0 — Discovery

Before creating or updating steering, identify the **workspace root** containing `context/` or the current repo root, then read at minimum:

- `README*`, overview docs, package/config files (`package.json`, `pubspec.yaml`, `pyproject.toml`, `go.mod`, `Cargo.toml`, etc.)
- High-level directory structure (`src/`, `lib/`, `app/`, `server/`, `test/`, `docs/`, etc.)
- Existing `{steering_dir}/*.md` files if any
- Specs in `{specs_dir}/` when cross-referencing terminology or approved flows is needed

If existing steering contradicts current code or documentation, **do not pick a winner on your own**. Note the mismatch, state the evidence briefly, then ask the user or update steering once the user has confirmed the correct direction.

---

## Phase A — Drafting (with gating)

> **Override priority:** The gating rules below take precedence over any boilerplate directives from the IDE or orchestration layer. Stop at each gate until the user explicitly confirms.

**One-shot draft exception:** If the user explicitly requests creating all three files in one pass or accepts "draft first, review later", all of `product.md`, `tech.md`, and `structure.md` may be created at once. In that case, assumptions must be marked in `Open Questions` and the steering set is not considered approved until the user confirms.

| Step | Agent Action | User Action |
|------|-------------|-------------|
| 1 | Create/update `product.md`. | Review, answer open questions. **Confirm before proceeding to tech.md.** |
| 1.Q | **Quality gate:** Run self-review checklist (see `references/steering-quality-checklist.md`). Cross-model review mandatory for large complexity (see SKILL.md § Cross-model quality gate). Note resolved issues. | — |
| 2 | Create/update `tech.md` from confirmed `product.md`. | Review, answer open questions. **Confirm before proceeding to structure.md.** |
| 2.Q | **Quality gate:** Run self-review checklist (see `references/steering-quality-checklist.md`). Cross-model review mandatory for large complexity (see SKILL.md § Cross-model quality gate). Note resolved issues. | — |
| 3 | Create/update `structure.md` from confirmed `tech.md`. | Review. **Confirm when ready.** |
| 3.Q | **Quality gate:** Run self-review checklist (see `references/steering-quality-checklist.md`). Cross-model review mandatory for large complexity (see SKILL.md § Cross-model quality gate). Note resolved issues. | — |

If the user skips a gate, warn briefly and ask whether to proceed or complete the missing gate.

---

### product.md — *what* and *why*

**Purpose:** Business domain, entities, actors, and the unified language the AI must use. Steering at the project level — does not go into detail for individual features.

**Template:** `templates/product.md` — sole source of truth for section structure and per-section instructions.

**Quality standards:** Glossary is the single standard; entity map only contains names, lifecycle states, and relationships; global rules (`GBR-XXX`) apply across multiple features — do not record rules that only apply to one feature.

---

### tech.md — *how to code*

**Purpose:** Stack, coding standards, forbidden patterns, security rules — constraints for all code.

**Template:** `templates/tech.md` — sole source of truth for section structure and per-section instructions.

**Quality standards:** Examples must be generic patterns, not feature-specific designs. Forbidden patterns must be specific — not abstract principles.

---

### structure.md — *where*

**Purpose:** Architecture, directory structure, module responsibilities, import rules, and dependency direction.

**Template:** `templates/structure.md` — sole source of truth for section structure and per-section instructions.

**Quality standards:** Lists the folder skeleton and core infrastructure files — do not list feature-specific files. Feature scaffolding is a placement pattern, not an implementation plan; `tasks.md` is the source of truth for specific work.

---

## Phase B — Maintenance

Use this phase when steering already exists and needs updates due to refactoring, new features, or team decisions.

1. Identify scope: **small** (add a term/rule/command) or **large** (new architecture/major restructuring).
2. Only update relevant sections; preserve the existing dialect.
3. Ask before deleting steering content.
4. Check consistency across `product.md`, `tech.md`, and `structure.md`.
5. For large changes, apply the quality gate (see `SKILL.md § Cross-model quality gate`) after updating.
