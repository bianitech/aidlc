# Output Conventions — Frontmatter & Versioning

## 1. Mandatory YAML Frontmatter

Each file must have **YAML frontmatter** at the top of the file (before the title):

```markdown
---
name: {output name, kebab-case}
version: {version from template}
description: {1-sentence summary}
based-on: {Document path / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# {File Name}
```

- **name**: output name, kebab-case format, following patterns from the template (e.g., `requirements-user-auth`, `design-payment-flow`)
- **version**: handled by case:
  - **Create (new):** inherits the `version` value from the template at the time of generation (helps trace which template version was used). Do not change it.
  - **Update (existing):** increment version following semver rules in [Output Versioning](#2-output-versioning-semver). Version only increases, never decreases.
- **description**: short 1-sentence description of this specific output's scope/purpose — do not repeat the content of the first section in the file (e.g., "Requirements for account registration feature")
- **based-on**: path to the source document or related URL. If the user writes requirements directly in the prompt → use the value `user prompt`
- **author**: username, determined by priority order:
  1. `git config user.name` (if available in the workspace)
  2. OS username (`whoami` / `$USER`)
  3. Username from the AI assistant's context/prompt (last fallback)
- **created-at**: file creation date, AI fills with the current date (format `YYYY-MM-DD`)
- **reviewer**: leave blank, reviewer will fill their own name
- **reviewed-at**: leave blank, reviewer will fill the review date

## 2. Output Versioning (semver)

Each output file has a `version` field in the YAML frontmatter, following Semantic Versioning (semver):

```
version: MAJOR.MINOR.PATCH
```

**Handling `version` by case:**

- **Create (new):** inherits the `version` value from the template at the time of generation (helps trace which template version was used). Do not change it.
- **Update (existing output file):** increment `version` in frontmatter based on the degree of content change:

| Type of Change | Increment | Example |
| --- | --- | --- |
| Fix typos, spelling, minor formatting | **Patch** (`x.y.Z`) | `1.0.0` → `1.0.1` |
| Add/modify sections, change guidance logic, add new features | **Minor** (`x.Y.0`) | `1.0.1` → `1.1.0` |
| Major structural change, output format change, breaking change making old file incompatible | **Major** (`X.0.0`) | `1.1.0` → `2.0.0` |

- Version only increases, never decreases.
