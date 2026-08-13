# Changelog

Records notable changes to the `aidlc-workflow` skill, starting from the current version (the `version` in the `SKILL.md` frontmatter). Format based on [Keep a Changelog](https://keepachangelog.com/), versioning follows [Semantic Versioning](https://semver.org/).

## [2.0.0]

### Changed

- **BREAKING — `requirements.md` structure:** The document now focuses purely on requirements.
  - `1. Brief` (with the sub-headings Goal / Related users / Short description / Constraints) → `1. Introduction` written as continuous prose: goal, layer scope, major constraints. No bullets, no sub-headings.
  - Added `2. Glossary` defining terms and component names used throughout the document (e.g. `Frontend_App`, `Organization_List_Page`, `effective_relation_type`) so acceptance criteria can stay short without being ambiguous. Terms already in `product.md` are not redefined.
  - `3. Scope` now contains only In-scope — anything not on the list is considered out-of-scope.
  - `3. User Stories` → `4. Requirements`. The heading for each requirement changed from `### US-XXX: <name>` to `### Requirement N: <title>`; content order: `Rules` (only when there's an upstream) → `User Story` → `Acceptance Criteria`.
  - Acceptance criteria moved from Gherkin `GIVEN/WHEN/THEN` in a code block to **EARS** as a numbered list, not wrapped in a code block. The template specifies 5 patterns: Ubiquitous, Event-driven, State-driven, Unwanted event, Optional feature.
- Traceability convention: removed `US-XXX` and `BR-XXX`; `design.md` / `tasks.md` trace back to `Requirement N` (or `Requirement N.M` when pointing to exactly one criterion), `GBR-XXX`, or an upstream ID (`SRS:FR-XX`, `SRS:BR-XXX`). Templates `design.md` `1.2.0`, `tasks.md` `1.2.0`, `product.md` `1.0.1`.
- `**Rules:**` changed role: no longer declares feature-specific `BR-XXX`, only used to reference a Business Rule / Functional Requirement / Validation of the parent document when there's an Upstream source. Content already fully specified in the source document is not rewritten into acceptance criteria. Without an upstream, this line is dropped entirely.

### Removed

- `BR-XXX` for feature-specific rules — feature-specific rules are now expressed directly as acceptance criteria, eliminating the situation where Rules and Acceptance Criteria restate the same content.
- The `Out-of-scope`, `Data Requirements` (including Entities / Validation / Lifecycle), and `Traceability Matrix` sections from `requirements.md`. Field-level validation is now written directly in the acceptance criteria; schema/data design belongs in `design.md`.

## [1.2.0]

### Added

- Quality Gate after coding: the agent self-grades code against `references/code-checklist.md`, fixing it until the entire checklist passes before reporting completion, then triggers the `aidlc-checklist` skill to generate a review checklist.
- A mechanism for referencing upstream documents (SRS from the `aidlc-srs` skill / approved Basic Design) in `requirements.md` via the `{SRC}:{ID} (ref)` syntax, avoiding rewriting content that has already been reviewed.

### Changed

- `design.md` / `tasks.md`: clearly split into 3 non-overlapping verification tiers — Verify (per subtask), Checkpoint (per task group, confirming the code has been written/runs), Final Verification Checklist (confirming the actual behavior of the whole feature). Error cases in Section 3/4 only reference the Error Code from Section 6 (single source of truth).
- Traceability convention changed from `FR-XXX` to `US-XXX` when linking `design.md` to requirements.
- Renamed frontmatter fields in the template and output files: `artifact` → `based-on`, `created at` → `created-at`, `reviewed at` → `reviewed-at`.
