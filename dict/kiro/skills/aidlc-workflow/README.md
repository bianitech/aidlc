# aidlc-workflow

A unified skill for creating **steering** (project-level AI guidance) and **spec** (feature-level design). The AI automatically detects your intent and runs the right flow.

---

## Input

| What you want to do | Input to provide |
|---|---|
| Create/update steering (product, tech, structure) | Project description, stack, architecture — or an existing repo for the AI to analyze |
| Create/update a spec for a feature | Description of the feature to build |
| Implement code from a spec | Feature-slug name (spec folder already exists) |

---

## Output

### Steering (project level)

```
context/steering/
├── product.md      # Domain, entities, business rules, terminology
├── tech.md         # Stack, coding standards, forbidden patterns
└── structure.md    # Architecture, directories, dependency rules
```

### Spec (feature level)

```
context/specs/<feature-slug>/
├── requirements.md   # What & why
├── design.md          # How
└── tasks.md           # Implementation order
```

### Implementation

Code is written following `tasks.md`, with checkboxes ticked `[x]` as each task completes. After coding, the AI automatically runs a **Quality Gate** against `references/code-checklist.md` — fixing code until the checklist passes before reporting completion.

---

## How to activate & use

### Activation

**Method 1 (primary):** Type `/aidlc-workflow` to activate the skill directly, then describe your request:

```text
/aidlc-workflow
Create steering for this project. Stack: NestJS, PostgreSQL, React.
```

**Method 2:** Direct prompt — if the content contains trigger keywords (like "create steering", "create spec", "implement"), the `aidlc-workflow-trigger` rule will automatically detect it and invoke the skill. The AI identifies the appropriate flow on its own.

### Steering Flow

**Minimum input:** Project overview + tech stack (or an existing repo for the AI to analyze).

```text
Create steering for this project.
- Product: Order management system for an F&B chain
- Actors: Admin, Staff, Customer
- Stack: NestJS, PostgreSQL, React, Redis
...
```

Or attach a PRD/overview document if available, with the note: "Create steering based on this document."

**Pipeline:** `product.md` → `tech.md` → `structure.md` (each step pauses for your confirmation)

### Spec Flow

**Minimum input:** A high-level feature requirement — describing what needs to be built, for whom, and the desired outcome.

```text
Create a spec for the user-auth feature.
- User can register with email/password
- Email verification via OTP
- Login returns a JWT and refresh token
- Password reset via email link
- Admin can lock/unlock accounts
```

Or attach an existing requirement/brief file, with the note: "Create a spec based on this document."

**Pipeline:** `requirements.md` → `design.md` → `tasks.md` (each step pauses for your confirmation)

### Implementing from an existing spec

**Minimum input:** The feature-slug name that already has a spec.

```text
Implement the tasks for the user-auth feature.
```

The AI reads steering + spec and then codes according to `tasks.md` from top to bottom.

### General workflow

1. Send a prompt with sufficient context (description or attached document)
2. The AI generates a draft → you review it
3. Confirm or request changes
4. The AI moves to the next step (approval gate at each step)
5. Repeat until complete

---

## Usage tips

- Steering should come before Spec — steering is the "contract" that keeps the AI consistent throughout the project
- Small changes (copy/config/validation) don't need a spec — the AI will ask you to confirm
- You can ask the AI to draft all 3 steering files at once (one-shot draft) and review afterward
- Templates are already available in `templates/` — the AI uses them automatically, no need to worry about them
