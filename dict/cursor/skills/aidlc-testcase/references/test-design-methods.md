# 4 Test Case Design Methods

## Order of Application

```
EP → BVA → ST → EG
```

Each method builds on the previous one. Apply them sequentially, without skipping a step.

---

## 1. EP — Equivalence Partitioning

### Definition

Divide the input domain into groups (classes) where, within the same class, every value has an equivalent defect-detection effectiveness. Only 1 representative value per class needs to be tested.

### Classification

- **Valid class**: values the system must process correctly
- **Invalid class**: values the system must reject + show an error message

### Partitioning rules

| Input condition | Valid class | Invalid class |
|-----------------|-------------|-------------------|
| Range [a, b] | Values within [a, b] | < a, > b |
| Set {A, B, C} | Each element | Outside the set |
| Boolean | true, false | Non-boolean |
| Format (e.g., email) | Correct format | Wrong format |
| Required | Has a valid value | Empty, null, undefined |
| Length [m, n] | Within [m, n] | < m or > n |

### Case generation principles

- Multiple valid classes → merge into 1 test case (reduce the count)
- Each invalid class → **separate** 1 test case (isolate the cause)

### Recognizing it from the requirement

Keywords: `range`, `within`, `not exceeding`, `minimum`, `only accepts`, `required`, `format`

---

## 2. BVA — Boundary Value Analysis

### Definition

Focus testing at the boundary between equivalence classes — where errors happen most often.

### 3 Point Types

- **On Point**: exactly on the boundary
- **Off Point**: just outside the boundary
- **In Point**: any point within the domain

### Test value table

| Boundary type | Test points | Example (range 1-100) |
|-----------|-----------|---------------------|
| Closed [a, b] | a-1, a, b, b+1 | 0, 1, 100, 101 |
| Open (a, b) | a, a+1, b-1, b | 1, 2, 99, 100 |
| Max length N | N-1, N, N+1 | — |
| Min length M | M-1, M, M+1 | — |

### Relationship with EP

BVA always follows EP — take the boundary from each equivalence class, then test the points around it.

### Recognizing it from the requirement

Keywords: `minimum`, `maximum`, `not more than`, `at least`, `≤`, `≥`, `<`, `>`, `characters`, `length`, `quantity`

---

## 3. ST — Scenario Testing

### Definition

Simulate real end-to-end usage flows.

### 3 Flow Types

| Type | Definition | Default priority |
|------|-----------|-------------------|
| **Basic Flow** | Happy path — the main successful flow | P0 |
| **Alternate Flow** | A valid alternative path that still achieves the goal | P1 |
| **Exception Flow** | Error flow, exception handling | P2 |

### How to determine the flow

1. Extract from the requirement: user story, precondition, postcondition, steps
2. Identify branches: `when`, `if...then`, `otherwise`, `or`, `fails when`
3. Each branch = 1 scenario test case

### Case generation rules

| Scenario type | Requirement |
|---------------|----------|
| Basic flow | ≥1 case covering the entire main flow |
| Alternate flow | Basic flow + alternative branches |
| Exception flow | Trigger point + error handling |

### Recognizing it from the requirement

Keywords: `step`, `process`, `flow`, `when...then`, `if...then`, `after`, `before`, `condition`

---

## 4. EG — Error Guessing

### Definition

Based on experience, guess where the system might fail. Complements the 3 methods above.

### Common Error Patterns

#### Special input

| Type | Test data |
|------|-----------|
| Empty | null, undefined, "", spaces only |
| Special characters | `' " < > & \ / # @ ! $ % ^ * ( )` |
| Extreme | 0, -1, MAX_INT, a 10000+ character string |
| Injection | `' OR 1=1 --`, `<script>alert(1)</script>` |
| Unicode | Vietnamese, 日本語, emoji 🔥, special Unicode characters |

#### Unusual actions

| Type | Scenario |
|------|----------|
| Double submit | Clicking the submit button rapidly in succession |
| Concurrent | 2 tabs/users editing the same record |
| Interrupt | Refresh, close the browser mid-action |
| Skip step | Directly accessing the URL of a later step |
| Back button | Pressing back after a successful submit |

#### Edge data

| Type | Scenario |
|------|----------|
| Empty list | A page with no data |
| First/Last record | The first, last record |
| Duplicate | Submitting duplicate data |
| Referenced data | Deleting a record that's being referenced |
| Expired data | Expired data |

### Trigger condition

- High-risk module (many past defects)
- Input that may contain user-generated content
- Feature related to payment/security
- Concurrent access exists

---

## Mapping Method → Priority

| Priority | Source |
|----------|-------|
| P0 | Basic flow (ST) + core valid class (EP) |
| P1 | Alternate flow (ST) + BVA + main invalid class (EP) |
| P2 | Exception flow (ST) + common EG + negative cases |
| P3 | Edge EG + compatibility + minor UX |

## Design Method Tag

Each test case records which method(s) were used:
- `EP` — Equivalence Partitioning
- `BVA` — Boundary Value Analysis
- `ST` — Scenario Testing
- `EG` — Error Guessing
- Combined: `EP+BVA`, `ST+EG`, etc.
