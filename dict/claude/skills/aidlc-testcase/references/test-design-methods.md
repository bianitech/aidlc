# Test Design Methods — 4 Approaches

## Application Order

```
EP → BVA → ST → EG
```

Each method supplements the previous. Apply sequentially; skip no step.

---

## 1. EP — Equivalence Partitioning

### Definition

Divide input domain into groups (classes) where within the same class, all values have equivalent fault detection capability. Test only 1 representative per class.

### Classification

- **Valid class**: values the system must handle correctly
- **Invalid class**: values the system must reject + show error

### Class partitioning rules

| Input condition | Valid class | Invalid class |
|-----------------|-----------|----------------|
| Range [a, b] | Values in [a, b] | < a, > b |
| Set {A, B, C} | Each element | Outside set |
| Boolean | true, false | Non-boolean |
| Format (e.g., email) | Correct format | Wrong format |
| Required | Has valid value | Empty, null, undefined |
| Length [m, n] | In [m, n] | < m or > n |

### Case generation rules

- Multiple valid classes → combine in 1 test case (reduce count)
- Each invalid class → **separate** 1 test case (isolate cause)

### Identification from requirement

Keywords: `range`, `within`, `not exceed`, `minimum`, `only accept`, `required`, `format`, `definition`

---

## 2. BVA — Boundary Value Analysis

### Definition

Focus testing at boundaries between equivalence classes — where faults occur most.

### 3 boundary point types

- **On Point**: exactly on boundary
- **Off Point**: just outside boundary
- **In Point**: any point inside region

### Test value table

| Boundary type | Test points | Example (range 1-100) |
|--------------|------------|------------------------|
| [a, b] closed | a-1, a, b, b+1 | 0, 1, 100, 101 |
| (a, b) open | a, a+1, b-1, b | 1, 2, 99, 100 |
| Max length N | N-1, N, N+1 | — |
| Min length M | M-1, M, M+1 | — |

### Relationship with EP

BVA always follows EP — take boundaries from each equivalence class then test surrounding points.

### Identification from requirement

Keywords: `minimum`, `maximum`, `not exceed`, `at least`, `≤`, `≥`, `<`, `>`, `character`, `length`, `count`

---

## 3. ST — Scenario Testing

### Definition

Simulate real-world end-to-end usage flows.

### 3 flow types

| Type | Definition | Default priority |
|------|-----------|-------------------|
| **Basic Flow** | Happy path — main successful path | P0 |
| **Alternate Flow** | Valid alternative path, still achieves goal | P1 |
| **Exception Flow** | Error path, exception handling | P2 |

### Flow identification

1. Extract from requirement: user story, precondition, postcondition, steps
2. Identify branches: `when`, `if...then`, `else`, `or`, `fail when`
3. Each branch = 1 scenario test case

### Case generation rules

| Scenario type | Requirement |
|---------------|----------|
| Basic flow | ≥1 case covering entire main path |
| Alternate flow | Basic flow + alternative branch |
| Exception flow | Trigger point + error handling |

### Identification from requirement

Keywords: `step`, `process`, `flow`, `when...then`, `if...then`, `after`, `before`, `condition`

---

## 4. EG — Error Guessing

### Definition

Based on experience, guess where the system might fail. Supplement the other 3 methods.

### Common fault patterns

#### Special input

| Type | Test data |
|------|-----------|
| Empty | null, undefined, "", spaces only |
| Special characters | `' " < > & \ / # @ ! $ % ^ * ( )` |
| Extreme values | 0, -1, MAX_INT, string 10000+ chars |
| Injection | `' OR 1=1 --`, `<script>alert(1)</script>` |
| Unicode | Vietnamese, 日本語, emoji 🔥, special Unicode |

#### Unusual operations

| Type | Scenario |
|------|----------|
| Double submit | Click submit button rapidly twice |
| Concurrent | 2 tabs/users edit same record |
| Interrupt | Refresh, close browser mid-transaction |
| Skip step | Access next wizard step directly |
| Back button | Press back after successful submit |

#### Edge data

| Type | Scenario |
|------|----------|
| Empty list | Page has no data |
| First/Last record | First and last record |
| Duplicate | Submit duplicate data |
| Referenced data | Delete record being referenced |
| Expired data | Data past expiration |

### Trigger condition

- High-risk module (history of defects)
- Input may contain user-generated content
- Feature involves payment/security
- Concurrent access possible

---

## Method → Priority Mapping

| Priority | Source |
|----------|--------|
| P0 | Basic flow (ST) + core valid class (EP) |
| P1 | Alternate flow (ST) + BVA + main invalid class (EP) |
| P2 | Exception flow (ST) + common EG + negative cases |
| P3 | Edge EG + compatibility + minor UX |

## Design Method Tag

Tag each test case with design method used:
- `EP` — Equivalence Partitioning
- `BVA` — Boundary Value Analysis
- `ST` — Scenario Testing
- `EG` — Error Guessing
- Combined: `EP+BVA`, `ST+EG`, etc.
