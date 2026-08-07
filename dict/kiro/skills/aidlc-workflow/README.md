# aidlc-workflow

A unified skill for creating **steering** (project-level AI guidance) and **spec** (feature-level design). The AI automatically detects your intent and routes to the correct flow.

---

## Input

| What you want to do | Input required |
|---|---|
| Create/update steering (product, tech, structure) | Project description, stack, architecture — or an existing repo for AI to analyze |
| Create/update spec for a feature | Description of the feature to build |
| Implement code from spec | Feature-slug name (spec directory must already exist) |

---

## Output

### Steering (project-level)

```text
context/steering/
├── product.md      # Domain, entities, business rules, glossary
├── tech.md         # Stack, coding standards, forbidden patterns
└── structure.md    # Architecture, directories, dependency rules
```

### Spec (feature-level)

```text
context/specs/<feature-slug>/
├── requirements.md   # What & why
├── design.md         # How
└── tasks.md          # In what order
```

### Implementation

Code is written following `tasks.md`, checkboxes are ticked `[x]` as each task is completed. After coding, the AI runs a **Quality Gate** against `references/code-checklist.md` — fixing code until the checklist passes before reporting completion.

---

## Activation & Usage

### Activation

**Method 1 (primary):** Type `/aidlc-workflow` to activate the skill directly, then describe your request:

```text
/aidlc-workflow
Create steering for this project. Stack: NestJS, PostgreSQL, React.
```

**Method 2:** Prompt directly — if the content contains trigger keywords (like "create steering", "create spec", "implement"), the `aidlc-workflow-trigger` rule will automatically detect and invoke the skill. The AI identifies the appropriate flow.

### Steering Flow

**Minimum input:** Project overview + tech stack (or an existing repo for AI to analyze).

```text
Create steering for this project.
- Product: Order management system for an F&B chain
- Actors: Admin, Staff, Customer
- Stack: NestJS, PostgreSQL, React, Redis
...
```

Or attach a PRD/overview document and say: "Create steering based on this document."

**Pipeline:** `product.md` → `tech.md` → `structure.md` (each step pauses for your confirmation)

### Spec Flow

**Minimum input:** High-level requirements for the feature — describe what needs to be done, for whom, and the expected outcome.

```text
Create spec for the user-auth feature.
- Users can register with email/password
- Email verification via OTP
- Login returns JWT and refresh token
- Forgot password via email reset link
- Admin can lock/unlock accounts
```

Or attach an existing requirement/brief file and say: "Create spec based on this document."

**Pipeline:** `requirements.md` → `design.md` → `tasks.md` (each step pauses for your confirmation)

### Implementing from an Existing Spec

**Minimum input:** Feature-slug name with an existing spec.

```text
Implement tasks for the user-auth feature.
```

The AI reads steering + spec then codes following `tasks.md` top to bottom.

### General Workflow

1. Send a prompt with sufficient context (description or attached documents)
2. AI creates a draft → you review
3. Confirm or request changes
4. AI proceeds to the next step (review gate at each step)
5. Repeat until complete

---

## Tips

- Do steering before spec — steering is the "contract" that keeps AI consistent across the project
- Small changes (copy/config/validation) don't need a spec — AI will ask you to confirm
- You can request all 3 steering files at once (one-shot draft) and review afterward
- Templates are in `templates/` — AI uses them automatically, no action needed from you
