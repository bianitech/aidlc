# Impact Analysis Strategy (token-optimized)

> Goal: determine the impact scope **precisely enough to be useful** without scanning the entire source code. Core principle: **Search, don't read** — use `git diff` and `grep` (returning only path + matching lines) instead of reading whole files. Only read a full file when you genuinely need to make a judgment at a high-risk boundary.

---

## Principles

1. **The diff is the source of truth; do not re-read the whole file.** What changed is in the diff — that is the only starting point. Do not read an entire file just to learn which lines changed.
2. **Only the "public surface" propagates outward.** Changing a local variable or the logic inside a private function → no downstream impact. Only public symbols (exported functions/classes, API routes, DB tables, events, config keys) can affect other places.
3. **Trace 1 hop, do not recurse fully.** Finding the direct callers of a changed symbol is enough. Only go to hop 2 when hop 1 touches a shared service / high-risk boundary.
4. **Have a budget.** Set a cap on the number of files read in full (default ≤ 5). If a symbol is referenced in too many places (e.g. > 20), report "wide blast radius" instead of listing them all.

---

## 4-step procedure

### Step 0 — Get the diff (do not read files)

Choose the diff source based on the state of the code under review (prefer `--stat` first to gauge the scale, then look at the detailed diff):

- **Uncommitted changes in the working directory** (the most common local-review case): `git diff` (unstaged) and `git diff --staged` (staged). Combine both so nothing is missed.
- **Against a clear base** (a feature branch, no MR/PR needed yet): `git diff <base>...<head>` — e.g. `git diff main...HEAD`. If you just finished coding and have both commits and uncommitted changes, additionally combine `git diff`/`git diff --staged` so nothing is missed.
- **Base cannot be determined**: ask the user for the base to compare against, or default to the main branch (`main`/`master`) if it can be inferred.
- **No git** (reviewing standalone code): use the file list in the scope provided by the user.

### Step 1 — Extract the changed "public surface"

Looking only at the diff, list the things that can propagate outward:

| Type | Signal in the diff |
|------|--------------------|
| Public function/method signature change | `+`/`-` lines on an exported/public function declaration |
| Exported class/type/interface change | added/removed field, changed type |
| API endpoint | new/modified route definition (path, method, request/response) |
| DB schema | new migration file, changed column/table/index/constraint |
| Event / message / queue | changed event name, topic, payload |
| Public config / env / constant | new/changed/removed key |

If there is **no** public surface change (only internal function edits) → the impact scope is contained within the directly changed files. **Stop here**, note clearly "no public surface change" and skip Steps 2–3.

### Step 2 — Trace downstream with grep (do not read files)

For each public symbol changed in Step 1, grep the symbol name across the codebase:

- Use `output_mode: "files_with_matches"` (or `count`) first to count/list the referencing files — the cheapest option.
- Exclude the changed file itself and test files when you need the production picture.

Heuristics:
- A symbol with a distinctive name (e.g. `calculateInvoiceTax`) → grep directly, clean results.
- A symbol with a generic name (e.g. `handle`, `data`, `get`) → narrow by grepping with a namespace/prefix, or grep the module's import path instead of the function name.

### Step 3 — Read in full only when a judgment is needed

Only read a full file when both conditions hold:
- The grep results are **ambiguous** (unclear whether it's a real usage or a name collision), **and**
- That file is at a **high-risk boundary** (shared service, cross-team module, code related to money/permissions/security).

Within the ≤ 5 file budget. Over the cap → report "needs manual dev confirmation" for the rest.

---

## Filling the report: from grep results → screen / endpoint name

The impact scope must be at the level of **feature / screen / endpoint name** — do not list files, classes, or modules.

### Determine the screen / feature name (App/Web)

From the referencing file list (Step 2), infer the screen name in priority order:

1. **File/component name**: `ProductListPage.tsx` → "Product list screen", `AddProductForm.tsx` → "Add product screen". Use the file name to infer, no need to read the content.
2. **Router file** (if confirmation is needed): grep the component name in the router file to find the route path, then infer the screen name. Do this only when the file name is not clear enough.
3. **Cannot be determined**: write "(unclear — dev to confirm)".

### Determine the endpoint & logic (API)

Take it directly from Step 1 (the route definition in the diff). Write it as "`METHOD /path` — description of the affected logic". State clearly whether it's breaking or non-breaking:
- Breaking: removing/changing the type of a parameter, changing the response shape, removing a field
- Non-breaking: only adding an optional field

### Filling the "Cause" column

The Cause column records the **reasoning chain** that led to the impact conclusion — so the dev and tech lead can verify or refute it. Format:

> "Because `{changed symbol}` is used by `{screen / endpoint / service}`"

Examples:
- "Because updating the function `validateProductId`, which both the Add product and Edit product screens call"
- "Because of the response shape change of `ProductService.create` — `POST /api/products` depends on it directly"
- "Because the migration drops the column `legacy_sku` — the `products` table has data in this column"

If you're unsure of the reasoning chain → write "(unclear — dev to confirm)" instead of making it up.

### DB and Cross-team / Cross-service

- **DB changes**: take them from the migration / schema file in the diff (Step 1). No need to scan the DB.
- **Cross-team / cross-service**: if the downstream (Step 2) touches another team's directory/module, a shared library, or an API client calling an external service → flag it. If you're unsure of the team boundary → write "(unclear — dev to confirm)".

---

## When to write "(unclear — dev to confirm)"

Better to report uncertainty than to scan dozens more files to be sure. Use this label when:
- The symbol name is too generic, grep is noisy, and it's not worth the tokens to filter manually.
- You've exceeded the file-read budget.
- The file/component name is not clear enough to infer the screen name.
- The team/service boundary cannot be determined from the directory structure.

This is not a failure — the dev will re-confirm the full scope in Step 2.
