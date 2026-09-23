# Changelog

Notable changes to the `aidlc-review` skill. Format based on [Keep a Changelog](https://keepachangelog.com/), versioned with [Semantic Versioning](https://semver.org/).

## [1.5.0]

### Changed

- **❌/⚠️ entry format** — removed criterion IDs (`[CORR-03 (edge cases)]`) from entry headers; replaced with sequential numbers `#{n}`. Entries are now markdown checkbox list items `- [ ] #{n} {❌/⚠️}: {Criterion name}` instead of `####` headings.
- **Entry fields** — renamed `Issue` → `Current state` (fact only), `Consequence` → `Issue / Risk` (inference only), `Fix suggestion` → `Suggestion`; added two new fields `Feedback` and `Action` for the dev/agent to fill in when fixing.
- **Location field** — now requires a full path from the project root as a markdown link with a line number (e.g. [`src/file.go:42`](src/file.go#L42)).
- **Dev Self-Review format** — checklist items now use the same full format as AI Review entries (`- [ ] #{n}: {item}` with all fields); sequential numbers continue from the AI Review section.
- **Re-review flow** — entries are updated by ticking `[x]` and appending a new line to the **History** field (never overwrite previous history); removed the old inline `Re-review history` field.
- **Output writing rules** — added mandatory file reference rule (full path markdown link) and method/function reference rule (full `file:method` path markdown link); updated entry structure description; removed SCOPE-01/DEV-A03 examples, kept BR-xxx.
- **Announcing results** — added step 4: if there are ⚠️ Warnings, list them and suggest the user evaluate each to decide whether to fix before merging.

## [1.3.0]

### Added

- **"Output writing rules" section** — writing voice, ID citation format (always include a one-sentence summary + link to file:line), and ❌/⚠️ entry 3-field separation rule (Issue / Consequence / Fix suggestion).
- **`references/peer-review-guide.md`** — replaces `pair-review-guide.md`; same strategic lenses, updated gate checklist referencing DEV-A04.
- **`references/writing-principles.md`** — new reference file covering content writing principles for all report output.

### Changed

- **"Do not print ✅" instruction** — strengthened from "no need to record" (soft) to "DO NOT print any group or criterion with a ✅ Pass result" (hard) to prevent AI from outputting redundant content.
- **❌/⚠️ entry format** — split `Note` into two separate fields: `Consequence` and `Fix suggestion`, preventing AI from packing problem + consequence + fix into a single sentence.
- **Step 3 renamed** from "Pair Review" to "Peer Review" throughout SKILL.md and review-report.md.
- **Template review-report.md** — updated entry template to match the new entry format.

## [1.2.0]

### Changed

- **Light review — Step 2 & 3 in the report** — when running a Light review, the Step 2 and Step 3 sections in the report file are now replaced with an explicit skip note explaining the reason, so team members don't mistake it for AI forgetting to fill them in.
- **Template review-report.md** — added Light review placeholder instruction to both Step 2 and Step 3 sections.

### Fixed

- **Missing "Review flow classification" section** in all dict platform files (claude/cursor/codex/kiro) — fully backfilled in this sync.

## [1.1.0]

### Added

- **Light review flow** — review flow classification table: Full review (Step 1 → 2 → 3) vs Light review (Step 1 only). Includes criteria for nature of change and impact scope.
- **`aidlc-review-trigger.md` rule** — always-on rule that suggests `aidlc-review` after any meaningful code change, independent of any workflow.
- **Re-review flow** — guidance for re-reviewing after a fix: only re-check ❌ Fail criteria, update the original report file, detect design drift.
- **Impact analysis strategy** — extracted to `references/impact-analysis-strategy.md`, using `git diff` + `grep` to trace instead of scanning the full source.
