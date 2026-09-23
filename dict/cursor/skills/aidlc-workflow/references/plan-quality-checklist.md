# Plan Quality Checklist

Use for self-review before presenting the plan file to the user. Applies to
all 3 types: fixbug, cr, plan.

---

## Structure

- [ ] Frontmatter complete: `type`, `spec`, `created`, `status`
- [ ] No unfilled placeholders: `{...}`
- [ ] No template comments remaining in output
- [ ] All required sections have content (none left empty)

---

## Content by Type

### fixbug
- [ ] Symptoms described well enough to reproduce the bug (or clearly stated as continuous)
- [ ] Root cause points to specific file and line — not generic
- [ ] Solution is clear, not vague

### cr
- [ ] Current behavior vs behavior after CR are clearly distinguished
- [ ] Breaking change has been identified (Yes/No)
- [ ] Change design is detailed enough to implement

### plan
- [ ] Out of scope is clearly stated — prevents scope creep
- [ ] Design records the important decisions clearly

---

## File Change List

- [ ] All files that will be affected are listed — none missed
- [ ] Change descriptions are specific enough for a developer to understand scope (not generic)
- [ ] Downstream dependencies considered — not just directly changed files

---

## Implementation Steps

- [ ] Each step has a specific `What to do` and an observable `Verify`
- [ ] Step order respects dependencies
- [ ] Final checkpoint has specific conditions to confirm "DONE" — not just "implemented"
- [ ] No step exceeds the scope stated in the plan

---

## Result Verification

- [ ] Based on observable behavior — not "code written"
- [ ] Covers the happy path
- [ ] Covers main error/edge cases (if applicable)

---

## Open Questions

- [ ] If questions exist: described clearly enough for the user to answer immediately, not vague
- [ ] If no questions: write `None.` — do not leave the section empty

---

## Scope and Risk

- [ ] No step breaks steering (naming, stack, folder, security) — if any, state it as a question requiring confirmation
- [ ] Rollback plan present if CR changes an API or DB _(check only if applicable)_

---

If any item does not pass: fix the plan file before notifying the user.
