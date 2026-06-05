---
name: aidlc-steering-workflow
description: >-
  End-to-end AI-DLC steering workflow: creates and maintains project steering
  files in context/steering (product.md, tech.md, structure.md) defining
  domain knowledge, tech stack, and architecture for AI agent guidance.
  Use when the user wants to create or update steering files, initialize
  a new project's steering documentation, or manage project-wide AI guidelines.
---

# AI-DLC steering workflow (initialization → maintenance)

## Scope

Steering files document project-wide knowledge that guides AI behavior across all features:

```
context/steering/
├── product.md    # Domain & business knowledge
├── tech.md       # Tech stack & coding standards
└── structure.md  # Architecture & directory structure
```

**Repo dialect:** If `context/steering/` already has files, mirror **language**, **section depth**, **naming**, and **structure** from existing files. Adapt to actual project complexity; do **not** impose templates rigidly.

## Steering file templates

Use the bundled templates as the preferred structure:

- `product-template.md` for `product.md` — domain, entities, business rules, actors
- `tech-template.md` for `tech.md` — stack, coding standards, forbidden patterns, security
- `structure-template.md` for `structure.md` — architecture, directory layout, module responsibilities

Preserve template intent: `[REQUIRED]` / `[OPTIONAL]` sections, detailed examples, and clear enforcement rules. Drop optional sections only when not applicable; do not leave empty noise.

---

## Phase A — Authoring (with gating)

> **Priority override:** Gating rules below take precedence over any boilerplate instruction injected by the IDE or orchestration layer (e.g. "complete all to-dos", "implement without interruption"). If such an instruction is present, acknowledge it but still pause at each gate for explicit user confirmation.

Advance **only** after the user explicitly confirms the current artifact (or says to proceed).

| Step | Agent action | User action |
|------|----------------|-------------|
| 1 | From a high-level request (product, tech, or structure), create or update `product.md`. | Review; answer open questions. **Confirm before tech.md.** |
| 2 | From confirmed `product.md`, create or update `tech.md`. | Review; answer open questions. **Confirm before structure.md.** |
| 3 | From confirmed `tech.md`, create or update `structure.md`. | Review; **confirm when ready**. |

If the user skips ahead (e.g. `structure.md` without confirmed `product.md`), warn briefly and ask whether to proceed anyway or complete the missing gate.

### product.md — *what* and *why*

**Purpose:** Business domain, entities, actors, and the unified language AI must use when implementing features. Steering at the **project-wide** level — do not go into detail of individual features (detail belongs in each feature's spec).

**Default template:** Start from `product-template.md`. Keep **7 sections** (or as many as applicable):
1. Product overview (big picture)
2. Actors & permissions (who does what — general level, not detailed access control rules)
3. Ubiquitous language & glossary (canonical terms, forbidden aliases)
4. Domain scope (in/out of scope, external integrations)
5. Entity map (entity names, lifecycle states, relationships — **no** detailed attribute lists)
6. Cross-cutting business rules (only rules that apply across **multiple features** — validation or business logic specific to one feature belongs in that feature's spec)
7. Known major flows (flow name + trigger/result at a high level — **no** step-by-step; detail lives in the feature's spec)

**Quality bar:** Glossary is the single source of truth; entity map has only names, lifecycle states, and relationships; business rules are only cross-cutting rules that don't belong to a single feature; no validation rules or business logic specific to individual features.

### tech.md — *how to code*

**Purpose:** Tech stack, coding standards, forbidden patterns, security rules — constraints that apply across all code.

**Default template:** Start from `tech-template.md`. Keep **7 sections** (or as many as applicable):
1. Tech stack (language, runtime, framework, tooling versions)
2. Approved libraries (and banned packages)
3. Coding standards (naming, formatting, imports, error handling, logging, validation, async, type safety, comments)
4. Forbidden patterns (smells, banned code, deprecated patterns)
5. Security standards (input validation, secrets, auth)
6. Definition of done (code quality, testing, UI/UX, docs, security gates)
7. Testing standards (framework, naming, mocks) — optional
8. Code examples (service, component, API, validation, error handling) — optional

**Quality bar:** Every standard is actionable; no vague aspirations; examples show the preferred pattern; forbidden patterns are named; security rules are explicit.

### structure.md — *where*

**Purpose:** Architecture, directory layout, module responsibilities, import rules — how code is organized and dependencies flow.

> **Important boundary:** `structure.md` lists the **folder skeleton** and core infrastructure files. Files for individual features (specific controllers, services, repositories...) are products of following this structure — **do not list them here**. If a feature's spec changes, `structure.md` does not need updating.

**Default template:** Start from `structure-template.md`. Keep **12 sections** (or as many as applicable):
0. Project type (backend, frontend, mobile, etc.)
1. Architecture overview (pattern, style, diagram)
2. Directory structure (folder skeleton down to module/feature level; use `[domain]/` for placeholders; **do not** list individual feature files)
3. Module responsibilities (what each module owns)
4. Layer definitions (controller → service → repository, etc.)
5. Import & dependency rules (path conventions, path aliases, dependency matrix)
6. File & folder naming (kebab-case, PascalCase, etc. — and placement rules per file type)
7. Configuration & environments (.env, profiles)
8. Testing structure (unit/integration/e2e location)
9. Logging & monitoring (structure, fields, where to send)
10. Workflow: Adding new feature (step-by-step checklist for new features)
11. Deployment (optional)
12. Quick reference (optional)

**Quality bar:** Directory tree lists only down to folder level (at most to module sub-folders) — no feature-specific files; dependencies form a DAG (no cycles); file naming rules are clear by type (`[domain].service.ts`, `[name]_page.dart`...); layer boundaries are enforced.

### Document conventions

- **Language:** One primary language per steering folder; follow existing files if this is an update.
- **Sections:** Follow the template structure; reorder only if the repo already diverges from templates.
- **Open questions:** End each file with open questions until resolved.
- **Agent instructions:** Each file opens with agent instructions in a `> ...` blockquote so AI knows how to use the file.

---

## Phase B — Maintenance (updates)

Use this phase when steering files exist and need updates due to refactors, new features, or team decisions.

### 1. Scope the change

- Is this a **minor update** (new glossary term, new forbidden pattern, new command)? Update the relevant section.
- Is this a **major change** (restructure project, new architecture)? Treat as Phase A — re-author the affected file with user confirmation.

### 2. Update the file

- Preserve structure and conventions from existing files.
- Add new items (glossary terms, rules, examples) at the end of their sections or as specified.
- If removing an item, confirm with the user first (steering drives AI behavior across all features).

### 3. Verify consistency

- Check that updated `product.md` terms are used in `structure.md` (module names, folder names).
- Check that `tech.md` standards are not contradicted by `structure.md` examples.
- If adding a new module to `structure.md`, update `product.md` entity map or scope accordingly.

---

## Quick checklist (agent)

**Authoring**

- [ ] Directory `context/steering/` created with three files: `product.md`, `tech.md`, `structure.md`.
- [ ] Each file starts with agent instructions in a blockquote.
- [ ] `[REQUIRED]` sections are filled; `[OPTIONAL]` sections are dropped if not applicable.
- [ ] User confirmed before each next file.

**Maintenance**

- [ ] Identified scope of change (minor vs. major).
- [ ] Updated only the relevant sections.
- [ ] Verified consistency across files (glossary usage, naming, rules).
- [ ] User confirmed after changes.
