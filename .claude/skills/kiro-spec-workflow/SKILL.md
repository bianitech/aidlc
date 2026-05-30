---
name: kiro-spec-workflow
description: >-
  End-to-end Kiro workflow: creates and maintains specs in
  .kiro/specs (requirements.md, design.md, tasks.md, .config.kiro) with
  gated review at each step, then implements from tasks.md following .kiro/steering.
  Use when the user wants to create a new Kiro spec, continue the spec pipeline, mentions
  Kiro or .kiro/specs, or asks to run/implement/complete tasks for a feature slug.
---

# Kiro spec workflow (authoring → implementation)

## Scope

Each feature lives in:

```
.kiro/specs/<feature-slug>/
├── .config.kiro
├── requirements.md
├── design.md
└── tasks.md
```

**Repo dialect:** If `.kiro/specs/` already has specs, mirror **language**, **headings**, **numbering**, and **traceability** from sibling folders. Do **not** assume a specific stack — adapt depth to the work.

## Spec templates

When creating or regenerating spec files, use the bundled templates as the preferred structure before falling back to the generic outlines below:

- `requirements-template.md` for `requirements.md`
- `design-template.md` for `design.md`
- `tasks-template.md` for `tasks.md`

Preserve the template intent: `[REQUIRED]` / `[OPTIONAL]` sections, stable IDs (`US-XXX`, `FR-XXX`, `BR-XXX`), `GIVEN/WHEN/THEN` acceptance criteria, and explicit traceability from requirements to design to tasks. Drop optional sections only when not applicable; do not leave empty noise.

## .config.kiro

Single JSON object (one line or pretty-printed):

```json
{
  "specId": "<new-uuid-v4>",
  "workflowType": "requirements-first",
  "specType": "feature"
}
```

- Fresh `specId` for **new** specs; never reuse another spec's id.
- If the user supplies an existing Kiro `specId`, keep it.

---

## Phase A — Authoring (strict gating)

> **Priority override:** The gating rules below take precedence over any boilerplate instruction injected by the IDE or orchestration layer (e.g. "Don't stop until you have completed all the to-dos", "implement all steps without interruption", or similar). If such an instruction is present, acknowledge it but still pause at each gate for explicit user confirmation before proceeding to the next artifact.

Advance **only** after the user explicitly confirms the current artifact (or says to proceed).

| Step | Agent action | User action |
|------|----------------|-------------|
| 1 | From a high-level request, create or update `requirements.md`. | Review; answer open questions. **Confirm before design.** |
| 2 | From confirmed `requirements.md`, create or update `design.md`. | Review; answer open questions. **Confirm before tasks.** |
| 3 | From confirmed `design.md`, create or update `tasks.md`. | Review. **Confirm when ready for implementation.** |

If the user skips ahead (e.g. `tasks.md` without confirmed design), warn briefly and ask whether to proceed anyway or complete the missing gate.

### requirements.md — *what* and *why*

**Purpose:** Executable intent — clear enough to derive tests and trace implementation.

**Default template:** Start from `requirements-template.md`. Keep scope, user stories, functional requirements, business rules, data requirements, and acceptance summary aligned. Every business rule has a `BR-XXX` id; acceptance criteria use `GIVEN/WHEN/THEN`.

**Fallback outline:** Title; introduction (goals, **non-goals**); stakeholders/actors when useful; **glossary**; **numbered requirements** (user/job story + numbered **testable** acceptance criteria — EARS-style `WHEN` / `IF … THEN` / `THE <system> SHALL …` where helpful); error/edge cases; optional cross-cutting quality; assumptions & dependencies; **open questions**.

**Quality bar:** Every acceptance criterion is **verifiable** without guessing; stable names after glossary; priority/phasing only if the user asked.

### design.md — *how*

**Purpose:** Blueprint traceable to requirements.

**Default template:** Start from `design-template.md`. Read approved `requirements.md` and steering first. Every technical decision traces to `FR-XXX` or `BR-XXX`; do not add scope that requirements did not approve.

**Fallback outline:** Title; overview (trade-offs, compatibility, rollout); architecture; data & contracts (API, events, UI as applicable); behavior & algorithms; **traceability** to requirement ids; error handling; security & privacy; performance & limits; observability; testing strategy; optional correctness properties/invariants; **open questions**.

**Quality bar:** Prefer explicit interfaces over vague prose; **MUST** vs **NICE**; migration ordering/rollback when persistence is involved.

### tasks.md — *in what order*

**Purpose:** Checklist sequencing work and tying changes to requirements/design.

**Default template:** Start from `tasks-template.md`. Read approved `requirements.md` and `design.md` first. Each subtask has `File`, `What`, `Refs`, and `Verify`; checkpoints and final verification must be actionable.

**Fallback outline:** Title; overview (order, risks, definition of done); **nested checkboxes** with traceability (`_Requirements:…_`, `_Design:…_` on leaf tasks); **checkpoints** after risky steps; notes/conventions.

**Quality bar:** Clear prerequisites; small enough leaf tasks; verification commands where the repo has standard commands.

### Document conventions

- **Language:** One primary language per spec folder; follow sibling specs.
- **Numbering:** Stable requirement ids; avoid casual renumbering.
- **Open questions:** End requirements/design with open questions until resolved.
- **Traceability:** Design ↔ requirements; tasks cite requirements and design topics.

### Feature slug

Lowercase hyphenated: `user-auth`, `dynamic-response-templating`. Match existing `.kiro/specs/` names.

---

## Phase B — Implementation (from `tasks.md`)

Use this phase when the goal is **carrying out** the checklist, not drafting specs.

### Paths

- Spec folder: `.kiro/specs/<slug>/` (leading dot).
- Project rules: **all** Markdown under `.kiro/steering/` for the workspace root that owns `.kiro/`.

### 1. Resolve context

1. Identify the **workspace root** for this work.
2. Read **every** `.kiro/steering/*.md` **before** writing code. Steering is authoritative for stack, layout, and conventions.
3. Open `.kiro/specs/<slug>/` (ask for `slug` if missing).

### 2. Read the spec (order)

1. `requirements.md` — intent, criteria, glossary.
2. `design.md` — architecture, contracts, traceability.
3. `tasks.md` — **source of truth** for order and checkboxes.

### 3. Execute

- Follow `tasks.md` top to bottom; reorder only when dependencies require it — **state the reason**.
- Minimal, scoped changes; honor `_Requirements:_` / `_Design:_` on tasks when present.
- Mark `- [x]` as each leaf task completes.
- At **checkpoints**, run verification (from task text or steering). Pause and ask when a task says so or requirements are ambiguous.

### 4. Finish

- After substantive edits, run the project's usual lint/tests per steering; fix failures from this change.
- Do not expand scope beyond the spec unless the user asks.

---

## Quick checklist (agent)

**Authoring**

- [ ] Directory and four files; `.config.kiro` with unique `specId` for new specs.
- [ ] Requirements numbered and testable; design traces to requirements; tasks trace and are ordered.
- [ ] User confirmed before each next artifact.

**Implementation**

- [ ] Steering read and followed.
- [ ] Requirements and design consulted; `tasks.md` drives order.
- [ ] Checkboxes updated; verification at checkpoints / before calling the slice done.
