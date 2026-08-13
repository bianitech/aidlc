---
name: aidlc-workflow
version: 1.3.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Unified aidlc workflow: project-level steering (context/steering/) and
  feature-level spec (context/specs/). Automatically routes to the correct flow
  based on user intent. Steering creates product.md, tech.md, structure.md to
  guide AI across the project. Spec creates requirements.md, design.md, tasks.md
  for feature implementation. Use when the user wants to create/update steering
  or specs, initialize a project, manage AI guidance, or implement features.
---

# aidlc workflow (steering + spec)

## Overview

This skill manages two complementary flows in a single pipeline:

```text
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

| User intent | Flow | Reference |
| --- | --- | --- |
| Create/update `context/steering/`, `product.md`, `tech.md`, `structure.md`, project-wide rules, glossary, architecture | **Steering Flow** | `steering-flow.md` |
| Create/update `context/specs/`, `requirements.md`, `design.md`, `tasks.md`, implement feature tasks | **Spec Flow** | `spec-flow.md` |
| Both in the same request | Steering first (when project contract is missing/unclear), then Spec | Both files |
| Small change (copy/UI text/config/validation) not requiring a spec | Ask whether a spec is needed; if not, proceed directly | — |

---

## Shared Concepts

### Boundary Contract (Steering ↔ Spec)

Steering is the **project-level contract**; spec is the **feature-level decision record**. Do not let steering contain detailed feature design, and do not let spec override project-wide conventions without user confirmation.

| Content | Steering (`context/steering/`) | Spec (`context/specs/<feature-slug>/`) |
| ------- | ------------------------------ | -------------------------------------- |
| Domain terms | Canonical project-wide glossary | Feature-local terms if needed, without changing canonical terms |
| Business rules | Global rules across features, ID `GBR-XXX` | Feature-specific rules, ID `BR-XXX`; reference `GBR-XXX` when relevant |
| Entities | Entity names, lifecycle states, high-level relationships | Attributes, schema, validation, migration, transition details |
| Flows | Flow name, actor, trigger, outcome, spec link | Step-by-step, happy/error paths, edge cases |
| Architecture | Layers, folder patterns, dependency direction | Concrete file list, API contract, feature data design |
| Testing | Test standards, test locations, shared commands | Feature-specific test cases and fixtures |

### Conflict Precedence

- **Steering wins** for glossary, naming, stack, folder/layer, dependency direction, security, and coding standards.
- **Approved spec wins** for behavior specific to that feature.
- If a spec needs to break steering, or steering conflicts with approved spec/code, **stop and ask the user**; do not decide silently.

### Scale by Complexity

| Level | Indicators | Steering | Spec |
| --- | --- | --- | --- |
| Small | Copy/UI/config/validation, no data model/API/core-flow change | Update if relevant | Short requirements, minimal/skip design if user confirms, 1-3 tasks |
| Medium | Add/modify one flow or one small UI/API, limited modules | Recommended | Requirements + design, only relevant sections |
| Large | Schema change, multiple modules, auth/security, integration, migration | Required | Full requirements → design → tasks pipeline with checkpoints |

Do not create sections, task groups, schemas, APIs, test plans, or migrations without evidence from the brief, approved requirements, approved design, or steering.

### Review Gates (general principle)

The gating rules in both flows **take priority over** any boilerplate instructions from the IDE or orchestration layer (e.g., "finish all todos", "continue without interruption"). Stop at each gate until the user explicitly confirms.

### Documentation Conventions

- One primary language per folder; follow existing files.
- Keep IDs stable (`US-XXX`, `BR-XXX`, `GBR-XXX`); avoid renumbering.
- **Upstream document (SRS/Basic Design):** When `requirements.md` is created from an approved/stable/fixed-ID document (SRS from skill `aidlc-srs`, Basic Design), use the reference mechanism `{SRC}:{ID} (ref)` (e.g., `SRS:BR-002`, `SRS:FR-03`) instead of rewriting content. Narrative sections (Rules, Validation, NFR) always include a 1-line summary after `(ref)`; matrix/tables allow ID-only. Do not use references for input in ticket/note form that has not been reviewed — write in full as usual. See the blockquote at the top of `templates/requirements.md` for details.
- Every file has `Open Questions`; write `None.` when resolved.
- Every file starts with agent instructions in a blockquote.
- Every file must have **YAML frontmatter** at the start of the file (before the title):

  ```markdown
  ---
  name: {output name, kebab-case}
  version: {version from template}
  description: {1-sentence summary}
  based-on: {Đường dẫn tài liệu / URL}
  author: {username}
  created-at: {YYYY-MM-DD}
  reviewer:
  reviewed-at:
  ---

  # {File name}
  ```

  - **name**: output name, kebab-case format, following the pattern in the template (e.g., `requirements-user-auth`, `design-payment-flow`)
  - **version**: handle by case:
    - **Create (new):** inherit the `version` value from the template at generation time (helps trace which template version was used). Do not change it.
    - **Update (existing):** bump version per semver rules in the [Output Versioning](#output-versioning) section. Version only increments, never decrements.
  - **description**: 1-sentence summary of the scope/purpose of this specific output — do not repeat the content of the first section in the file (e.g., "Requirements for user registration feature")
  - **based-on**: path to the source document or related URL. If the user writes requirements directly in the prompt → use value `user prompt`
  - **author**: user name, determined by priority:
    1. `git config user.name` (if available in workspace)
    2. OS username (`whoami` / `$USER`)
    3. User name from AI assistant context/prompt (last fallback)
  - **created-at**: file creation date, AI auto-fills with current date (format `YYYY-MM-DD`)
  - **reviewer**: left blank, reviewer fills in their name
  - **reviewed-at**: left blank, reviewer fills in review date

- Before review, remove unfilled placeholders, template comments, unused project-type blocks, empty rows, and non-applicable optional sections. Final output must not contain `[path/to/file]`, `[Fill ...]`, `[Name ...]`, `[command]`, or `<!-- ... -->`.
- **Steering only:** Must not contain feature-specific endpoints, DTOs/schemas/table columns, UI behavior of screens, `GIVEN/WHEN/THEN` acceptance criteria, feature task plans, or business rules that apply to only one feature.
- **Traceability (spec):** Design ↔ requirements; tasks cite requirements and design topics.

---

## Cross-Model Quality Gate

When output from any phase (steering or spec) is important or complex, apply cross-model verification to detect blind spots.

### When to Trigger

| Condition | Gate required |
| --- | --- |
| Large complexity (schema changes, multiple modules, security, migration) | **Mandatory** after each steering file and each spec artifact |
| Medium complexity | **Recommended** after `requirements.md` and `design.md` |
| Small complexity | Optional; user may skip |
| User explicitly requests a quality check | Always apply |

### Gate Process

After completing a draft (steering file or spec artifact), before presenting to the user for approval:

1. **Self-Review** — The drafting model re-reads its output against a checklist:
   - Does the content respect the Boundary Contract?
   - Are all IDs stable and traceable?
   - Are there unsupported assumptions (content with no evidence from brief/steering/code)?
   - Is language consistent with the `product.md` glossary?
   - Are there empty placeholders or leftover template artifacts?

2. **Cross-Model Review** — Paste the draft into a different AI model (or new session) with this prompt template:

   ```text
   You are a QA reviewer for an AIDLC artifact. Please review the following [artifact type]
   against the provided [steering/requirements/design].

   Check for:
   - Logical contradictions
   - Missing edge cases or error paths
   - Terminology drift from the glossary
   - Over-engineering or under-specification
   - Boundary violations (feature content in steering, or project content in spec)
   - Traceability gaps (unreferenced IDs, orphaned rules)

   Return a numbered list of issues with severity (BLOCKER / MAJOR / MINOR).
   If no issues found, write "No issues detected."

   === ARTIFACT ===
   [paste draft]

   === REFERENCE ===
   [paste steering or upstream spec]
   ```

3. **Resolve** — Fix BLOCKER and MAJOR before presenting to user. MINOR goes to `Open Questions` or is fixed inline.

4. **Disclose** — When presenting the artifact to the user, briefly note:
   - Whether cross-model review was performed
   - Number of issues found and resolved
   - Any MINOR issues moved to Open Questions

### Model Pairing Suggestions

| Drafting model | Suggested reviewer | Strength |
| --- | --- | --- |
| Claude | GPT-4o / Gemini | Different reasoning patterns, catches different assumptions |
| GPT-4o | Claude / Gemini | Strong at logical consistency checking |
| Gemini | Claude / GPT-4o | Good at detecting over-engineering |
| Any model | Same model, new session | Eliminates context bias from drafting session |

### Lightweight Option (single-model)

If cross-model review is not feasible, use a **new session** of the same model with the review prompt above. This still eliminates accumulated context bias from the drafting process.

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

### Output Versioning

Each output file has a `version` field in its YAML frontmatter, following Semantic Versioning (semver):

```
version: MAJOR.MINOR.PATCH
```

**Handling `version` by case:**

- **Create (new):** inherit the `version` value from the template at generation time (helps trace which template version was used). Do not change it.
- **Update (existing output file):** bump `version` in frontmatter according to the degree of content change:

| Change type | Bump | Example |
| --- | --- | --- |
| Typo fix, minor formatting | **Patch** (`x.y.Z`) | `1.0.0` → `1.0.1` |
| Add/modify sections, change guidance logic, add new features | **Minor** (`x.Y.0`) | `1.0.1` → `1.1.0` |
| Major structural changes, output format changes, breaking changes making old files incompatible | **Major** (`X.0.0`) | `1.1.0` → `2.0.0` |

- Version only increments, never decrements.

---

## Quick Checklist

### Steering Authoring

- [ ] Discovery was completed before drafting or updating.
- [ ] `context/steering/` contains `product.md`, `tech.md`, `structure.md`.
- [ ] Required sections are filled; non-applicable optional sections are removed.
- [ ] Boundary is correct; global rules use `GBR-XXX`.
- [ ] Does not contain endpoints/DTOs/schemas/GIVEN-WHEN-THEN or feature-only rules.
- [ ] No placeholders or template comments remain.
- [ ] Cross-model quality gate was applied (if complexity requires it).
- [ ] User confirmed before moving to the next file.

### Steering Maintenance

- [ ] Scope of change was classified (small vs. large).
- [ ] Only relevant sections were updated; existing dialect was preserved.
- [ ] User confirmed before deleting steering content.
- [ ] Consistency was checked across `product.md`, `tech.md`, `structure.md`.
- [ ] Quality gate was applied for large changes.

### Spec Authoring

- [ ] Requirements are numbered and testable; `GBR-XXX` only references global rules, `BR-XXX` only for feature-specific rules. Each User Story is self-contained (behavior + rules + AC).
- [ ] If an Upstream document (SRS/Basic Design) is approved: use reference `{SRC}:{ID}` with a 1-line summary in narrative; do not rewrite content already reviewed in the source document.
- [ ] Design traces to requirements/GBR; tasks are ordered and traceable.
- [ ] Depth matches complexity; no unsupported sections/tasks were generated.
- [ ] No placeholders/template comments remain; final output does not contain `[path/to/file]`, `[Fill ...]`, `[Name ...]`, `[command]`, or `<!-- ... -->`.
- [ ] Cross-model quality gate was applied (if complexity requires it).
- [ ] User confirmed before each next artifact.

### Spec Implementation

- [ ] Steering was read and followed.
- [ ] Requirements and design were consulted; `tasks.md` controls order.
- [ ] Checkboxes were updated; verification at checkpoints/end was run.
- [ ] **Quality Gate:** Code self-checked against `references/code-checklist.md`; every item passes before reporting completion (see `spec-flow.md` § Quality Gate).
