---
description: Trigger the aidlc-review skill when the user directly requests a code review, or suggest it after new code is written — regardless of source: implemented from tasks.md, hand-written by dev, vibe coding, AI-generated, or any other code change. aidlc-review is an independent phase, not part of any workflow.
alwaysApply: true
---

# aidlc Review — Trigger

## Trigger immediately: User requests a code review

When the user **actively requests a code review** — whether stated directly or implied — **activate the `aidlc-review` skill immediately** instead of reviewing in the usual way.

Request patterns that should trigger:
- Direct requests: "review this code", "review for me", "can you review", "please review", "check my code"
- Implied need for review: "is this code OK?", "any issues?", "can you look over this?", "does this code have any bugs?"
- Pre-merge/ship review: "I want to merge this", "getting ready to ship", "about to push"
- Using `/review`, `/code-review`, or a similar command

Check whether the `aidlc-review` skill exists in the project:
- If **present** → activate the skill immediately; do not self-review.
- If **not present** → perform a regular review.

## Suggest after code is done

Suggest a review **whenever new code has been written or existing code has changed significantly**, including:

- Finished implementing code from `tasks.md` in the specs dir (Phase B of aidlc-workflow — path configured via `aidlc-workflow.specs_dir` in `aidlc.config.yml`, default: `context/specs/<slug>/tasks.md`)
- Developer wrote code manually and wants a second opinion or is ready to merge/ship
- Vibe coding — AI generated code quickly without going through a spec
- Refactor, bug fix, or feature added from a direct request
- Any situation that ends with a meaningful amount of new code

Check whether the `aidlc-review` skill exists in the project:
- If **present** → suggest the user run a review using this skill.
- If **not present** → skip; do not mention it.

## How to suggest (after code is done)

After announcing completion, add one short suggestion, for example:

> _"Would you like to review the code you just wrote using the `aidlc-review` skill? It's best to open a fresh session to avoid bias — reviewing in the same session where you wrote the code makes it harder to catch issues objectively."_

## When NOT to suggest

Skip the review suggestion when the change is too small or has no real risk:

- **Text/copy edits** — changing a label, message, comment, or string literal that does not affect logic
- **Single config change** — adding/updating a config value, env var, or constant unrelated to a flow
- **Pure rename** — renaming a variable/function/file with no behavior change
- **Format/style** — adjusting indent, spacing, import order, linting auto-fix
- **Adding a log or comment** — adding a debug log or explanatory comment without logic changes
- **Fixing a typo** — correcting a clearly misspelled variable or function name
- **Small isolated helper** — a short helper function (< ~20 lines), no side effects, no external service calls, no shared state changes

Judgment rule: if the change **cannot cause a user-facing bug** and **does not affect business flows**, a review is not needed.

## Execution rules

- This is a **suggestion**, not a mandatory step — do not block if the user skips it.
- Ask **once only** after the code is done; do not repeat if the user declines.
- `aidlc-review` is an **independent phase** — it does not belong to any step of any workflow.
- A fresh session lets the AI review without being influenced by context accumulated during coding.
