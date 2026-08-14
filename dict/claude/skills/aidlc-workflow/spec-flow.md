# Spec Flow (drafting → implementation)

## Scope

Each feature resides in:

```
context/specs/<feature-slug>/
├── requirements.md
├── design.md
└── tasks.md
```

**Repo language:** If `context/specs/` already has specs, follow the **language**, **headings**, **numbering**, and **traceability** from sibling directories. Do not assume a stack — adjust depth per task.

### Feature slug

Lowercase hyphenated: `user-auth`, `dynamic-response-templating`. Matches the name in existing `context/specs/`.

---

## Phase A — Drafting (strict gating)

> **Absolute priority:** The gating rules below take precedence over any boilerplate directives from the IDE or orchestration layer. Stop at each gate until the user explicitly confirms.

Only proceed when the user **explicitly confirms** the current artifact. Only use a prior artifact as input when that file has `Status: Approved` or the user explicitly confirms in chat. If the file is still Draft/Reviewed without explicit confirmation, stop and ask.

| Step | Agent Action | User Action |
|------|-------------|-------------|
| 1 | From high-level requirements, create or update `requirements.md`. | Review; answer open questions. **Confirm before proceeding to design.** |
| 1.Q | **Quality gate:** Run self-review checklist. Cross-model review recommended for medium, mandatory for large (see SKILL.md § Cross-model quality gate). Note resolved issues. | — |
| 2 | From confirmed `requirements.md`, create or update `design.md`. | Review; answer open questions. **Confirm before proceeding to tasks.** |
| 2.Q | **Quality gate:** Run self-review checklist. Cross-model review recommended for medium, mandatory for large. Note resolved issues. | — |
| 3 | From confirmed `design.md`, create or update `tasks.md`. | Review. **Confirm when ready to implement.** |
| 3.Q | **Quality gate:** Run self-review checklist. Cross-model review mandatory for large. Note resolved issues. | — |

If the user skips a step (e.g., requests `tasks.md` without a design), warn briefly and ask whether to continue or complete the missing step.

---

### requirements.md — *what* and *why*

**Purpose:** Actionable intent — clear enough to derive tests and trace implementation.

**Template:** `templates/requirements.md`

**Input:** High-level requirements from the user, or — when available — an SRS document (`docs/srs/{spec-name}/srs.md`, skill `aidlc-srs`) / approved Basic Design. An SRS/BD may cover broader scope than one spec (multiple actors/devices/modules); `requirements.md` only takes the portion/cases belonging to this feature — declare the scope slice in Section 1 (Introduction).

**Core structure:** `Introduction` (short prose: objective, layer scope, major constraints — no bullets) → `Glossary` (terms and component names that criteria reference, e.g., `Frontend_App`, `Organization_List_Page`, `effective_relation_type`) → `Scope` (in-scope only; anything not listed is out-of-scope) → `Requirements`.

Each requirement follows this exact order: heading `### Requirement N: <title>` → `**Rules:**` (only when upstream exists, pointing to `BR-XXX`/`FR-XX`/`VAL-XX` of the source document; omit this line entirely when no upstream) → `**User Story:**` (As a / I want to / so that) → `#### Acceptance Criteria` as a numbered list following **EARS**:

See the EARS pattern table and edge case suggestions at `references/ears-patterns.md`.

Criteria are not wrapped in code blocks. Feature-specific business rules are expressed directly as criteria — `Rules` is only used to reference parent documents; content already fully specified in the source document is not rewritten into criteria.

**Document scope:** WHAT and WHY only. Does not contain schemas, endpoint contracts, component trees, algorithms — those belong in `design.md`.

**Quality standards:** Every acceptance criterion is testable without guessing (states condition, component, observable outcome, including field-level validation); components are named per Glossary; terminology follows `product.md`; no duplicate information across sections.

**Traceability:** `design.md` / `tasks.md` point to `Requirement N`, or `Requirement N.M` when targeting a specific acceptance criterion.

**Minimum context before drafting:** When the user's high-level request lacks minimum context — main persona/actor, stack or related component, major constraints (business rules, performance, security...) — the agent asks the user once to supplement the missing points before drafting `requirements.md`, rather than guessing and having the user discover errors at Step 1 (see `## Phase A`). If the user has no additional information, the agent states the assumptions used directly in the `Introduction` of the draft.

---

### design.md — *how*

**Purpose:** A blueprint traceable to approved requirements and steering.

**Template:** `templates/design.md`

All technical decisions trace to `Requirement N`, `GBR-XXX`, or upstream IDs (`SRS:FR-XX`, `SRS:BR-XXX`) that the corresponding requirement references. Do not add scope that requirements have not approved.

**Quality standards:** Interfaces are clearer than vague prose; MUST vs SHOULD is explicit; migration/rollback order when persistence is involved.

---

### tasks.md — *in what order*

**Purpose:** Ordered work checklist tied to requirements/design.

**Template:** `templates/tasks.md`

Each leaf task has `File`, `What`, `Refs`, and `Verify`.

**Quality standards:** Prerequisites are clear; leaf tasks are small enough; verification commands when the repo has standard commands.

See the task sequencing strategy at `references/task-sequencing.md` when drafting `tasks.md`.

---

## Phase B — Implementation (from `tasks.md`)

Use this phase when the goal is to **execute** the checklist, not draft a spec.

### 1. Establish Context

1. Identify the workspace root.
2. Read **all** `context/steering/*.md` **before** writing code. Steering is the authoritative source for stack, layout, and conventions.
3. Open `context/specs/<slug>/`; ask for `slug` if missing.
4. If the spec requires breaking steering, or steering/spec conflict, stop and ask before modifying code.

### 2. Read Spec (in order)

1. `requirements.md` — intent, criteria, glossary.
2. `design.md` — architecture, contracts, traceability.
3. `tasks.md` — **source of truth** for order and checkboxes.

### 3. Execute

- Follow `tasks.md` top-to-bottom; only reorder when dependency requires it — state the reason.
- Minimal, scoped changes; follow `_Requirements:_` / `_Design:_` on task when present.
- Mark `- [x]` when each leaf task is complete.
- At checkpoints, run verification (from task content or steering). Stop and ask when a task requires it or requirements are unclear.
- When a task is blocked or spec diverges from reality during implementation, see `references/troubleshooting.md`.

### 4. Quality Gate (after coding)

> Mandatory immediately after completing all (or each major checkpoint) of `tasks.md`, before reporting completion to the user.

1. Read the checklist at `references/code-checklist.md` (in this skill).
2. Self-score each item in the checklist against the code just implemented (naming, directory structure, design principles, logic/correctness, logging, security, dependency).
3. If any item **does not pass**:
   - Fix the code to pass that item.
   - Rerun the entire checklist from the beginning (not just the item just fixed) to ensure the fix doesn't break other items.
   - Repeat until **all checklist items pass**.
4. Do not skip any item in the checklist unless it clearly does not apply (e.g., the project has no new dependency) — state the reason briefly when skipping.
5. After the checklist passes, activate skill `aidlc-checklist` to generate `checklists/{feature}/code-{YYMMDD}.md` for user review.

### 5. Wrap Up

- After substantive edits, run standard lint/test per steering; fix errors from this change.
- Do not expand scope beyond the spec unless the user requests it.
