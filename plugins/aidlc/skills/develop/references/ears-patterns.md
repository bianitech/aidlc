# EARS Patterns, Keywords by Language & Edge Case Suggestions

## 1. EARS pattern table

Original English keywords — documents in other languages translate them per Section 2.

| Pattern | Structure | Use when |
| --- | --- | --- |
| Ubiquitous | `THE <component> SHALL <behavior>` | Always true, no condition |
| Event-driven | `WHEN <event>, THE ... SHALL ...` | Reacting to an action |
| State-driven | `WHILE <state>, THE ... SHALL ...` | True throughout a state |
| Unwanted event | `IF <error condition>, THEN THE ... SHALL ...` | Error handling, edge cases |
| Optional feature | `WHERE <feature is present>, THE ... SHALL ...` | Behavior depends on configuration |

## 2. Keywords by document language

English documents use the original keywords in Section 1. Other languages: translate the keywords (WHEN, WHILE, IF/THEN, WHERE, SHALL) into the document's language so sentences read naturally, without mixing in English keywords.

**Getting the keyword set:**

1. Read the `EARS keywords` section in `{perspective_dir}/spec/requirements.md`. It already has a keyword set for the document's language → use exactly that set.
2. Not there → look in the project's existing `requirements.md` files (`{specs_dir}`) in the same language. Criteria use translated keywords → evaluate each keyword against the keyword selection rules below: keep it if it passes, otherwise adjust it per the rules (do not use it as-is), then write it to the perspective. Specs using English keywords are skipped.
3. Still none → choose them yourself per the rules below and write them to the perspective.
4. The user specifies different keywords → follow the user and update the table in the perspective.
5. Writing to the perspective: create the file/section if missing (heading per `shared/conventions.md` § Perspective), add a column for a new language. Report the file and the keyword set just written to the user in § Report results of the run that drafts `requirements.md`.
6. The keyword set in the perspective changes → it applies only to later drafts; do not edit already-written specs on your own.

**Keyword selection rules:**

- Keywords are written in ALL CAPS; languages without letter case (Japanese, Chinese, Korean, Thai...) bold the keywords instead. The rest of the sentence is written normally.
- Each pattern has its own keyword, not shared with another pattern (e.g. Optional feature does not reuse the word of Event-driven or Unwanted event).
- Place keywords where the language's grammar naturally puts them; drop the article (THE) if the language has none.

**Format of the section in the perspective** — one column per language, column name is the ISO 639-1 code (`vi`, `ja`...); cells hold plain text, not wrapped in backticks, so bold renders. Vietnamese example:

```markdown
## EARS keywords

| Pattern | vi |
| --- | --- |
| Ubiquitous | [component] PHẢI [hành vi] |
| Event-driven | KHI [sự kiện], [component] PHẢI ... |
| State-driven | TRONG LÚC [trạng thái], [component] PHẢI ... |
| Unwanted event | NẾU [điều kiện lỗi] THÌ [component] PHẢI ... |
| Optional feature | VỚI [feature có mặt], [component] PHẢI ... |
```

Criterion: `KHI người dùng nhấn Lưu, Registration_Form PHẢI hiển thị thông báo thành công.`

## 3. Edge case suggestions when writing Acceptance Criteria

When drafting `requirements.md`, for each requirement, consider adding a criterion (usually in the form `IF ... THEN ... SHALL ...`) for the following cases if applicable — not required if the component cannot encounter that case:

- Empty or null input, or a missing required field
- Boundary values (min/max, maximum length, 0 items / N items)
- An operation failing midway (network error, transaction rollback)
- An actor without access permission performing the action
- Multiple actors acting on the same data (concurrent access)
- An empty collection/list when displaying
