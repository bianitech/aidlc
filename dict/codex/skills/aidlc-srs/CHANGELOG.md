# Changelog

Notable changes to the `aidlc-srs` skill, starting from the current version (`version` in the `SKILL.md` frontmatter). Format based on [Keep a Changelog](https://keepachangelog.com/), versioning per [Semantic Versioning](https://semver.org/).

## [1.6.0]

### Changed

- **Extracted examples to a separate file:** Moved the entire "Examples — Good vs Bad" section (~130 lines) to `references/examples.md`. SKILL.md retains only a short reference link. Result: SKILL.md reduced from 624 → **500 lines** (within the recommended threshold).

## [1.5.0]

### Changed

- **Expanded description:** Added trigger cases — updating an existing SRS, editing FR/BR/UI, providing a wireframe/mockup for specification. Helps the skill trigger correctly in more situations.
- **Condensed STEP 0 and STEP 1:** Removed duplication with `elicit-flow.md`; each step retains its principle, key decisions, and GATE condition. Implementation details remain in the flow file. Reduced ~40 lines, lowering token cost per invocation.
- **Grouped Red Flags by category:** Split into 3 groups A/B/C (Process / Content / Files & IDs) instead of a flat list of 18+ items.
- **Renumbered Quality Gates:** Continuous numbering 1–25 instead of 5/5a/5b/12/12a/12b/12c. STEP 3 updated to reference range 19–25.
- **Forward reference for Edit Mode:** Added a note in the "Automatic mode detection" section pointing to "Edit Mode" at the end of the file.

## [1.4.0]

### Fixed

- **HTML Wireframe — only copy `_marked.html`:** Fixed the injection process so the AI overwrites the original file at its original location (`{original-wireframe-path}`); the script runs with the original file as input and outputs directly into `docs/srs/{spec-name}/`. The original HTML file is not copied to the output directory — only `{wireframe}_marked.html` exists there.
- **Sequential UI Component IDs:** Added a mandatory rule to assign `UI-NN` in document order (top-to-bottom, left-to-right), in one pass only, before injecting into HTML. No adding or reusing old numbers after the list is finalized.
- Added 2 corresponding Red Flags: copying the original file to the output directory, and non-sequential IDs.

## [1.3.0]

### Changed

- **UI Component — Granularity rule:** Sub-elements of a card/list item (thumbnail, title, date...) must be separate UI-NNs if they have different Desc, Format, or Behavior. Do not group multiple elements into the Value field of a single UI-NN.
- **UI Component — Format field:** Clarified that Format describes **data** format only (e.g., `YYYY/MM/DD HH:MM ~`, `#,###.##`). CSS/visual style (colors, padding, border-radius...) goes in Note, not Format.
- Updated Good/Bad examples in SKILL.md: added card decomposition example, clarified Format vs Note distinction.
- Added 2 Red Flags: grouping sub-elements into a single UI-NN, and Format containing CSS style.
- Added 2 Content Quality Gate criteria (5a, 5b): granularity check and Format correctness.
- Template `templates/srs.md`: updated Format field comment.

## [1.2.0]

### Added

- UI Component ID marking feature: new "Marking UI Component IDs in Wireframes" section in `SKILL.md`.
- Script `scripts/mark_component_ids.py`: processes HTML wireframes, finds all elements with `data-component-id="UI-NN"`, adds a position-absolute label (red text, white background, box-shadow, rounded border) above each element. Void elements (input, img…) are wrapped in a span before inserting the label.
- Wireframes (all formats) are automatically copied to `docs/srs/{spec-name}/` alongside `srs.md`; HTML → marking script runs automatically without prompting.
- `Reference / Image` in Wireframe is always a markdown link/image pointing to the copied file in the output directory.
- Manual marking guide message for Figma, IMAGE, and PDF wireframe formats.
- Template `templates/srs.md`: added `Format` field and updated `Reference / Image` comment to clarify the markdown link/image syntax.

## [1.0.0]

### Added

- Skill that generates SRS (Software Requirements Specification) documents from a standardized template, applicable to any domain.
- Sub-flows supporting requirements elicitation, data modeling, and NFRs: `elicit-flow.md`, `data-model-flow.md`, `nfr-flow.md`.
- Script `scripts/generate_doc.py` supporting SRS document generation from the template.

### Fixed

- Minor fixes in `scripts/generate_doc.py` and updates to `templates/srs.md`.
