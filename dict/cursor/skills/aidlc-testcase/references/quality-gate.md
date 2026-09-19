# Quality Gate Checklist

Run entire checklist after Phase 6 (Deduplication). If issues found → **fix before output**, do not record in file.

---

## A. Coverage

```
□ Coverage ≥ 95% — each requirement has ≥1 test case
□ 8 test groups reviewed (case present or reason documented if skipped):
    □ Navigation
    □ Permission
    □ UI
    □ State / Flow
    □ Logic > Invalid cases
    □ Logic > Error cases
    □ Logic > Happy cases
    □ Performance / Security / Impact (as applicable)
□ Each requirement covered by ≥1 design method (EP/BVA/ST/EG)
□ No "invented" test cases outside requirements
□ Uncovered requirements → documented in Open Questions
```

---

## B. Priority & Distribution

```
□ P0 within 10–15% range
□ P1 within 30–40% range
□ P2 within 30–40% range
□ P3 within 10–15% range
□ All cases have Priority assigned
□ P0 only for core flows or security/money critical
    (Not assigned to all "important" cases)
```

---

## C. Test Case Format

```
□ No placeholders: {email}, {username}, {password}, {value}... — use specific data
□ Step count = Expected Result count (per case)
□ Each step has 1 action (no mixing action + verify)
□ Expected Result: observable + verifiable (not "system handles correctly")
□ Title: describes specific behavior (not "test login works", "verify valid")
□ Each case has 1 clear purpose
```

---

## D. Category & Organization

```
□ Each case has valid Category (not empty, correct format Level1 > Level2)
□ Cases in same Category grouped together in output
□ Each Category has ≥2 cases (no single-case categories)
□ Category names in English, Title Case
□ Order within Category: main case → variations → by frequency → natural flow
```

---

## E. Traceability

```
□ Each case has Requirement field pointing to source requirement
□ Traceability matrix: each requirement ID ↔ list of test case IDs complete
□ No orphan test case (must link to requirement)
```

---

## F. Deduplication (spot-check)

```
□ No cases with different titles testing same behavior
□ 3 overlap zones checked:
    □ EP ↔ BVA in Logic > Invalid cases
    □ Permission ↔ Security
    □ Happy case ↔ Impact
□ Cases combining data (e.g., multiple invalid email formats in 1 case) are merged correctly
```

---

## Problem Handling

| Severity | Issue | Action |
|---------|--------|-----------|
| **Critical** | Coverage < 80%, placeholder data present, missing traceability | Fix immediately before output |
| **Medium** | P0 > 20% or < 5%, category errors | Fix before output |
| **Minor** | Few unclear titles, category order | Fix if possible, note if not |

Quality gate results are **NOT recorded in file output**.
