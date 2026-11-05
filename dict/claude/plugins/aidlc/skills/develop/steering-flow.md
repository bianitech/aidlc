# Steering Flow (bootstrap → maintenance)

> **Paths:** `{steering_dir}`, `{spec_dir}`, `{detail_dir}` — see `shared/conventions.md` § Spec directory structure.

## Scope

Steering files capture project-wide knowledge that guides AI behavior across all features:

```
{steering_dir}/
├── product.md    # Domain & business knowledge
├── tech.md       # Tech stack & coding standards
└── structure.md  # Architecture & directory structure
```

**Repo dialect:** If `{steering_dir}/` already has files, mimic the **language**, **section depth**, **naming**, and **structure** of the existing files. Adapt to the actual complexity of the project; **do not** rigidly impose the template.

**Choose a phase** (after Phase 0 — Discovery):

| Situation | Phase |
|-----------|-------|
| `{steering_dir}/` has no files yet, or the user asks to recreate the whole set | **Phase A** — draft each file, with gates |
| Steering exists and needs updating (terms, rules, commands, architecture) | **Update mode** — edit only the relevant sections |
| Steering exists but one of the three files is missing | **Phase A** for the missing file, Update mode for the files that must be reconciled with it |

End every phase with § Report results.

---

## Phase 0 — Discovery

Before creating or updating steering, identify the **workspace root** (root of the current repo), then read at minimum:

- `README*`, overview docs, package/config files (`package.json`, `pubspec.yaml`, `pyproject.toml`, `go.mod`, `Cargo.toml`, etc.)
- High-level directory structure (`src/`, `lib/`, `app/`, `server/`, `test/`, `docs/`, etc.)
- Existing `{steering_dir}/*.md` files, if any
- Specs in `{specs_dir}/` when terminology or approved flows need cross-checking

If existing steering contradicts the current code or documentation, **do not pick a winner on your own**. Record the mismatch, state the evidence briefly, then ask the user, or update steering once the user has confirmed the correct direction.

---

## Phase A — Drafting (with gating)

> Each step below stops at a gate per SKILL.md § Gating principles.

**One-shot draft exception:** If the user explicitly asks to create all three files in one pass or accepts "draft first, review later", `product.md`, `tech.md`, and `structure.md` may be created at once. In that case, assumptions must be marked in `Open Questions` and the steering set is not considered approved until the user confirms.

**Perspective:** Before step 1, read `{perspective_dir}/steering.md` (if present) and apply it to all 3 files per `shared/conventions.md` § Perspective.

| Step | Agent action | User action |
|------|--------------|-------------|
| 1 | Create/update `product.md`. | Review, answer open questions. **Confirm before moving to tech.md.** |
| 2 | Create/update `tech.md` from the confirmed `product.md`. | Review, answer open questions. **Confirm before moving to structure.md.** |
| 3 | Create/update `structure.md` from the confirmed `tech.md`. | Review. **Confirm when ready.** |

> **Quality gate (after each step):** Run self-review per `references/cross-model-review.md`, passing `references/steering-quality-checklist.md` as the checklist. Mandatory for large complexity, recommended for medium. Note resolved issues before presenting to the user.

---

### product.md — *what* and *why*

**Purpose:** Business domain, entities, actors, and the unified language the AI must use. Steering at the project-wide level — does not go into the details of individual features.

**Template:** `templates/product.md` — the single source of truth for section structure and per-section instructions.

**Quality standards:** The glossary is the single standard; the entity map only has names, lifecycle states, and relationships; global rules (`GBR-XXX`) apply across many features — do not record rules that apply to only one feature.

---

### tech.md — *how to code*

**Purpose:** Stack, coding standards, forbidden patterns, security rules — constraints for all code.

**Template:** `templates/tech.md` — the single source of truth for section structure and per-section instructions.

**Quality standards:** Examples must be generic patterns, not a feature's design. Forbidden patterns must be specific — not abstract principles.

---

### structure.md — *where*

**Purpose:** Architecture, directory structure, module responsibilities, import rules, and dependency direction.

**Template:** `templates/structure.md` — the single source of truth for section structure and per-section instructions.

**Quality standards:** List the folder skeleton and core infrastructure files — do not list each feature's files. Feature scaffolding is a placement pattern, not an implementation plan; `tasks.md` is the source of truth for specific work.

---

## Update mode — editing existing steering

Use when steering already exists and needs updating due to a refactor, a new feature, or a team decision. Edit in place, do not regenerate the whole file — steering is loaded as project rules in every later session, and specs point to existing terms / `GBR-XXX`.

1. **Read the current state** — all three files, the `version` and `status` of each file.
2. **Identify the changes** — **small** scope (add a term/rule/command) or **large** (new architecture/major restructuring). Classify each point: edit an existing item · add new · remove. Unclear points → ask in one pass, or record in Open Questions.
3. **Edit in place** — only the relevant sections, preserving the existing dialect. Ask before deleting steering content.
   - Keep `GBR-XXX` numbers unchanged; new items continue the numbering; removed items keep their number, marked `[REMOVED] — {reason}`, without renumbering the items after them.
   - Bump `version` per `references/output-conventions.md` §2; set `status` back to `draft`.
4. **Propagate the change** — check consistency across `product.md`, `tech.md`, and `structure.md`. Renaming/removing a canonical term or `GBR-XXX` → grep in `{specs_dir}/`, list the affected specs (do not edit specs yourself — edit specs per `spec-flow.md` § Update mode when the user asks).
5. **Gate** — present the changes and the list of affected specs; stop per SKILL.md § Gating principles. Large changes: run self-review per `references/cross-model-review.md` (passing `references/steering-quality-checklist.md` as the checklist) before presenting.

---

## Report results

A short report after the final gate (Phase A or Update mode):

1. Files created/edited and the main sections changed. Update mode: new version, affected specs that need updating accordingly.
2. Open Questions still open; steering ↔ code mismatches recorded in Phase 0 that the user has not yet settled.
3. Suggested next step if the user is preparing to build a feature: Spec Flow or Quick Flow (`SKILL.md` § Workflow).
