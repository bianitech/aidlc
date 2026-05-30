# tasks.md — Implementation Plan

> **How to use this file:**
>
> - **Input:** `requirements.md` (approved) + `design.md` (approved).
> - **AI generating this file:** Read both `requirements.md` and `design.md` carefully first. Each task must trace back to FR-XXX, BR-XXX, or US-XXX. Do not add tasks outside scope.
> - **AI executing tasks:** Work through each subtask in order. After each subtask, self-verify according to the recorded criteria. Do not skip. Do not invent a different implementation unless the spec is not feasible — document it clearly.
> - **Dev reviewing:** Use checkboxes to track actual progress. Verify checkpoints before moving to the next task.

---

## Meta

```
Feature name:   [Must match requirements.md and design.md]
Feature ID:     [FEAT-XXX]
Requirements:   [Path to requirements.md]
Design:         [Path to design.md]
Created:        [YYYY-MM-DD]
Status:         [ ] Draft  [ ] In Progress  [ ] Done
Estimated:      [X tasks / Y subtasks]
```

---

## Overview

<!--
Summarize the implementation plan in 3–5 sentences.
State clearly: priority order, dependencies between tasks, main risks.
Agent reads this section first to understand the full picture before starting.
-->

**Execution order:** <!-- e.g. Data layer → Business logic → API → Tests -->

**Dependencies:** <!-- Which task must finish before another -->

**Risks / notes:** <!-- What could go wrong, what needs extra care -->

---

## Task List

<!--
TASK BREAKDOWN GUIDE:
- Each Task (1, 2, 3...) is a group of related work (e.g. "Database", "Service Layer", "API")
- Each Subtask (1.1, 1.2...) is a specific unit of work that can be verified independently
- Each subtask does only ONE thing — if the description needs "and" multiple times, split it
- Subtask order = execution order — dependencies must be arranged correctly

SUBTASK TEMPLATE:
- [ ] X.Y — [Short name]
  - **File:** `path/to/file.ts` [New / Modified]
  - **What:** [What to do specifically — enough detail to implement without asking questions]
  - **Refs:** FR-XXX, BR-XXX, US-XXX
  - **Verify:** [How to know this subtask is correctly done]

─── SUGGESTED TASK ORDER BY PROJECT TYPE ────────────────────────────────────────

Backend API (Layered):
  Task 1: Database / Migration
  Task 2: Repository / Data Access
  Task 3: DTOs / Validation
  Task 4: Service / Business Logic
  Task 5: Controller / API Layer
  Task 6: Module Wiring / DI Registration
  Task 7: Tests [OPTIONAL]
  Task 8: Integration / External Services [OPTIONAL]

Frontend SPA (Feature-based):
  Task 1: Types / Interfaces  ← use terms from product.md Glossary
  Task 2: API Layer           ← API call functions
  Task 3: State / Store       ← Redux slice / Zustand / hook
  Task 4: Components          ← UI components of the feature
  Task 5: Page / Route        ← connect to router, export index.ts
  Task 6: Tests [OPTIONAL]

SSR Web App (Next.js / Nuxt):
  Task 1: Types / Interfaces
  Task 2: Server-side Logic   ← server/services/
  Task 3: Server Components   ← data fetching
  Task 4: Client Components   ← interactivity
  Task 5: Page / Route        ← app/[route]/page.tsx
  Task 6: API Route / Server Action [OPTIONAL]
  Task 7: Tests [OPTIONAL]

Mobile App — Flutter (Clean Architecture):
  Task 1: Domain Layer        ← Entity, Repository interface, UseCase
  Task 2: Data Layer          ← Model, DataSource, Repository impl
  Task 3: Presentation        ← BLoC/ViewModel, Widgets, Page
  Task 4: DI / Routes         ← register get_it, add routes
  Task 5: Tests [OPTIONAL]

Mobile App — Native (Swift / Kotlin / Java / Objective-C):
  Task 1: Model / Entity
  Task 2: Repository / DataSource
  Task 3: ViewModel / Presenter
  Task 4: View / Screen       ← ViewController / Fragment / Activity
  Task 5: DI / Navigation     ← register DI, add navigation
  Task 6: Tests [OPTIONAL]

Delete this comment after choosing the order appropriate for the project type.
────────────────────────────────────────────────────────────────────────────────
-->

---

### Task 1: [Group name — e.g. Database / Schema]

<!--
Refs: FR-XXX
Usually the first task because other tasks depend on the data layer.
-->

- [ ] 1.1 — [Subtask name]

  - **File:** `[path/to/file]` [New]
  - **What:** [Specific description — e.g. "Create migration file, define table X with columns per Section 2 of design.md"]
  - **Refs:** FR-XXX
  - **Verify:** [e.g. "Migration runs without errors, table exists with correct columns and indexes"]

- [ ] 1.2 — [Subtask name]

  - **File:** `[path/to/file]` [New / Modified]
  - **What:** [Description]
  - **Refs:** FR-XXX
  - **Verify:** [Verification criteria]

<!-- Add subtasks as needed -->

**✓ Checkpoint 1:** <!-- State the condition to consider Task 1 DONE before moving to Task 2 -->

- [ ] [Condition 1 — e.g. Migration applied successfully in local environment]
- [ ] [Condition 2]

---

### Task 2: [Group name — e.g. Repository / Data Access Layer]

<!--
Refs: FR-XXX
Depends on: Task 1
-->

- [ ] 2.1 — [Subtask name]

  - **File:** `[path/to/repository.ts]` [New]
  - **What:** [e.g. "Implement XxxRepository with methods: findById, findMany, create, update per the interface in design.md Section 5"]
  - **Refs:** FR-XXX
  - **Verify:** [e.g. "Each method can be called and returns the correct type"]

- [ ] 2.2 — [Subtask name]

  - **File:** `[path/to/file]` [Modified]
  - **What:** [Description]
  - **Refs:** FR-XXX
  - **Verify:** [Verification criteria]

**✓ Checkpoint 2:**

- [ ] [Condition 1]
- [ ] [Condition 2]

---

### Task 3: [Group name — e.g. DTOs / Validation]

<!--
Refs: FR-XXX
Depends on: Task 1
-->

- [ ] 3.1 — [Subtask name]

  - **File:** `[path/to/dto.ts]` [New]
  - **What:** [e.g. "Create CreateXxxDto with validation decorators per Data Validation in design.md Section 2"]
  - **Refs:** FR-XXX, BR-XXX
  - **Verify:** [e.g. "DTO rejects input missing required field with the correct error code"]

- [ ] 3.2 — [Subtask name]

  - **File:** `[path/to/response.dto.ts]` [New]
  - **What:** [Description]
  - **Refs:** FR-XXX
  - **Verify:** [Verification criteria]

**✓ Checkpoint 3:**

- [ ] [Condition 1]
- [ ] [Condition 2]

---

### Task 4: [Group name — e.g. Service / Business Logic]

<!--
Refs: FR-XXX, BR-XXX
Depends on: Task 2, Task 3
This is usually the most complex task — implement the flows in design.md Section 4 correctly.
-->

- [ ] 4.1 — [Subtask name]

  - **File:** `[path/to/service.ts]` [New]
  - **What:** [e.g. "Implement createXxx() method per the Flow in design.md Section 4: validate input → check business rule BR-001 → persist → return response"]
  - **Refs:** US-001, FR-XXX, BR-001
  - **Verify:** [e.g. "Happy path creates successfully; BR-001 violation throws the correct error code"]

- [ ] 4.2 — [Subtask name — e.g. implement second flow]

  - **File:** `[path/to/service.ts]` [Modified]
  - **What:** [Description]
  - **Refs:** FR-XXX, BR-XXX
  - **Verify:** [Verification criteria]

- [ ] 4.3 — [Error handling]

  - **File:** `[path/to/service.ts]` [Modified]
  - **What:** [e.g. "Ensure all error cases in design.md Section 6 throw the correct error code and HTTP status"]
  - **Refs:** FR-XXX
  - **Verify:** [e.g. "Each error case in Section 6 table is handled — no case throws a generic 500"]

**✓ Checkpoint 4:**

- [ ] [Condition 1 — e.g. All business rules from BR-001 to BR-00X are enforced]
- [ ] [Condition 2 — e.g. All exception paths in design.md Section 4 are covered]

---

### Task 5: [Group name — e.g. Controller / API Layer]

<!--
Refs: FR-XXX
Depends on: Task 3, Task 4
-->

- [ ] 5.1 — [Subtask name — e.g. implement endpoint 1]

  - **File:** `[path/to/controller.ts]` [New]
  - **What:** [e.g. "Implement POST /xxx per design.md Section 3 spec: bind DTO, call service, return correct HTTP status 201 and response shape"]
  - **Refs:** US-001, FR-XXX
  - **Verify:** [e.g. "curl POST /xxx with valid body returns 201 + object; body missing field returns 400 VALIDATION_ERROR"]

- [ ] 5.2 — [Subtask name — e.g. implement endpoint 2]

  - **File:** `[path/to/controller.ts]` [Modified]
  - **What:** [Description]
  - **Refs:** FR-XXX
  - **Verify:** [Verification criteria]

- [ ] 5.3 — [Auth / Guard]

  - **File:** `[path/to/controller.ts or guard]` [New / Modified]
  - **What:** [e.g. "Apply authentication guard, check role per design.md Section 7"]
  - **Refs:** FR-XXX
  - **Verify:** [e.g. "Request without token returns 401; wrong role returns 403"]

**✓ Checkpoint 5:**

- [ ] [Condition 1 — e.g. All endpoints in design.md Section 3 are implemented]
- [ ] [Condition 2 — e.g. Auth/authorization works correctly per design.md Section 7]

---

### Task 6: [Group name — e.g. Module Wiring / DI Registration]

<!--
Refs: (no specific FR needed — technical task)
Depends on: All previous tasks
-->

- [ ] 6.1 — [Register providers into module]

  - **File:** `[path/to/module.ts]` [Modified]
  - **What:** [e.g. "Import and register Controller, Service, Repository into XxxModule. Add import dependencies (TypeOrmModule, etc.)"]
  - **Refs:** design.md Section 5
  - **Verify:** [e.g. "App starts without dependency injection errors"]

- [ ] 6.2 — [Export if needed]

  - **File:** `[path/to/module.ts]` [Modified]
  - **What:** [e.g. "Export Service if other modules need to use it"]
  - **Refs:** design.md Section 5
  - **Verify:** [Other modules can inject this service]

**✓ Checkpoint 6:**

- [ ] App builds successfully without errors
- [ ] App starts without runtime errors

---

### Task 7: [Group name — e.g. Tests] `[OPTIONAL]`

<!--
Skip this task if the project does not require writing tests.
Depends on: All previous tasks
-->

- [ ] 7.1 — [Unit tests for Service]

  - **File:** `[path/to/service.spec.ts]` [New]
  - **What:** [e.g. "Write unit tests per the test cases in design.md Section 9: happy path, error cases, edge cases"]
  - **Refs:** FR-XXX, BR-XXX
  - **Verify:** [e.g. "All test cases in design.md Section 9 pass"]

- [ ] 7.2 — [E2E / Integration tests]

  - **File:** `[path/to/xxx.e2e-spec.ts]` [New]
  - **What:** [e.g. "Write E2E tests for all endpoints per the table in design.md Section 9"]
  - **Refs:** US-XXX, FR-XXX
  - **Verify:** [e.g. "npm run test:e2e passes 100%"]

**✓ Checkpoint 7:**

- [ ] [e.g. Unit test coverage > X%]
- [ ] [e.g. E2E tests pass on CI environment]

---

### Task 8: [Group name — e.g. Integration Points / External Services] `[OPTIONAL]`

<!--
Skip this task if the feature does not integrate with external systems.
Refs: design.md Section 10
-->

- [ ] 8.1 — [Subtask name]
  - **File:** `[path/to/file]` [New / Modified]
  - **What:** [Describe the specific integration]
  - **Refs:** FR-XXX
  - **Verify:** [Verification criteria]

**✓ Checkpoint 8:**

- [ ] [Condition 1]

---

## Final Verification Checklist

<!--
Copy from requirements.md Section 9 — Acceptance Criteria Summary.
Agent self-checks this entire list after completing all tasks.
Dev verifies one final time before merging.
-->

### Functional (from requirements.md)

- [ ] [US-001] [Acceptance criterion]
- [ ] [US-002] [Acceptance criterion]

  <!-- Copy each item from requirements.md Section 9 -->

### Technical (from design.md)

- [ ] All endpoints in design.md Section 3 work per spec
- [ ] All business rules BR-XXX through BR-XXX are enforced
- [ ] All error cases in design.md Section 6 return the correct HTTP status + error code
- [ ] Security requirements in design.md Section 7 are fully implemented
- [ ] No raw SQL — using ORM parameterized queries
- [ ] Sensitive fields are not logged (per design.md Section 7)

### Edge Cases & Error Handling

- [ ] [Edge case 1 from requirements.md Section 9]
- [ ] [Edge case 2]

  <!-- Copy from requirements.md Section 9 -->

### Non-Functional

- [ ] [NFR 1 from requirements.md Section 8]
- [ ] [NFR 2]

  <!-- Copy from requirements.md Section 8 -->

---

## Notes / Deviations

<!--
Agent records here if:
- A problem is encountered during implementation — spec is not feasible, conflict with existing code
- Implementation differs from design.md — state the reason clearly
- Scope creep is discovered — record it and DO NOT implement; wait for confirmation
- Questions that need clarification from dev before continuing

Format:
[YYYY-MM-DD] [TASK-X.Y] [DEVIATION / ISSUE / QUESTION]: [Description]
-->

| Date | Task | Type                         | Description |
| ---- | ---- | ---------------------------- | ----------- |
|      |      | DEVIATION / ISSUE / QUESTION |             |
