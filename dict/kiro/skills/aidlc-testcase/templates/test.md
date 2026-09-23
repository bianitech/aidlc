---
name: test-cases-{spec name, kebab-case}
version: 1.0.0
description: {One-sentence summary of which spec/feature is being tested — don't repeat Requirement Summary content}
based-on: {Path to requirement document / URL, or "user prompt"}
author: {username from git config or OS}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# Test Cases: {Spec Name}

## Requirement Summary

{3–6 bullet requirement summary}

<!-- ## Open Questions — add this section only when gaps exist -->
<!-- **[OQ-XXX]** Question + related requirement + why test case can't be written. -->
<!-- Don't write test cases for requirements in Open Questions -->

<!-- STATIC SECTION — keep structure; translate all content to test case language -->
## Conventions & Terminology

### Design Method

| Symbol | Full Name | Meaning |
|----------|------------|----------|
| **EP** | Equivalence Partitioning | Divide input into equivalent groups, select 1 representative value per group to test |
| **BVA** | Boundary Value Analysis | Test values near boundaries (min, max, min−1, max+1) — where errors occur most |
| **ST** | Scenario Testing | Test by real-world use scenarios from start to end (happy path, branches, error paths) |
| **EG** | Error Guessing | Guess error-prone spots based on experience (unusual input, abnormal actions, edge data) |

Combine multiple methods using `+`, example: `EP+BVA`, `ST+EG`.

### Priority

| Level | Meaning | Target Percentage |
|-----|----------|-----------------|
| **P0** | Blocking — Core function, unusable = system down | 10–15% |
| **P1** | Critical — Main function, affects business flow | 30–40% |
| **P2** | Major — Secondary function, doesn't affect main flow | 30–40% |
| **P3** | Minor — UX, edge cases, UI issues | 10–15% |

### Status

| Value | Meaning | When to use |
|---------|----------|--------------|
| **Not Run** | Not executed | Default when generating test cases |
| **Passed** | Passed | Actual result matches expected result |
| **Failed** | Failed | Actual result differs from expected result |
| **Blocked** | Blocked | Cannot execute due to dependency/environment not ready |
| **Skipped** | Skipped | Don't need to test this time (out of scope or deprioritized) |
| **In Progress** | In progress | Tester is testing, conclusion pending |
<!-- END STATIC SECTION -->

## Test Coverage Strategy

{Coverage areas, methods used, priority distribution plan}

## Test Cases

### {Category name: Navigation, Permission, UI, State/Flow, Logic, Performance, Security, Impact}

### [P0] TC-XXX-001: {Title}

- **Platform:** {Optional — omit if spec doesn't require multi-platform}
- **Category:** {Category Level 1} > {Category Level 2}
- **Test Type:** {Functional | Negative | Boundary | Validation | UI | Permission | Workflow | Security | Performance | Compatibility | Usability | Data Persistence}
- **Design Method:** {EP | BVA | ST | EG or combination}
- **Requirement:** {Source requirement reference}
- **Precondition:** {Prerequisite condition, or "None"}
- **Test Steps:**
  1. {Step 1}
  2. {Step 2}
- **Test Data:** {Concrete data — no placeholders}
- **Expected Results:**
  1. {Expected result for step 1}
  2. {Expected result for step 2}
- **Notes:**
- **Status:** Not Run
- **Actual Result:**
- **Tester:**
