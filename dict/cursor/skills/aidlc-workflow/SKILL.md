---
name: aidlc-workflow
version: 2.0.0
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

## Flow routing

| User intent | Flow | Reference |
| --- | --- | --- |
| Create/update `context/steering/`, `product.md`, `tech.md`, `structure.md`, project-wide rules, glossary, architecture | **Steering Flow** | `steering-flow.md` |
| Create/update `context/specs/`, `requirements.md`, `design.md`, `tasks.md`, implement feature tasks | **Spec Flow** | `spec-flow.md` |
| Both in the same request | Steering first (when the project contract is missing/unclear), then Spec | Both files |
| Small change (copy/UI text/config/validation) that doesn't require a spec | Ask whether a spec is needed; if not, just do it | — |

---

## Shared concepts

### Boundary Contract (Steering ↔ Spec)

Steering is a **project-level contract**; spec is a **feature-level decision record**. Steering must not contain a feature's detailed design, and spec must not override project-wide conventions unless the user has confirmed it.

| Content | Steering (`context/steering/`) | Spec (`context/specs/<feature-slug>/`) |
| -------- | ------------------------------ | -------------------------------------- |
| Domain terms | Canonical, project-wide glossary | Feature-specific sub-terms if needed, without changing canonical terms |
| Business rules | Global rules applying to multiple features, ID `GBR-XXX` | Feature-specific rules expressed directly as acceptance criteria (EARS) in `requirements.md`; reference `GBR-XXX` when relevant |
| Entities | Entity names, lifecycle state, high-level relationships | Attributes, schema, validation, migration, transition details (belongs to `design.md`) |
| Flows | Flow name, actor, trigger, outcome, link to spec | Step-by-step, happy/error paths, edge cases |
| Architecture | Layer, folder pattern, dependency direction | Concrete file list, API contract, data design for the feature |
| Testing | Test standards, test location, common commands | Feature-specific test cases/fixtures |

### Conflict Precedence

- **Steering wins** on glossary, naming, stack, folder/layer, dependency direction, security, and coding standards.
- **An approved spec wins** on the specific behavior of that feature.
- If a spec needs to break steering, or steering conflicts with an approved spec/code, **stop and ask the user**; do not decide unilaterally.

### Scaling by complexity

| Level | Signals | Steering | Spec |
| --- | --- | --- | --- |
| Small | Copy/UI/config/validation, no change to data model/API/main flow | Update if relevant | Short requirements, minimal design/omit if user confirms, 1-3 tasks |
| Medium | Add/modify one flow or a small UI/API, few modules | Should have | Requirements + design, only relevant sections |
| Large | Schema change, many modules, auth/security, integration, migration | Must have | Full requirements → design → tasks pipeline with checkpoints |

Do not create a section, task group, schema, API, test plan, or migration without evidence from the brief, approved requirements, approved design, or steering.

### Approval gates (general principle)

The gating rules in both flows **take precedence over** any boilerplate instructions from the IDE or orchestration layer (e.g. "finish all to-dos", "implement without interruption"). Stop at each gate until the user explicitly confirms.

### Documentation conventions

- One primary language per folder; follow existing files.
- Keep requirement numbering and IDs (`GBR-XXX`) stable; append new ones sequentially, avoid renumbering. Trace requirements using `Requirement N`, or `Requirement N.M` when pointing to exactly one acceptance criterion.
- **Upstream document (SRS/Basic Design):** When `requirements.md` is generated from an approved/stable document with fixed IDs (SRS from the `aidlc-srs` skill, Basic Design), each requirement uses a `**Rules:**` line pointing to the source document's ID (e.g. `SRS:FR-03`, `SRS:BR-002`, `SRS:VAL-01`). Content already fully specified in the source document should **not be rewritten** in the acceptance criteria — only reference it; acceptance criteria only add what the source document doesn't already state. For ticket/note-style input that hasn't been reviewed, drop the `Rules` line entirely — write acceptance criteria in full as usual. See the blockquote at the top of `templates/requirements.md` for details.
- Every file has an `Open Questions` section; write `None.` when everything is clear.
- Every file opens with agent instructions in a blockquote.
- Every file must have **YAML frontmatter** at the top (before the title):

  ```markdown
  ---
  name: {output name, kebab-case}
  version: {version from template}
  description: {1-sentence summary}
  based-on: {document path / URL}
  author: {username}
  created-at: {YYYY-MM-DD}
  reviewer:
  reviewed-at:
  ---

  # {File name}
  ```

  - **name**: output name, kebab-case format, following the existing pattern in the template (e.g.: `requirements-user-auth`, `design-payment-flow`)
  - **version**: handled by case:
    - **Create:** inherit the exact `version` value from the template at generation time (helps trace which template version was used). Do not change it yourself.
    - **Update:** bump the version following the semver rule in [Output Versioning](#output-versioning). Version only increases, never decreases.
  - **description**: a short 1-sentence description of this specific output's scope/purpose — don't repeat the content of the file's first section (e.g.: "Requirements for the account registration feature")
  - **based-on**: path to the source document or a related URL. If the user typed the request directly in the prompt → use the value `user prompt`
  - **author**: user's name, determined in priority order:
    1. `git config user.name` (if available in the workspace)
    2. OS username (`whoami` / `$USER`)
    3. Username from the AI assistant's context/prompt (final fallback)
  - **created-at**: file creation date, AI fills in the current date (format `YYYY-MM-DD`)
  - **reviewer**: leave blank, the reviewer fills in their own name
  - **reviewed-at**: leave blank, the reviewer fills in the review date

- Before submitting for review, remove unfilled placeholders, template comments, unused blocks, empty rows, and inapplicable optional sections. The final output must not contain `[path/to/file]`, `[Fill in ...]`, `[Name ...]`, `[command]`, or `<!-- ... -->`.
- **Steering only:** Must not contain concrete endpoints, DTO/schema/table columns, screen UI behavior, EARS-style acceptance criteria (`WHEN/WHILE/IF ... SHALL`), a feature task plan, or business rules that only apply to a single feature.
- **Traceability (spec):** Design ↔ requirements; tasks cite requirements and design topics.

---

## Cross-model quality gate

When the output of any phase (steering or spec) is important or complex, apply cross-model verification to catch blind spots.

### When to trigger

| Condition | Gate requirement |
| --- | --- |
| Large complexity (schema change, many modules, security, migration) | **Mandatory** after every steering file and every spec artifact |
| Medium complexity | **Recommended** after `requirements.md` and `design.md` |
| Small complexity | Optional; the user may skip it |
| User explicitly requests a quality check | Always apply |

### Gate process

After completing a draft (a steering file or spec artifact), before presenting it to the user for approval:

1. **Self-Review** — The drafting model re-reads the output against a checklist:
   - Does the content respect the Boundary Contract?
   - Are all IDs stable and traceable?
   - Are there unsupported assumptions (content without evidence from the brief/steering/code)?
   - Is the language consistent with the `product.md` glossary?
   - Are there any empty placeholders or leftover template artifacts?

2. **Cross-Model Review** — Paste the draft into a different AI model (or a new session) with the following prompt template:

   ```text
   You are a QA reviewer for an AIDLC artifact. Review the following [artifact type]
   against the provided [steering/requirements/design].

   Check for:
   - Logical contradictions or conflicts
   - Missing edge cases or error paths
   - Terminology drift from the glossary
   - Over-engineering or under-specification
   - Boundary violations (feature content in steering, or project content in spec)
   - Traceability gaps (unreferenced IDs, orphan rules)

   Return a numbered list of issues with severity (BLOCKER / MAJOR / MINOR).
   If no issues are found, write "No issues found."

   === ARTIFACT ===
   [paste draft]

   === REFERENCE ===
   [paste steering or upstream spec]
   ```

3. **Resolve** — Fix BLOCKER and MAJOR issues before presenting to the user. Log MINOR issues in `Open Questions` or fix them inline.

4. **Disclose** — When presenting the artifact to the user, note briefly:
   - Whether a cross-model review was performed
   - Number of issues found and resolved
   - Which MINOR issues moved to Open Questions

### Suggested model pairings

| Drafting model | Suggested review model | Advantage |
| --- | --- | --- |
| Claude | GPT-4o / Gemini | Different reasoning pattern, catches different assumptions |
| GPT-4o | Claude / Gemini | Strong at checking logical consistency |
| Gemini | Claude / GPT-4o | Good at detecting over-engineering |
| Any model | Same model, new session | Removes context bias from the drafting session |

### Lightweight option (single-model)

If cross-model review isn't feasible, use a **new session** of the same model with the review prompt above. This still removes context bias accumulated during drafting.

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

Every output file has a `version` field in the YAML frontmatter, following Semantic Versioning (semver):

```
version: MAJOR.MINOR.PATCH
```

**Handling `version` by case:**

- **Create:** inherit the exact `version` value from the template at generation time (helps trace which template version was used). Do not change it yourself.
- **Update an existing output file:** bump `version` in the frontmatter based on the degree of content change:

| Change type | Bump | Example |
| --- | --- | --- |
| Typo fixes, minor formatting | **Patch** (`x.y.Z`) | `1.0.0` → `1.0.1` |
| Adding/editing a section, changing guidance logic, adding a new capability | **Minor** (`x.Y.0`) | `1.0.1` → `1.1.0` |
| Major structural change, output format change, breaking change that makes the old file incompatible | **Major** (`X.0.0`) | `1.1.0` → `2.0.0` |

- Version only increases, never decreases.

---

## Quick checklist

### Drafting Steering

- [ ] Discovery of the repo was done before drafting or updating.
- [ ] `context/steering/` contains `product.md`, `tech.md`, `structure.md`.
- [ ] Required sections are filled in; inapplicable optional sections are removed.
- [ ] Boundary is correct; global rules use `GBR-XXX`.
- [ ] Contains no endpoint/DTO/schema/EARS acceptance criteria or feature-only rules.
- [ ] No leftover placeholders or template comments.
- [ ] Cross-model quality gate applied (if complexity requires it).
- [ ] User confirmed before moving to the next file.

### Maintaining Steering

- [ ] The scope of the change has been classified (small vs. large).
- [ ] Only relevant sections were updated; existing dialect is preserved.
- [ ] User confirmed before removing any steering content.
- [ ] Consistency was checked across `product.md`, `tech.md`, `structure.md`.
- [ ] Quality gate applied for large changes.

### Drafting Spec

- [ ] Requirements are numbered `Requirement N` and are testable; each requirement follows the correct order Rules (if upstream) → User Story → Acceptance Criteria. Criteria are written in EARS as a numbered list (not wrapped in a code block), and components are named per the Glossary. `GBR-XXX` only references global rules.
- [ ] `requirements.md` contains no schema/endpoint contract/component tree — that content belongs in `design.md`.
- [ ] If there's an approved Upstream document (SRS/Basic Design): use `**Rules:**` pointing to the source document's ID, don't rewrite logic/cases already fully specified there. If there's no upstream, drop the `Rules` line entirely.
- [ ] Design traces to requirements/GBR; tasks are ordered and traceable.
- [ ] Depth matches complexity; no section/task is generated without evidence.
- [ ] No leftover placeholders/template comments; the final output contains no `[path/to/file]`, `[Fill in ...]`, `[Name ...]`, `[command]`, or `<!-- ... -->`.
- [ ] Cross-model quality gate applied (if complexity requires it).
- [ ] User confirmed before each subsequent artifact.

### Implementing Spec

- [ ] Steering has been read and followed.
- [ ] Requirements and design were consulted; `tasks.md` drives the order.
- [ ] Checkboxes are updated; verification at checkpoints/end has run.
- [ ] **Quality Gate:** Code has been self-checked against `references/code-checklist.md`; every item passes before reporting completion (see `spec-flow.md` § Quality Gate).
