# design.md — Feature Detail Design

> **How to use this file:**
>
> - **Input:** `requirements.md` (approved) + steering files (`product.md`, `tech.md`, `structure.md`).
> - **AI generating this file:** Read in this order before writing:
>   1. `requirements.md` — understand WHAT needs to be built
>   2. `product.md` Section 5 (Entity Map) — cross-reference entities/attributes before designing the schema; do not invent new names
>   3. `product.md` Section 6 (Business Rules) — enforce the correct BRs in the business logic flow
>   4. `structure.md` Section 6 (File Placement Rules) — place files in the correct location per project type
>   5. `tech.md` Section 1 (Tech Stack) — use the correct DB, ORM, framework when writing schema and API
> - **AI generating this file:** Every design decision must trace back to FR-XXX or BR-XXX. Do not add scope that is not in the requirements.
> - **AI reading this file (when executing tasks):** This is the source of truth for HOW. Implement exactly per spec — do not invent a different solution unless the spec is not feasible, and note it.
> - **`[REQUIRED]` sections:** Must be completed before creating `tasks.md`.
> - **`[OPTIONAL]` sections:** Skip if not applicable.

---

## Meta `[OPTIONAL]`

```
Feature name:   [Must match requirements.md]
Feature ID:     [FEAT-XXX — must match requirements.md]
Requirements:   [Link / path to requirements.md]
Created:        [YYYY-MM-DD]
Status:         [ ] Draft  [ ] Reviewed  [ ] Approved
```

---

## 1. Design Overview `[REQUIRED]`

<!--
Brief description of the overall technical approach.
Agent reads this section first to understand the "big picture" before reading the details.
Must answer: what is being implemented, following which pattern, and why this approach was chosen.
-->

**Approach:** <!-- 3–5 sentences describing the overall technical solution -->

**Main modules / files to change:**
| File / Module | Type of change | Reason |
|---------------|----------------|--------|
| | New / Modified / Deleted | |

**Decisions & trade-offs:**

<!-- Record important design decisions and rationale — the agent must not change these decisions on its own -->

| Decision | Reason | Discarded alternatives |
| -------- | ------ | ---------------------- |
|          |        |                        |

---

## 2. Data Design `[REQUIRED if feature has Database]`

<!--
Concrete schema — the agent implements exactly per this spec.
Before writing the schema: cross-reference with product.md Section 5 (Entity Map) — use the correct entity and attribute names already defined.
Name migration files according to the convention in structure.md Section 6 (File Placement Rules).
-->

### Database Changes

#### New Tables

```sql
-- [table_name]
-- Refs: FR-XXX, BR-XXX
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
-- Add/modify columns in existing table
-- Refs: FR-XXX
ALTER TABLE [table_name]
  ADD COLUMN [column] [type] [constraints];
```

#### Migration File

```
Location:  src/database/migrations/[timestamp]_[description].ts
Rollback:  [Describe how to rollback if migration fails]
```

### Data Validation (Technical)

<!--
Technical-level validation — implement in DTO/schema.
Business-level validation is already in requirements.md Section 5.
-->

| Field | Schema rule | Error code | HTTP status |
| ----- | ----------- | ---------- | ----------- |
|       |             |            |             |

---

## 3. API Design `[REQUIRED if feature has API]`

<!--
Complete spec so the agent can implement without guessing.
Use the correct naming convention from structure.md Section 7.
-->

### Endpoints

---

#### `[METHOD] /[resource]`

**Refs:** FR-XXX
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

**Error Cases:**
| Condition | HTTP Status | Error Code |
|-----------|-------------|------------|
| | | |

---

<!-- Repeat the block above for each endpoint -->

---

## 4. Business Logic `[REQUIRED]`

<!--
This is the most important section for the agent.
Describe in enough detail that the agent can implement correctly — not too abstract.
Use pseudo-code or step-by-step flow, not prose.
-->

### Flow: [Main flow name]

**Refs:** US-XXX, FR-XXX

```
INPUT: [params]

STEP 1: [Validate input]
  - Check [rule] → if fail: throw [ErrorCode]
  - Check [rule] → if fail: throw [ErrorCode]

STEP 2: [Main business logic]
  - IF [condition] THEN [action]
  - ELSE [action]

STEP 3: [Persist data]
  - [DB operation]
  - [Side effects: emit event, send notification, etc.]

STEP 4: [Return]
  - Map to ResponseDto
  - Return

EXCEPTION PATHS:
  - [Condition] → [Error code] → [HTTP status]
  - [Condition] → [Error code] → [HTTP status]
```

---

<!-- Add other flows if needed -->

### Decision Logic

<!--
Decisions with multiple branches — be explicit so the agent doesn't decide on its own.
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
Specify which modules/classes/components need to be created or modified, which methods/props, and their signatures.
Agent uses this section to know where to implement — do not invent structure.
Place files according to structure.md (File Placement Rules).

Fill in according to actual project type, remove inapplicable blocks:
  Backend/API  → Service Interface + Repository Interface
  Frontend SPA → Component Tree + Hook/Store Interface
  SSR          → Page/Layout + Server Action/Loader Interface
  Mobile       → Screen/Widget + ViewModel/Store Interface
  Desktop      → View/Panel + Controller/ViewModel Interface
-->

### Files to create / modify

#### New Files

```
[List paths of new files — following the structure in structure.md]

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
[List existing files to modify and why]
[path/to/file]  ← [Description of change: add method / add prop / modify logic]
```

---

### Service / Use Case Interface

<!--
Backend: Service class handles business logic
Frontend/Mobile: Custom hook, store action, use case, view model method
SSR: Server action, loader function
Fill in according to the actual project language.
-->

```
// [Name]Service / use[Name] / [Name]ViewModel
// Location: [path per structure.md]

// Refs: FR-XXX
methodName(input):
  - Input:  [describe params]
  - Output: [describe return value / state change]
  - Side effects: [emit event / update store / navigate / etc.]

// Refs: FR-XXX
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
// Add / remove methods as needed
```

---

### UI Component Tree

<!--
Only fill in for Frontend / Mobile / Desktop / SSR.
Remove this block for pure Backend/API.
-->

```
[ParentScreen / PageComponent]
├── [ChildComponent A]          ← Props: [main props list]
│   └── [GrandchildComponent]  ← Props: [main props list]
├── [ChildComponent B]          ← Props: [main props list]
└── [SharedComponent]           ← Reused from [path]
```

**State & Props:**

| Component | Props (input) | Local state | Emits / Callbacks |
| --------- | ------------- | ----------- | ----------------- |
|           |               |             |                   |

---

## 6. Error Handling `[REQUIRED]`

<!--
List all error cases this feature may throw.
Agent implements the correct error code and HTTP status.
Use the error format from tech.md Section 5 (API Response Format).
-->

| Error Code                | HTTP Status | Cause                              | Handling       |
| ------------------------- | ----------- | ---------------------------------- | -------------- |
| `[ENTITY]_NOT_FOUND`      | 404         | Entity does not exist with given ID | Throw AppError |
| `[ENTITY]_ALREADY_EXISTS` | 409         | Duplicate per unique constraint    | Throw AppError |
| `UNAUTHORIZED`            | 401         | Token missing/invalid              | Guard handles  |
| `FORBIDDEN`               | 403         | Authenticated but no permission    | Throw AppError |
| `VALIDATION_ERROR`        | 400         | Invalid input                      | Pipe handles   |
|                           |             |                                    |                |

---

## 7. Security Considerations `[REQUIRED]`

<!--
Be explicit so the agent doesn't miss security implementation.
If the feature has no special security concerns, write "No additional security requirements beyond tech.md standards."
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

<!-- Are there any fields that need to be encrypted / masked? -->

- Fields to encrypt: [list or "None"]
- Fields that must not be logged: [list or "None"]

---

## 8. Performance Considerations `[OPTIONAL]`

<!--
Skip this section if the feature has no special performance concerns.
Only record if special handling is needed beyond the standard.
-->

### Expected Bottlenecks

-

### Caching Strategy

```
Cache key:    [pattern]
Cache TTL:    [seconds]
Invalidate:   [when to invalidate cache]
```

### Query Optimization

<!-- Queries that need special optimization attention — indexes are already in Section 2 -->

-

---

## 9. Testing Strategy `[OPTIONAL]`

<!--
Specify test cases to write so the agent (or dev) implements correctly.
Unit tests are optional per workflow, but the design should still record what needs to be tested.
-->

### Unit Test Cases (for Service layer)

| Test case           | Input | Expected output  | Refs   |
| ------------------- | ----- | ---------------- | ------ |
| Happy path: [desc]  |       |                  | FR-XXX |
| Error: [condition]  |       | AppError([code]) | BR-XXX |
| Edge case: [desc]   |       |                  |        |

### E2E Test Cases (for API)

| Endpoint              | Scenario               | Expected HTTP        | Refs   |
| --------------------- | ---------------------- | -------------------- | ------ |
| `POST /[resource]`    | Valid input            | 201 + created object | US-XXX |
| `POST /[resource]`    | Missing required field | 400 VALIDATION_ERROR | FR-XXX |
| `GET /[resource]/:id` | Non-existent ID        | 404 NOT_FOUND        |        |
| `GET /[resource]/:id` | Unauthorized           | 401                  |        |

---

## 10. Integration Points `[OPTIONAL]`

<!--
Skip this section if the feature does not integrate with external systems.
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
