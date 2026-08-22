# Changelog

Records notable changes to the `aidlc-checklist` skill, starting from the current version (`version` in the `SKILL.md` frontmatter). Format based on [Keep a Changelog](https://keepachangelog.com/), versioning follows [Semantic Versioning](https://semver.org/).

## [1.4.0]

### Changed

- **Description** — Added trigger (2): aidlc-testcase activates the skill automatically after
  completing test case generation.

## [1.3.0]

### Changed

- **Description** — Expanded trigger keywords and increased pushiness: added direct user trigger
  cases ("create checklist", "generate review checklist", "review output"), and clarified that
  the skill is also activated automatically by aidlc-workflow after completing code/spec.
- **Output Versioning section** (SKILL.md) — Trimmed to a 1-line summary; removed redundant
  table. Full rules still present in Execution Rules Rule 3.
- **Rule 3 (Execution Rules)** — Removed the embedded version-handling table that duplicated
  Output Versioning; kept only a brief note pointing to [Output Versioning].
- **templates/steering-{YYMMDD}.md** — Fixed misalignment with aidlc-workflow Boundary Contract:
  - `product.md` section: Removed "tech stack" item (belongs to `tech.md`) and "directory
    structure" item (belongs to `structure.md`); added glossary, entity map, and GBR-XXX checks
    matching the aidlc-workflow definition.
  - `tech.md` section: Added checks for forbidden patterns and approved libraries.
  - `structure.md` section: Added checks for placement pattern (not implementation plan),
    no circular dependency, and file placement rules matching directory structure.

## [1.2.0]

### Changed

- Expanded Rule 3 (Execution Rules): added a full list of frontmatter placeholders to replace
  (name, description, based-on, author, created-at, version, reviewer, reviewed-at), along with
  version rules for create vs. update.
- Added Rule 5: clarified the `{YYMMDD}` format (2 digits per component).
- Added Rule 7: do not block the main workflow if checklist creation fails — log it and continue.

## [1.1.0]

### Added

- Semantic Versioning for templates (`version: MAJOR.MINOR.PATCH` in frontmatter), along with rules for bumping the version (patch/minor/major) when template content is updated.

### Changed

- Moved all template files into the `templates/` directory (instead of placing them alongside `SKILL.md`).
- Renamed frontmatter fields in templates and output files: `artifact` → `based-on`, `created at` → `created-at`, `reviewed at` → `reviewed-at`.
