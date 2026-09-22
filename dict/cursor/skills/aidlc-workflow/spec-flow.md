# Spec Flow (drafting → implementation)

> **Paths:** `{specs_dir}` and `{steering_dir}` are read from `aidlc.config.yml` (see SKILL.md § Path Configuration).

## Scope

Each feature resides in:

```
{specs_dir}/<feature-slug>/
├── requirements.md
├── design.md
└── tasks.md
```

**Repo language:** If `{specs_dir}/` already has specs, follow the **language**, **headings**, **numbering**, and **traceability** from sibling directories. Do not assume a stack — adjust depth per task.

### Feature slug

Lowercase hyphenated: `user-auth`, `dynamic-response-templating`. Matches the name in existing `{specs_dir}/`.

---

## Phase A — Drafting (strict gating)

> **Absolute priority:** The gating rules below take precedence over any boilerplate directives from the IDE or orchestration layer. Stop at each gate until the user explicitly confirms.

Only proceed when the user **explicitly confirms** the current artifact. Only use a prior artifact as input when that file has `Status: Approved` or the user explicitly confirms in chat. If the file is still Draft/Reviewed without explicit confirmation, stop and ask.

| Step | Agent Action | User Action |
|------|-------------|-------------|
| 1 | From high-level requirements, create or update `requirements.md`. | Review; answer open questions. **Confirm before proceeding to design.** |
| 1.Q | **Quality gate:** Run self-review checklist (see `references/spec-quality-checklist.md`). Cross-model review recommended for medium, mandatory for large (see SKILL.md § Cross-model quality gate). Note resolved issues. | — |
| 2 | From confirmed `requirements.md`, create or update `design.md`. | Review; answer open questions. **Confirm before proceeding to tasks.** |
| 2.Q | **Quality gate:** Run self-review checklist (see `references/spec-quality-checklist.md`). Cross-model review recommended for medium, mandatory for large. Note resolved issues. | — |
| 3 | From confirmed `design.md`, create or update `tasks.md`. | Review. **Confirm when ready to implement.** |
| 3.Q | **Quality gate:** Run self-review checklist (see `references/spec-quality-checklist.md`). Cross-model review mandatory for large. Note resolved issues. | — |

If the user skips a step (e.g., requests `tasks.md` without a design), warn briefly and ask whether to continue or complete the missing step.

---

### requirements.md — *what* and *why*

**Purpose:** Actionable intent — clear enough to derive tests and trace implementation.

**Template:** `templates/requirements.md` — sole source of truth for section structure, field order, and per-section instructions.

**Input:** High-level requirements from the user, or — when available — an SRS document (`docs/srs/<feature-slug>/srs.md`, skill `aidlc-srs`) / approved Basic Design. An SRS/BD may cover broader scope than one spec; `requirements.md` only takes the portion/cases belonging to this feature — declare the scope slice in Section 1 (Introduction).

**Document scope:** WHAT and WHY only. Does not contain schemas, endpoint contracts, component trees, algorithms — those belong in `design.md`.

**Quality standards:** Every acceptance criterion is testable without guessing (states condition, component, observable outcome); including field-level validation unless already fully specified in an upstream document. Components are named per Glossary; terminology follows `product.md`; no duplicate information across sections. See the EARS pattern table at `references/ears-patterns.md`.

**Traceability:** `design.md` / `tasks.md` point to `Requirement N`, or `Requirement N.M` when targeting a specific acceptance criterion.

**Minimum context before drafting:** When the user's high-level request lacks minimum context — main persona/actor, stack or related component, major constraints (business rules, performance, security...) — the agent asks the user once to supplement the missing points before drafting, rather than guessing and having the user discover errors at Step 1. If the user has no additional information, the agent states the assumptions used directly in the `Introduction` of the draft.

---

### design.md — *how*

**Purpose:** A blueprint traceable to approved requirements and steering.

**Template:** `templates/design.md` — sole source of truth for section structure and per-section instructions.

**Input:** Approved `requirements.md` + steering files. For the detailed steering reading order, see the blockquote at the top of `templates/design.md`.

**Quality standards:** Apply `references/design-criteria.md` while drafting — every technical decision traces to a requirement, interface contracts are explicit, and the error/security/logging strategy is defined clearly before moving to code.

---

### tasks.md — *in what order*

**Purpose:** Ordered work checklist tied to requirements/design.

**Template:** `templates/tasks.md` — sole source of truth for section structure and per-section instructions. See `references/task-sequencing.md` to choose the appropriate Task group ordering for the project type.

**Input:** Approved `requirements.md` + approved `design.md`.

**Quality standards:** Prerequisites are clear; leaf tasks are small enough; verification commands when the repo has standard commands. Each task traces back to the corresponding requirement or design section.

---

## Phase B — Implementation (from `tasks.md`)

Use this phase when the goal is to **execute** the checklist, not draft a spec.

### 1. Establish Context

1. Identify the workspace root.
2. Read **all** `{steering_dir}/*.md` **before** writing code. Steering is the authoritative source for stack, layout, and conventions.
3. Open `{specs_dir}/<slug>/`; ask for `slug` if missing.
4. If the spec requires breaking steering, or steering/spec conflict, stop and ask before modifying code.

### 2. Read Spec (in order)

1. `requirements.md` — intent, criteria, glossary.
2. `design.md` — architecture, contracts, traceability.
3. `tasks.md` — **source of truth** for order and checkboxes.

### 3. Execute

> **Before writing code:** read `references/code-criteria.md` and code to those criteria from the start (conventions, correct spec scope, no hardcoding, logging/security per design) — do not code freely then fix at step 4.

- Follow `tasks.md` top-to-bottom; only reorder when dependency requires it — state the reason.
- Minimal, scoped changes; follow `_Requirements:_` / `_Design:_` on task when present.
- Mark `- [x]` when each leaf task is complete.
- At checkpoints, run verification (from task content or steering). Stop and ask when a task requires it or requirements are unclear.
- When a task is blocked or spec diverges from reality during implementation, see `references/troubleshooting.md`.

### 4. Quality Gate (final check)

> Code already follows `code-criteria.md` from step 3; this is a final pass to catch issues that slipped through mid-way, run before reporting completion to the user.

1. Quickly review the code just implemented against `references/code-criteria.md`. If a criterion does not apply, note it briefly and skip.
2. Any criterion that does not pass: fix the code, then re-verify that criterion only — no need to rerun the whole list.

### 5. Wrap Up

- After substantive edits, run standard lint/test per steering; fix errors from this change.
- Do not expand scope beyond the spec unless the user requests it.

---

## After completing the workflow — Suggest a review

When all of Phase A and Phase B are done (steering in place, spec approved, code implemented):

**If the `aidlc-review` skill is available in the project** → suggest the user run a review using this skill. Important: it's best to **open a fresh session** to avoid bias — reviewing in the same session where the code was written makes it harder to catch issues objectively.
