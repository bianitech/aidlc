---
name: requirements-{feature-slug}
version: 1.0.0
description: {One-sentence summary of what this feature does — do not repeat Introduction content}
based-on: {Document path / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# requirements.md — Feature Requirements

> **How to use this file:**
>
> - **Dev:** Write Introduction (Section 1) in a few sentences, then prompt AI to generate the entire file.
> - **AI generating this file:** Read steering files before writing:
>   - `product.md` Section 2 (Actors) → use the correct persona in User Story
>   - `product.md` Section 3 (Glossary) → use the correct terms; do not redefine terms already there
>   - `product.md` Section 6 (Global Business Rules) → reference `GBR-XXX`, do not duplicate
>   - `structure.md` Section 0 (Project Type) → identify the project type
> - **AI generating this file:** This file specifies only **WHAT** and **WHY**. Do not write schema, endpoint contract, component tree, algorithms — those belong in `design.md`.
> - **AI generating this file:** Each requirement is a self-contained unit: rules (if upstream exists) + user story + acceptance criteria. Do not repeat information across sections.
> - **AI generating this file:** Acceptance criteria are written in **EARS** format (pattern table in Section 4), as numbered lists — **not wrapped in code blocks**.
> - **AI generating this file — Upstream Source (SRS/Basic Design):** If input is an **approved, stable document with fixed IDs** (SRS from skill `aidlc-srs`, Basic Design, or equivalent — not a ticket/draft note) → use `**Rules:**` to reference `BR-XXX` / `FR-XX` / `VAL-XX` / `ERR-XXX` from the source document. **Content already fully specified in the source document MUST NOT be rewritten into acceptance criteria** — only reference it; criteria then only supplement what the source document hasn't covered (e.g., specific UI behavior for this spec). If input is a regular brief/ticket/note (not reviewed, may change/be deleted) → **omit the `Rules` line entirely**, write acceptance criteria in full as usual.
> - **AI generating this file:** Scale to complexity. Small features may use 1–2 requirements, skip Glossary/NFR/Integrations if not applicable.
> - **AI reading this file (when executing tasks):** This is the source of truth for WHAT and WHY. Each requirement has enough context to implement without extensive cross-referencing.
> - **Traceability:** `design.md` / `tasks.md` reference requirements via `Requirement N`, or `Requirement N.M` when pointing to a specific acceptance criterion. Requirement numbering stays stable — new requirements are appended, never renumbered.
> - **Sections marked `[REQUIRED]`:** Must be present before creating `design.md`.
> - **Conditional sections:** Only add when applicable — do not leave empty sections as noise.
> - Before presenting for review: remove unfilled placeholders, template comments, unused sections.

---

## 1. Introduction `[REQUIRED]`

<!--
A continuous prose paragraph (2–10 sentences): what this feature does (goal), which layer/scope
it belongs to, and the most important constraints to respect. NO bullets, NO sub-headings.
Dev can write a rough draft; AI expands from here to the entire file.

E.g.: "Add an Organization management screen on the frontend SPA, replace the
'Projects' header with a 'Workspaces' dropdown, permission-based on memberships model.
Feature belongs to the frontend layer — only consumes existing Admin API, does not create
new backend endpoints."
-->



**Upstream source** *(remove this line and block below if there is no SRS/Basic Design as input)*

<!--
Only fill when input is an approved, stable document with fixed IDs (not a draft ticket/note).
From here on, each requirement uses the `**Rules:**` line to reference source document IDs,
without rewriting the logic/cases already specified there.
-->

- **Document:** [SRS / Basic Design] — [file path, e.g.: `docs/srs/{spec-name}/srs.md`]
- **Scope slice:** [which part of the source document this spec implements — e.g.: admin role only, FR-03/FR-05 only, excludes mobile]

---

## 2. Glossary `[REQUIRED if feature has its own terms/actors/components]`

<!--
Define terminology and COMPONENT NAMES used throughout this document — the purpose is
to keep acceptance criteria concise without ambiguity.
Name components using Pascal_Snake_Case so criteria can reference them directly.

Should include: app/system, each screen/page/component appearing in criteria, actor/role,
fields or configuration flags that govern behavior.

E.g.:
- **Frontend_App**: Client-side SPA application
- **Organization_List_Page**: Page displaying the list of organizations
- **effective_relation_type**: Field from API response, representing user's effective permission on entity
- **allow_member_invite**: Flag in project settings, controlling invite member permission

Terms already defined in product.md Section 3 (Glossary) MUST NOT be redefined here.
Remove this entire section if the feature has no unique terms.
-->

- **{Term}**: {One-line definition}

---

## 3. Scope `[REQUIRED]`

<!--
Only list what is in scope. Anything not in this list is considered out of scope —
no separate Out-of-scope section needed.
If there are items easily mistaken as in-scope but actually not covered, clarify in
Introduction (constraints) or Open Questions.
-->

-

---

## 4. Requirements `[REQUIRED]`

<!--
STRUCTURE OF EACH REQUIREMENT (in this exact order):
  ### Requirement N: <title>
  **Rules:**            ← only when Upstream source exists; omit this line entirely if none
  **User Story:**       ← As a / I want to / so that
  #### Acceptance Criteria  ← numbered list, EARS, NOT wrapped in code block

See EARS pattern table and edge case suggestions at `references/ears-patterns.md`.

<component> uses the exact name defined in Section 2 (Glossary).

Each criterion must be verifiable without guessing: state the condition, component,
and observable result clearly. Include field-level validation (required, format,
min/max) — write directly in the criterion, do not create a separate section.
-->

### Requirement 1: [Requirement title]

**Rules:** <!-- ONLY when Upstream source exists (Section 1). E.g.: SRS:FR-03, SRS:BR-002, SRS:VAL-01. Content already fully specified at these IDs must not be rewritten into Acceptance Criteria. Omit this line entirely if no upstream. -->

**User Story:** As a [persona from product.md], I want to [specific action], so that [value delivered].

#### Acceptance Criteria

1. WHEN [event], THE [component] SHALL [observable behavior]
2. WHILE [state], THE [component] SHALL [behavior]
3. IF [error condition], THEN THE [component] SHALL [error handling]

**UI/UX notes:** *(remove this line if none)*

-

---

<!-- Repeat the block above for each requirement, numbering sequentially: Requirement 2, Requirement 3, ... -->

---

## 5. Non-Functional Requirements `[OPTIONAL]`

<!--
Only NFRs specific to this feature. General NFRs are already in tech.md.
Remove this section if there are no special NFRs.
Refs column: specify which requirement the NFR applies to (e.g.: Requirement 3, Requirement 5.2)
— prevents AI from applying it broadly across the entire feature when designing performance/caching/security.
If Upstream source exists: NFRs already in the source document (PERF-XX/SEC-XX) should be
referenced by ID with a one-line summary, not rewritten in detail.
-->

| Type | Requirement | How to measure | Refs |
| ---- | ----------- | -------------- | ---- |
|      |             |                |      |

---

## 6. External Integrations `[OPTIONAL]`

<!--
Remove this section if the feature does not call/receive from external systems.
Only describe at business level: which system, for what purpose, direction of call.
Endpoint/retry/timeout details belong in design.md.
-->

| System | Purpose | Call direction | Refs |
| ------ | ------- | -------------- | ---- |
|        |         |                |      |

---

## 7. Open Questions `[REQUIRED]`

<!--
Questions needing user confirmation before approval.
If none remain: write "None."
-->

-
