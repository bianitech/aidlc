# 4 Test Design Methods

## Application Order

```
EP → BVA → ST → EG
```

Each method supplements the previous. Apply sequentially, do not skip steps.

---

## 1. EP — Equivalence Partitioning

### Definition

Divide the input domain into groups (classes) where all values within the same class have equivalent fault-detection effectiveness. Only 1 representative per class needs to be tested.

### Classification

- **Valid class**: values the system must process correctly
- **Invalid class**: values the system must reject + display error message

### Partitioning rules

| Input condition | Valid class | Invalid class |
|-----------------|-------------|---------------|
| Range [a, b] | Value within [a, b] | < a, > b |
| Set {A, B, C} | Each element | Outside the set |
| Boolean | true, false | Non-boolean |
| Format (e.g., email) | Correct format | Incorrect format |
| Required | Valid value present | Empty, null, undefined |
| Length [m, n] | Within [m, n] | < m or > n |

### Case generation principles

- Multiple valid classes → combine into 1 test case (reduce count)
- Each invalid class → **separate** test case (isolate cause)

### Detection from requirements

Keywords: `range`, `between`, `not exceeding`, `minimum`, `only accepts`, `required`, `format`

---

## 2. BVA — Boundary Value Analysis

### Definition

Focus testing at boundaries between equivalence classes — where errors occur most frequently.

### 3 point types

- **On Point**: exactly on the boundary
- **Off Point**: just outside the boundary
- **In Point**: any point within the domain

### Test value table

| Boundary type | Test points | Example (range 1-100) |
|---------------|-------------|----------------------|
| [a, b] closed | a-1, a, b, b+1 | 0, 1, 100, 101 |
| (a, b) open | a, a+1, b-1, b | 1, 2, 99, 100 |
| Max length N | N-1, N, N+1 | — |
| Min length M | M-1, M, M+1 | — |

### Relationship with EP

BVA always follows EP — take boundaries from each equivalence class then test surrounding points.

### Detection from requirements

Keywords: `minimum`, `maximum`, `not more than`, `at least`, `≤`, `≥`, `<`, `>`, `characters`, `length`, `count`

---

## 3. ST — Scenario Testing

### Definition

Simulate real end-to-end usage flows.

### 3 flow types

| Type | Definition | Default priority |
|------|-----------|-----------------|
| **Basic Flow** | Happy path — main success flow | P0 |
| **Alternate Flow** | Valid alternative path, still achieves goal | P1 |
| **Exception Flow** | Error flow, exception handling | P2 |

### Identifying flows

1. Extract from requirements: user story, precondition, postcondition, steps
2. Identify branches: `when`, `if...then`, `otherwise`, `or`, `fails when`
3. Each branch = 1 scenario test case

### Case generation rules

| Scenario type | Requirement |
|---------------|------------|
| Basic flow | ≥1 case covering the entire main flow |
| Alternate flow | Basic flow + alternative branch |
| Exception flow | Trigger point + error handling |

### Detection from requirements

Keywords: `step`, `process`, `flow`, `when...then`, `if...then`, `after`, `before`, `condition`

---

## 4. EG — Error Guessing

### Definition

Based on experience, predict where the system might fail. Supplements the 3 methods above.

### Common error patterns

#### Special input

| Type | Test data |
|------|-----------|
| Empty | null, undefined, "", spaces only |
| Special characters | `' " < > & \ / # @ ! $ % ^ * ( )` |
| Extreme | 0, -1, MAX_INT, 10000+ character string |
| Injection | `' OR 1=1 --`, `<script>alert(1)</script>` |
| Unicode | Vietnamese, 日本語, emoji 🔥, special Unicode characters |

#### Unusual behavior

| Type | Scenario |
|------|----------|
| Double submit | Click submit button rapidly in succession |
| Concurrent | 2 tabs/users edit the same record |
| Interrupt | Refresh, close browser mid-process |
| Skip step | Directly access URL of a later step |
| Back button | Press back after successful submit |

#### Edge data

| Type | Scenario |
|------|----------|
| Empty list | Page with no data |
| First/Last record | First record, last record |
| Duplicate | Submit duplicate data |
| Referenced data | Delete a record being referenced |
| Expired data | Data past expiration |

### Trigger conditions

- High-risk module (many historical defects)
- Input can contain user-generated content
- Feature relates to payment/security
- Has concurrent access

---

## Method → Priority Mapping

| Priority | Source |
|----------|--------|
| P0 | Basic flow (ST) + core valid class (EP) |
| P1 | Alternate flow (ST) + BVA + main invalid class (EP) |
| P2 | Exception flow (ST) + common EG + negative cases |
| P3 | Edge EG + compatibility + minor UX |

## Design Method Tag

Each test case records the method tag used:
- `EP` — Equivalence Partitioning
- `BVA` — Boundary Value Analysis
- `ST` — Scenario Testing
- `EG` — Error Guessing
- Combinations: `EP+BVA`, `ST+EG`, etc.
