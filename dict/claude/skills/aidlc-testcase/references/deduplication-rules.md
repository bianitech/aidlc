# Deduplication Rules

Apply before final test case output.

---

## Duplicate Detection

Two cases are considered **duplicate** when **all** the following factors are identical:

- Module/feature
- Role/permission context
- Preconditions
- Action under test
- Input category (type of input, not specific value)
- Expected result

**Different wording ≠ different test case.**

---

## Merge Similar Cases

When multiple cases test same behavior, differing only in specific values → merge into 1 case, listing multiple values in Test Data.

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

| Different factor | Reason | Example |
|--------------|-------|-------|
| Role/permission | Behavior differs by permission | Admin delete vs User delete |
| Workflow stage | Logic varies by state | Delete Draft vs Delete Approved |
| Validation rule | Error message differs | Email empty → "Required" vs invalid → "Invalid" |
| Error message | Each message needs verification | |
| Business risk/severity | Different impact | Wrong money (Critical) vs wrong label (Minor) |
| UI vs Backend validation | 2 validation layers | Frontend block vs Backend 400 |
| Outcome | Different result | Submit OK vs Submit rejected |

---

## State Variant Dedup

### Principle

If 1 business rule already verified by 1 specific test case, do **not** create another variant that differs only in initial data state, verifying the same goal.

### Decision criteria

**Ask: "What DIFFERENT thing does the new test case verify compared to existing case?"**
- Can answer (different behavior/rule) → KEEP
- Cannot answer (same rule, just different data setup) → REMOVE

### Example

✅ Already have:
```
TC-01: Verify system report shows [System] tag
TC-02: Verify custom report does NOT show [System] tag
```

❌ Don't need:
```
TC-03: Verify when only custom reports exist, no [System] tag shown
TC-04: Verify after adding new system report, [System] tag auto-appears
TC-05: Verify after deleting system report, custom report still has no tag
```
→ TC-03/04/05 verify same rule as TC-01/02, just different initial data state.

---

## Scene Modifier Dedup

### Principle

Do not create new case by adding "when simultaneously", "when mixed", "when coexisting" to existing case, if verifying same goal.

### Example

✅ Already have:
```
TC-01: Verify system reports sort above custom reports
```

❌ Don't need:
```
TC-02: Verify sort order correct when system and custom reports coexist
```
→ "coexist" is implicit precondition of TC-01. Same assertion.

### Criteria

Drop modifier ("simultaneously", "mixed", "coexist") → if 2 cases have same core assertion → merge, keep clearer wording.

---

## Quality Check After Dedup

After deduplication, each remaining case must pass 5 questions:

1. **Covers what?** — Which requirement/business rule/risk?
2. **Executable?** — Steps clear, no guessing needed?
3. **Verifiable?** — Expected result concrete, observable?
4. **Unique?** — No other case already proves this behavior?
5. **Value if fails?** — Does failure help isolate the bug?
