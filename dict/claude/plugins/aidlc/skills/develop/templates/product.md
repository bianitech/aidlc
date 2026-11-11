---
name: product-{project name, kebab-case}
version: 1.0.0
description: {One-sentence summary of what the product/project is — do not repeat Section 1 Product Overview content}
based-on: {Document path / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# product.md — Domain & Business Knowledge

> **Agent Instructions:**
>
> - Read this file **first**, before writing business logic, naming entities, or implementing flows.
> - This is the **source of truth** for approved domain language. When conflicting with existing code/documentation → stop, report the mismatch, do not pick a winner.
> - Encounter a term not in **Section 3 (Glossary)** → stop and ask, do not infer.
> - When naming modules, folders, classes → use the exact terms from **Section 3 (Glossary)**, cross-reference with `structure.md`.
> - This file describes **WHAT** (domain, entities, general rules) — **HOW** to implement each feature is in spec files (`requirements.md` → `design.md` → `tasks.md`). Do not look for step-by-step instructions here.
> - This file belongs to one project (`{steering_dir}/{project}/`). Terms and `GBR-XXX` shared by several projects live in `overview.md` — reference them, do not redefine.
> - Global business rules in this file use IDs `GBR-XXX`. Feature specs express feature-specific rules as acceptance criteria (EARS) and only reference `GBR-XXX`, without duplicating.
> - `[REQUIRED]` = must be filled completely. `[OPTIONAL]` = only fill when applicable.

---

## 1. Product Overview `[REQUIRED]`

<!--
3–5 sentences. Goal: AI understands the "big picture" — what the product does, for whom, why it exists.
Do not list features, do not include implementation details.
-->

**Product:** <!-- Name -->

**Description:** <!-- What it does, for whom, why it exists -->

**Problem statement:** <!-- Specific problem being solved -->

**Philosophy / Core values:** <!-- Design principles / measurable values -->

---

## 2. Actors `[REQUIRED]`

<!--
List who interacts with the system and their general permissions.
Do not include detailed access control rules (those belong in auth spec for each feature).
-->

| Actor | Description | General permissions | Cannot do |
| ----- | ----------- | ------------------- | --------- |
|       |             |                     |           |

---

## 3. Ubiquitous Language & Glossary `[REQUIRED]`

<!--
This is the MOST IMPORTANT section.
AI MUST use these exact terms in: variable names, class names, function names, API endpoints, DB columns.
- Use English for code identifiers, Vietnamese for descriptions.
- When multiple terms exist → pick one canonical term, list banned aliases in the last column.
-->

### Canonical Terms

| Term (EN) | Meaning | Short definition | Banned aliases |
| --------- | ------- | --------------- | -------------- |
|           |         |                 |                |

### Forbidden Terms

| Forbidden term | Use instead | Reason |
| -------------- | ----------- | ------ |
|                |             |        |

---

## 4. Domain Scope `[REQUIRED]`

<!--
Define clear boundaries so AI does not add features outside scope.
List external integrations so AI knows boundaries when calling/receiving data from other systems.
-->

**In-scope** — this system is responsible for:
-

**Out-of-scope** — this system does NOT handle:
-

**External integrations:** *(remove if none)*

| System | Role | Interaction direction |
| ------ | ---- | -------------------- |
|        |      |                      |

---

## 5. Entity Map `[REQUIRED]`

<!--
Goal: AI knows which entities exist, how they relate, and which states are valid.
This is a HIGH-LEVEL domain map — not a DB schema, not a per-feature design.

Only include:
✅ Entity name + short description (1 sentence)
✅ State lifecycle if entity has states (draft / active / archived...)
✅ Relationships and cardinality between entities

Do NOT include here:
❌ Detailed attribute tables → belong in DB schema / feature spec
❌ Detailed transition rules (who can transition which state, conditions) → belong in feature spec
❌ Per-attribute validation rules → belong in feature spec
❌ Business rules specific to 1 feature → belong in Section 6 only when rule spans multiple features
-->

### Entities

| Entity | Description | States (if any) |
| ------ | ----------- | --------------- |
|        |             |                 |

### Relationships

<!--
Use concise ERD notation or a table.
-->

| Relationship | Cardinality | Notes |
| ------------ | ----------- | ----- |
|              |             |       |

---

## 6. Global Business Rules `[OPTIONAL]`

<!--
Only include rules that apply ACROSS multiple features — rules AI needs to remember in ALL contexts.
Each rule must have a stable ID `GBR-XXX`.
Feature specs in `{specs_dir}/{spec}/details/{detail}/` express feature-specific rules as acceptance criteria (EARS) and reference `GBR-XXX` when needed.

Correct examples: "All entities must have createdBy and updatedBy", "Soft delete applies system-wide"
Wrong examples: "Email must be unique when registering" (belongs in auth spec), "Order cannot be cancelled after SHIPPED" (belongs in order spec)

If a rule only applies to 1 feature → put it in that feature's spec, not here.
-->

| ID | Rule | Applies to | Feature specs reference |
| -- | ---- | ---------- | ----------------------- |
| GBR-001 |      |            |                         |

---

## 7. Core Business Flows `[OPTIONAL]`

<!--
Only fill when a flow is important at the PROJECT-WIDE level — AI needs to know it EXISTS so it doesn't invent a different flow.

Conditions for including here:
✅ Flow spans multiple modules (AI needs to know boundaries between modules)
✅ Flow has special preconditions AI needs to remember across all features

Do NOT include here:
❌ Step-by-step of the flow → belongs in design.md in that feature's spec
❌ Detailed happy path / exception paths → belongs in design.md in that feature's spec
❌ Flow only related to 1 feature → belongs in that feature's spec, not here

The "Spec" column points to the spec file where flow details are fully described.
-->

| Flow | Actor | Trigger | Outcome | Spec |
| ---- | ----- | ------- | ------- | ---- |
|      |       |         |         |      |

---

## 8. Open Questions `[REQUIRED]`

<!--
Questions needing user confirmation before considering product.md as approved.
If none remain: write "None."
-->

-
