# Changelog

Notable changes to the `aidlc-spec` skill, starting from the current version (`version` in the `SKILL.md` frontmatter). Format based on [Keep a Changelog](https://keepachangelog.com/), versioning per [Semantic Versioning](https://semver.org/).

## [4.0.0] — SRS flow Requirement-Centric: Customer Request, Scope/Impact, BR Grouping, Single Source of Truth

### Changed

- **`srs-flow.md` — Core Principles:** Added "SRS as a reading flow" concept — SRS is not a collection of independent tables but a specification with a flow from Customer Request → Scope → Functions → BR → UI → FR. Added standard reading flow diagram.
- **`srs-flow.md` — Workflow 4 steps → 5 steps (STEP 0–4):**
  - STEP 0: Added Customer Request identification and Requirement Candidates list creation.
  - STEP 1: Expanded to "Brainstorm, Clarify & Requirement Consolidation". Added STEP 1B — Requirement Consolidation mandatory before writing BR (group requirement candidates into groups; internal output is Requirement Group table).
  - STEP 2 (new): SRS Flow Design — build SRS outline and preliminary traceability map before writing.
  - STEP 3 (was STEP 2): Generate SRS — updated to 8-section structure.
  - STEP 4 (was STEP 3): Verify & Review — added checks 9-11 (Requirement Grouping, Content Ownership, Flow Coherence).
- **`srs-flow.md` — STEP 3 Generate SRS:** Updated from 7 to 8 sections. Added 1.1 Customer Request (with writing guidance) and 1.2 Scope/Impact; renumbered subsections 1.3–1.8.
- **`srs-flow.md` — New section "Business Rules — Grouping":** Added full BR Grouping ruleset: unit of 1 BR, conditions for separate BR, BR vs FR distinction table, Good/Bad example with Public On/Off setting.
- **`srs-flow.md` — New section "Content Partitioning — Single Source of Truth":** Added principle that each piece of information has one primary location in the SRS, 13-item partitioning matrix, reference rules.
- **`srs-flow.md` — Quality Gates:** Added criteria 5a, 5b to Group 1 (Customer Request determined, Requirement Consolidation complete). Added new Group 2 (Outline Quality Gate). Added RG-01 to RG-10 to Group 3 (requirement grouping, BR not split, section ownership, flow coherence, low-tech readable). Added criteria 27, 28 to Group 4.
- **`srs-flow.md` — Red Flags A:** Added 2 violations: Creating BR before Requirement Consolidation (STEP 1B); Skipping STEP 2 and writing SRS directly from STEP 1.
- **`srs-flow.md` — Red Flags B:** Added 5 violations: BR split unnecessarily; not performing Requirement Grouping; repeating requirements across sections; placing supporting info in BR/FR; placing detailed FRs in Product Functions.
- **`srs-flow.md` — Anti-rationalization:** Added 5 new entries: "3 options = 3 BRs", "each important case needs its own BR", "no need for Customer Request", "can repeat BR in FR", "STEP 2 outline takes too long".
- **`templates/srs.md`:** Updated structure from 7 to 8 sections. Added 1.1 Customer Request (with writing guidance) and 1.2 Scope/Impact; renumbered subsections 1.3–1.8; updated Business Rules section comment.

---

## [3.3.0] — Clarify Business Rules criteria: general principles, not coupled to specific FR/event

### Changed

- **`srs-flow.md` — STEP 2 Section 2 Business Rules:** Removed "testable" requirement; added 2 principles: (1) BR must be general — applicable to multiple FRs/flows; logic only for 1 FR belongs in that FR. (2) Detailed cases, triggers, processing flows belong in FR; FR must be self-sufficient and not just reference BR.
- **`srs-flow.md` — Red Flags B:** Added 3 violations: BR tightly coupled to a single event/UI/FR or created only for a reference ID; BR lists all FR case details or contains specific triggers; FR only writes "process according to BR-xxx" without describing case behavior.
- **`srs-flow.md` — Quality Gates Group 2:** Added criterion `18h` — BR generality: each BR applicable to multiple FRs/flows, does not contain FR triggers/cases, FR self-sufficient without consulting BR.
- **`srs-flow.md` — Anti-rationalization:** Merged 2 overlapping entries into 1; added entry about FR self-sufficiency.
- **`templates/srs.md` — Section 2 BR:** Updated section comment and example to reflect general principle style.

---

## [3.2.0] — Clarify rules for Product Functions, Definitions, Screen Flow, Appendix in SRS flow

### Changed

- **`srs-flow.md` — STEP 2 Section 1 Overview:** Expanded 3 sections with detailed rules: Product Functions (high-level only, may omit if covered in Perspective); Definitions (terms only, no FR/logic, preserve keywords from input); Navigation/Screen Flow (navigation between screens only, no UI interactions inside screen).
- **`srs-flow.md` — STEP 2 Section 6 Appendix:** Replaced "always include" rule with non-redundancy principle — not required to have content, no repeating FR/BR already covered.
- **`srs-flow.md` — Red Flags B:** Added 4 violations: Definitions contains business logic/FR/validation; Definitions renames keywords; Screen Flow describes UI interactions instead of navigation; Screen Flow duplicates UI > Behavior.
- **`srs-flow.md` — Quality Gates Group 2:** Added 4 criteria (18d–18g): Product Functions scope, Definitions purity, Screen Flow scope, Appendix non-redundancy.

---

## [3.0.0] — Complete rewrite of BD flow as solution narrative

### Changed

- **BD mindset:** From "10 independent technical blocks" → "solution narrative": requirements → problems → high-level solution → processing flows → technical design → risks.
- **BD.md structure:** From 10 technical sections (Architecture, Process Flow, Data Design, Transaction, Error Handling...) → 4 narrative-driven parts: I. Overview / II. Solution / III. Design / V. Risks.
- **Transaction, Error Handling, Concurrency:** Moved from standalone chapters (Sections 6, 7) → embedded within each flow (4.x.6 Transaction Design, 4.x.7 Error Cases). Information related to a flow is now placed close to the flow it serves.
- **Each processing flow (4.x):** Unified structure: Purpose → Happy Case → Data → APIs → Batch → Transaction Design → Error Cases.
- **Part I — Overview:** New. Separates "tasks to perform" (by business function) and "challenges/problems" (no solutions). Problems section is conditional — skip for simple CRUD.
- **Part II.1 — High-level solution:** Elevated to most important section for customers and BrSE. Includes Solution Overview diagram, solution description, and flow summary table.
- **Part II.2 — Deployment platform:** Replaces old Section 1 (System Architecture). Answers "what does this solution need to operate?" instead of just listing technology.
- **Part III — Design:** All subsections are conditional — only create when content exists. No empty headings.
- **Red Flags:** Updated — added structural violations (presenting III before II, splitting transactions into separate chapters) and content violations (mixing solutions into the problems section).
- **Quality Gates:** Restructured into 7 groups: Structure, Understandability, Solution, Data, Error/Transaction, Clarity, Diagram. Total 30 criteria.
- **templates/BD.md:** Completely rewritten following I/II/III/V structure with clear placeholders and conditional guidance per section.

---

## [2.2.0] — User-facing cleanliness: enforce SRS as product specification

### Added

- **`references/srs-perspectives.md`:** Comprehensive guide (27 rules) on writing SRS from the user/product perspective. Covers: core principles, the "can the user understand this?" check, content partitioning, enum/state conversion, data field naming, config value translation, technical term conversion, code reference partitioning, Technical Appendix usage, ID/error code handling, UI text sourcing, language consistency, platform differences, NFR scope, security/logging/analytics scope, and output quality standards.
- **Quality Gate 26:** User-facing cleanliness audit — all user-facing fields clean of implementation detail, config values as actual values, states by UI labels, code references only in `Source`.
- **Quality Gate criteria 18a / 18b / 18c:** Explicit checks for user-facing cleanliness, code reference partitioning, and metric scope in Group 2.
- **Red Flags (B section):** 13 new anti-patterns related to implementation leakage into SRS (enum names, field names, technical terms, internal metrics, platform implementation details, code references outside Source, resource keys in UI text, etc.).
- **Red Flag (C section):** Orphan ID deletion — when removing a requirement with an ID, all cross-references pointing to that ID must also be removed.
- **Template `SRS.md` / `BD.md`:** Uppercase versions of the templates (matching the uppercase output filenames introduced in v2.1.0).

### Changed

- **`srs-flow.md` — Core Principles section:** Added at the top of the file. Includes invariant rule, content partitioning table, reverse-engineering 8-step process, and the "can the user understand this?" check.
- **`srs-flow.md` — STEP 0:** Added source conflict resolution rule: do not automatically prioritize source code; distinguish "intended design" from "currently implemented behavior".
- **`srs-flow.md` — STEP 1 Glossary:** Added rule on terminology consistency — write terms in the SRS language, preserve actual UI text, define retained original-language terms in Definitions, use one name per business concept.
- **`srs-flow.md` — STEP 3:** Updated gate range from "19–25" to "19–26". Added criterion 8 (User-facing cleanliness).
- **`srs-flow.md` — Quality Gate 11:** Reworded to "Requirement testable from UI" — QA must be able to answer "what do I do and see to verify this requirement?".
- **`srs-flow.md` — Anti-rationalization:** Added 5 new rows for common justifications that lead to implementation detail leaking into SRS.
- **`srs-flow.md` — Edit Rules:** Added rule for orphan ID cleanup when deleting items.
- **`references/srs-examples.md`:** Updated FR-01 example to remove technical detail from Main Flow (no payload field names, no bcrypt detail). Updated UI-17/18/19 Value fields to use business meaning instead of field names. Updated UI-01 Value to describe invite link behavior without query param reference. Added 6 new example sections: State/Enum, Value (field name vs meaning), Technical term → Observable behavior, Platform Difference, NFR metric scope, Source field traceability.
- **`templates/srs.md`:** Updated `Value` comment to guide business-language descriptions. Updated `Appendix` comment to describe Technical Appendix usage.
- **`SKILL.md`:** Version bump 2.1.0 → 2.2.0. Routing condition updated: `srs.md` → `SRS.md` (uppercase, matching v2.1.0 output convention).

---

## [2.1.0] — Uppercase output filenames + split export scripts

### Changed

- **Output filenames changed to uppercase:** `srs.md` → `SRS.md`, `bd.md` → `BD.md`, `srs.docx` → `SRS.docx`, `bd.docx` → `BD.docx`. Updated throughout SKILL.md, srs-flow.md, bd-flow.md, templates, and README.

### Fixed

- **Split `generate_doc.py` into two dedicated scripts:**
  - `export_SRS_doc.py` — converts SRS markdown to DOCX with structured item tables (BR, FR, UI, NFR, OQ).
  - `export_BD_doc.py` — converts BD markdown to DOCX with heading-based layout (tables, code blocks, blockquotes, Mermaid placeholders).
  - Added `extract_non_item_lines()` and post-item plain-text rendering in SRS export.
  - Both scripts handle code blocks (render as shaded Consolas), skip mermaid diagrams, and render free markdown tables.

---

## [2.0.0] — Rename aidlc-srs → aidlc-spec, add BD workflow

### Added

- **BD workflow (`bd-flow.md`):** 3-step Basic Design process with quality gates. BD maps 1:1 with SRS, output at `docs/specs/{spec-name}/bd.md`.
- **BD template (`templates/bd.md`):** Standardized 10-section template: System Architecture, Module Decomposition (optional), Process Flow, Data Design, Interface Design (optional), Transaction Design, Error Handling, Security Solution (optional), Non-functional Solution (optional), Risk & Open Issues.
- **BD ID convention:** `BD-IF-NN`, `BD-RISK-NN`, `BD-OI-NN` — separate from SRS IDs.
- **Routing logic in SKILL.md:** Auto-detects SRS mode vs BD mode from user request.

### Changed

- **Renamed skill:** `aidlc-srs` → `aidlc-spec` (reflects expanded scope to include BD).
- **SKILL.md restructured as orchestrator:** Holds shared conventions (ID convention, Requirement Language, output location, DOCX export). SRS logic moved to `srs-flow.md`.
- **SRS workflow moved to `srs-flow.md`:** Separated from SKILL.md to keep the orchestrator lean. Content unchanged, only paths updated.
- **Output location changed to `docs/specs/`:** From `docs/srs/{spec-name}/` → `docs/specs/{spec-name}/` to hold both SRS and BD in the same directory.
- **Extended flows moved to `references/srs-extended-flows/`:** `elicit-flow.md`, `data-model-flow.md`, `nfr-flow.md` from skill root → `references/srs-extended-flows/`.
- **Renamed `references/examples.md` → `references/srs-examples.md`:** Disambiguates from BD examples (future).

---

## [1.6.0]

### Changed

- **Extracted examples to a separate file:** Moved the entire "Examples — Good vs Bad" section (~130 lines) to `references/examples.md`. SKILL.md retains only a short reference link. Result: SKILL.md reduced from 624 → **500 lines** (within the recommended threshold).

## [1.5.0]

### Changed

- **Expanded description:** Added trigger cases — updating an existing SRS, editing FR/BR/UI, providing a wireframe/mockup for specification.
- **Condensed STEP 0 and STEP 1:** Removed content duplicated in `elicit-flow.md`.
- **Red Flags grouped by category:** Split into 3 groups A/B/C (Process / Content / Files & IDs).
- **Quality Gates renumbered:** Continuous numbering 1–25.
- **Forward reference for Edit Mode.**

## [1.4.0]

### Fixed

- **HTML Wireframe — only copy `_marked.html`:** Fixed the injection process so the AI overwrites the original file at its original location; the script outputs directly into `docs/srs/{spec-name}/`. The original HTML file is not copied to the output directory.
- **UI Component IDs sequential:** Added mandatory rule to assign in document order, in a single pass.

## [1.3.0]

### Changed

- **UI Component — Granularity rule:** Sub-elements of a card/list item must be separate UI-NNs.
- **UI Component — Format field:** Clarified that Format only describes data format, not CSS style.

## [1.2.0]

### Added

- UI Component ID annotation in wireframes.
- Script `scripts/mark_component_ids.py`.
- Wireframe auto-copy to output directory.

## [1.0.0]

### Added

- Skill for generating SRS documents following a standardized template.
- Supporting flows: `elicit-flow.md`, `data-model-flow.md`, `nfr-flow.md`.
- Script `scripts/generate_doc.py`.
