# Changelog

Notable changes to the `aidlc-srs` skill, starting from the current version (`version` in the `SKILL.md` frontmatter). Format based on [Keep a Changelog](https://keepachangelog.com/), versioning per [Semantic Versioning](https://semver.org/).

## [1.0.0]

### Added

- Skill that generates SRS (Software Requirements Specification) documents from a standardized template, applicable to any domain.
- Sub-flows supporting requirements elicitation, data modeling, and NFRs: `elicit-flow.md`, `data-model-flow.md`, `nfr-flow.md`.
- Script `scripts/generate_doc.py` supporting SRS document generation from the template.

### Fixed

- Minor fixes in `scripts/generate_doc.py` and updates to `templates/srs.md`.
