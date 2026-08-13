---
name: test-cases-{spec name, kebab-case}
version: 1.2.0
description: {1-sentence summary of which spec/feature is being tested — do not repeat the content of the Requirement Summary}
based-on: {Path to the requirement document / URL, or "user prompt"}
author: {username from the user prompt}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# Test Cases: {Spec Name}

## Requirement Summary
{3-6 bullet requirement summary}

## Live Mockup Observation Summary
{Only when there is a URL — pages observed, elements, states, limitations}

## Requirement vs Mockup Gap Analysis
{Only when there is a mockup — 5 gap types}

## Assumptions
{Assumptions made when the requirement is unclear}

## Clarifications Needed
{Questions that need the user's answer — or "None"}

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

#### {Category Level 1} > {Different Category Level 2}

##### [P1] TC-XXX-003: {Title}

- **Category:** {Category Level 1} > {Different Category Level 2}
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

| Symbol | Full name | Meaning |
|----------|------------|----------|
| **EP** | Equivalence Partitioning | Divide inputs into similar groups, choose 1 representative value per group to test |
| **BVA** | Boundary Value Analysis | Test values right at the boundary (min, max, min−1, max+1) — where errors happen most often |
| **ST** | Scenario Testing | Test based on real end-to-end usage scenarios (happy path, alternate branch, error branch) |
| **EG** | Error Guessing | Guess where errors are likely based on experience (unusual input, abnormal actions, edge data) |

Combine multiple methods with a `+` sign, e.g.: `EP+BVA`, `ST+EG`.

### Priority

| Level | Meaning | Target ratio |
|-----|----------|-----------------|
| **P0** | Blocking — Core function, unusable = the system stops working | 10–15% |
| **P1** | Critical — Main function, affects the business flow | 30–40% |
| **P2** | Major — Secondary function, doesn't affect the main flow | 30–40% |
| **P3** | Minor — UX, edge case, UI issue | 10–15% |

### Status

| Value | Meaning | When to use |
|---------|----------|--------------|
| **Not Run** | Not yet executed | Default when generating test cases |
| **Passed** | Passed | Actual result matches the expected result |
| **Failed** | Failed | Actual result differs from the expected result |
| **Blocked** | Blocked | Cannot be executed due to dependency/environment not being ready |
| **Skipped** | Skipped | Not needed this time (out of scope or deprioritized) |
| **In Progress** | In progress | Tester is currently testing, no conclusion yet |

## Missing/Unclear Requirements
{Requirements that are unclear or missing}

## Suggested Improvements
{Suggestions for improving the requirement/feature}

