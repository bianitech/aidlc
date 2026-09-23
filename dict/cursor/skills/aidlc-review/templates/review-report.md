# Review Report — {scope-name}

**Scope:** {short description — feature, PR, ticket name}
**Review date:** {YYYY-MM-DD HH:MM}
**AI Reviewer:** {model-name}
**Files in scope:**
- `{file-path-1}`
- `{file-path-2}`
- _(add more lines if needed)_

---

## Step 1 — AI Review

### Impact scope

> AI analyzes based on the code. The dev confirms in Step 2.

| Type | Content | Cause | Notes |
|------|---------|-------|-------|
| App/Web — screen & feature | {Screen name — affected feature name} | {E.g. "Because updating the function `validateProductId`, used by screens X, Y"} | N/A if none |
| API — endpoint & logic | {`METHOD /path` — affected logic} | {E.g. "Because of the response shape change of `ProductService.create`"} | breaking / non-breaking / N/A if none |
| DB change | {schema, migration, index, constraint} | {E.g. "Migration adds column `sku` to table `products`"} | N/A if none |
| Cross-team / cross-service | {other team or service that may be affected} | {E.g. "The inventory service subscribes to the event `product.created`"} | N/A if none |

### Review results

**Summary:** ✅ X &nbsp;|&nbsp; ❌ Y &nbsp;|&nbsp; ⚠️ Z &nbsp;|&nbsp; N/A W

_{If everything passes: replace the section below with **"AI review passed — no issues to address."**}_

_{Only list criteria that were ❌ or ⚠️. NEVER print ✅ Pass criteria. Each issue = one independent entry — the same ID may appear in multiple entries if there are multiple distinct issues. Dynamic criteria use the IDs `DYN-01`, `DYN-02`…_

#### {❌/⚠️} [{ID} ({short name of ID})] {Criterion name}
- **Issue:** {short sentence — what specifically is wrong}
- **Consequence:** {what happens if not fixed}
- **Location:** `{file:line}`, `{file:line}`
- **Fix suggestion:** {concrete fix suggestion | "Dev to confirm" | leave blank if none}
- **Re-review history:** _(leave blank on the first review)_
  - Round 2 (YYYY-MM-DD HH:mm): {result}
  - Round 3 (YYYY-MM-DD HH:mm): {result}

---

## Step 2 — Dev Self-Review

> Tick **[x]** once you have verified each item. This is a precondition for pushing the MR.
>
> _{If Light review: replace this entire section with `_(Skipped — Light review: small change, low risk. Step 1 AI review alone is sufficient to merge.)_`}_
>
> _{If the dev is self-fixing issues from Step 1: replace this entire section with `_(Not done — dev is fixing. Re-run the review after fixing.)_`}_

### Impact scope confirmation

- [ ] The impact scope the AI analyzed in Step 1 is accurate and complete
  - **Correction:** _{leave blank if you agree}_

_{The AI generates the checklist below based on dev-review-guide.md, filtered to the actual scope}_

{checklist}

---

## Step 3 — Peer Review (Tech Lead on the MR)

> Suggested focus points for the tech lead when reviewing the MR. Feedback is commented directly on the MR — no need to tick this file.
>
> _{If Light review: replace this entire section with `_(Skipped — Light review: small change, low risk. Step 1 AI review alone is sufficient to merge.)_`}_
>
> _{If the dev is self-fixing issues from Step 1: replace this entire section with the line `> _(Not done — re-run the review after fixing.)_`}_

**Gate (check first):** The MR has all team-required deliverables, the workflow is correct (CI passes, Step 2 self-review done, linked ticket…), and relevant stakeholders have confirmed. If it's not sufficient → send it back to the dev, do not review further.

_{The AI picks 2–4 specific questions based on the diff — see peer-review-guide.md}_

- {Suggestion 1}
- {Suggestion 2}
- {Suggestion 3}
