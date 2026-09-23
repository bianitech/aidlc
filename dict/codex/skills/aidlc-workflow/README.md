# aidlc-workflow

A unified skill for creating **steering** (project-level AI guidance), **spec** (feature-level design), **Quick Flow** (single plan file for small tasks), and **Vibe code** (direct edits for light changes). The AI automatically identifies your intent and runs the appropriate flow.

---

## Input

| What you want to do | Required input |
|---|---|
| Create/update steering (product, tech, structure) | Project description, stack, architecture — or an existing repo for the AI to analyze |
| Create/update spec for a feature | Description of the feature to build |
| Implement code from spec | Feature-slug name (spec directory already exists) |
| Fix bug / small CR / small feature (Quick Flow) | Describe the bug/CR/feature — AI drafts a single plan file for your approval |
| Extremely small change (Vibe code) | Describe the change — AI edits directly, no documentation files |

---

## Output

### Steering (project-level)

```
context/steering/
├── product.md      # Domain, entity, business rules, glossary
├── tech.md         # Stack, coding standards, forbidden patterns
└── structure.md    # Architecture, directories, dependency rules
```

### Spec (feature-level)

```
context/specs/<feature-slug>/
├── requirements.md   # What & why
├── design.md         # How
└── tasks.md          # Implementation order
```

### Implementation

Code is written following `tasks.md`, with checkboxes ticked `[x]` as each task is completed. After coding, the AI runs a **Quality Gate** per `references/code-criteria.md` before reporting completion.

---

## Activation & Usage

### Activation

**Method 1 (primary):** Type `/aidlc-workflow` to activate the skill directly, then describe your request:

```text
/aidlc-workflow
Create steering for this project. Stack: NestJS, PostgreSQL, React.
```

**Method 2:** Prompt directly — if the content contains trigger keywords (like "create steering", "create spec", "implement", "fix bug"), the rule `aidlc-workflow-trigger` will automatically detect and invoke the skill. The AI identifies the appropriate flow.

### Steering Flow

**Minimum input:** Project overview + tech stack (or an existing repo for AI to analyze).

```text
Create steering for this project.
- Product: Order management system for F&B chain
- Actors: Admin, Staff, Customer
- Stack: NestJS, PostgreSQL, React, Redis
...
```

Or attach a PRD/overview document if available, with: "Create steering based on this document."

**Pipeline:** `product.md` → `tech.md` → `structure.md` (each step pauses for your confirmation)

### Spec Flow

**Minimum input:** High-level requirement of the feature — describe what needs to be done, for whom, and the expected outcome.

```text
Create spec for the user-auth feature.
- User can register with email/password
- Email verification via OTP
- Login returns JWT, refresh token
- Forgot password via email reset link
- Admin can lock/unlock accounts
```

Or attach an existing requirement/brief file, with: "Create spec based on this document."

**Pipeline:** `requirements.md` → `design.md` → `tasks.md` (each step pauses for your confirmation)

### Implementation from existing spec

**Minimum input:** Feature-slug name with an existing spec.

```text
Implement tasks for feature user-auth.
```

The AI reads steering + spec then codes following `tasks.md` top-to-bottom.

### Quick Flow (small tasks)

For bugs, small change requests, or small new features without an existing spec. The AI drafts a **single plan file** (`fixbug-{bug}.md` / `cr-{cr}.md` / `plan.md`) in the spec directory, then pauses for your approval before coding.

```text
Fix bug: the "Save" button on the profile screen doesn't work when email is empty.
```

If the actual scope is larger than expected (touching schema, multiple modules, new business flows...), the AI will suggest escalating to Spec Flow.

### Vibe code (light changes)

For extremely small, low-risk changes (copy/label edits, single config, rename, add log, small isolated helper) with scope ≤ 2 files and ≤ ~20 lines, no DB/API/business flow impact. The AI edits directly, no documentation files created.

### General Process

1. Send a prompt with sufficient context (description or attached document)
2. AI creates a draft → you review
3. Confirm or request changes
4. AI proceeds to the next step (gating at each step)
5. Repeat until complete

---

## Usage Tips

- Steering should be done before Spec — steering is the "contract" that keeps AI consistent across the project
- Extremely small changes (copy/config/rename) → Vibe code, AI edits directly; small tasks (bug/CR/small feature) → Quick Flow with a single plan file
- You can request the AI to create all 3 steering files at once (one-shot draft) and review later
- Templates are available in `templates/` — the AI uses them automatically, you don't need to worry about them
