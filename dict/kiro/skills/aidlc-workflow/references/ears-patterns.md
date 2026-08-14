# EARS Patterns & Edge Case Suggestions

## 1. EARS Pattern Table

| Pattern | Structure | Use When |
| --- | --- | --- |
| Ubiquitous | `THE <component> SHALL <behavior>` | Always true, no condition |
| Event-driven | `WHEN <event>, THE ... SHALL ...` | Reacting to an action |
| State-driven | `WHILE <state>, THE ... SHALL ...` | True throughout a state |
| Unwanted event | `IF <error condition>, THEN THE ... SHALL ...` | Error handling, edge case |
| Optional feature | `WHERE <feature is present>, THE ... SHALL ...` | Behavior depends on configuration |

## 2. Edge Case Suggestions When Writing Acceptance Criteria

When drafting `requirements.md`, for each requirement, consider adding a criterion (typically in the form `IF ... THEN ... SHALL ...`) for the following cases if applicable — not required if the component cannot encounter that case:

- Empty, null, or missing required field input
- Boundary values (min/max, maximum length, 0 items / N items)
- Operation failing midway (network error, transaction rollback)
- Actor lacking permission to perform the action
- Multiple actors acting on the same data simultaneously (concurrent access)
- Empty collection/list when displaying
