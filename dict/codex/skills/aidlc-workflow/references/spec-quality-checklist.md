# Quality Checklist — Spec Flow

## 1. General Self-Review (all phases)

- Does the content respect the Boundary Contract?
- Are all IDs stable and traceable?
- Are there unsupported assumptions (content without evidence from brief/steering/code)?
- Is the language consistent with the `product.md` glossary?
- Are there empty placeholders or leftover template artifacts?

## 2. Exit Criteria — requirements.md

- [ ] Each acceptance criterion follows exactly 1 EARS pattern from `references/ears-patterns.md`, not wrapped in a code block.
- [ ] Components are named per Glossary (Section 2 of `requirements.md` or `product.md` Section 3).
- [ ] No conflicting requirements (manually scan all of Section 4).
- [ ] If an Upstream document (SRS/Basic Design) is approved: each related requirement has a `Rules` line pointing to correct source document IDs, without rewriting logic/cases already fully specified there.
- [ ] `requirements.md` does not contain schema/endpoint contract/component tree (belongs in `design.md`).

## 3. Exit Criteria — design.md

- [ ] All technical decisions trace to `Requirement N` / `GBR-XXX` / upstream ID.
- [ ] No scope exceeding the approved `requirements.md`.
- [ ] Error Handling (Section 6) is the single source for Error Codes — Sections 3/4 only reference them.
- [ ] Important decisions use the correct Context/Options/Decision/Rationale format (see `templates/design.md` Section 1).

## 4. Exit Criteria — tasks.md

- [ ] Each task group has a Checkpoint; each subtask has Verify — no content duplication between the two tiers.
- [ ] Final Verification Checklist copies all acceptance criteria from `requirements.md`, without reinterpreting.
- [ ] Tasks are ordered by correct dependency (see `references/task-sequencing.md`).
- [ ] No task outside the scope of the approved `design.md`.

## 5. Spec Drafting — Operation Checklist

- [ ] Requirements are numbered `Requirement N` and testable; each requirement follows the exact order User Story → Rules (if upstream) → Acceptance Criteria. Criteria follow EARS as a numbered list (not in code blocks), components named per Glossary. `GBR-XXX` only references global rules.
- [ ] If an Upstream document (SRS/Basic Design) is approved: use `**Rules:**` pointing to source document IDs (`SRS:FR-03`, `SRS:BR-002`...), without rewriting logic/cases already fully specified there. Without upstream, omit the `Rules` line entirely.
- [ ] Design traces to requirements/GBR; tasks are ordered and traceable.
- [ ] Depth matches complexity; no sections/tasks generated without evidence.
- [ ] No remaining placeholder/template comments; final output does not contain `[path/to/file]`, `[Fill ...]`, `[Name ...]`, `[command]`, or `<!-- ... -->`.
- [ ] Cross-model quality gate applied (if complexity requires it).
- [ ] User confirms before each subsequent artifact.

## 6. Spec Implementation — Operation Checklist

- [ ] Steering has been read and followed.
- [ ] Requirements and design have been consulted; `tasks.md` governs the order.
- [ ] Checkboxes are updated; verification at checkpoints/end has been run.
- [ ] **Quality Gate:** Code self-checked against `references/code-checklist.md`; all items pass before reporting completion.
- [ ] **Activate skill `aidlc-checklist`** to generate `checklists/{feature}/code-{YYMMDD}.md` for user review (see `spec-flow.md` § Quality Gate step 5).
