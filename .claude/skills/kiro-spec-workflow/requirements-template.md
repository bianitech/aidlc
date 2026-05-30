# requirements.md — Feature Requirements

> **How to use this file:**
>
> - **Dev:** Write a short brief (Section 1), then prompt AI to generate the full file from that brief.
> - **AI generating this file:** Read steering files before writing anything:
>   - `product.md` Section 2 (Actors) → use the correct persona in User Stories
>   - `product.md` Section 3 (Glossary) → use the correct terms in all descriptions, entity names, field names
>   - `product.md` Section 6 (Business Rules) → cross-check feature BRs against system-wide BRs; no duplicates, no contradictions
>   - `structure.md` Section 0 (Project Type) → identify project type to fill in correct Interface Requirements
> - **AI generating this file:** Fill in all `[REQUIRED]` sections completely. Use `GIVEN/WHEN/THEN` format for Acceptance Criteria. Every feature-specific business rule must have an ID (`BR-XXX`).
> - **AI reading this file (when executing tasks):** This is the source of truth for WHAT and WHY. When there is ambiguity in tasks.md, come back to this file.
> - **`[REQUIRED]` sections:** Must be completed before creating `design.md`.
> - **`[OPTIONAL]` sections:** Skip if not applicable — do not leave them empty as noise.

---

## Meta `[OPTIONAL]`

```
Feature name:   [Short feature name]
Feature ID:     [FEAT-XXX]
Created:        [YYYY-MM-DD]
Status:         [ ] Draft  [ ] Reviewed  [ ] Approved
Refs:           [Link to ticket / Notion / Jira if available]
```

---

## 1. Brief (Dev input) `[OPTIONAL]`

<!--
THIS SECTION IS WRITTEN BY DEV — keep it short, it doesn't need to be complete.
AI will expand from this section into the full file.

Write in bullets or natural prose. Include:
- What does the user want to do?
- What problem is being solved?
- Are there any constraints or edge cases the dev already knows about?
-->

**Goal:**

**Related users:**

**Short description:**

**Known constraints / edge cases:**

---

## 2. Scope `[REQUIRED]`

<!--
In-scope / Out-of-scope must be clear so the agent doesn't add features on its own.
Out-of-scope is especially important — list things that "seem related but are NOT in scope".
-->

### In-scope

-
-

### Out-of-scope

<!-- Important: State clearly so the agent doesn't implement extras -->

-
-

---

## 3. User Stories `[REQUIRED]`

<!--
Format: As a [persona], I want to [action], so that [value].
Each story has an ID for tasks.md to reference.
Acceptance Criteria use GIVEN/WHEN/THEN — the agent uses these to verify after implementation.
-->

---

### US-001: [Story name]

**As a** [persona from product.md]
**I want to** [specific action]
**So that** [value delivered]

**Acceptance Criteria:**

```gherkin
GIVEN [initial state]
WHEN  [action occurs]
THEN  [expected result]

GIVEN [different initial state]
WHEN  [action]
THEN  [different result / error case]
```

---

<!-- Repeat US-XXX block for each user story -->

---

## 4. Functional Requirements `[REQUIRED]`

<!--
List of specific functions the agent must implement.
Each FR has an ID for traceability with tasks.md.
Format: FR-XXX | Description | Input → Output | Applied business rules
-->

| FR ID  | Description | Input | Output | Business Rules |
| ------ | ----------- | ----- | ------ | -------------- |
| FR-001 |             |       |        |                |
| FR-002 |             |       |        |                |

---

## 5. Business Rules `[REQUIRED]`

<!--
Every rule has an ID (BR-XXX).
Classify as HARD (must not be violated) vs SOFT (warning, can be overridden).
Agent uses this section when implementing validation and decision logic.
-->

| Rule ID | Description | Type        | Applies to |
| ------- | ----------- | ----------- | ---------- |
| BR-001  |             | HARD / SOFT |            |
| BR-002  |             | HARD / SOFT |            |

---

## 6. Data Requirements `[REQUIRED]`

<!--
Describe data at the business level — not the DB schema (schema belongs in design.md).
Agent uses this section to understand data semantics before designing the schema.
-->

### Related Entities

<!-- List entities from product.md that are involved, or new entities if the feature creates them -->

| Entity | New / Existing | What changes |
| ------ | -------------- | ------------ |
|        |                |              |

### Data Validation Rules

<!-- Business-level validation — not technical -->

| Field | Rule | Error message shown to user |
| ----- | ---- | --------------------------- |
|       |      |                             |

### Data Lifecycle

<!-- If the feature creates/deletes/archives data — describe the lifecycle clearly -->

- Created when:
- Expires / archived when:
- Hard deleted when:

---

## 7. Interface Requirements `[OPTIONAL]`

<!--
Skip this section if the feature has no new UI or external system integration.
-->

### UI Requirements

<!-- Describe behavior-level, not visual design -->

-
-

### External API / Integrations

| System | Purpose | Direction |
| ------ | ------- | --------- |
|        |         |           |

---

## 8. Non-Functional Requirements `[OPTIONAL]`

<!--
Only record NFRs specific to this feature.
Project-wide NFRs are already in tech.md and product.md.
Skip this section if the feature has no special NFRs.
-->

| NFR         | Requirement | How to measure |
| ----------- | ----------- | -------------- |
| Performance |             |                |
| Security    |             |                |
