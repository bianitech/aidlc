# Quality Checklist — Spec Flow

## 1. General self-review (all phases)

- Does the content respect the Boundary Contract?
- Are all IDs stable and traceable?
- Are there unsupported assumptions (content without evidence from the brief/steering/code)?
- Is the language consistent with the `product.md` glossary?
- Are there empty placeholders or leftover template artifacts?

## 2. Exit criteria — requirements.md

- [ ] Each acceptance criterion follows exactly 1 EARS pattern from `references/ears-patterns.md`, not wrapped in a code block. Keywords are in the document's language, in ALL CAPS (or bold if the language has no letter case), matching the keyword set in the perspective (`references/ears-patterns.md` § 2).
- [ ] Components are named per the Glossary (`requirements.md` Section 2 or `product.md` Section 3).
- [ ] No conflicting requirements (manually scan all of Section 4).
- [ ] With a finalized base-on document: only requirements not in the base-on or different from it are present, each with a `Base-on` line (`Added` / `Differs {ID}`) pointing to the correct ID; unchanged base-on parts are only listed by ID in the scope slice.
- [ ] `requirements.md` does not contain schema/endpoint contracts/component trees (they belong in `design.md`).

## 3. Exit criteria — design.md

- [ ] Every technical decision traces to `Requirement N` / `GBR-XXX` / a base-on ID.
- [ ] No scope beyond the approved `requirements.md`.
- [ ] Error Handling (Section 6) is the single source for Error Codes — Sections 3/4 only reference them.
- [ ] Important decisions use the correct Context/Options/Decision/Rationale format (see `templates/design.md` Section 1).

## 4. Exit criteria — tasks.md

- [ ] Each task group has a Checkpoint; each subtask has a Verify — no duplicated content between the two tiers.
- [ ] The Final Verification Checklist copies all acceptance criteria from `requirements.md`, without reinterpreting them; base-on IDs in the scope slice one ID per line, without copying criteria from the base-on.
- [ ] Tasks are ordered by the correct dependencies (see `references/task-sequencing.md`).
- [ ] No task outside the scope of the approved `design.md`.

## 5. Spec drafting — operation checklist

- [ ] Requirements are numbered `Requirement N` and testable; each requirement follows the exact order User Story → Base-on (if any) → Acceptance Criteria. Criteria are written in EARS as a numbered list (not wrapped in a code block), components named per the Glossary. `GBR-XXX` only references global rules.
- [ ] With a finalized base-on document: `requirements.md` only contains `Added` / `Differs {ID}` requirements; unchanged base-on parts only have their IDs in the scope slice, not rewritten. Without base-on, drop the base-on block and the `Base-on` line entirely.
- [ ] Design traces to requirements/GBR; tasks are ordered and traceable.
- [ ] Depth matches complexity; no sections/tasks generated without evidence.
- [ ] No leftover placeholders/template comments; the final output does not contain `[path/to/file]`, `[Fill ...]`, `[Name ...]`, `[command]`, or `<!-- ... -->`.
- [ ] Cross-model quality gate applied (if complexity requires it).
- [ ] User confirms before each subsequent artifact.

## 6. Spec implementation — operation checklist

- [ ] Steering has been read and followed.
- [ ] Requirements and design have been consulted; `tasks.md` governs the order.
- [ ] Checkboxes are updated; verification at checkpoints/at the end has been run.
- [ ] **Quality Gate:** Code self-checked against `references/code-criteria.md`; all items pass before reporting completion.
