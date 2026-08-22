# Changelog

Notable changes to the `aidlc-testcase` skill, starting from the current version (`version` in the `SKILL.md` frontmatter). Format based on [Keep a Changelog](https://keepachangelog.com/), versioning follows [Semantic Versioning](https://semver.org/).

## [1.5.0]

### Added

- **Phase 6 step 5** — After exporting the test case markdown file, conditionally activate
  skill `aidlc-checklist` (only if available in the project) to generate
  `checklists/{spec_name}/test-{YYMMDD}.md` for developer/tester review.

## [1.4.0]

### Changed

- **Description** — Expanded trigger keywords (writing test cases, creating tests, generating
  test scenarios, feature QA, test plan, Excel export) and increased pushiness to reduce
  undertriggering. Added examples of short phrases users commonly say.
- **Deduplication Rules section** (inline SKILL.md) — Trimmed to a 3-line summary; removed
  content that duplicates `references/deduplication-rules.md`. Full details and examples remain
  in the reference file.
- **Output Versioning section** — Trimmed to 2 lines; removed the redundant table. Semver
  rules remain complete.

## [1.3.0]

### Added

- New Requirement ID format for the case where the user provides a high-level requirement
  (no document, no fixed codes): AI decomposes it into sub-requirements using the format
  `[High-level] > "Feature" > "Sub-requirement"`, and records in `Assumptions` that these
  are AI-decomposed sub-requirements.
- Granularity principles for Category: a category must group ≥2 test cases; must not repeat
  title content; default is 2 levels, only use level 3 when a level-2 group has >10 cases.

### Changed

- Cross-category assignment guidance: when a test case involves multiple components, assign
  Category by the **primary purpose (action under test)**, not by each individual input.
- Category ordering in output: child category placed immediately after the parent category.

## [1.2.0]

### Added

- `Category` field (multi-level test case classification, separated by `>`) for each test case, along with rules for assignment, ordering, and grouped display in the output.
- Support for generating Excel using a custom template via `scripts/generate_excel_from_template.py`, along with a guide for creating templates at `docs/excel-template-guide.md`.
- Automatic background color for the Priority column (P0–P3) in the exported Excel file.

### Changed

- Renamed the mandatory section `Quy ước & Thuật ngữ` → `Conventions & Terminology`.
- Renamed frontmatter fields in the template and output file: `artifact` → `based-on`, `created at` → `created-at`, `reviewed at` → `reviewed-at`.
