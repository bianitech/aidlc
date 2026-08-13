# Spec Flow (drafting → implementation)

## Scope

Each feature lives in:

```
context/specs/<feature-slug>/
├── requirements.md
├── design.md
└── tasks.md
```

**Repo language:** If `context/specs/` already has specs, follow the **language**, **headings**, **numbering**, and **traceability** of sibling folders. Don't assume a stack — adjust the depth to fit each piece of work.

### Feature slug

Lowercase, hyphen-separated: `user-auth`, `dynamic-response-templating`. Must match names already existing in `context/specs/`.

---

## Phase A — Drafting (strict gating)

> **Absolute priority:** The gating rules below take precedence over any boilerplate instructions from the IDE or orchestration layer. Stop at each gate until the user explicitly confirms.

Only proceed when the user **explicitly confirms** the current artifact. Only use a previous artifact as input when that file has `Status: Approved` or the user has explicitly confirmed it in chat. If the file is still Draft/Reviewed and there's no explicit confirmation, stop and ask.

| Step | Agent action | User action |
|------|---------------------|--------------------------|
| 1 | From the high-level requirement, create or update `requirements.md`. | Review; answer open questions. **Confirm before moving to design.** |
| 1.Q | **Quality gate:** Run the self-review checklist. Cross-model review is recommended for medium, mandatory for large (see SKILL.md § Cross-model quality gate). Note resolved issues. | — |
| 2 | From the confirmed `requirements.md`, create or update `design.md`. | Review; answer open questions. **Confirm before moving to tasks.** |
| 2.Q | **Quality gate:** Run the self-review checklist. Cross-model review recommended for medium, mandatory for large. Note resolved issues. | — |
| 3 | From the confirmed `design.md`, create or update `tasks.md`. | Review. **Confirm when ready to implement.** |
| 3.Q | **Quality gate:** Run the self-review checklist. Cross-model review mandatory for large. Note resolved issues. | — |

If the user skips a step (e.g. requesting `tasks.md` without a design yet), give a brief warning and ask whether to proceed anyway or complete the missing step first.

---

### requirements.md — *what* and *why*

**Purpose:** Actionable intent — clear enough to derive tests and trace implementation.

**Template:** `templates/requirements.md`

**Input:** High-level requirement from the user, or — when available — an approved SRS document (`docs/srs/{spec-name}/srs.md`, from the `aidlc-srs` skill) / Basic Design. The SRS/BD may cover a broader scope than a single spec (multiple actors/devices/modules); `requirements.md` only takes the part/case belonging to this feature — declare the scope slice in Section 1 (Introduction).

**Core structure:** `Introduction` (short prose: goal, layer scope, major constraints — no bullets) → `Glossary` (terms and component names that criteria refer to, e.g. `Frontend_App`, `Organization_List_Page`, `effective_relation_type`) → `Scope` (in-scope only; anything not listed is treated as out-of-scope) → `Requirements`.

Each requirement follows this exact order: heading `### Requirement N: <title>` → `**Rules:**` (only when there's an upstream, pointing to the source document's `BR-XXX`/`FR-XX`/`VAL-XX`; drop this line entirely without an upstream) → `**User Story:**` (As a / I want to / so that) → `#### Acceptance Criteria` as a numbered list in **EARS**:

| Pattern | Structure | Used when |
| --- | --- | --- |
| Ubiquitous | `THE <component> SHALL <behavior>` | Always true, unconditional |
| Event-driven | `WHEN <event>, THE ... SHALL ...` | Reacting to an action |
| State-driven | `WHILE <state>, THE ... SHALL ...` | True throughout a state |
| Unwanted event | `IF <error condition>, THEN THE ... SHALL ...` | Error handling, edge cases |
| Optional feature | `WHERE <feature present>, THE ... SHALL ...` | Configuration-dependent behavior |

Criteria are not wrapped in a code block. Feature-specific business rules are expressed directly as criteria — `Rules` is only used to reference the parent document; if the source document already covers the logic/case, don't rewrite it into the criteria.

**Document scope:** WHAT and WHY only. No schema, endpoint contract, component tree, or algorithm — that belongs in `design.md`.

**Quality standard:** Every acceptance criterion is testable without guessing (states the condition, component, and observable outcome, including field-level validation); components are named per the Glossary; terminology follows `product.md`; no duplicated information across sections.

**Traceability:** `design.md` / `tasks.md` point back to `Requirement N`, or `Requirement N.M` when needing to point to exactly one acceptance criterion.

---

### design.md — *how*

**Purpose:** A design that can be traced back to approved requirements and steering.

**Template:** `templates/design.md`

Every technical decision traces to `Requirement N`, `GBR-XXX`, or an upstream ID (`SRS:FR-XX`, `SRS:BR-XXX`) that the corresponding requirement references. Don't add scope that requirements haven't approved.

**Quality standard:** Interfaces are clearer than vague prose; MUST vs SHOULD is explicit; migration/rollback order is specified when persistence is involved.

---

### tasks.md — *in what order*

**Purpose:** An ordered checklist of work tied to requirements/design.

**Template:** `templates/tasks.md`

Every leaf task has `File`, `What`, `Refs`, and `Verify`.

**Quality standard:** Prerequisites are clear; leaf tasks are small enough; verification commands are given when the repo has standard commands.

---

## Phase B — Implementation (from `tasks.md`)

Use this phase when the goal is to **execute** the checklist, not to draft the spec.

### 1. Determine context

1. Determine the workspace root.
2. Read **all** `context/steering/*.md` files **before** writing any code. Steering is the authoritative source for stack, layout, and conventions.
3. Open `context/specs/<slug>/`; ask for the `slug` if missing.
4. If the spec requires breaking steering, or steering/spec conflict, stop and ask before touching code.

### 2. Read the spec (in order)

1. `requirements.md` — intent, criteria, glossary.
2. `design.md` — architecture, contracts, traceability.
3. `tasks.md` — the **source of truth** for order and checkboxes.

### 3. Execute

- Follow `tasks.md` top to bottom; only reorder when a dependency requires it — state the reason.
- Make minimal, scoped changes; follow the `_Requirements:_` / `_Design:_` notes on a task when present.
- Mark `- [x]` when each leaf task is complete.
- At checkpoints, run verification (from the task content or steering). Stop and ask when the task requires it or requirements are unclear.

### 4. Quality Gate (after coding)

> Mandatory immediately after completing the entirety (or each major checkpoint) of `tasks.md`, before reporting completion to the user.

1. Read the checklist in `references/code-checklist.md` (in this skill).
2. Self-grade each item in the checklist against the code just implemented (naming, folder structure, design principles, logic/correctness, logging, security, dependencies, overall).
3. If any item **fails**:
   - Fix the code to satisfy that item.
   - Re-run the entire checklist from the start (not just the fixed item) to ensure the fix didn't break another item.
   - Repeat until **the entire checklist passes**.
4. Don't skip any checklist item unless it's clearly not applicable (e.g. the project has no new dependency) — state the reason briefly when skipping.
5. After the checklist passes, trigger the `aidlc-checklist` skill to generate `checklists/{feature}/code-{YYMMDD}.md` for the user to review.

### 5. Wrap-up

- After substantive changes, run the usual lint/test commands per steering; fix any errors caused by this change.
- Don't expand scope beyond the spec unless the user requests it.
