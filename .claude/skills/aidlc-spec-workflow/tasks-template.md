# tasks.md — Implementation Plan

> **How to use this file:**
>
> - Input: approved `requirements.md` + approved `design.md`.
> - Read requirements, design, and steering before generating tasks.
> - Every task must trace to `FR-XXX`, `BR-XXX`, `GBR-XXX`, or `US-XXX`.
> - Only create task groups backed by design. Small features should have short checklists.
> - If task/design requires breaking steering, stop and ask.

---

## Meta

```text
Feature name:   [must match requirements.md/design.md]
Feature ID:     [FEAT-XXX]
Requirements:   [path]
Design:         [path]
Created:        [YYYY-MM-DD]
Status:         [ ] Draft  [ ] In Progress  [ ] Done
Estimated:      [X tasks / Y subtasks]
```

---

## Overview

**Execution order:**

**Dependencies:**

**Risks / notes:**

---

## Task List

Tasking rules:

- Each task is a coherent group of work.
- Each subtask is independently verifiable.
- Each subtask does exactly one thing.
- Preserve dependency order.
- Remove Database/API/Auth/Tests/Integration groups if the feature does not need them.

Subtask format:

```markdown
- [ ] X.Y — [short name]
  - **File:** `path/to/file` [New / Modified]
  - **What:** [specific action]
  - **Refs:** FR-XXX, BR-XXX, GBR-XXX, US-XXX
  - **Verify:** [how to know it is done]
```

---

### Task 1: [group name]

- [ ] 1.1 — [subtask]
  - **File:** `[path]` [New / Modified]
  - **What:** [specific action]
  - **Refs:** FR-XXX
  - **Verify:** [verification]

**Checkpoint 1:**

- [ ] [condition]

---

### Task 2: [group name] `[OPTIONAL]`

- [ ] 2.1 — [subtask]
  - **File:** `[path]` [New / Modified]
  - **What:** [specific action]
  - **Refs:** FR-XXX, BR-XXX, GBR-XXX
  - **Verify:** [verification]

**Checkpoint 2:**

- [ ] [condition]

---

## Final Verification Checklist

Copy from `requirements.md` Section 9.

### Functional

- [ ] [US-XXX] [acceptance criterion]

### Technical

- [ ] All relevant BR-XXX and referenced GBR-XXX are enforced.
- [ ] Error cases from design are handled.
- [ ] Security requirements from design and steering are satisfied.
- [ ] Required checks from steering pass.

### Non-Functional

- [ ] [NFR if applicable]

---

## Notes / Deviations

Record issues, deviations, questions, or steering conflicts. Do not silently break steering.

| Date | Task | Type | Description |
| ---- | ---- | ---- | ----------- |
|      |      | DEVIATION / ISSUE / QUESTION | |
