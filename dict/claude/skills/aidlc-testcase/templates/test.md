---
name: test-cases-{spec-name, kebab-case}
version: 1.2.0
description: {One-sentence summary of which spec/feature is being tested — do not repeat Requirement Summary content}
based-on: {Path to requirement document / URL, or "user prompt"}
author: {username from user prompt}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# Test Cases: {Spec Name}

## Requirement Summary
{Summarize requirement in 3-6 bullets}

## Live Mockup Observation Summary
{Only when URL provided — pages observed, elements, states, limitations}

## Requirement vs Mockup Gap Analysis
{Only when mockup available — 5 gap types}

## Assumptions
{Assumptions when requirement is unclear}

## Clarifications Needed
{Questions requiring user answers — or "None"}

## Test Coverage Strategy
{Coverage areas, methods used, priority distribution plan}

## Test Cases

### Navigation
{Navigation cases — or write "Not applicable: {reason}"}

#### {Category Level 1} > {Category Level 2}

##### [P0] TC-XXX-001: {Title}

- **Category:** {Category Level 1} > {Category Level 2}
- **Test Type:** ...
- ...

##### [P1] TC-XXX-002: {Title}

- **Category:** {Category Level 1} > {Category Level 2}
- ...

#### {Category Level 1} > {Category Level 2 other}

##### [P1] TC-XXX-003: {Title}

- **Category:** {Category Level 1} > {Category Level 2 other}
- ...

### UI
{UI cases — grouped by Category}

### Response (API)
{API response cases — grouped by Category}

### Data Flow
{Data flow cases — grouped by Category}

### Performance
{Performance cases — grouped by Category}

### Security
{Security cases — grouped by Category}

### Impact
{Impact cases — grouped by Category}

## Traceability Matrix

| Requirement ID | Test Case IDs | Coverage |
|---|---|---|
| FR-001 | TC-XXX-001, TC-XXX-002 | ✅ |
| "Payment Spec" > "Checkout Rules" | TC-XXX-003 | ✅ |
| [Prompt] > "Login must support 2FA" | TC-XXX-004, TC-XXX-005 | ✅ |
| [High-level] > "Checkout" > "Validate payment method" | TC-XXX-006 | ✅ |
| "BRD v2" > "Security" > Line 45 | — | ⚠️ Not covered |

## Quality Gate Results

| Criteria | Status |
|----------|--------|
| Coverage ≥ 95% | ✅ 98% |
| P0: 10-15% | ✅ 12% |
| P1: 30-40% | ✅ 35% |
| No placeholders | ✅ |
| Steps = Expected count | ✅ |
| No duplicates | ✅ |
| Category valid & grouped | ✅ |


## Conventions & Terminology

### Design Method

| Symbol | Full Name | Meaning |
|--------|-----------|---------|
| **EP** | Equivalence Partitioning | Divide input into equivalent groups, select 1 representative value from each group to test |
| **BVA** | Boundary Value Analysis | Test values at boundaries (min, max, min−1, max+1) — where errors most commonly occur |
| **ST** | Scenario Testing | Test based on real usage scenarios end-to-end (happy path, alternate path, error path) |
| **EG** | Error Guessing | Guess error-prone areas based on experience (unusual input, abnormal operations, edge data) |

Combine multiple methods with `+`, e.g.: `EP+BVA`, `ST+EG`.

### Priority

| Level | Meaning | Target Ratio |
|-------|---------|--------------|
| **P0** | Blocking — Core functionality, unusable = system stops operating | 10–15% |
| **P1** | Critical — Main functionality, affects business flow | 30–40% |
| **P2** | Major — Secondary functionality, does not affect main flow | 30–40% |
| **P3** | Minor — UX, edge cases, UI issues | 10–15% |

### Status

| Value | Meaning | When to Use |
|-------|---------|-------------|
| **Not Run** | Not yet executed | Default when test case is generated |
| **Passed** | Passed | Actual result matches expected result |
| **Failed** | Failed | Actual result differs from expected result |
| **Blocked** | Blocked | Cannot execute due to dependency/environment not ready |
| **Skipped** | Skipped | Not needed this time (out of scope or deprioritized) |
| **In Progress** | In progress | Tester is testing, no conclusion yet |

## Missing/Unclear Requirements
{Missing or unclear requirements}

## Suggested Improvements
{Improvement suggestions for requirement/feature}
