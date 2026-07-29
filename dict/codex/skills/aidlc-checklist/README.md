# aidlc-checklist

A skill that automatically creates review checklist files whenever the AI generates steering, spec, code, or test cases. Checklists help you verify output quality before accepting.

---

## Input

This skill **does not require any input from you**. It activates automatically when the AI completes one of the following tasks:

| AI task just completed | Checklist created |
|---|---|
| Create/update steering files | `checklists/steering-{YYMMDD}.md` |
| Create/update spec files | `checklists/{feature_name}/spec-{YYMMDD}.md` |
| Implement code from tasks | `checklists/{feature_name}/code-{YYMMDD}.md` |
| Create/update test cases | `checklists/{feature_name}/test-{YYMMDD}.md` |

---

## Output

Checklist files are located in the `checklists/` directory at the project root.

Each file contains a checkbox list `- [ ]` for you to tick during review. Example:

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

## Activation & Usage

### Automatic (no action needed)

This skill runs automatically after the AI completes steering, spec, code, or test cases. You will see the checklist file appear in the `checklists/` directory.

### Using the checklist

1. Open the corresponding checklist file
2. Read each review item
3. Tick `[x]` if the item meets requirements
4. If any item does not pass → ask the AI to fix it

---

## Tips

- A new checklist is created each day. Running the same feature again on the same day overwrites the old file
- No need to remember file names — the AI names them correctly
- Use checklists as the final step before merging/accepting changes
