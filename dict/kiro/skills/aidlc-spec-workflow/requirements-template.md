# requirements.md — Feature Requirements

> **How to use this file:**
>
> - **Developer:** Write a short brief in Section 1, then ask AI to expand the full file.
> - **AI generating this file:** Read steering before writing:
>   - `product.md` Section 2 (Actors): use approved personas.
>   - `product.md` Section 3 (Glossary): use canonical terms.
>   - `product.md` Section 6 (Global Business Rules): reference `GBR-XXX`, do not duplicate.
>   - `structure.md` Section 0 (Project Type): fill interface requirements appropriately.
> - Feature-specific business rules use `BR-XXX`; global steering rules are referenced as `GBR-XXX`.
> - Scale to feature complexity; do not create data/API/NFR content when the feature does not touch those areas.
> - Required sections must be complete before creating `design.md`.

---

## Meta `[OPTIONAL]`

```text
Feature name:   [short feature name]
Feature ID:     [FEAT-XXX]
Created:        [YYYY-MM-DD]
Status:         [ ] Draft  [ ] Reviewed  [ ] Approved
Refs:           [ticket / Notion / Jira link]
```

---

## 1. Brief (Developer Input) `[OPTIONAL]`

**Goal:**

**Users involved:**

**Short description:**

**Known constraints / edge cases:**

---

## 2. Scope `[REQUIRED]`

### In-scope

-

### Out-of-scope

-

---

## 3. User Stories `[REQUIRED]`

### US-001: [Story name]

**As a** [persona from product.md]
**I want to** [specific action]
**So that** [value]

**Acceptance Criteria:**

```gherkin
GIVEN [initial state]
WHEN  [action]
THEN  [expected result]
```

---

## 4. Functional Requirements `[REQUIRED]`

| FR ID | Description | Input | Output | Rules |
| ----- | ----------- | ----- | ------ | ----- |
| FR-001 |             |       |        | BR-XXX, GBR-XXX |

---

## 5. Business Rules `[REQUIRED]`

### Feature-specific Rules

| Rule ID | Description | Type | Applies to |
| ------- | ----------- | ---- | ---------- |
| BR-001 |             | HARD / SOFT | |

### Global Rule References

| GBR ID | How it applies in this feature | Refs |
| ------ | ------------------------------ | ---- |
| GBR-001 |                                | FR-XXX |

---

## 6. Data Requirements `[REQUIRED]`

If the feature does not read/write/change data, write: `No data requirement changes.`

### Related Entities

| Entity | New / Existing | Change |
| ------ | -------------- | ------ |
|        |                |        |

### Business-level Data Validation

| Field | Rule | User-facing error message |
| ----- | ---- | ------------------------- |
|       |      |                           |

### Data Lifecycle

- Created when:
- Expires / archives when:
- Hard-deleted when:

---

## 7. Interface Requirements `[OPTIONAL]`

### UI Requirements

-

### External API / Integrations

| System | Purpose | Direction |
| ------ | ------- | --------- |
|        |         |           |

---

## 8. Non-Functional Requirements `[OPTIONAL]`

Only include NFRs specific to this feature. Project-wide NFRs belong in steering.

| NFR | Requirement | Measurement |
| --- | ----------- | ----------- |
|     |             |             |

---

## 9. Acceptance Criteria Summary `[REQUIRED]`

| Story | Acceptance criterion | Verify |
| ----- | -------------------- | ------ |
| US-001 |                      |        |

---

## 10. Open Questions `[REQUIRED]`

Write `None.` when resolved.

-
