# Deduplication Rules

Apply before outputting final test cases.

---

## Detecting Duplicates

Two cases are considered **duplicates** when **all** of the following are identical:

- Module/feature
- Role/permission context
- Preconditions
- Action under test
- Input category (type of input, not specific values)
- Expected result

**Different wording ≠ different test case.**

---

## Merge Similar Cases

When multiple cases test the same behavior and only differ in specific values → merge into 1 case, list multiple values in Test Data.

### Example

❌ **Duplicate — 3 separate cases:**
```
TC-01: Verify invalid email "abc" is rejected
TC-02: Verify invalid email "abc@" is rejected
TC-03: Verify invalid email "abc.com" is rejected
```

✅ **Correct — 1 merged case:**
```
TC-01: Verify invalid email format is rejected
Test Data: "abc", "abc@", "abc.com"
```

---

## Keep Separate (DO NOT merge)

Keep cases separate when **any** of these factors differ meaningfully:

| Differing factor | Reason | Example |
|------------------|--------|---------|
| Role/permission | Behavior differs by permission | Admin deletes vs User deletes |
| Workflow stage | Processing logic differs | Delete Draft vs delete Approved |
| Validation rule | Error message differs | Email empty → "Required" vs wrong format → "Invalid" |
| Error message | Need to verify each message | |
| Business risk/severity | Impact differs | Wrong amount (Critical) vs wrong label (Minor) |
| UI vs Backend validation | 2 verification layers | Frontend blocks vs Backend 400 |
| Outcome | Consequence differs | Submit OK vs Submit rejected |

---

## State Variant Dedup

### Principle

If 1 business rule is already verified by 1 specific test case, **do not** create additional variants that only differ in initial data state while verifying the same objective.

### Decision criteria

**Ask: "What does the new test case verify that is DIFFERENT from the existing case?"**
- If answerable (verifies different behavior/rule) → KEEP
- If not answerable (verifies same rule, only differs in data setup) → REMOVE

### Example

✅ Already have:
```
TC-01: Verify system report shows [System] tag
TC-02: Verify custom report does NOT show [System] tag
```

❌ Do not need to add:
```
TC-03: Verify when only custom reports exist, no [System] tag shown
TC-04: Verify after adding new system report, [System] tag auto-appears
TC-05: Verify after deleting system report, custom report still has no tag
```
→ TC-03/04/05 verify the same rule as TC-01/02, only differ in initial data state.

---

## Scene Modifier Dedup

### Principle

Do not create new cases by adding "simultaneously", "mixed", "coexisting" to an existing case if they verify the same objective.

### Example

✅ Already have:
```
TC-01: Verify system reports sort above custom reports
```

❌ Do not need to add:
```
TC-02: Verify sort order correct when system and custom reports coexist
```
→ "coexist" is the implicit precondition of TC-01. Same assertion.

### Criteria

Remove modifier ("simultaneously", "mixed", "coexisting") → if 2 cases have the same core assertion → merge, keep the more clearly worded case.

---

## Quality Check for each remaining case

After dedup, each case must pass 5 questions:

1. **Covers what?** — Which requirement/business rule/risk?
2. **Executable?** — Steps are clear, no guessing needed?
3. **Verifiable?** — Expected result is concrete, observable?
4. **Unique?** — No other case already proves the same behavior?
5. **Valuable on failure?** — If the case fails, does the information help isolate the bug?
