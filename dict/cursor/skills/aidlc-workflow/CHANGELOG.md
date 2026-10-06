# Changelog

Records notable changes to the `aidlc-workflow` skill, starting from the current version (`version` in `SKILL.md` frontmatter). Format based on [Keep a Changelog](https://keepachangelog.com/), versioning follows [Semantic Versioning](https://semver.org/).

## [3.7.1]

### Fixed

- **`references/writing-principles.md`** — fixed 2 incorrect expression principles:
  - "Clarity before completeness" → renamed "Complete but not redundant": previously framed as a trade-off between clarity and completeness ("prioritize understanding over providing more information"); corrected to: the document must be complete for its purpose/scope, only removing redundant/duplicate/irrelevant parts — not cutting necessary content to be brief.
  - "Get to the point" → renamed "Lead into the point, don't go around it": the old principle conflicted with "Follow logical flow" by skipping lead-in/context the content actually needs. Corrected to: skip the lead-in only when the reader already has enough context; if the content depends on background/problem/goal, lead into it first.

## [3.7.0]

### Added

- **Quick Flow** — merged skill `aidlc-plan` into `aidlc-workflow` as a third flow: a single plan file for small tasks with 3 sub-flows `fixbug` / `cr` / `plan`. Added `quick-flow.md` (Steps 1–4: Draft plan → Approval gate → Implement → Final check), 3 templates (`templates/fixbug.md`, `cr.md`, `plan.md`), and `references/plan-quality-checklist.md`. Sub-flow selection (`fixbug`/`cr`/`plan`) and the escalation decision are both handled in SKILL.md § Flow Routing (after Prerequisite Steps); the flow file starts when the flow is already determined — no re-routing/clarifying/exploring.
- **Vibe code** — branch for light changes: edit directly, no documentation files. `SKILL.md` § Flow Routing adds "Light Change Criteria" (change nature + impact scope).
- **Decision tree** in `SKILL.md` § Flow Routing: Steering → Vibe code → Quick Flow → Spec Flow, with "New Feature Classification Criteria" (9 conditions for escalating to Spec Flow, migrated from `aidlc-plan`).
- **`references/writing-principles.md`** — content expression principles referenced from SKILL.md § Principles.

### Changed

- **Description** — expanded: two flows → three flows, added triggers `fix bug`, `small CR`, `add small feature`.
- **`SKILL.md` § Templates & References** — added Quick Flow template group, flow files list, and `references/plan-quality-checklist.md`.
- **`SKILL.md` § Prerequisite Steps** — renamed "Spec Flow" to "Spec Flow & Quick Flow", applies Clarify requirements + Explore context steps to both Quick Flow and Vibe code. Clarified these are prerequisites for confirming routing: actual scope must be estimated before evaluating Light change / new feature classification criteria. Decision tree adds note that initial route is provisional. Added "Tool order tip" (`find/ls → grep → Read`, offset+limit), migrated from old quick-flow.

### Removed

- **Skill `aidlc-plan`** — all content merged into `aidlc-workflow` (Quick Flow). No behavior lost.

## [3.6.0]

### Changed

- **`SKILL.md` — restructured by action category:** Purpose / Setup / Flow Routing / Prerequisite Steps / Principles / Templates & References. Each principle now has a clear "When to apply:" label so the AI knows when to use it: Scale (when receiving a request), Boundary (when uncertain where content belongs), Gating (at each gate), Conventions (when drafting + before review), Quality gate (after each artifact).

## [3.5.0]

### Changed

- **`SKILL.md` — full restructure** following the flow Problem → Solution → Configuration → Routing → Prerequisites → Boundary → Scale → Gating → Conventions → Quality → Templates. Added a "Purpose" section explaining why the pipeline is needed; merged "Cross-model quality gate" with checklist links into one section; added a complete references list at the end.

## [3.4.0]

### Added

- **"Prerequisite Steps — Spec Flow" section** in `SKILL.md` — two mandatory steps before starting any Spec Flow phase (A or B): (1) **Clarify requirements** — ask at most 3–5 questions when the brief lacks context; (2) **Explore code** — read related files/modules, understand actual interfaces/patterns, stop and ask if contradictions are found. Exploration depth increases progressively: overview before requirements → detailed before design → comprehensive before implementation.

### Changed

- **`spec-flow.md` Phase A** — removed Step 0 "Clarify requirements" from the table (moved to `SKILL.md` as a prerequisite step).
- **`spec-flow.md` Phase B** — removed Step 3 "Explore code" (moved to `SKILL.md`); renumbered to 1–5.

## [3.3.0]

### Added

- **"After completing the workflow — Suggest a review" section** in `spec-flow.md` — when Phase A and Phase B are both done, suggests the user run `aidlc-review` (with a reminder to open a fresh session to avoid bias).

### Removed

- **Step to activate `aidlc-checklist`** — removed step 3 from the Quality Gate in `spec-flow.md` and the corresponding checkbox in `spec-quality-checklist.md` (skill `aidlc-checklist` has been removed from the toolset).

### Changed

- **`spec-quality-checklist.md`** — updated reference from `code-checklist.md` → `code-criteria.md`.

## [3.2.0]

### Added

- **`references/design-criteria.md`** — Criteria embedded while drafting `design.md`
  (traceability to requirements, SRP/SoC, explicit contracts, error/retry/concurrency
  strategy, architecture-level security, logging, backward compatibility). "Shift-left":
  applied during design, not discovered at a final gate.
- **`references/code-criteria.md`** — Replaces `code-checklist.md`. Criteria used at two
  points: while writing code (Phase B step 3) and as a final check (step 4). Dropped
  checkboxes, more concise, includes a "Clean code" item (function-level SRP, DRY, KISS/YAGNI).

### Changed

- **`spec-flow.md`** — The `design.md` section references `design-criteria.md`. Phase B step 3
  requires reading `code-criteria.md` and coding to the criteria from the start; step 4 becomes
  a "final check", dropping the "rerun the entire checklist" loop.

### Removed

- **`references/code-checklist.md`** — Replaced by the `design-criteria.md` + `code-criteria.md` pair.

## [3.1.0]

### Changed

- **Description** — Expanded to cover more trigger keywords (write requirement,
  create tasks, update steering, follow tasks.md, start a new feature, etc.) and
  increased pushiness to avoid undertriggering.
- **Routing table** — Split the "Spec Flow" row into two separate rows: "Spec Flow — Phase A"
  (drafting spec) and "Spec Flow — Phase B" (implementing from existing tasks.md), helping
  the agent route more accurately when the user only wants to implement without re-drafting the spec.
- **Conventions section** — Clarified the "Upstream document" bullet description to reduce
  ambiguity about the reference document path.

## [3.0.0]

### Changed

- **BREAKING** — `SKILL.md` extracted detailed content (frontmatter/versioning conventions, cross-model
  review process, operation checklists) into new `references/*.md` files; SKILL.md now only serves as
  a routing guide + summary.
- `spec-flow.md` extracted EARS pattern table and task sequencing suggestions into `references/`.
- `templates/design.md` Section 1 changed to decision documentation pattern
  (Context/Options/Decision/Rationale) for important design decisions.
- `templates/tasks.md` extracted the "suggested task order by project type" block into
  `references/task-sequencing.md`.

### Added

- `references/output-conventions.md`, `references/cross-model-review.md`,
  `references/spec-quality-checklist.md`, `references/steering-quality-checklist.md`,
  `references/ears-patterns.md`, `references/task-sequencing.md`,
  `references/troubleshooting.md`.
- Guidance for handling spec-reality divergence or tasks blocked by dependencies
  (`references/troubleshooting.md`), referenced from `templates/tasks.md` § Notes/Deviations.
- Edge case suggestions when writing acceptance criteria (`references/ears-patterns.md`).

### Removed

- No confirmed behavior was removed — all content "removed" from its original location was
  moved intact to new `references/` files (see `design.md` of the spec
  `aidlc-workflow-optimization` for detailed comparison).

## [2.0.0]

### Changed

- **BREAKING — `requirements.md` structure:** Document now focuses solely on requirements.
  - `1. Brief` (with sub-headings Objective / Related Users / Short Description / Constraints) → `1. Introduction` written as continuous prose: objective, layer scope, major constraints. No bullets, no sub-headings.
  - Added `2. Glossary` defining terms and COMPONENT NAMES used throughout the document (e.g., `Frontend_App`, `Organization_List_Page`, `effective_relation_type`) so acceptance criteria can be written concisely without ambiguity. Terms already in `product.md` are not redefined.
  - `3. Scope` now only contains In-scope — everything not listed is considered out-of-scope.
  - `3. User Stories` → `4. Requirements`. Heading for each requirement changed from `### US-XXX: <name>` to `### Requirement N: <title>`; content order: `Rules` (only with upstream) → `User Story` → `Acceptance Criteria`.
  - Acceptance criteria changed from Gherkin `GIVEN/WHEN/THEN` in code blocks to **EARS** as numbered lists, not wrapped in code blocks. Template specifies 5 patterns: Ubiquitous, Event-driven, State-driven, Unwanted event, Optional feature.
- Traceability convention: dropped `US-XXX` and `BR-XXX`; `design.md` / `tasks.md` trace to `Requirement N` (or `Requirement N.M` when pointing to a specific criterion), `GBR-XXX`, or upstream ID (`SRS:FR-XX`, `SRS:BR-XXX`). Template `design.md` `1.2.0`, `tasks.md` `1.2.0`, `product.md` `1.0.1`.
- `**Rules:**` changed role: no longer declares feature-specific `BR-XXX`; only used to reference Business Rule / Functional Requirement / Validation from the parent document when an Upstream source exists. Content already fully specified in the source document is not rewritten into acceptance criteria. Without upstream, this line is omitted entirely.

### Removed

- `BR-XXX` for feature-specific rules — feature-specific rules are now expressed directly as acceptance criteria, eliminating the situation where Rules and Acceptance Criteria say the same thing.
- Sections `Out-of-scope`, `Data Requirements` (including Entities / Validation / Lifecycle), and `Traceability Matrix` from `requirements.md`. Field-level validation is now written directly in acceptance criteria; schema/data design belongs in `design.md`.

## [1.2.0]

### Added

- Quality Gate after coding: agent self-checks code against `references/code-checklist.md`, fixes until all checklist items pass before reporting completion, then activates skill `aidlc-checklist` to generate the review checklist.
- Upstream document reference mechanism (SRS from skill `aidlc-srs` / approved Basic Design) in `requirements.md` via `{SRC}:{ID} (ref)` syntax, avoiding rewriting already-reviewed content.

### Changed

- `design.md` / `tasks.md`: clearly separated 3 verification tiers without content overlap — Verify (each subtask), Checkpoint (each task group, confirming code is written/runnable), Final Verification Checklist (confirming real behavior of the entire feature). Error cases in Section 3/4 only reference Error Codes from Section 6 (single source of truth).
- Traceability convention changed from `FR-XXX` to `US-XXX` when linking `design.md` to requirements.
- Renamed frontmatter fields in templates and output files: `artifact` → `based-on`, `created at` → `created-at`, `reviewed at` → `reviewed-at`.
