# Spec Flow (authoring → implementation)

## Scope

Each feature lives under:

```text
context/specs/<feature-slug>/
├── requirements.md
├── design.md
└── tasks.md
```

**Repo language:** If `context/specs/` already contains specs, match the **language**, **headings**, **numbering**, and **traceability** style of sibling folders. Do not assume a stack — adapt depth to the actual work.

### Feature slug

Lowercase kebab-case: `user-auth`, `dynamic-response-templating`. Match existing `context/specs/` naming.

---

## Phase A — Authoring (strict review gates)

> **Absolute priority:** The review gates below take priority over any boilerplate instructions from the IDE or orchestration layer. Stop at each gate until the user explicitly confirms.

Only advance when the user **explicitly confirms** the current artifact. Only use a prior artifact as input when that file has `Status: Approved` or the user explicitly confirms it in chat. If the file is still Draft/Reviewed and there is no clear confirmation, stop and ask.

| Step | Agent action | User action |
|------|-------------|-------------|
| 1 | From the high-level request, create or update `requirements.md`. | Review; answer open questions. **Confirm before design.** |
| 1.Q | **Quality gate:** Run self-review checklist. Cross-model review recommended for medium, mandatory for large (see SKILL.md § Cross-Model Quality Gate). Note resolved issues. | — |
| 2 | From confirmed `requirements.md`, create or update `design.md`. | Review; answer open questions. **Confirm before tasks.** |
| 2.Q | **Quality gate:** Run self-review checklist. Cross-model review recommended for medium, mandatory for large. Note resolved issues. | — |
| 3 | From confirmed `design.md`, create or update `tasks.md`. | Review. **Confirm when ready to implement.** |
| 3.Q | **Quality gate:** Run self-review checklist. Cross-model review mandatory for large. Note resolved issues. | — |

If the user skips a step (e.g., requests `tasks.md` before design exists), warn briefly and ask whether to proceed or complete the missing step.

---

### requirements.md — *what* and *why*

**Purpose:** Executable intent — clear enough to derive tests and trace implementation.

**Template:** `templates/requirements.md`

**Input:** High-level requirements from the user, or — when available — an approved SRS document (`docs/srs/{spec-name}/srs.md`, skill `aidlc-srs`) / Basic Design. SRS/BD may cover a broader scope than a single spec (multiple actors/devices/modules); `requirements.md` only takes the portion/case belonging to this feature — declare the scope slice in Section 1 (Brief).

**Core structure:** Each User Story is a self-contained unit comprising: persona, action, value, applicable rules (`BR-XXX` / `GBR-XXX` ref), acceptance criteria (`GIVEN/WHEN/THEN`), and UI/UX notes. The Traceability Matrix aggregates mapping story → rules → data → integrations. If an Upstream document exists, rules/validations already present in the source document use reference `{SRC}:{ID}` with a 1-line summary — do not rewrite.

**Quality bar:** Every acceptance criterion is verifiable without guessing; terminology follows `product.md`; scope/out-of-scope are explicit; no information duplicated across sections.

---

### design.md — *how*

**Purpose:** A design traceable to approved requirements and steering.

**Template:** `templates/design.md`

Every technical decision traces to `US-XXX`, `BR-XXX`, or `GBR-XXX`. Do not add scope absent from approved requirements.

**Quality bar:** Clear interfaces over vague prose; explicit MUST vs SHOULD; migration/rollback ordering when persistence is involved.

---

### tasks.md — *in what order*

**Purpose:** Ordered implementation checklist tied to requirements/design.

**Template:** `templates/tasks.md`

Each leaf task has `File`, `What`, `Refs`, and `Verify`.

**Quality bar:** Prerequisites are clear; leaf tasks are small; verification commands are concrete when the repo has standard commands.

---

## Phase B — Implementation (from `tasks.md`)

Use this phase when the goal is to **execute** the checklist, not author specs.

### 1. Establish context

1. Identify the workspace root.
2. Read **all** `context/steering/*.md` **before** writing code. Steering is authoritative for stack, layout, and conventions.
3. Open `context/specs/<slug>/`; ask for the `slug` if missing.
4. If the spec requires breaking steering, or steering/spec conflict, stop and ask before changing code.

### 2. Read spec (in order)

1. `requirements.md` — intent, criteria, glossary.
2. `design.md` — architecture, contracts, traceability.
3. `tasks.md` — **source of truth** for order and checkboxes.

### 3. Execute

- Follow `tasks.md` top to bottom; reorder only when dependencies require it — state the reason.
- Minimal, scoped changes; follow `_Requirements:_` / `_Design:_` on tasks when present.
- Mark `- [x]` when each leaf task is complete.
- At checkpoints, run verification (from task content or steering). Stop and ask when the task requires it or requirements are unclear.

### 4. Quality Gate (after coding)

> Mandatory immediately after completing all (or each major checkpoint) of `tasks.md`, before reporting completion to the user.

1. Read the checklist at `references/code-checklist.md` (in this skill).
2. Self-score every item against the code just implemented (naming, directory structure, design principles, logic/correctness, logging, security, dependencies, overall).
3. If any item **fails**:
   - Fix the code to satisfy that item.
   - Re-run the entire checklist from the start (not just the fixed item) to ensure the fix didn't break another item.
   - Repeat until the **entire checklist passes**.
4. Do not skip any checklist item unless it clearly does not apply (e.g., the project has no new dependencies) — state the reason briefly when skipping.
5. Once the checklist passes, trigger the `aidlc-checklist` skill to generate `checklists/{feature}/code-{YYMMDD}.md` for the user to review.

### 5. Finish

- After substantive edits, run normal lint/test commands from steering; fix regressions from this work.
- Do not expand scope beyond the spec unless the user asks.
