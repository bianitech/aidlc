---
name: product-{project name, kebab-case}
version: 1.0.0
description: {1-sentence summary of what the product/project is — don't repeat the content of Section 1 Product Overview}
based-on: {document path / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# product.md — Domain & Business Knowledge

> **Agent Instructions:**
>
> - Read this file **first**, before writing business logic, naming entities, or implementing a flow.
> - This is the **source of truth** for the approved domain language. On conflict with existing code/documentation → stop, report the mismatch, don't pick a winner unilaterally.
> - Encountering a term not in **Section 3 (Glossary)** → stop and ask, don't infer it yourself.
> - When naming modules, folders, classes → use the exact term from **Section 3 (Glossary)**, cross-checked with `structure.md`.
> - This file describes **WHAT** (domain, entities, general rules) — **HOW** to implement each feature is in the spec (`requirements.md` → `design.md` → `tasks.md`). Don't look for step-by-step instructions here.
> - Global business rules in this file use ID `GBR-XXX`. Feature specs express feature-specific rules as acceptance criteria (EARS) and only reference `GBR-XXX`, without duplicating them.
> - `[REQUIRED]` = must be fully filled in. `[OPTIONAL]` = fill in only if applicable.

---

## 1. Product Overview `[REQUIRED]`

<!--
3-5 sentences. Goal: the AI understands the "big picture" — what the product does, for whom, and why it exists.
Don't write a feature list, don't write implementation detail.
-->

**Product:** <!-- Name -->

**Description:** <!-- What the product does, for whom, why it exists -->

**Problem statement:** <!-- The specific problem being solved -->

**Philosophy / Core values:** <!-- Design principles / measurable values -->

---

## 2. Actors `[REQUIRED]`

<!--
List who interacts with the system and their general permissions.
Don't write detailed access control rules (belongs to each feature's auth spec).
-->

| Actor | Description | General permissions | Not allowed to do |
| ----- | ----- | ------------------- | -------------- |
|       |       |                     |                |

---

## 3. Ubiquitous Language & Glossary `[REQUIRED]`

<!--
This is the MOST IMPORTANT section.
The AI MUST use these exact terms in: variable names, class names, function names, API endpoints, DB columns.
- Use English for code identifiers, and the primary spoken language for descriptions.
- When there are multiple ways to say something → pick one canonical term, list forbidden aliases in the last column.
-->

### Canonical Terms

| Term (EN) | Meaning | Short definition | Forbidden alias |
| --------- | ---------- | --------------- | ------------ |
|           |            |                 |              |

### Forbidden Terms

| Forbidden term | Use instead | Reason |
| --------- | -------------- | ----- |
|           |                |       |

---

## 4. Domain Scope `[REQUIRED]`

<!--
Define clear boundaries so the AI doesn't add features outside the scope.
Note external integrations so the AI knows the boundary when calling/receiving data from other systems.
-->

**In-scope** — this system is responsible for:
-

**Out-of-scope** — this system does NOT do:
-

**External integrations:** *(remove if none)*

| System | Role | Interaction direction |
| -------- | ------- | --------------- |
|          |         |                 |

---

## 5. Entity Map `[REQUIRED]`

<!--
Goal: the AI knows which entities exist, how they relate to each other, and which states are valid.
This is a HIGH-LEVEL domain map — not a DB schema, not a per-feature design.

Only write:
✅ Entity name + short description (1 sentence)
✅ State lifecycle if the entity has state (draft / active / archived...)
✅ Relationship and cardinality between entities

Don't write here:
❌ Detailed attribute table → belongs to DB schema / feature spec
❌ Detailed transition rules (who can transition to which state, under what conditions) → belongs to feature spec
❌ Per-attribute validation rules → belongs to feature spec
❌ Feature-specific business rules → belongs in Section 6 only if the rule spans multiple features
-->

### Entities

| Entity | Description | States (if any) |
| ------ | ----- | --------------- |
|        |       |                 |

### Relationships

<!--
Use short ERD notation or a table.
-->

| Relationship | Cardinality | Notes |
| ------------ | ----------- | ------- |
|              |             |         |

---

## 6. Global Business Rules `[OPTIONAL]`

<!--
Only record rules here that apply ACROSS multiple features — rules the AI needs to remember in EVERY context.
Each rule must have a stable ID `GBR-XXX`.
Feature specs in context/specs express feature-specific rules as acceptance criteria (EARS) and reference `GBR-XXX` when needed.

Good example: "Every entity must have createdBy and updatedBy", "Soft delete applies system-wide"
Bad example: "Email must be unique on registration" (belongs to auth spec), "Order cannot be cancelled after SHIPPED" (belongs to order spec)

If a rule only applies to 1 feature → record it in that feature's spec, not here.
-->

| ID | Rule | Applies to | Feature specs reference |
| -- | ---- | ---------- | ----------------------- |
| GBR-001 |      |            |                         |

---

## 7. Core Business Flows `[OPTIONAL]`

<!--
Only fill in when a flow is important at the WHOLE-PROJECT level — the AI needs to know it EXISTS so it doesn't invent a different flow.

Conditions to record here:
✅ Flow spans multiple modules (the AI needs to know the boundary between modules)
✅ Flow has a special precondition the AI needs to remember across all features

Don't write here:
❌ Step-by-step of the flow → belongs to design.md in that feature's spec
❌ Detailed happy path / exception path → belongs to design.md in that feature's spec
❌ Flow relevant to only 1 feature → belongs to that feature's spec, not here

The "Spec" column points to the spec file where the flow's full detail is described.
-->

| Flow | Actor | Trigger | Outcome | Spec |
| ---- | ----- | ------- | ------- | ---- |
|      |       |         |         |      |

---

## 8. Open Questions `[REQUIRED]`

<!--
Record questions needing user confirmation before product.md is considered approved.
If there are none: write "None."
-->

-
