# Impact Analysis Strategy (Impact Scope)

## 1. Objective

Analyze a code change and list the **Impact Scope** of that change.

### Definition

**Impact = dependencies affected by the code change.**

Do not include in the Impact Scope the feature that the requirement explicitly asks to change.

Example:

* The requirement asks to change feature `A`.
* The code change modifies logic `A`.
* `B` calls or depends on `A`.
* `C` uses the output/data produced by `A`.

Result:

* `A` = **not Impact Scope** if `A` is the feature the requirement explicitly asks to change.
* `B`, `C` = **Impact Scope** if there is evidence they are affected by the code change.

If there is no requirement:

> There is no predefined scope to exclude. List all areas with evidence of being affected by the code change.

---

## 2. Input

The skill can receive:

* Code diff / changed files
* Pull request
* Commit
* Requirement / ticket / specification, if available
* Repository source code
* Architecture / API / screen documentation if available

Requirement is **optional**.

---

## 3. Two cases

### Case A — Clear requirement

First determine:

> Which features does the requirement directly ask to change?

This is the **Requirement Scope**.

Requirement Scope **must not be included in Impact Scope**.

Then analyze the dependencies of the code change to find other affected features.

Example:

```text
Requirement:
Change the shipping fee calculation logic.

Changed:
ShippingFeeCalculator

Dependency:
Checkout → ShippingFeeCalculator
Invoice → Order.shippingFee
Reporting → Order.shippingFee
```

Impact Scope:

```text
Checkout (/checkout) > Display Shipping Fee
Invoice (/invoices/:id) > Calculate/Display Shipping Fee
Reporting > Shipping Fee Data
```

Do not list:

```text
Shipping fee calculation
```

if that is the feature the requirement asks to change.

#### Important

Do not exclude a dependency just because the requirement says that feature is "out of scope".

If the code change actually affects a feature marked out of scope in the requirement, it must still be listed in the Impact Scope.

Example:

```text
Requirement:
- In scope: Product search
- Out of scope: Recommendation

Code change:
Shared SearchQuery model changed.

Recommendation → RecommendationService
                 → Shared SearchQuery
```

Result:

```text
Recommendation > Recommendation Logic
```

is still Impact Scope because this is a real dependency affected by the change.

---

### Case B — No requirement

There is no predefined scope to exclude.

Analyze the entire repository to find dependencies affected by the code change.

Only include in Impact Scope when there is evidence.

Do not guess based on module names, file names, or business assumptions.

If there is insufficient evidence, do not list it as impacted.

---

## 4. How to identify affected dependencies

Analyze along the following dimensions.

### 4.1. Direct dependency

Find functions, classes, services, modules, or components that directly:

* call the modified function/method
* import the modified module
* implement/extend the modified interface
* consume the modified API
* use the modified type/model/schema
* read the output of the modified logic
* write/read data whose behavior has changed

Example:

```text
SearchService.search()
        ↑
SearchController
```

If `SearchService.search()` changes and `SearchController` depends on its behavior:

```text
SearchController → search endpoint
```

is impacted.

---

### 4.2. Indirect dependency

Trace dependencies across multiple hops.

Example:

```text
A
↓
B
↓
C
↓
D
```

If the code change at `A` changes behavior that `C` or `D` depends on, `C` and `D` must be considered impacted.

Do not limit impact analysis to the direct caller.

---

### 4.3. Data dependency

Analyze dependencies through data as well.

Example:

```text
TaxCalculator
    ↓
Order.taxAmount
    ↓
InvoiceService
```

`InvoiceService` does not call `TaxCalculator` directly but uses the changed data.

If there is evidence that `InvoiceService`'s behavior depends on that data, list:

```text
Invoice (/invoices/:id) > Tax Calculation/Display
```

---

### 4.4. API / contract dependency

If the code change affects:

* API request
* API response
* HTTP status
* validation
* DTO
* schema
* event
* message
* serialization format

then find all consumers of that contract.

Example:

```text
GET /orders/{id}
        ↓
OrderResponse
        ↓
Web UI
Mobile API consumer
External service
```

Affected consumers must be included in the Impact Scope if there is evidence.

---

### 4.5. Configuration dependency

Analyze dependencies through:

* configuration
* feature flag
* environment variable
* routing
* dependency injection
* build configuration

If the code change affects the behavior of a configuration or its consumers, consider those consumers.

---

### 4.6. Shared component dependency

Pay special attention to:

* shared utility
* common library
* base class
* shared component
* common model
* shared DTO
* shared validation
* shared middleware

A change to a shared component can affect many features.

Trace actual consumers before drawing conclusions.

---

## 5. Evidence rule

Every Impact Scope entry must have **evidence from the codebase**.

Evidence in priority order:

1. Direct code reference
2. Call/reference relationship
3. Data flow
4. API/contract usage
5. Configuration/dependency relationship
6. Documentation with a clear mapping to code

Do not treat the following as sufficient evidence:

* File name that seems related
* Module name that seems related
* Guessed business behavior
* "May be affected" with no reference found
* General domain knowledge

If no evidence is found, **do not include it in the Impact Scope**.

---

## 6. Identifying "affected feature"

Output must represent the dependency in the form:

```text
<Screen name (Url)> or <API name (HTTP Method /endpoint)> > <Affected logic name>
```

Examples:

```text
Order Detail (/orders/:id) > Calculate Order Total
Get Order Detail (GET /orders/{id}) > Build Order Response
Checkout (/checkout) > Calculate Shipping Fee
Create Order (POST /orders) > Validate Order Price
```

### Mapping

If the dependency is in the UI:

```text
<Screen name (Url)> > <Logic name>
```

Examples:

```text
Checkout (/checkout) > Display Shipping Fee
Order Detail (/orders/:id) > Calculate Order Total
```

If the dependency is in the API:

```text
<API name (HTTP Method /endpoint)> > <Logic name>
```

Examples:

```text
Get Order Detail (GET /orders/{id}) > Build Order Detail Response
Create Order (POST /orders) > Validate Order Amount
```

If neither screen nor endpoint can be identified:

```text
<Module/Component> > <Logic name>
```

Example:

```text
InvoiceService > Calculate Tax Amount
```

Do not invent screen or endpoint names if the repository does not provide evidence.

### General naming principles

Applies to screen names, API names, and logic names:

- **Prefer names already established in the project**: If you have already read project documentation (steering, spec, requirements, design, API docs…) and a screen / API / feature name is already defined there, use that exact name — do not rename it.
- **Name based on meaning, not technical identifiers**: Read the code or documentation to understand *what the feature does*, then name it to describe the actual business action. Avoid generic technical names (`handleRequest`, `processData`, `execute`) if they do not convey the actual business behavior.
- **The name must answer**: *"What is this screen / API / feature doing for the user or system?"*

### How to determine the screen name and URL

Apply the general naming principles, then look for technical sources in priority order:

1. **File/component name**: Infer from the file name if it is clear enough. E.g. `CheckoutPage.tsx` → `Checkout (/checkout)`.
2. **Router file**: If the URL is not clear yet, grep the component name in the router file to find the corresponding route path.
3. **Cannot be determined**: Skip the name, do not fill in a placeholder.

### How to determine the API name and endpoint

Apply the general naming principles, then look for technical sources in priority order:

1. **Route definition in the diff or controller**: Get `HTTP Method + /path` from a decorator or route registration (`@Get`, `router.get`, `app.get`…).
2. **Cannot be determined**: Skip the name, do not fill in a placeholder.

### How to determine the affected logic name

The logic name describes the **specific feature affected** within that screen or API — not a file or class name.

Apply the general naming principles, then look for technical sources in priority order:

1. **Function/method name**: Use as a starting point if the function name already describes the business behavior clearly. E.g. `calculateShippingFee()` → `Calculate Shipping Fee`.
2. **Cannot be determined**: Skip the name, do not fill in a placeholder.

---

## 7. Refer column

Each impact entry must reference the code that causes the effect.

The `Refer` column must contain:

```text
<file path>:<line> → <evidence file>:<line>
```

Where:

* **Before `→`**: file/line in the code change that causes the impact
* **After `→`**: file/line proving the dependency (can be omitted if the same file as the first part)

Example:

```text
src/services/TaxCalculator.ts:42 → src/services/InvoiceService.ts:87
```

If the environment provides a repository URL, create a markdown link directly to the file/line.

### The reference must point to:

> Which file/line in the code change causes this dependency to be affected.

Do not only reference the dependency's own file.

---

## 8. Output format

Return only the main Impact Scope table.

| # | Affected Feature                                         | Refer                                          |
|---|----------------------------------------------------------|------------------------------------------------|
| 1 | Checkout (/checkout) > Calculate Order Total             | `TaxCalculator.ts:42` → `OrderService.ts:87`   |
| 2 | Get Order Detail (GET /orders/:id) > Build Response      | `OrderService.ts:87`                           |
| 3 | Invoice Detail (/invoices/:id) > Display Tax Amount      | `TaxCalculator.ts:42` → `InvoiceService.ts:31` |

If no impact is found:

```text
No affected dependencies identified from the code change based on available evidence.
```

---

## 9. Exclusion rules

Do not include in the table:

### 9.1. The feature the requirement explicitly asks to change

If:

```text
Requirement Scope:
Checkout > Calculate Shipping Fee
```

and the code change is within that logic, do not include it in the Impact Scope.

### 9.2. A file/module that is only changed but is not a dependency

A changed file does not mean impacted functionality.

### 9.3. A caller that does not truly depend on the changed behavior

The fact that a module imports or calls a function does not automatically mean that module is affected.

You must determine whether the behavior/data/contract that the caller is using has actually changed.

### 9.4. Hypothetical impact

Do not list:

```text
May affect Mobile App
May affect External System
May affect Reporting
```

if there is no evidence in the repository or documentation.

---

## 10. Analysis principles

### Rule 1 — Impact is not Change Scope

```text
Change Scope:
What the code change directly modifies.

Impact Scope:
The dependencies affected by that change.
```

### Rule 2 — Requirement is only used to exclude the intended scope

With requirement:

```text
Impact = Dependencies affected by change
          - Functions explicitly/directly targeted by requirement
```

Without requirement:

```text
Impact = All evidenced affected dependencies
```

### Rule 3 — No guessing

Only conclude impacted when there is evidence.

### Rule 4 — Trace multiple hops

Do not stop at the direct caller.

### Rule 5 — Trace both code and data dependencies

Do not only look for function calls.

### Rule 6 — Impact must be explainable

For each row, you must be able to answer:

> "Where in the code change caused this feature to be affected?"

If you cannot answer with a code reference, do not include it in the output.

### Rule 7 — Precision over recall

When uncertain between "there is evidence" and "there is a possibility", only include cases with evidence in the Impact Scope.

Do not broaden the scope just to avoid missing hypothetical impact.

---

## 11. Process

Execute in order:

1. Read the code diff and identify exactly what behavior/contract/data has changed.
2. If there is a requirement:
   * identify the features the requirement directly asks to change;
   * mark them as `Change Scope` and exclude from Impact Scope.
3. Find direct dependencies.
4. Trace indirect dependencies.
5. Trace data dependencies.
6. Trace API/contract/event dependencies if applicable.
7. Map dependencies to a screen, endpoint, or component/logic.
8. Verify evidence for each dependency.
9. Remove dependencies based only on assumption.
10. Output the Impact Scope table in the required format.
11. Each row must have the file and line of the code change that causes the impact, plus evidence if needed.
12. If possible, create markdown links directly to the file/line in the repository.

---

## 12. Output quality criteria

A valid result must ensure:

* Does not include the intended requirement scope in the Impact Scope.
* Does not miss indirect dependencies with evidence.
* Does not include hypothetical dependencies in the output.
* Each impact has code evidence.
* `Refer` points to the code change that caused the impact; use `cause → evidence` format if additional evidence is needed.
* Feature name follows the format `Screen name (Url) > Logic` or `API name (HTTP Method /endpoint) > Logic`.
* Does not invent screen/endpoint names without evidence.
* Does not claim "all impacted areas" if the repository does not have enough information to verify.
