# Changelog

Records notable changes to the `aidlc-testcase` skill, starting from current version (version in `SKILL.md` frontmatter). Format based on [Keep a Changelog](https://keepachangelog.com/), version per [Semantic Versioning](https://semver.org/).

## [3.1.0]

### Removed

- **Step to activate `aidlc-checklist`** — removed step 4 that auto-generated `checklists/{spec}/test-{YYMMDD}.md` after test case completion (skill `aidlc-checklist` has been removed from the toolset).

## [3.0.0]

### Added

- **`Platform` field** (optional) — appears before `Category` in test case contract; omit if spec doesn't require multi-platform.
- **Group header row in Excel** — each test group (Navigation, Permission, UI, State/Flow, Logic, Performance, Security, Impact) gets separate header row in test case table, background `#95B3D7`, black text, ALL CAPS name.
- **Blank row between sub-sections** in `{conventions}` when exporting Excel via template (Priority, Status, Design Method no longer adjacent).
- **`## Open Questions` section** — generated only when gaps exist; no test cases generated for requirements in Open Questions.
- **`### Preparation`** — structured requirement reading step before test case generation: determine spec, read requirements in priority order, read `perspective.md`, view mockups, apply Gap Policy.
- **2-tier Gap Policy** — small/isolated gap → continue + record Open Questions; large/widespread gap → stop + ask user.

### Changed

- **SKILL.md** completely rewritten (3.0.0): 4-phase workflow, 8 clearly numbered groups (Navigation=1 … Impact=8), `## Conventions & Terminology` section placed before `## Test Coverage Strategy`.
- **Output path** changed to `docs/test/cases/{spec}/{spec}-{version}.md`; version uses semver; old file not auto-deleted.
- **`coverage_areas`** in both scripts updated to correct 8 new groups: `Navigation`, `Permission`, `UI`, `State / Flow`, `Logic`, `Performance`, `Security`, `Impact`.
- **`SECTION_SHORTCODES`** reduced to 4 actually generated sections: `{requirement_summary}`, `{open_questions}`, `{coverage_strategy}`, `{conventions}`.
- **Priority styling** in Excel: removed cell background color, switched to text color — P0 dark red, P1 orange, P2 blue, P3 gray.
- **Hide extra columns** in `export_xls.py`: Testcases sheet shows exactly 17 field columns, hides remaining empty columns.

### Renamed

- `scripts/generate_excel.py` → `scripts/export_xls.py`
- `scripts/generate_excel_from_template.py` → `scripts/export_xls_with_template.py`

## [1.5.0]

### Added

- **Phase 6 step 5** — After outputting markdown test case file, automatically activate
  `aidlc-checklist` skill to generate `checklists/{spec_name}/test-{YYMMDD}.md` for developer/tester review.

## [1.4.0]

### Changed

- **Description** — Expanded trigger keywords (write test case, create test, generate test scenario,
  feature QA, test plan, export Excel) and increased "pushiness" to reduce undertriggering.
  Added short example phrases users often say.
- **Deduplication section** (inline SKILL.md) — Shortened to 5-line summary, removed content
  duplicated in `references/deduplication-rules.md`. Detailed content and examples remain
  in reference file.
- **Output Versioning section** — Shortened to 2 lines, removed duplicate table; semver rules still complete.

## [1.3.0]

### Added

- New Requirement ID format for high-level requirements from user (no document, no fixed code): AI auto-decomposes into sub-requirements, using format `[High-level] > "Feature" > "Sub-requirement"`, clearly note in `Assumptions` that these are AI-decomposed sub-requirements.
- Granularity principle for Category: category must group ≥2 test cases; don't repeat title content; default 2 levels, use level 3 only when level 2 group has >10 cases.

### Changed

- Category assignment guidance for cross-component test cases: assign by **primary purpose (action under test)** instead of by individual inputs.
- Category ordering in output: child category placed right after parent category.

## [1.2.0]

### Added

- `Category` field (multi-level test case classification, separated by `>`) for each test case, with assignment, ordering, and group display rules in output.
- Support generating Excel from custom template via `scripts/export_xls_with_template.py`, with template creation guide at `docs/excel-template-guide.md`.
- Auto background color for Priority column (P0–P3) in exported Excel file.

### Changed

- Renamed required section `Quy ước & Thuật ngữ` → `Conventions & Terminology`.
- Renamed frontmatter fields in template and output file: `artifact` → `based-on`, `created at` → `created-at`, `reviewed at` → `reviewed-at`.
