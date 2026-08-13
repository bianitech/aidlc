# Deduplication Rules

Apply before producing the final test cases.

---

## Detecting Duplicates

Two cases are considered **duplicates** when **all** of the following elements are the same:

- Module/feature
- Role/permission context
- Preconditions
- Action under test
- Input category (the type of input, not the specific value)
- Expected result

**Different wording ≠ different test case.**

---

## Merge Similar Cases

When multiple cases test the same behavior and only differ in a specific value → merge into 1 case, listing multiple values in the Test Data.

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

Keep cases separate when **any** of the following elements differ in a meaningful way:

| Different element | Reason | Example |
|--------------|-------|-------|
| Role/permission | Behavior differs by permission | Admin delete vs User delete |
| Workflow stage | Processing logic differs | Delete Draft vs delete Approved |
| Validation rule | Error message differs | Empty email → "Required" vs wrong format → "Invalid" |
| Error message | Need to verify each message | |
| Business risk/severity | Impact differs | Wrong amount (Critical) vs wrong label (Minor) |
| UI vs Backend validation | 2 layers of checking | Frontend block vs Backend 400 |
| Outcome | Different consequences | Submit OK vs Submit rejected |

---

## State Variant Dedup

### Principle

If a business rule has already been verified by a specific test case, **do not** create an additional variant that only differs in the initial data state but verifies the same objective.

### Judgment criteria

**Ask: "What does the new test case verify that's DIFFERENT from the existing case?"**
- If you can answer (verifies a different behavior/rule) → KEEP
- If you can't answer (verifies the same rule, only differs in data setup) → REMOVE

### Example

✅ Already have:
```
TC-01: Verify system report shows [System] tag
TC-02: Verify custom report does NOT show [System] tag
```

❌ No need to add:
```
TC-03: Verify when only custom reports exist, no [System] tag shown
TC-04: Verify after adding new system report, [System] tag auto-appears
TC-05: Verify after deleting system report, custom report still has no tag
```
→ TC-03/04/05 verify the same rule as TC-01/02, only differing in initial data state.

---

## Scene Modifier Dedup

### Principle

Do not create a new case by adding "when simultaneous", "when mixed", "when coexisting" to an existing case, if it verifies the same objective.

### Example

✅ Already have:
```
TC-01: Verify system reports sort above custom reports
```

❌ No need to add:
```
TC-02: Verify sort order correct when system and custom reports coexist
```
→ "coexist" is simply the implicit precondition of TC-01. Same assertion.

### Criteria

Remove the modifier ("simultaneous", "mixed", "coexisting") → if the 2 cases have the same core assertion → merge them, keeping the more clearly worded case.

---

## Quality Check for Each Remaining Case

After deduplication, each case must pass 5 questions:

1. **What does it cover?** — Which requirement/business rule/risk?
2. **Can it be executed?** — Are the steps clear, with no need to guess?
3. **Can it be verified?** — Is the expected result concrete and observable?
4. **Is it unique?** — Has no other case already proven the same behavior?
5. **Is a failure valuable?** — If the case fails, does the information help isolate the bug?
