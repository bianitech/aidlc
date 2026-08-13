---
name: design-{feature-slug}
version: 1.0.0
description: {1-sentence summary of the feature's technical approach — don't repeat the content of Section 1 Design Overview}
based-on: {document path / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# design.md — Feature Detail Design

> **How to use this file:**
> 
> - **Input:** `requirements.md` (approved) + steering files (`product.md`, `tech.md`, `structure.md`).
> - **AI generating this file:** Read in this order before writing:
>   1. `requirements.md` — understand WHAT needs to be built
>   2. `product.md` Section 5 (Entity Map) — cross-check entity names, lifecycle state, and relationships before designing schema; detailed attributes come from the feature's requirements/design
>   3. `product.md` Section 6 (Global Business Rules) — enforce the `GBR-XXX` referenced by requirements correctly
>   4. `structure.md` Section 6 (File Placement Rules) — place files correctly per project type
>   5. `tech.md` Section 1 (Tech Stack) — use the right DB, ORM, framework when writing schema and API
> - **AI generating this file:** Every design decision must trace to `Requirement N`, `GBR-XXX`, or an upstream ID that the requirement references (e.g.: `SRS:FR-03`). Don't add scope not in the requirements.
> - **AI generating this file:** If the design needs to break steering on naming/stack/folder/security/coding standards, stop and ask the user first.
> - **AI generating this file:** Scale to complexity. A small feature uses a minimal design; keep only sections with evidence from requirements or steering.
> - **AI reading this file (when executing tasks):** This is the source of truth for HOW. Implement exactly per spec — don't invent a different solution unless the spec isn't feasible, and note it clearly.
> - **`[REQUIRED]` sections:** Must be filled in before creating `tasks.md`.
> - **`[OPTIONAL]` sections:** Remove if not applicable.

---

## Meta `[OPTIONAL]`

```
Feature name:   [Must match requirements.md]
Requirements:   [Link / path to requirements.md]
Created:        [YYYY-MM-DD]
Status:         [ ] Draft  [ ] Reviewed  [ ] Approved
```

---

## 1. Design Overview `[REQUIRED]`

<!--
Short description of the overall technical approach.
The agent reads this section first to understand the "big picture" before reading details.
Must answer: what is being implemented, following which pattern, and why this approach was chosen.
-->

**Approach:** <!-- 3-5 sentences describing the overall technical solution, naming the main modules/layers it touches -->

<!-- The concrete file list (new/modified) is only listed in Section 5 — don't repeat it here. -->

**Decisions & trade-offs:**

<!-- Record important design decisions and rationale — the agent must not change these decisions on its own -->

| Decision | Rationale | Alternatives rejected |
| ---------- | ----- | ---------------------- |
|            |       |                         |

---

## 2. Data Design `[REQUIRED if the feature has a Database]`

<!--
Concrete schema — the agent implements exactly per this spec.
Before writing the schema: cross-check with product.md Section 5 (Entity Map) — use the correct entity names, lifecycle states, and relationships; detailed attributes belong to the feature's requirements/design.
Name migration files per the convention in structure.md Section 6 (File Placement Rules).
-->

### Database Changes

#### New Tables

```sql
-- [table_name]
-- Refs: Requirement N, GBR-XXX
CREATE TABLE [table_name] (
  id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  -- [column]  [type]  [constraints]  -- [description]
  created_at  TIMESTAMP NOT NULL DEFAULT NOW(),
  updated_at  TIMESTAMP NOT NULL DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_[table]_[column] ON [table_name]([column]);
```

#### Modified Tables

```sql
-- Add/modify columns on an existing table
-- Refs: Requirement N
ALTER TABLE [table_name]
  ADD COLUMN [column] [type] [constraints];
```

#### Migration File

```
Location:  src/database/migrations/[timestamp]_[description].ts
Rollback:  [Describe how to roll back if the migration fails]
```

### Data Validation (Technical)

<!--
Technical-level validation — implemented in the DTO/schema.
Business-level validation is already in the acceptance criteria of requirements.md Section 4 (Requirements).
-->

| Field | Schema rule | Error code | HTTP status |
| ----- | ----------- | ---------- | ----------- |
|       |             |            |             |

---

## 3. API Design `[REQUIRED if the feature has an API]`

<!--
Spec detailed enough for the agent to implement without guessing.
Use the correct naming convention from structure.md Section 6.
-->

### Endpoints

---

#### `[METHOD] /[resource]`

**Refs:** Requirement N  
**Auth:** [Required / Public / Role-based: admin]  
**Description:** [Short description]

**Request:**

```typescript
// Headers
Authorization: Bearer <token>    // if required
Content-Type: application/json

// Params (if any)
:id  string  UUID

// Query (if any)
page?     number   default: 1
pageSize? number   default: 20, max: 100

// Body (if any)
{
  field:    type    // [required/optional] — description
}
```

**Response:**

```typescript
// 200 OK / 201 Created
{
  "success": true,
  "data": {
    // returned fields
  }
}

// 400 Bad Request
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "...",
    "details": [{ "field": "...", "message": "..." }]
  }
}
```

**Error Cases:** <!-- Only list Error Codes — see Section 6 (Error Handling) for HTTP status/cause detail -->

- `[ERROR_CODE]` <!-- add one line per error code applicable to this endpoint -->

<!-- If an endpoint has a special error case not yet in Section 6, add that case to the Section 6 table instead of creating a separate table here. -->

---

<!-- Repeat the block above for each endpoint -->

---

## 4. Business Logic `[REQUIRED]`

<!--
This is the most important section for the agent.
Describe in enough detail for the agent to implement correctly — not too abstract.
Use pseudo-code or step-by-step flow, not prose.
-->

### Flow: [Main flow name]

**Refs:** Requirement N <!-- list additional requirements if the flow serves multiple requirements -->

```
INPUT: [params]

STEP 1: [Validate input]
  - Check [Requirement N / GBR-XXX criterion] → if fail: throw [ErrorCode]
  - Check [Requirement N / GBR-XXX criterion] → if fail: throw [ErrorCode]

STEP 2: [Main business logic]
  - IF [condition] THEN [action]
  - ELSE [action]

STEP 3: [Persist data]
  - [DB operation]
  - [Side effects: emit event, send notification, etc.]

STEP 4: [Return]
  - Map to ResponseDto
  - Return

EXCEPTION PATHS: <!-- Only list Error Codes — see Section 6 for HTTP status/cause detail -->
  - [Condition] → [ErrorCode]
  - [Condition] → [ErrorCode]
```

---

<!-- Add other flows if any -->

### Decision Logic

<!--
Decisions with multiple branches — spell them out so the agent doesn't decide on its own.
-->

**[Decision name]:**

```
IF [condition A]
  → [result A]
ELSE IF [condition B]
  → [result B]
ELSE
  → [default result]
```

---

## 5. Module / Component Design `[REQUIRED]`

<!--
Specify which module/class/component needs to be created or modified, which method/prop, and what signature.
The agent uses this section to know where to implement — don't invent structure on your own.
Place files per structure.md (File Placement Rules).

Fill in based on the actual project type, delete blocks that don't apply:
  Backend/API  → Service Interface + Repository Interface
  Frontend SPA → Component Tree + Hook/Store Interface
  SSR          → Page/Layout + Server Action/Loader Interface
  Mobile       → Screen/Widget + ViewModel/Store Interface
  Desktop      → View/Panel + Controller/ViewModel Interface
-->

### Files to create / modify

#### New Files

```
[List new file paths — following the structure in structure.md]

Backend example:
  src/modules/[domain]/
  ├── [name].service.ts        ← New
  ├── [name].repository.ts     ← New
  └── dto/[action]-[name].dto.ts

Frontend example:
  src/features/[domain]/
  ├── components/[Name].tsx    ← New
  ├── hooks/use[Name].ts       ← New
  └── [name].store.ts          ← New / Modified

Mobile example:
  src/screens/[Domain]/
  ├── [Name]Screen.tsx         ← New
  ├── [Name]ViewModel.ts       ← New
  └── components/[Name]Card.tsx
```

#### Modified Files

```
[List existing files to be modified and why]
[path/to/file]  ← [Description of change: add method / add prop / modify logic]
```

---

### Service / Use Case Interface

<!--
Backend: Service class handling business logic
Frontend/Mobile: Custom hook, store action, use case, view model method
SSR: Server action, loader function
Fill in based on the actual language of the project.
-->

```
// [Name]Service / use[Name] / [Name]ViewModel
// Location: [path per structure.md]

// Refs: Requirement N
methodName(input):
  - Input:  [description of params]
  - Output: [description of return value / state change]
  - Side effects: [emit event / update store / navigate / etc.]

// Refs: Requirement N
anotherMethod(id):
  - Input:  [description]
  - Output: [description]
```

---

### Data Access Interface

<!--
Backend: Repository / DAO pattern
Frontend/Mobile: API client method, local DB query, cache layer
SSR: Data fetching function (getServerSideProps / loader / server component)
Remove this block if the feature has no separate data access layer.
-->

```
// [Name]Repository / [name]Api / [name]Query
// Location: [path per structure.md]

findById(id)      → [Entity | null]
findMany(filter)  → [[Entity], totalCount]
create(data)      → [Entity]
update(id, data)  → [Entity]
// Add / remove methods as actually needed
```

---

### UI Component Tree

<!--
Only fill in for Frontend / Mobile / Desktop / SSR.
Remove this block for pure Backend/API.
-->

```
[ParentScreen / PageComponent]
├── [ChildComponent A]          ← Props: [list main props]
│   └── [GrandchildComponent]  ← Props: [list main props]
├── [ChildComponent B]          ← Props: [list main props]
└── [SharedComponent]           ← Reused from [path]
```

**State & Props:**

| Component | Props (input) | Local state | Emits / Callbacks |
| --------- | ------------- | ----------- | ----------------- |
|           |               |             |                   |

---

## 6. Error Handling `[REQUIRED]`

<!--
SINGLE SOURCE OF TRUTH for every error code of this feature.
Section 3 (API) and Section 4 (Business Logic) only reference the Error Code from this
table — don't repeat HTTP status/cause. If a new error case arises while writing
Section 3/4, add that case to this table first, then reference it back.
Use the project's standard error format if it's already in tech.md or the codebase; if not, use the format in Section 3 of this file and note it clearly in the design.
-->

| Error Code                | HTTP Status | Cause                        | Handling          |
| ------------------------- | ----------- | ---------------------------------- | -------------- |
| `[ENTITY]_NOT_FOUND`      | 404         | Entity doesn't exist for the given ID | Throw AppError |
| `[ENTITY]_ALREADY_EXISTS` | 409         | Duplicate per unique constraint   | Throw AppError |
| `UNAUTHORIZED`            | 401         | Token missing/invalid              | Handled by guard    |
| `FORBIDDEN`               | 403         | Authenticated but no permission       | Throw AppError |
| `VALIDATION_ERROR`        | 400         | Invalid input                 | Handled by pipe     |
|                           |             |                                    |                |

---

## 7. Security Considerations `[REQUIRED]`

<!--
Spell this out so the agent doesn't miss security implementation.
If the feature has no special security concern, write "No additional security requirements beyond tech.md standards."
-->

### Authentication & Authorization

- **Auth required:** Yes / No
- **Roles allowed:** [list roles]
- **Data ownership rule:** [e.g. User can only access their own data]

### Input Security

- [ ] All inputs validated via DTO schema
- [ ] No raw SQL — use ORM parameterized queries
- [ ] File upload validation (if any): allowed types, max size
- [ ] Rate limiting required: Yes / No — [limit if Yes]

### Sensitive Data

<!-- Any fields that need encryption / masking? -->

- Fields requiring encryption: [list or "None"]
- Fields that must not be logged: [list or "None"]

---

## 8. Performance Considerations `[OPTIONAL]`

<!--
Remove this section if the feature has no special performance concern.
Only fill in if special handling is needed compared to the standard.
-->

### Expected bottlenecks

-

### Caching Strategy

```
Cache key:    [pattern]
Cache TTL:    [seconds]
Invalidate:   [when to invalidate the cache]
```

### Query Optimization

<!-- Queries needing optimization attention — indexes are already in Section 2 -->

-

---

## 9. Testing Strategy `[OPTIONAL]`

<!--
Spell out test cases to write so the agent (or dev) implements the right tests.
Unit testing is optional per the workflow, but the design must still note what to test.
-->

### Unit Test Cases (for the Service layer)

| Test case           | Input | Expected output  | Refs   |
| ------------------- | ----- | ---------------- | ------ |
| Happy path: [description] |       |                  | Requirement N |
| Error: [condition]  |       | AppError([code]) | Requirement N, GBR-XXX |
| Edge case: [description]  |       |                  |        |

### E2E Test Cases (for the API)

| Endpoint              | Scenario               | Expected HTTP        | Refs   |
| --------------------- | ---------------------- | --------------------- | ------ |
| `POST /[resource]`    | Valid input            | 201 + created object | Requirement N |
| `POST /[resource]`    | Missing required field | 400 VALIDATION_ERROR | Requirement N |
| `GET /[resource]/:id` | Non-existent ID        | 404 NOT_FOUND        |        |
| `GET /[resource]/:id` | Unauthorized           | 401                   |        |

---

## 10. Integration Points `[OPTIONAL]`

<!--
Remove this section if the feature doesn't integrate with an external system.
-->

### External Systems

| System | Endpoint | Method | Retry strategy | Timeout |
| ------ | -------- | ------ | -------------- | ------- |
|        |          |        |                |         |

### Events / Queues

<!-- If the feature emits or consumes events -->

| Event | Direction      | Payload | Trigger |
| ----- | -------------- | ------- | ------- |
|       | Emit / Consume |         |         |

---

## 11. Open Questions `[REQUIRED]`

<!--
Record questions that need user confirmation before design.md is considered approved.
If there are none: write "None."
-->

-
