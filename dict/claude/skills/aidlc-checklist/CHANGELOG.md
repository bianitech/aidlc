# Changelog

Records notable changes to the `aidlc-checklist` skill, starting from the current version (`version` in the `SKILL.md` frontmatter). Format based on [Keep a Changelog](https://keepachangelog.com/), versioning follows [Semantic Versioning](https://semver.org/).

## [1.1.0]

### Added

- Semantic Versioning for templates (`version: MAJOR.MINOR.PATCH` in frontmatter), along with rules for bumping the version (patch/minor/major) when template content is updated.

### Changed

- Moved all template files into the `templates/` directory (instead of placing them alongside `SKILL.md`).
- Renamed frontmatter fields in templates and output files: `artifact` → `based-on`, `created at` → `created-at`, `reviewed at` → `reviewed-at`.
