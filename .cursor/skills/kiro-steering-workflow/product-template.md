# product.md — Domain & Business Knowledge

> **Agent Instructions:**
>
> - Read this file **first**, before writing business logic, naming entities, or implementing flows.
> - This is the **source of truth** for domain language. When there is a conflict between this file and code — this file wins.
> - If you encounter a term not found in **Section 3 (Glossary)** → stop and ask; do not infer on your own.
> - When naming modules, folders, classes → use the correct terms from **Section 3 (Glossary)**, cross-reference with `structure.md`.
> - This file describes **WHAT** (domain, entities, general rules) — **HOW** to implement each feature is in the spec (`requirements.md` → `design.md` → `tasks.md`). Do not look for step-by-step here.
> - `[REQUIRED]` = must be filled in completely. `[OPTIONAL]` = only fill in when applicable.

---

## 1. Product Overview `[REQUIRED]`

<!--
3–5 sentences. Goal: AI understands the "big picture" — what the product does, for whom, why it exists.
Do not list features; do not include implementation details.
-->

**Product:** <!-- Name -->

**Description:** <!-- What the product does, for whom, why it exists -->

**Problem statement:** <!-- The specific problem being solved -->

**Philosophy / Core values:** <!-- Design principles / measurable values -->

---

## 2. Actors `[REQUIRED]`

<!--
List who interacts with the system and their general permissions.
Do not record detailed access control rules here (those belong in each feature's auth spec).
-->

| Actor | Description | General permissions | Cannot do |
| ----- | ----------- | ------------------- | --------- |
|       |             |                     |           |

---

## 3. Ubiquitous Language & Glossary `[REQUIRED]`

<!--
This is the MOST IMPORTANT section.
AI MUST use these exact terms in: variable names, classes, functions, API endpoints, DB columns.
- Use English for code identifiers, native language for descriptions.
- When there are multiple ways to refer to something → choose one canonical term, record banned aliases in the last column.
-->

### Canonical Terms

| Term (EN) | Meaning | Short definition | Banned aliases |
| --------- | ------- | ---------------- | -------------- |
|           |         |                  |                |

### Forbidden Terms

| Forbidden term | Use instead | Reason |
| -------------- | ----------- | ------ |
|                |             |        |

---

## 4. Domain Scope `[REQUIRED]`

<!--
Define clear boundaries so AI does not add features outside scope.
Record external integrations so AI knows the boundary when calling/receiving data from other systems.
-->

**In-scope** — this system is responsible for:
-

**Out-of-scope** — this system does NOT do:
-

**External integrations:** *(omit if none)*

| System | Role | Direction |
| ------ | ---- | --------- |
|        |      |           |

---

## 5. Entity Map `[REQUIRED]`

<!--
Goal: AI knows which entities exist, how they relate to each other, and what states are valid.

Only record:
✅ Entity name + short description (1 sentence)
✅ Valid states (if the entity has a lifecycle)
✅ Relationships and cardinality

Do NOT record here:
❌ Detailed attribute tables → belongs in DB schema / feature spec
❌ Detailed transition rules → belongs in feature spec
❌ Per-entity business rules → belongs in Section 6 or feature spec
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

## 6. Cross-cutting Business Rules `[OPTIONAL]`

<!--
Only record rules here that apply ACROSS multiple features — rules that AI needs to remember in ALL contexts.

Correct examples: "All entities must have createdBy and updatedBy", "Soft delete applies system-wide"
Incorrect examples: "Email must be unique at registration" (belongs in auth spec), "Order cannot be cancelled after SHIPPED" (belongs in order spec)

If a rule only applies to 1 feature → record it in that feature's spec, not here.
-->

-

---

## 7. Core Business Flows `[OPTIONAL]`

<!--
Only fill in when:
- A flow is important and AI needs to know it EXISTS so it doesn't invent a different one
- A flow spans multiple modules — AI needs to know the boundary
- There is a special precondition AI needs to remember throughout

Do NOT record: step-by-step, happy path, exception path → those belong in design.md in the feature's spec.
-->

| Flow | Actor | Trigger | Result | Spec |
| ---- | ----- | ------- | ------ | ---- |
|      |       |         |        |      |
