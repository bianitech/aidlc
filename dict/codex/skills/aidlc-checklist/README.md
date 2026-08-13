# aidlc-checklist

A skill that helps the AI automatically generate a review checklist file whenever the AI produces steering, spec, code, or test cases. The checklist helps you verify output quality before accepting it.

---

## Input

This skill **doesn't require you to provide any input**. It triggers automatically when the AI completes one of the following tasks:

| Task the AI just completed | Checklist created |
|---|---|
| Created/updated steering files | `checklists/steering-{YYMMDD}.md` |
| Created/updated spec files | `checklists/{feature_name}/spec-{YYMMDD}.md` |
| Implemented code from tasks | `checklists/{feature_name}/code-{YYMMDD}.md` |
| Created/updated test cases | `checklists/{feature_name}/test-{YYMMDD}.md` |

---

## Output

The checklist file lives in the `checklists/` directory at the project root.

Each file contains a list of `- [ ]` checkboxes for you to tick during review. Example:

```
checklists/
├── steering-260710.md
├── user-auth/
│  ├── spec-260710.md
│  ├── code-260710.md
└──├── test-260710.md
```

Open the file → read each item → tick `[x]` if it passes.

---

## How to trigger & use

### Automatic (no action needed)

This skill runs automatically after the AI finishes steering, spec, code, or test cases. You'll see the checklist file appear in the `checklists/` directory.

### Using the checklist

1. Open the corresponding checklist file
2. Read each check item
3. Tick `[x]` if the item meets the requirement
4. If any item doesn't pass → ask the AI to fix it

---

## Usage tips

- A new checklist is created each day. Running the same feature again on the same day overwrites the old file
- No need to remember the file name — the AI names it in the correct format automatically
- Use the checklist as the final step before merging/accepting changes
