# Changelog

Notable changes to the `aidlc-testcase` skill, starting from the current version (`version` in the `SKILL.md` frontmatter). Format based on [Keep a Changelog](https://keepachangelog.com/), versioning follows [Semantic Versioning](https://semver.org/).

## [1.2.0]

### Added

- `Category` field (multi-level test case classification, separated by `>`) for each test case, along with rules for assignment, ordering, and grouped display in the output.
- Support for generating Excel using a custom template via `scripts/generate_excel_from_template.py`, along with a guide for creating templates at `docs/excel-template-guide.md`.
- Automatic background color for the Priority column (P0–P3) in the exported Excel file.

### Changed

- Renamed the mandatory section `Quy ước & Thuật ngữ` → `Conventions & Terminology`.
- Renamed frontmatter fields in the template and output file: `artifact` → `based-on`, `created at` → `created-at`, `reviewed at` → `reviewed-at`.
