# Changelog

Notable changes to the `aidlc-spec` skill, starting from the current version (`version` in the `SKILL.md` frontmatter). Format based on [Keep a Changelog](https://keepachangelog.com/), versioning per [Semantic Versioning](https://semver.org/).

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
