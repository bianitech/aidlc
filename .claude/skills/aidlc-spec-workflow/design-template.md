# design.md — Feature Detail Design

> **How to use this file:**
>
> - Input: approved `requirements.md` plus steering files (`product.md`, `tech.md`, `structure.md`).
> - Read in order: requirements, `product.md` Entity Map and Global Business Rules, `structure.md` placement rules, `tech.md` stack.
> - Every decision must trace to `FR-XXX`, `BR-XXX`, or `GBR-XXX`.
> - If the design needs to break steering for naming/stack/folder/security/coding standards, stop and ask.
> - Scale to complexity; keep only sections backed by requirements or steering.

---

## Meta `[OPTIONAL]`

```text
Feature name:   [must match requirements.md]
Feature ID:     [FEAT-XXX]
Requirements:   [path/link]
Created:        [YYYY-MM-DD]
Status:         [ ] Draft  [ ] Reviewed  [ ] Approved
```

---

## 1. Design Overview `[REQUIRED]`

**Approach:** [3-5 sentences describing the technical approach]

**Main modules / files to change:**

| File / Module | Change type | Reason |
| ------------- | ----------- | ------ |
|               | New / Modified / Deleted | |

**Decisions & trade-offs:**

| Decision | Reason | Alternatives rejected |
| -------- | ------ | --------------------- |
|          |        |                       |

---

## 2. Data Design `[REQUIRED if database changes]`

Before designing schema, check `product.md` Entity Map for entity names, lifecycle states, and relationships. Attribute details belong in this feature spec.

### Database Changes

```sql
-- Refs: FR-XXX, BR-XXX, GBR-XXX
CREATE TABLE [table_name] (
  id UUID PRIMARY KEY
);
```

### Migration

```text
Location: [path from structure.md Section 6]
Rollback: [rollback plan]
```

### Technical Validation

| Field | Schema rule | Error code | HTTP status |
| ----- | ----------- | ---------- | ----------- |
|       |             |            |             |

---

## 3. API Design `[REQUIRED if feature has API]`

Use naming and placement conventions from `structure.md` Section 6.

### `[METHOD] /[resource]`

**Refs:** FR-XXX
**Auth:** Required / Public / Role-based
**Description:**

**Request:**

```typescript
{
  field: "type"
}
```

**Response:**

```json
{
  "success": true,
  "data": {}
}
```

**Error Cases:**

| Condition | HTTP Status | Error Code |
| --------- | ----------- | ---------- |
|           |             |            |

---

## 4. Business Logic `[REQUIRED]`

Use pseudo-code or step-by-step flow. Do not leave behavior ambiguous.

### Flow: [flow name]

**Refs:** US-XXX, FR-XXX, BR-XXX, GBR-XXX

```text
INPUT: [params]

STEP 1: Validate input
  - Check [BR-XXX or GBR-XXX] -> if fail, throw [ErrorCode]

STEP 2: Execute business logic
  - IF [condition] THEN [action]

STEP 3: Persist / side effects

STEP 4: Return result

EXCEPTION PATHS:
  - [condition] -> [error code] -> [status/result]
```

---

## 5. Module / Component Design `[REQUIRED]`

List only files/components required by this feature.

### Files to Create / Modify

```text
[path]  [New / Modified]  [reason]
```

### Interfaces

```text
methodName(input) -> output
Refs: FR-XXX
Side effects: [if any]
```

### UI Component Tree `[OPTIONAL]`

```text
[Parent]
└── [Child]
```

---

## 6. Error Handling `[REQUIRED]`

Use the project's standard error format if one exists; otherwise use the format defined in this design.

| Error Code | Status / Result | Cause | Handling |
| ---------- | --------------- | ----- | -------- |
|            |                 |       |          |

---

## 7. Security Considerations `[REQUIRED]`

If no feature-specific security concerns exist, write: `No additional security requirements beyond tech.md standards.`

- Auth required:
- Roles allowed:
- Data ownership rule:
- Inputs validated:
- Sensitive fields not logged:

---

## 8. Performance Considerations `[OPTIONAL]`

Only include feature-specific performance concerns.

---

## 9. Testing Strategy `[OPTIONAL]`

| Test case | Input | Expected output | Refs |
| --------- | ----- | --------------- | ---- |
|           |       |                 | FR-XXX |

---

## 10. Integration Points `[OPTIONAL]`

| System / Event | Direction | Contract | Retry / timeout |
| -------------- | --------- | -------- | --------------- |
|                |           |          |                 |

---

## 11. Open Questions `[REQUIRED]`

Write `None.` when resolved.

-
