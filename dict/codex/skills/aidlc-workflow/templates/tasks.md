---
name: tasks-{feature-slug}
version: 1.0.0
description: {1-sentence summary of the implementation plan's scope — don't repeat the content of Overview}
based-on: {document path / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# tasks.md — Implementation Plan

> **How to use this file:**
> 
> - **Input:** `requirements.md` (approved) + `design.md` (approved).
> - **AI generating this file:** Read `requirements.md`, `design.md`, and steering carefully first. Every task must trace to `Requirement N`, `GBR-XXX`, or an upstream ID that the requirement references (e.g.: `SRS:FR-03`). Don't add tasks outside the scope.
> - **AI generating this file:** Only create a task group with evidence from design.md/needed work. A small feature should have a short checklist; don't create Database/API/Tests/Migration if the design doesn't require it.
> - **AI executing tasks:** Do each subtask in order. After each subtask, self-verify against the stated criteria. Don't skip. Don't invent a different implementation unless the spec isn't feasible — must note it clearly.
> - **AI executing tasks:** If a task/design needs to break steering on naming/stack/folder/security/coding standards, stop and ask the user first.
> - **Dev reviewing:** Use checkboxes to track actual progress. Verify each checkpoint before moving to the next task.

---

## Meta

```
Feature name:   [Must match requirements.md and design.md]
Requirements:   [Path to requirements.md]
Design:         [Path to design.md]
Created:        [YYYY-MM-DD]
Status:         [ ] Draft  [ ] In Progress  [ ] Done
Estimated:      [X tasks / Y subtasks]
```

---

## Overview

<!--
Summarize the implementation plan in 3-5 sentences.
State clearly: priority order, dependencies between tasks, main risks.
The agent reads this section first to understand the big picture before starting.
-->

**Execution order:** <!-- e.g. Data layer → Business logic → API → Tests -->

**Dependencies:** <!-- Which task must finish before which -->

**Risks / notes:** <!-- What could go wrong, where to be careful -->

---

## Task List

<!--
TASK BREAKDOWN GUIDANCE:
- Each Task (1, 2, 3...) is a group of related work (e.g. "Database", "Service Layer", "API")
- Each Subtask (1.1, 1.2...) is a concrete, independently verifiable unit of work
- Each subtask does exactly one thing — if the description needs the word "and" multiple times, split it
- Subtask order = execution order — dependencies must be arranged correctly
- Only keep task groups that apply to design.md. Delete the entire Database/API/Auth/Tests/Integration group if the feature doesn't need it.

TEMPLATE FOR EACH SUBTASK:
- [ ] X.Y — [Short name]
  - **File:** `path/to/file.ts` [New / Modified]
  - **What:** [Specific action — enough to implement without needing to ask more]
  - **Refs:** Requirement N, GBR-XXX
  - **Verify:** [How to know this subtask is done correctly]

3-TIER VERIFICATION ROLE SPLIT (no overlapping content between tiers):
- **Verify** (per subtask): a specific file/unit runs correctly — e.g. "function X returns the correct type".
- **Checkpoint** (per Task group): the whole group's code has been written and runs locally —
  e.g. "build/start with no errors", "calling the API shows the right response shape". DON'T repeat
  the Verify statement of each subtask.
- **Final Verification Checklist** (end of file): the behavior of the WHOLE feature is correct per
  requirements once the parts are assembled — based on acceptance criteria, not on
  "it's implemented" (that's the Checkpoint's job).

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
  Task 4: Components          ← the feature's UI components
  Task 5: Page / Route        ← wire into router, export index.ts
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

Delete this comment after choosing the order fitting the project type.
────────────────────────────────────────────────────────────────────────────────
-->

---

### Task 1: [Group name — e.g. Database / Schema]

<!--
Refs: Requirement N
Usually the first task since other tasks depend on the data layer.
-->

- [ ] 1.1 — [Subtask name]
  
  - **File:** `[path/to/file]` [New]
  - **What:** [Specific description — e.g. "Create migration file, define table X with columns per Section 2 of design.md"]
  - **Refs:** Requirement N
  - **Verify:** [e.g. "Migration runs without error, table exists with the correct columns and indexes"]

- [ ] 1.2 — [Subtask name]
  
  - **File:** `[path/to/file]` [New / Modified]
  - **What:** [Description]
  - **Refs:** Requirement N
  - **Verify:** [Verification criteria]

<!-- Add more subtasks if needed -->

**✓ Checkpoint 1:** <!-- State the condition for Task 1 to be considered DONE before moving to Task 2 -->

- [ ] [Condition 1 — e.g. Migration applies successfully in the local environment]
- [ ] [Condition 2]

---

### Task 2: [Group name — e.g. Repository / Data Access Layer]

<!--
Refs: Requirement N
Depends on: Task 1
-->

- [ ] 2.1 — [Subtask name]
  
  - **File:** `[path/to/repository.ts]` [New]
  - **What:** [e.g. "Implement XxxRepository with methods: findById, findMany, create, update per the interface in design.md Section 5"]
  - **Refs:** Requirement N
  - **Verify:** [e.g. "Each method can be called and returns the correct type"]

- [ ] 2.2 — [Subtask name]
  
  - **File:** `[path/to/file]` [Modified]
  - **What:** [Description]
  - **Refs:** Requirement N
  - **Verify:** [Verification criteria]

**✓ Checkpoint 2:**

- [ ] [Condition 1]
- [ ] [Condition 2]

---

### Task 3: [Group name — e.g. DTOs / Validation]

<!--
Refs: Requirement N
Depends on: Task 1
-->

- [ ] 3.1 — [Subtask name]
  
  - **File:** `[path/to/dto.ts]` [New]
  - **What:** [e.g. "Create CreateXxxDto with validation decorators per Data Validation in design.md Section 2"]
  - **Refs:** Requirement N, GBR-XXX
  - **Verify:** [e.g. "DTO rejects input missing a required field with the correct error code"]

- [ ] 3.2 — [Subtask name]
  
  - **File:** `[path/to/response.dto.ts]` [New]
  - **What:** [Description]
  - **Refs:** Requirement N
  - **Verify:** [Verification criteria]

**✓ Checkpoint 3:**

- [ ] [Condition 1]
- [ ] [Condition 2]

---

### Task 4: [Group name — e.g. Service / Business Logic]

<!--
Refs: Requirement N, GBR-XXX
Depends on: Task 2, Task 3
This is usually the most complex task — implementing the exact flows in design.md Section 4.
-->

- [ ] 4.1 — [Subtask name]
  
  - **File:** `[path/to/service.ts]` [New]
  - **What:** [e.g. "Implement createXxx() method per the Flow in design.md Section 4: validate input → check Requirement 1 and GBR-001 criteria → persist → return response"]
  - **Refs:** Requirement 1, GBR-001
  - **Verify:** [e.g. "Happy path succeeds; violating Requirement 1 / GBR-001 criteria throws the correct error code"]

- [ ] 4.2 — [Subtask name — e.g. implement the second flow]
  
  - **File:** `[path/to/service.ts]` [Modified]
  - **What:** [Description]
  - **Refs:** Requirement N, GBR-XXX
  - **Verify:** [Verification criteria]

- [ ] 4.3 — [Error handling]
  
  - **File:** `[path/to/service.ts]` [Modified]
  - **What:** [e.g. "Ensure all error cases in design.md Section 6 are thrown with the correct error code and HTTP status"]
  - **Refs:** Requirement N
  - **Verify:** [e.g. "Every error case in the Section 6 table is handled — none fall through to a generic 500"]

**✓ Checkpoint 4:** <!-- Code is done — actual rule/exception behavior is checked at Final Verification -->

- [ ] [Condition 1 — e.g. All flows in design.md Section 4 have code implemented, no remaining TODOs]
- [ ] [Condition 2 — e.g. Every exception path throws the correct ErrorCode referencing Section 6]

---

### Task 5: [Group name — e.g. Controller / API Layer]

<!--
Refs: Requirement N
Depends on: Task 3, Task 4
-->

- [ ] 5.1 — [Subtask name — e.g. implement endpoint 1]
  
  - **File:** `[path/to/controller.ts]` [New]
  - **What:** [e.g. "Implement POST /xxx per design.md Section 3 spec: bind DTO, call service, return the correct HTTP status 201 and response shape"]
  - **Refs:** Requirement 1, Requirement 2
  - **Verify:** [e.g. "curl POST /xxx with a valid body returns 201 + object; a body missing a field returns 400 VALIDATION_ERROR"]

- [ ] 5.2 — [Subtask name — e.g. implement endpoint 2]
  
  - **File:** `[path/to/controller.ts]` [Modified]
  - **What:** [Description]
  - **Refs:** Requirement N
  - **Verify:** [Verification criteria]

- [ ] 5.3 — [Auth / Guard]
  
  - **File:** `[path/to/controller.ts or guard]` [New / Modified]
  - **What:** [e.g. "Apply the authentication guard, check role per design.md Section 7"]
  - **Refs:** Requirement N
  - **Verify:** [e.g. "A request without a token returns 401; wrong role returns 403"]

**✓ Checkpoint 5:** <!-- Code is written, runs locally — behavior correctness per requirements is checked at Final Verification -->

- [ ] [Condition 1 — e.g. All endpoints in design.md Section 3 have a route, build has no errors]
- [ ] [Condition 2 — e.g. Guard/middleware is wired into the correct endpoint per design.md Section 7]

---

### Task 6: [Group name — e.g. Module Wiring / DI Registration]

<!--
Refs: (no specific US/BR/GBR needed — a purely technical task, no requirement trace)
Depends on: All previous tasks
-->

- [ ] 6.1 — [Register providers into the module]
  
  - **File:** `[path/to/module.ts]` [Modified]
  - **What:** [e.g. "Import and register Controller, Service, Repository into XxxModule. Add import dependencies (TypeOrmModule, etc.)"]
  - **Refs:** design.md Section 5
  - **Verify:** [e.g. "App starts with no dependency injection errors"]

- [ ] 6.2 — [Export if needed]
  
  - **File:** `[path/to/module.ts]` [Modified]
  - **What:** [e.g. "Export the Service if another module needs to use it"]
  - **Refs:** design.md Section 5
  - **Verify:** [Another module can inject this service]

**✓ Checkpoint 6:**

- [ ] App builds successfully, no errors
- [ ] App starts with no runtime errors

---

### Task 7: [Group name — e.g. Tests] `[OPTIONAL]`

<!--
Remove this task if the project doesn't require writing tests.
Depends on: All previous tasks
-->

- [ ] 7.1 — [Unit tests for the Service]
  
  - **File:** `[path/to/service.spec.ts]` [New]
  - **What:** [e.g. "Write unit tests per the test cases in design.md Section 9: happy path, error cases, edge cases"]
  - **Refs:** Requirement N, GBR-XXX
  - **Verify:** [e.g. "All test cases in design.md Section 9 pass"]

- [ ] 7.2 — [E2E / Integration tests]
  
  - **File:** `[path/to/xxx.e2e-spec.ts]` [New]
  - **What:** [e.g. "Write E2E tests for all endpoints per the table in design.md Section 9"]
  - **Refs:** Requirement N
  - **Verify:** [e.g. "npm run test:e2e passes 100%"]

**✓ Checkpoint 7:**

- [ ] [e.g. Unit test coverage > X%]
- [ ] [e.g. E2E tests pass in the CI environment]

---

### Task 8: [Group name — e.g. Integration Points / External Services] `[OPTIONAL]`

<!--
Remove this task if the feature doesn't integrate with an external system.
Refs: design.md Section 10
-->

- [ ] 8.1 — [Subtask name]
  - **File:** `[path/to/file]` [New / Modified]
  - **What:** [Specific integration description]
  - **Refs:** Requirement N
  - **Verify:** [Verification criteria]

**✓ Checkpoint 8:**

- [ ] [Condition 1]

---

## Final Verification Checklist

<!--
Unlike a Checkpoint (confirming CODE is written): this section confirms the actual BEHAVIOR of the
feature matches spec when run — tested via real requests/tests, not by reading code.
Copy each acceptance criterion (EARS) from requirements.md Section 4 (Requirements) — one group of criteria per requirement.
The agent self-checks this entire list after completing all tasks.
The dev does a final verification before merging.
-->

### Functional (from requirements.md Section 4 — Requirements)

- [ ] [Requirement 1.1] [Acceptance criterion — copy from requirements.md, test via a real request/action]
- [ ] [Requirement 1.2] [Acceptance criterion]

  <!-- Copy each acceptance criterion for every requirement -->

### Technical (from design.md)

- [ ] Every error case in the design.md Section 6 table — trigger it for real, get the correct HTTP status + error code
- [ ] Data ownership / role check in design.md Section 7 — try with a user with the wrong permission, get the correct 401/403
- [ ] No raw SQL — using ORM parameterized queries
- [ ] Sensitive fields are not logged (per design.md Section 7)

### Edge Cases & Error Handling

- [ ] [Edge case 1 — copy from an `IF ... THEN ...` criterion in requirements.md Section 4]
- [ ] [Edge case 2]

  <!-- Copy from `IF ... THEN ...` criteria of each requirement -->

### Non-Functional

- [ ] [NFR 1 from requirements.md Section 6]
- [ ] [NFR 2]

  <!-- Copy from requirements.md Section 6 — Non-Functional Requirements -->

---

## Notes / Deviations

<!--
The agent records here if:
- A problem was encountered during implementation — spec not feasible, conflict with existing code
- A conflict with steering was encountered — DO NOT break steering unilaterally, wait for confirmation
- Implementation had to differ from design.md — state the reason clearly
- Scope creep was detected — record it and DO NOT implement it, wait for confirmation
- A question needs clarification from the dev before continuing

Format:
[YYYY-MM-DD] [TASK-X.Y] [DEVIATION / ISSUE / QUESTION]: [Description]
-->

| Date | Task | Type                         | Description |
| ---- | ---- | ---------------------------- | ----- |
|      |      | DEVIATION / ISSUE / QUESTION |       |
