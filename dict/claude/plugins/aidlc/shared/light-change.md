# AIDLC — Light change criteria

A change is a **light change** when it satisfies **both** groups below. If any point is not satisfied → it is not a light change.

**Nature of the change** (the change is of a low-risk type):
- Editing text/copy, labels, messages, string literals that do not affect logic
- A single config, env var, or constant unrelated to the flow
- A pure rename that does not change behavior
- Format/style, import order, linting auto-fix
- Adding logs or explanatory comments, without changing logic
- A small isolated helper function (< ~20 lines), with no side effects

**Impact scope** (no risk of spreading):
- No DB changes (schema, migration, new query)
- No public API/interface changes (endpoint, contract, event)
- Does not affect existing business flows
- Does not affect cross-module or cross-service behavior
- Change scope ≤ 2 files and meaningful diff ≤ ~20 lines (excluding blank lines, imports, formatting)

**Judgment principle:** the change **cannot cause bugs for users** and **does not affect business flows**. When unsure → treat it as not a light change.
