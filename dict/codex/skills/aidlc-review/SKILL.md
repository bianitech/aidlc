---
name: aidlc-review
version: 1.5.1
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Code review skill with a 3-step quality gate: (1) AI self-reviews code against automatically verifiable technical criteria; (2) generates a checklist for the dev to verify points AI commonly misses or gets wrong; (3) suggests criteria for the tech lead to review on the merge request. Works with any codebase — does not require the AIDLC process. Output is a review-report-YYMMDD-HHmm.md file in {reviews_dir}/{scope-name}/ (default: context/reviews/{scope-name}/). Always use this skill when the user mentions: "review code", "quality gate", "check code", "review report", "aidlc review", "code review", "verify output", "gen review report", "review PR", "review feature" — even when they say something short like "review this", "check the code", or "show me the review results".
---

# aidlc-review

## Path Configuration

Read `aidlc.config.yml` at the project root (if it exists) and map config keys to variables used throughout this skill:

```yaml
aidlc-review:
  reviews_dir: context/reviews   # → {reviews_dir}
aidlc-workflow:
  steering_dir: context/steering # → {steering_dir}
  specs_dir: context/specs       # → {specs_dir}
```

If `aidlc.config.yml` does not exist or a key is missing, use the default values shown above.

---

## Overview

The skill runs 3 consecutive review passes and merges them all into a single report file:

```
[Any code] → [Step 1: AI Review] → [Step 2: Dev Self-Review] → [Step 3: Peer Review on MR]
```

Does not require the AIDLC process — works with any codebase. When used inside an AIDLC process, additionally leverage `tasks.md`, `requirements.md`, `design.md` for more context-aware reviews.

**Who does what:**

| Step | Performed by | Action |
|------|--------------|--------|
| Step 1 | AI | Self-reviews code, writes results into the report |
| Step 2 | Developer | Ticks the checklist in the report file |
| Step 3 | Tech Lead | Reviews the MR, comments directly on the MR (does not tick the file) |

---

## Before you start

**Step 0 — Read config:** Read `aidlc.config.yml` at project root and resolve `{reviews_dir}`, `{steering_dir}`, `{specs_dir}` (see "Path Configuration" above).

Determine the following information — ask the user if you don't have enough:

1. **Review scope**: The file/module/PR/feature to review. If the user does not specify, ask a short question. In an AIDLC workflow, read `{specs_dir}/{spec-name}/tasks.md` to get the file list.

2. **Scope name** (used to name the output directory): Prefer, in order:
   - Feature/spec name in `{specs_dir}/`
   - PR / ticket name (e.g. `feat-user-auth`, `pr-123`)
   - A name provided by the user
   - If none can be derived from the sources above: ask the user a short question before creating the file (consistent with the "Creating the report file" section).

3. **Steering** (if any): Read `{steering_dir}/` to understand coding conventions and architecture. If absent, apply common best practices for the tech stack in use.

4. **Spec documents** (if any — AIDLC workflow): Read `requirements.md` and `design.md` to review with full business context and technical decisions.

---

## Review flow classification

Before starting Step 1, assess the scope of the change to choose the appropriate flow:

| Flow | When to apply | Steps to run |
|------|---------------|--------------|
| **Full review** | Significant change: multiple files, business logic, DB, API, or cross-module | Step 1 → Step 2 → Step 3 |
| **Light review** | Small change, low risk (see criteria below) | Step 1 only; skip Step 2 and Step 3 |

**Criteria for applying Light review** — assess based on the nature of the change and actual risk:

**Nature of change** (change belongs to a low-risk category):
- Text/copy edits, labels, messages, string literals that do not affect logic
- Single config, env var, or constant unrelated to a flow
- Pure rename with no behavior change
- Format/style, import order, linting auto-fix
- Adding a log or explanatory comment, no logic change
- Small isolated helper (< ~20 lines), no side effects

**Impact scope** (no risk of broad spread):
- No DB change (schema, migration, new query)
- No public API/interface change (endpoint, contract, event)
- Does not affect existing business flows
- Does not affect cross-module or cross-service
- Change scope ≤ 2 files and meaningful diff ≤ ~20 lines (excluding blank lines, imports, formatting)

**Judgment rule:** If the change **cannot cause a user-facing bug** and **does not affect business flows**, Light review is sufficient. When unsure → use Full review.

When running Light review:
- Record in the report header: `Flow: Light review — Step 2 and Step 3 skipped (small change, low risk).`
- **Step 2** section in the report: replace the entire content with `_(Skipped — Light review: small change, low risk. Step 1 AI review alone is sufficient to merge.)_`
- **Step 3** section in the report: replace the entire content with `_(Skipped — Light review: small change, low risk. Step 1 AI review alone is sufficient to merge.)_`

---

## Step 1 — AI Review

> **Goal:** The AI self-checks the implemented code against technical criteria that can be verified from the source code. This is the automated review pass, catching issues before the dev spends time reading.

Read `references/ai-review-criteria.md` for the full criteria list and an explanation of each group.

**Procedure:**

1. Determine the list of files in scope (from `tasks.md` if available, or as specified by the user, or from the PR diff).
2. Read each file in scope.
3. Analyze and report the **impact scope** — see the guidance below.
4. Evaluate each criterion in `ai-review-criteria.md`.
5. Write the results into the report following the standard table.

**Impact analysis (step 3):**

Read `references/impact-analysis-strategy.md` and follow the full process there. Fill the results into the report's "Impact scope" table using a 2-column format: `Affected Feature` (as `Screen name (Url) > Logic` or `API name (HTTP Method /endpoint) > Logic`) and `Refer` (as `cause:line → evidence:line`).

Impact Scope contains only dependencies affected by the code change — do not include the feature the requirement explicitly asked to change. Every entry must have evidence from the codebase; no guessing.

**Dynamic criteria:** Beyond the static list in `ai-review-criteria.md`, add extra criteria if the review context has specific needs (e.g. idempotency for a payment flow, rate limiting for a public API, RBAC for a permission feature).

**Result convention:**

| Symbol | Meaning |
|--------|---------|
| ✅ Pass | Meets the bar, no action needed |
| ❌ Fail | Does not meet — must fix before merge |
| ⚠️ Warning | Noteworthy but does not block merge |
| N/A | Does not apply to this feature/tech stack |

When marking N/A, write a short reason in the Notes column (e.g. "N/A — no DB in this feature").

**Rules for recording review results:**

Still **evaluate all criteria** to get the counts for the Summary line (`✅ X / ❌ Y / ⚠️ Z / N/A W`), but the detail section follows these rules:

- **DO NOT print any group or criterion with a ✅ Pass result** — not in a table, heading, list, or note.
- Only write a detail entry for ❌ Fail and ⚠️ Warning criteria.
- If **all criteria pass** → write exactly one line: `"✅ No issues found — all criteria passed."` and stop; do not add anything else.

Each issue is an independent entry, numbered sequentially `#1`, `#2`, … from the top of the report. One criterion with multiple distinct issues → multiple entries, each with its own number. Format of each entry:

```
- [ ] #{n} {❌/⚠️}: {Criterion name}
  - **Current state:** {observable fact from the code — fact only, no inference}
  - **Issue / Risk:** {consequence or risk — inference only, no fact}
  - **Location:** [`path/to/file.go:42`]({relative-prefix}/path/to/file.go#L42), [`path/to/file.go:18`]({relative-prefix}/path/to/file.go#L18)
  - **Suggestion:** {concrete fix suggestion | "Dev to confirm" | leave blank if none}
  - **Feedback:** _(Dev fills in response or notes for this issue)_
  - **Action:** _(Dev or agent fills in the action taken when fixing)_
```

The **History** field is omitted on the first review — added only when re-reviewing.

> **Important rule:** The dev or agent performing the fix must fill in **Action**; the reviewer only ticks `[ ]` → `[x]` after verifying.

**Current state** records only pure fact: what is observable in the code. **Issue / Risk** records only inference: what may happen as a consequence. Never mix fact and inference in the same field. **Location** must be a full path from the project root as a markdown link with a line number, using the relative-path prefix (see "Relative path prefix for markdown links" in Output writing rules). Do not use nested parentheticals. If you are unsure how to fix, write `(dev to review — {reason})` in Suggestion instead of leaving it blank.

---

## After Step 1 — Create the report and ask the dev

**Mandatory step — always do this first:** Create the report file with the full Step 1 results (impact scope, the full criteria status, the list of ❌ Fail and ⚠️ Warning). See the guidance in the "Creating the report file" section below.

After the report file has been created and the Step 1 results announced:

**If there is no ❌ Fail** → continue to Step 2 and Step 3 immediately.

**If there is at least one ❌ Fail** → ask the dev a short question:

> _"There are [Y] issues to fix before merge. Do you want me to fix them now, or fix them yourself?"_

- **Dev fixes:** Mark Step 2 and Step 3 in the report as `_(Not done — dev is fixing. Re-run the review after fixing.)_`, then announce _"Re-run the review once you're done fixing."_ Stop here.
- **AI fixes:** Fix the ❌ Fail issues, then continue to Step 2 and Step 3 as usual.

---

## Re-review (Round 2+)

When the dev reports the fixes are done and asks for another review:

**Re-review scope — only check:**
- The criteria that were ❌ Fail in the previous review
- New/changed code in the fix (do not re-read files outside the modified scope)

The ✅ Pass and N/A results from the previous report are kept as-is — not re-run.

**Check for design drift (if design docs exist):**

If the project has `design.md` or an equivalent design document: compare the fixed code against it. If the fixed code diverges from the documented design — even if the fix is technically correct — record it in the report:

> `[Design Drift]` {describe the divergence} — Dev needs to update the design document.

Applies to both AI fixes and dev fixes.

**Update the existing report file — do not create a new one.** A re-review belongs to the same original review session. For each entry that was ❌ Fail: tick `[ ]` → `[x]` and update the emoji if resolved, then **append** a new line to the end of the **History** field — do not delete previous history lines:

```
- [x] #{n} ✅: {Criterion name}
  - **Current state:** {keep the original content}
  - **Issue / Risk:** {keep the original content}
  - **Location:** [`path/to/file.go:line`]({relative-prefix}/path/to/file.go#Lline)
  - **Suggestion:** {keep or supplement}
  - **Feedback:** {dev's response}
  - **Action:** {action taken}
  - **History:**
    - Round 2 (YYYY-MM-DD HH:mm): {short result}
    - Round 3 (YYYY-MM-DD HH:mm): {short result}  ← append, do not delete the line above
```

If a fix introduces a new issue, create a new entry following the Step 1 format (with the next sequential number).

---

## Step 2 — Dev Self-Review Checklist

> **Goal:** Generate a checklist for the developer to verify the points that **only a human can confirm** — especially the ones AI agents commonly miss or get wrong in practice.

Read `references/dev-review-guide.md` for the full static criteria.

**Important — only include checklist items relevant to the scope:** Do not list every possible criterion. Filter based on the type of code under review:

| Group | Include only when |
|-------|-------------------|
| Impact scope confirmation | Always |
| A — Business correctness & integration | Always |
| B — Data & Database | There is a DB migration, query, or schema change |
| C — Naming & readability | Always |

**Total item limit: at most 10 checkboxes** (static and dynamic combined). A checklist that is too long loses its practical value — the reviewer ticks through carelessly. If after group filtering it still exceeds 10, prioritize the highest-risk items and drop the ones least likely for AI to get wrong for this feature.

**Dynamic criteria:** Add only when there is budget left (total < 10). Prioritize concrete risks observed in Step 1 — do not add generic criteria already covered by the static groups.

**Output format:** Each item uses the full format — same structure as an AI Review entry. The AI pre-fills the fields that can be determined from the code (Current state, Location, Suggestion); leave Feedback and Action blank for the dev to fill in:

```
- [ ] #{n}: {checklist item description}
  - **Current state:** {what the AI observed related to this criterion — fact}
  - **Issue / Risk:** {risk if the criterion is not satisfied — inference}
  - **Location:** [`path/to/file.go:line`]({relative-prefix}/path/to/file.go#Lline)
  - **Suggestion:** {concrete guidance for the dev to self-verify}
  - **Feedback:** _(Dev fills in response)_
  - **Action:** _(Dev fills in the action taken)_
```

Use sequential numbers continuing from the AI Review section (do not reset to #1). The dev ticks `[x]` in the report file after verifying each item.

---

## Step 3 — Peer Review Suggestions (Tech Lead on MR)

> **Goal:** Suggest focus points for the tech lead when reviewing the merge request. Peer review adds a systems-level perspective the dev cannot see for themselves — it is not about re-confirming what the dev already did in Step 2.

Read `references/peer-review-guide.md` for the list of strategic lenses and guidance on generating suggestions.

**How to do it:** Read the PR diff → pick **2–4 specific questions** from the lenses relevant to the actual changes in the diff. Do not pick evenly across all lenses — only generate questions for lenses that are actually relevant.

**Do not repeat Step 2:** Points the dev already confirmed (tests pass, business correctness, notifying stakeholders, DB safety, naming) — the tech lead does not need to re-check.

**Output format:** A bullet list (`- specific question`). This is suggested input for the tech lead — not a checklist to tick in the file. Feedback will be commented directly on the MR.

---

## Output writing rules

Applies to all content in the report — AI Review entries, Dev Self-Review checklist, Peer Review suggestions.

**Writing principles:** Read and follow all of `references/writing-principles.md` before writing any content into the report.

**Voice:** Write as a colleague explaining a problem to another colleague — not writing academic technical documentation.

**When citing an ID:** Every ID must include two things — (1) a one-sentence summary so the reader understands immediately without looking it up, and (2) a link to the source file if the line can be identified.

- **If you know the source file and line:** use a markdown link `[ID](file-path#Lxx)`, followed by a dash and the content summary.
  - Example: `[BR-014](context/specs/order/requirements.md#L45) — maximum 99 products per order`
- **If you cannot identify file:line (fallback):** write the ID with a summary in parentheses — `BR-014 (maximum 99 products per order)`.
- **Never write a bare ID** under any circumstance.

To find the line of an ID in the spec: grep `BR-014` in `{specs_dir}/{spec-name}/requirements.md` and `design.md`. For technical criteria: grep the ID in `references/ai-review-criteria.md` and `references/dev-review-guide.md`.

**File references in the report:** Every mention of a file name anywhere in the report MUST use the full path from the project root as a markdown link with a line number:

```
✅ [`src/services/order_service.go:42`](../../../src/services/order_service.go#L42)
❌ `order_service.go:42`                    — missing full path
❌ src/services/order_service.go:42         — missing markdown link
```

**Method/function references in the report:** Every mention of a method name anywhere in the report MUST include the full `file:method` path from the project root as a markdown link pointing to the definition line:

```
✅ [`src/services/order_service.go:OrderService.Create`](../../../src/services/order_service.go#L15)
❌ `Create()`           — no file path
❌ `OrderService.Create` — missing file path and link
```

**Relative path prefix for markdown links:** The report file is located at `{reviews_dir}/{scope-name}/`, not at the project root. All markdown link URLs must be relative to the report file's location — not relative to the project root.

How to compute the prefix — count path segments in `{reviews_dir}/{scope-name}`:
- `context/reviews/{scope}/` → 3 segments → prefix = `../../..`
- `reviews/{scope}/` → 2 segments → prefix = `../..`

Apply: keep the display text as the root-relative path; prefix the URL accordingly:

```
✅ [`src/services/order.go:42`](../../../src/services/order.go#L42)   — report at context/reviews/{scope}/
❌ [`src/services/order.go:42`](src/services/order.go#L42)            — broken link, missing prefix
```

**❌/⚠️ entry structure:** The fields **Current state**, **Issue / Risk**, **Suggestion** must be three separate lines — do not pack all three into one sentence, do not use nested parentheticals like `[assertion] — [concept] ([reference code])`. **Current state** records only fact; **Issue / Risk** records only inference.

---

## Creating the report file

**Read the template:** `templates/review-report.md`

**File name:** `review-report-YYMMDD-HHmm.md`
- Example: `review-report-260920-1435.md`

**Location:** `{reviews_dir}/{scope-name}/review-report-YYMMDD-HHmm.md`

**Determine scope-name** — prefer, in order:
1. Feature/spec name (AIDLC: directory name in `{specs_dir}/`)
2. PR or branch name (e.g. `feat-user-auth`, `pr-123`)
3. A name provided by the user
4. Unclear → ask a short question before creating the file

Create the `{reviews_dir}/{scope-name}/` directory if it does not exist. Fill in the full content per the template — do not leave any section blank.

---

## Announcing results

After creating the report file, give a short announcement:

1. The full path of the report file.
2. Step 1 summary: `X ✅ / Y ❌ / Z ⚠️`.
3. If there are ❌ Fail: a short list of items to fix (`#{n}` + one-line description).
4. If there are ⚠️ Warning: a short list of warning items (`#{n}` + one-line description) and suggest the user evaluate each issue to decide whether to fix it before merging.
5. Remind the dev to continue ticking Step 2 and to forward the Step 3 suggestions to the tech lead when opening the MR.
