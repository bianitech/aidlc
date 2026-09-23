---
name: aidlc-workflow
version: 3.7.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Unified AIDLC workflow with three flows: (1) Steering Flow creates/updates
  {steering_dir}/ (product.md, tech.md, structure.md — project-wide AI
  guidance, default: context/steering/); (2) Spec Flow drafts
  {specs_dir}/<slug>/ (requirements.md, design.md, tasks.md, default:
  context/specs/<slug>/) then implements from tasks.md; (3) Quick Flow creates
  a single plan file (fixbug / cr / plan) for small tasks. Extremely small
  changes (light changes) use Vibe code — edit directly, no documentation
  files needed. Always use this skill when the user mentions any AIDLC step:
  write requirement / spec / design / tasks, create steering, update glossary
  or coding standards, bootstrap a project with AI context, implement a feature
  from spec, update architecture, fix bug, small change request, add small
  feature — even when the user says just "create spec for X", "write
  requirements", "update steering", "follow tasks.md", "start a new feature",
  "fix bug", "small CR".
---

# aidlc workflow (steering + spec)

## Purpose

This skill solves the problem of AI agents receiving vague briefs and coding immediately — leading to output that doesn't match intent, is inconsistent with the codebase, and has no traceable technical decisions.

Solution: establish **steering** (project-wide conventions) and **spec** (per-feature decisions) as a foundation before writing code, following the pipeline:

```
steering → requirements → design → tasks → implementation
```

```
{steering_dir}/                # Project-level contract
├── product.md                 # Domain & business knowledge
├── tech.md                    # Tech stack & coding standards
└── structure.md               # Architecture & directory structure

{specs_dir}/<feature-slug>/    # Feature-level decisions
├── requirements.md            # What & why
├── design.md                  # How
└── tasks.md                   # In what order
```

---

## Setup

### Path Configuration

Read `aidlc.config.yml` at the project root (if it exists):

```yaml
aidlc-workflow:
  steering_dir: context/steering  # project-level steering directory
  specs_dir: context/specs        # directory for feature specs
```

Default: `steering_dir = context/steering`, `specs_dir = context/specs`.
Use `{steering_dir}` and `{specs_dir}` for all paths in this skill and its flow files.

---

## Flow Routing

Based on user intent, select the appropriate flow:

| User Intent | Flow | Reference |
| --- | --- | --- |
| Create/update steering, project-wide rules, glossary, architecture | **Steering Flow** | `steering-flow.md` |
| Draft a new spec: `requirements.md`, `design.md`, `tasks.md` | **Spec Flow — Phase A** | `spec-flow.md` |
| Implement from an existing `tasks.md` (no re-drafting spec) | **Spec Flow — Phase B** | `spec-flow.md` |
| Fix bug / small CR / add small feature (single plan file) | **Quick Flow** | `quick-flow.md` |
| Extremely small change (light change) — see criteria below | **Vibe code** (edit directly, no documentation file) | — |
| Both steering and spec in the same request | Steering first when project contract is missing/unclear, then Spec | Both files |

### Decision Tree (Vibe code → Quick Flow → Spec Flow)

> **When to apply:** As soon as a code/feature/bug/CR request is received (not steering). Check top-to-bottom, stop at the first matching branch.
>
> **Before confirming:** The initial route from the user's words is provisional. Light change and new feature classification criteria **require actual scope** — run the "Prerequisite Steps" (Clarify requirements + Explore context) first, then confirm Vibe code / Quick Flow / Spec Flow.

1. **Is the request about steering / project-wide rules?** → **Steering Flow** (`steering-flow.md`).
2. **Is it a light change** (meets **all** criteria in "Light Change Criteria" below)? → **Vibe code**: edit directly, no plan/spec file. Still follow steering and `references/code-criteria.md` when writing code.
3. **Is it a bug, small CR, or small new feature** — does not trigger any "New Feature Classification Criteria" below, and CR ≤ ~30% of existing feature logic? → **Quick Flow** (`quick-flow.md`). Select sub-flow here:
   - Bug / error / crash / incorrect behavior → **fixbug** flow (`templates/fixbug.md`)
   - Modification to existing feature, actual scope ≤ ~30% → **cr** flow (`templates/cr.md`)
   - Small new feature, no existing spec, does not trigger 9 criteria → **plan** flow (`templates/plan.md`)
4. **Otherwise** (triggers any new feature classification criteria, or CR > ~30%, or large scope) → **Spec Flow** (`spec-flow.md`).

**If uncertain between two adjacent branches:** choose the heavier branch, or ask the user one brief question.

> Sub-flow (`fixbug` / `cr` / `plan`) and the decision to escalate to Spec Flow are locked in here — after running "Prerequisite Steps" to get actual scope. When entering `quick-flow.md`, the flow is already determined; the flow file only handles plan drafting → approval → implementation.

### Light Change Criteria (→ Vibe code)

Evaluate based on the nature of the change and actual risk. Apply Vibe code only when **both** groups below are satisfied.

**Change nature** (the change is low-risk by type):
- Text/copy edits, labels, messages, string literals that do not affect logic
- Single config, env var, or constant unrelated to a flow
- Pure rename with no behavior change
- Format/style, import order, linting auto-fix
- Add log or explanatory comment without changing logic
- Small isolated helper function (< ~20 lines), no side effects

**Impact scope** (no risk of spreading):
- No DB changes (schema, migration, new query)
- No public API/interface changes (endpoint, contract, event)
- No impact on existing business flows
- No cross-module or cross-service impact
- Change scope ≤ 2 files and meaningful diff ≤ ~20 lines (excluding blank lines, imports, formatting)

If any point is not satisfied → **not** a light change → move down to Quick Flow (or Spec Flow).

### New Feature Classification Criteria (→ Spec Flow)

A task that touches **any** of the following belongs in Spec Flow (not Quick Flow):

1. Creating a new management screen with data operations (CRUD)
2. Creating a new workflow or business flow
3. Architecture or system design change
4. DB schema/data change with non-trivial migration
5. API/public contract change requiring significant compatibility or coordination
6. New integration or complex integration flow
7. Significant security/authorization or data integrity change
8. Complex business rules/workflow or multiple states
9. Significant technical/business uncertainty requiring investigation or design

### Scale by Complexity

> **When to apply:** As soon as a request is received — determine scale before drafting anything. Scale determines the depth of steering and spec needed.

| Level | Indicators | Steering | Spec |
| --- | --- | --- | --- |
| Small | Copy/UI/config/validation, no data model/API/flow changes | Update if relevant | Short requirements; minimal design or skip if user confirms; 1–3 tasks |
| Medium | Add/modify one flow or one UI/API, few modules | Recommended | Requirements + design, relevant sections only |
| Large | Schema change, many modules, auth/security, integration, migration | Required | Full pipeline: requirements → design → tasks with checkpoints |

Do not create sections, task groups, schemas, APIs, test plans, or migrations without evidence from the brief, approved requirements, approved design, or steering.

---

## Prerequisite Steps

> **When to apply:** Before entering any step of a specific flow. For code/feature/bug/CR requests, the prerequisite steps **run before confirming routing** — they provide the actual scope needed to evaluate "Light Change Criteria" and "New Feature Classification Criteria" (SKILL.md § Flow Routing). Provisionally route from the user's words, then clarify + explore to confirm Vibe code / Quick Flow / Spec Flow.

### Steering Flow

**1. Clarify Intent**

Clarify the objective before reading the project: creating all new steering or only updating one file? What triggered the request (major refactor, new AI onboarding, new architecture decision)? If unclear, ask at most 2–3 short questions.

→ Then proceed to **Phase 0 — Discovery** in `steering-flow.md` to explore the project.

---

### Spec Flow & Quick Flow

> Applies to all three feature/task-level code branches: **Spec Flow**, **Quick Flow**, and **Vibe code**. The two steps below are prerequisites for confirming routing — without clarifying + exploring, there is insufficient information to classify. Vibe code requires a minimum (enough to confirm all "Light Change Criteria" are met); Quick Flow runs both steps right after Step 0 (before confirming the flow — see `quick-flow.md`); Spec Flow goes deeper per artifact.

**1. Clarify Requirements**

When the brief lacks minimum context — main persona/actor, stack/related component, major constraints (business, performance, security) — ask at most 3–5 short questions to supplement (Quick Flow: ask in one pass). If the user has no additional information, state the assumptions to be used in the `Introduction` of the first draft (Spec Flow) or at the top of the plan file (Quick Flow).

**2. Explore Context**

Read related files/modules before drafting specs/plans or writing code:

1. Identify files/modules that will be modified or extended (based on requirements and steering) — simultaneously estimate the **actual impact scope** (number of files, diff, whether DB/API/business flow/cross-module is touched) to classify the flow.
2. Read existing interfaces, exports, patterns, conventions — do not assume structure from brief or steering alone.
3. Note surprises (naming, patterns, dependencies) that may affect requirements or design.
4. If a contradiction is found with the brief or steering, stop and ask the user before continuing.

> **Tool order tip:** Read only, no edits. Use in priority order, stop when enough context is gathered:
>
> ```
> find / ls   → Understand related directory structure
> grep        → Find symbols, patterns, usage locations
> Read        → Read specific files (only the needed parts)
> ```
>
> - Use `grep` to narrow down related files first, then `Read` — do not read the entire codebase.
> - Long files: only read the relevant portion using `offset` + `limit` to save tokens.

> **Depth:** Vibe code — just enough to confirm all "Light Change Criteria" are met. Quick Flow — enough to accurately fill the plan file and check the escalation threshold. Spec Flow — overview before `requirements.md` (understand scope); more detailed before `design.md` (understand interfaces/patterns); comprehensive before Phase B implementation.

---

## Principles

### Steering ↔ Spec Boundary

> **When to apply:** Whenever uncertain about "does this content belong in steering or spec?" — check throughout the drafting process. Quick question: *does this content apply to multiple features or just one?* If just one feature → belongs in spec.

| Content | Steering (`{steering_dir}/`) | Spec (`{specs_dir}/<slug>/`) |
| --- | --- | --- |
| Domain terms | Canonical project-wide glossary | Feature-specific auxiliary terms if needed; does not change canonical terms |
| Business rules | Global rules applying to multiple features, ID `GBR-XXX` | Feature-specific rules → acceptance criteria (EARS) in `requirements.md` |
| Entities | Name, lifecycle state, high-level relationship | Attributes, schema, validation, migration, transition detail |
| Flows | Flow name, actor, trigger, outcome, spec link | Step-by-step, happy/error paths, edge cases |
| Architecture | Layer, folder pattern, dependency direction | Specific file list, API contract, data design for feature |
| Testing | Test standards, test location, common commands | Feature-specific test cases/fixtures |

**When there is a conflict:** Steering wins on glossary, naming, stack, folder/layer, dependency direction, security, coding standards. Approved spec wins on specific feature behavior. If spec needs to break steering or steering conflicts with approved spec/code — **stop and ask the user**, do not decide on your own.

---

### Gating Principles

> **When to apply:** At **each gate** in all three flows (Steering, Spec, Quick) — takes priority over any boilerplate directive from IDE or orchestration layer (e.g., "complete all to-dos", "implement without interruption").

Only proceed to the next step when the user **explicitly confirms** the current artifact. Do not infer "implicitly agreed". Only use a prior artifact as input when that file has `Status: Approved` or the user explicitly confirms in chat.

---

### Content Expression Principles

> **When to apply:** When writing any documentation file — steering, spec, quick flow. Apply throughout, not only during review.

Follow all principles in `references/writing-principles.md`.

---

### Document Conventions

> **When to apply:** When drafting any steering or spec file. Review this list before submitting for review.

- One primary language per folder; follow the language of existing files.
- Keep requirement numbering and IDs (`GBR-XXX`) stable; append new ones, avoid renumbering.
- Traceability: `design.md` / `tasks.md` point to `Requirement N`, or `Requirement N.M` when targeting a specific acceptance criterion.
- **Upstream document (SRS/Basic Design):** When input is an approved document with fixed IDs, use `**Rules:**` to reference rather than rewriting logic. See instructions in the blockquote at the top of `templates/requirements.md`.
- Each file has an `Open Questions` section; write `None.` when clear.
- Each file begins with agent instructions in a blockquote.
- Frontmatter and output versioning: see `references/output-conventions.md`.
- Before submitting for review: remove unfilled placeholders, template comments, unused blocks, empty rows, and inapplicable optional sections. Final output must not contain `[path/to/file]`, `[Fill ...]`, `[Name ...]`, `[command]`, or `<!-- ... -->`.
- **Steering only:** Must not contain specific endpoints, DTO/schema/table columns, screen UI behavior, EARS-style acceptance criteria, feature task plans, or business rules applying to only one feature.

**Quick Flow** — applies a subset: consistent language within the folder, correct frontmatter per `references/output-conventions.md`, and remove placeholders before submitting. Requirement ID rules, traceability, and Open Questions are not mandatory.

---

## Templates & References

**Steering** (in `templates/`):
- `product.md` → `{steering_dir}/product.md`
- `tech.md` → `{steering_dir}/tech.md`
- `structure.md` → `{steering_dir}/structure.md`

**Spec** (in `templates/`):
- `requirements.md` → `{specs_dir}/<slug>/requirements.md`
- `design.md` → `{specs_dir}/<slug>/design.md`
- `tasks.md` → `{specs_dir}/<slug>/tasks.md`

**Quick Flow** (in `templates/`):
- `fixbug.md` → `{specs_dir}/<slug>/fixbug-{bug}.md`
- `cr.md` → `{specs_dir}/<slug>/cr-{cr}.md`
- `plan.md` → `{specs_dir}/<slug>/plan.md`

**Flow files:**
- `steering-flow.md` — Steering Flow process
- `spec-flow.md` — Spec Flow process (Phase A drafting, Phase B implementation)
- `quick-flow.md` — Quick Flow process (fixbug / cr / plan)

**References:**
- `references/output-conventions.md` — frontmatter, versioning
- `references/ears-patterns.md` — EARS patterns for acceptance criteria
- `references/task-sequencing.md` — task group ordering by project type
- `references/design-criteria.md` — criteria for drafting `design.md`
- `references/code-criteria.md` — criteria for writing and reviewing code
- `references/plan-quality-checklist.md` — self-review for Quick Flow plan files
- `references/cross-model-review.md` — cross-model gate process
- `references/troubleshooting.md` — handling blocked tasks or spec divergence
- `references/writing-principles.md` — content expression principles
