# product.md — Domain & Business Knowledge

> **Agent Instructions:**
>
> - Read this file before writing business logic, naming entities, or implementing flows.
> - This is the approved source of truth for domain language. If it conflicts with code/docs, stop and report the mismatch.
> - Unknown terms must be clarified; do not invent names.
> - Use glossary terms for modules, folders, classes, APIs, and identifiers.
> - This file describes WHAT at project level. Feature HOW belongs in specs.
> - Global business rules use `GBR-XXX`; feature specs use `BR-XXX` and reference `GBR-XXX`.

---

## 1. Product Overview `[REQUIRED]`

**Product:**

**Description:**

**Problem statement:**

**Core principles / values:**

---

## 2. Actors `[REQUIRED]`

| Actor | Description | General permissions | Must not do |
| ----- | ----------- | ------------------- | ----------- |
|       |             |                     |             |

---

## 3. Ubiquitous Language & Glossary `[REQUIRED]`

### Canonical Terms

| Term (EN) | Meaning | Short definition | Forbidden aliases |
| --------- | ------- | ---------------- | ----------------- |
|           |         |                  |                   |

### Forbidden Terms

| Forbidden term | Use instead | Reason |
| -------------- | ----------- | ------ |
|                |             |        |

---

## 4. Domain Scope `[REQUIRED]`

**In-scope:**

-

**Out-of-scope:**

-

**External integrations:**

| System | Role | Direction |
| ------ | ---- | --------- |
|        |      |           |

---

## 5. Entity Map `[REQUIRED]`

High-level only: entity names, lifecycle states, and relationships. Do not include attribute tables, transition rules, validation rules, or feature-only business rules.

### Entities

| Entity | Description | States |
| ------ | ----------- | ------ |
|        |             |        |

### Relationships

| Relationship | Cardinality | Notes |
| ------------ | ----------- | ----- |
|              |             |       |

---

## 6. Global Business Rules `[OPTIONAL]`

Only rules that apply across multiple features. Use stable IDs `GBR-XXX`.

| ID | Rule | Applies to | Feature specs reference |
| -- | ---- | ---------- | ----------------------- |
| GBR-001 | | | |

---

## 7. Core Business Flows `[OPTIONAL]`

Only project-level flow awareness: name, actor, trigger, outcome, and spec link. Step-by-step flow details belong in feature `design.md`.

| Flow | Actor | Trigger | Outcome | Spec |
| ---- | ----- | ------- | ------- | ---- |
|      |       |         |         |      |

---

## 8. Open Questions `[REQUIRED]`

Write `None.` when resolved.

-
