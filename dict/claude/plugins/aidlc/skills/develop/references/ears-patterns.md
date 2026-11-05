# EARS Patterns & Edge Case Suggestions

## 1. EARS pattern table

| Pattern | Structure | Use when |
| --- | --- | --- |
| Ubiquitous | `THE <component> SHALL <behavior>` | Always true, no condition |
| Event-driven | `WHEN <event>, THE ... SHALL ...` | Reacting to an action |
| State-driven | `WHILE <state>, THE ... SHALL ...` | True throughout a state |
| Unwanted event | `IF <error condition>, THEN THE ... SHALL ...` | Error handling, edge cases |
| Optional feature | `WHERE <feature is present>, THE ... SHALL ...` | Behavior depends on configuration |

## 2. Edge case suggestions when writing Acceptance Criteria

When drafting `requirements.md`, for each requirement, consider adding a criterion (usually in the form `IF ... THEN ... SHALL ...`) for the following cases if applicable — not required if the component cannot encounter that case:

- Empty or null input, or a missing required field
- Boundary values (min/max, maximum length, 0 items / N items)
- An operation failing midway (network error, transaction rollback)
- An actor without access permission performing the action
- Multiple actors acting on the same data (concurrent access)
- An empty collection/list when displaying
