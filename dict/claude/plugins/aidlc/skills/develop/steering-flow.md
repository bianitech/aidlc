# Steering Flow (bootstrap → maintenance)

> **Paths:** `{steering_dir}`, `{project_steering_dir}`, `{spec_dir}`, `{detail_dir}` — see `shared/conventions.md` § Steering directory structure, § Spec directory structure.

## Scope

Steering files capture cross-feature knowledge that guides AI behavior. One documentation set can serve several projects, so steering has two tiers:

```
{steering_dir}/
├── overview.md        # Whole system — under 100 lines
└── {project}/         # = {project_steering_dir}, one directory per project
    ├── product.md     # Domain & business knowledge
    ├── tech.md        # Tech stack & coding standards
    └── structure.md   # Architecture & directory structure
```

**Content scope:** True for every project (or describes relationships between projects) → `overview.md`. True for only one project → `{project}/`. Do not copy the same content into several `{project}/` — if several projects share it, lift it to `overview.md` as a single line.

**Repo dialect:** If `{steering_dir}/` already has files, mimic the **language**, **section depth**, **naming**, and **structure** of the existing files. Adapt to the actual complexity of the project; **do not** rigidly impose the template.

**Choose a phase** (after Phase 0 — Discovery):

| Situation | Phase |
|-----------|-------|
| `{steering_dir}/` has no files yet, or the user asks to recreate the whole set | **Phase A** — `overview.md` then each project, with gates |
| Adding a new project to a system that already has `overview.md` | **Phase A** for `{project}/` + **Update mode** for `overview.md` (project list, relationships) |
| Steering exists and needs updating (terms, rules, commands, architecture) | **Update mode** — edit only the relevant sections |
| Steering exists but a file is missing (`overview.md` or one of the project's three files) | **Phase A** for the missing file, Update mode for the files that must be reconciled with it |
| Old flat steering (`product.md`, `tech.md`, `structure.md` directly in `{steering_dir}/` or `docs/steering/`) | Ask the user for the project name → move the 3 files into `{project}/`, then Phase A for `overview.md`. Only move files after the user confirms |

End every phase with § Report results.

---

## Phase 0 — Discovery

Before creating or updating steering, identify the **workspace root** (root of the current repo) and the **project** being worked on:

- Project list: take it from `overview.md` if it exists; otherwise infer it from the workspace layout (each app/service with its own package/config is a project), then ask the user to confirm the name (kebab-case, no `_`) and code path of each project. Code outside the workspace → ask for the path; cannot read it → record in Open Questions.
- `{project}` to draft/update: per `shared/conventions.md` § Determine `{project}`. Changes only to `overview.md` need no `{project}`.

Then read at minimum, **within the code path of the project** being worked on (drafting `overview.md` → skim each project):

- `README*`, overview docs, package/config files (`package.json`, `pubspec.yaml`, `pyproject.toml`, `go.mod`, `Cargo.toml`, etc.)
- High-level directory structure (`src/`, `lib/`, `app/`, `server/`, `test/`, `docs/`, etc.)
- Existing `{steering_dir}/overview.md` and `{project_steering_dir}/*.md`, if any
- Specs in `{specs_dir}/` when terminology or approved flows need cross-checking

If existing steering contradicts the current code or documentation, **do not pick a winner on your own**. Record the mismatch, state the evidence briefly, then ask the user, or update steering once the user has confirmed the correct direction.

---

## Phase A — Drafting (with gating)

> Each step below stops at a gate per SKILL.md § Gating principles.

**One-shot draft exception:** If the user explicitly asks to create all three files in one pass or accepts "draft first, review later", `product.md`, `tech.md`, and `structure.md` may be created at once. In that case, assumptions must be marked in `Open Questions` and the steering set is not considered approved until the user confirms.

**Perspective:** Before step 0, read `{perspective_dir}/steering.md` (if present) and apply it to every steering file per `shared/conventions.md` § Perspective.

**Viewpoint and readers:**
- Written from the viewpoint of: a tech lead / architect describing the current state (`overview.md`, `tech.md`, `structure.md`); a BA / PO describing the business (`product.md`).
- Primary readers: devs. Secondary: AI agents, tech leads of other projects, QA.
- Used to: understand the system, the business and the conventions to code to the project's standards.
- Already know: a dev new to the project — knows the stack; does not know the project's domain, architecture and conventions.
- Each convention carries a short reason. Rules must be specific and checkable, because AI agents apply them too.

| Step | Agent action | User action |
|------|--------------|-------------|
| 0 | Create/update `{steering_dir}/overview.md` (skip if it exists and needs no change). | Review the project list and relationships. **Confirm before moving to the projects.** |
| 1 | Create/update `{project_steering_dir}/product.md`. | Review, answer open questions. **Confirm before moving to tech.md.** |
| 2 | Create/update `{project_steering_dir}/tech.md` from the confirmed `product.md`. | Review, answer open questions. **Confirm before moving to structure.md.** |
| 3 | Create/update `{project_steering_dir}/structure.md` from the confirmed `tech.md`. | Review. **Confirm when ready.** |

Several projects → repeat steps 1–3 for each project, in the order listed in `overview.md` unless the user specifies otherwise.

> **Quality gate (after each step):** Run self-review per `references/cross-model-review.md`, passing `references/steering-quality-checklist.md` as the checklist. Mandatory for large complexity, recommended for medium. Note resolved issues before presenting to the user.

---

### overview.md — *the big picture*

**Purpose:** Tell the AI which projects the system has, what each does, where it lives, and how they talk to each other — enough to pick the right `{project}/` to read next.

**Template:** `templates/overview.md`.

**Quality standards:** **Under 100 lines** including frontmatter — if over, move details down into `{project}/`; do not trim the project list. Only content true for several projects or describing relationships between them: no detailed stack, directory tree, coding standards or entity map of a single project.

---

### product.md — *what* and *why*

**Purpose:** Business domain, entities, actors, and the unified language the AI must use within the project. Steering at the project level — does not go into the details of individual features. Terms and `GBR-XXX` already in `overview.md` are referenced, not redefined.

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

1. **Read the current state** — `overview.md` and all three files of the relevant `{project}`, the `version` and `status` of each file. Decide whether each change belongs to `overview.md` or `{project}/` per § Scope.
2. **Identify the changes** — **small** scope (add a term/rule/command) or **large** (new architecture/major restructuring). Classify each point: edit an existing item · add new · remove. Unclear points → ask in one pass, or record in Open Questions.
3. **Edit in place** — only the relevant sections, preserving the existing dialect. Ask before deleting steering content.
   - Keep `GBR-XXX` numbers unchanged; new items continue the numbering; removed items keep their number, marked `[REMOVED] — {reason}`, without renumbering the items after them.
   - Bump `version` per `references/output-conventions.md` §2; set `status` back to `draft`.
4. **Propagate the change** — check consistency across the project's `product.md`, `tech.md`, `structure.md`, and with `overview.md` (project list, relationships, shared terms). Editing `overview.md` → check which `{project}/` files point to the changed part. After editing, `overview.md` must still be under 100 lines. Renaming/removing a canonical term or `GBR-XXX` → grep in `{specs_dir}/`, list the affected specs (do not edit specs yourself — edit specs per `spec-flow.md` § Update mode when the user asks).
5. **Gate** — present the changes and the list of affected specs; stop per SKILL.md § Gating principles. Large changes: run self-review per `references/cross-model-review.md` (passing `references/steering-quality-checklist.md` as the checklist) before presenting.

---

## Report results

A short report after the final gate (Phase A or Update mode):

1. Files created/edited and the main sections changed. Update mode: new version, affected specs that need updating accordingly.
2. Open Questions still open; steering ↔ code mismatches recorded in Phase 0 that the user has not yet settled.
3. Suggested next step if the user is preparing to build a feature: Spec Flow or Quick Flow (`SKILL.md` § Workflow).
