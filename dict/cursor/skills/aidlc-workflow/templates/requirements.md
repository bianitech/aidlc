---
name: requirements-{feature-slug}
version: 1.0.0
description: {1-sentence summary of what this feature does — don't repeat the content of Introduction}
based-on: {document path / URL}
author: {username}
created-at: {YYYY-MM-DD}
status: draft
reviewer:
reviewed-at:
---

# requirements.md — Feature Requirements

> **How to use this file:**
>
> - **Dev:** Write a few sentences for the Introduction (Section 1), then prompt the AI to generate the whole file.
> - **AI generating this file:** Read steering files first:
>   - `product.md` Section 2 (Actors) → use the correct persona in the User Story
>   - `product.md` Section 3 (Glossary) → use the correct term; terms already here should not be redefined
>   - `product.md` Section 6 (Global Business Rules) → reference `GBR-XXX`, don't duplicate
>   - `structure.md` Section 0 (Project Type) → determine the project type
> - **AI generating this file:** This file only specifies **WHAT** and **WHY**. Don't write schema, endpoint contract, component tree, algorithm — that content belongs to `design.md`.
> - **AI generating this file:** Each requirement is a self-contained unit: rules (if there's an upstream) + user story + acceptance criteria. Don't repeat information across sections.
> - **AI generating this file:** Acceptance criteria are written in **EARS** (pattern table in Section 4), as a numbered list — **not wrapped in a code block**.
> - **AI generating this file — Upstream Source (SRS/Basic Design):** If the input is a document that's **approved, stable, and has fixed IDs** (SRS from the `aidlc-srs` skill, Basic Design, or equivalent — not a draft ticket/note) → use `**Rules:**` to point to `BR-XXX` / `FR-XX` / `VAL-XX` / `ERR-XXX` of the source document. **Content already fully specified with logic and cases in the source document must NOT be rewritten into acceptance criteria** — only reference it; criteria in that case only add what the source document doesn't already state (e.g.: specific UI behavior for this spec). If the input is a regular brief/ticket/note (not yet reviewed, may change/be deleted) → **drop the `Rules` line**, write acceptance criteria in full as usual.
> - **AI generating this file:** Scale to complexity. A small feature can use 1-2 requirements, omitting Glossary/NFR/Integrations if not touched.
> - **AI reading this file (when executing tasks):** This is the source of truth for WHAT and WHY. Each requirement has enough context to implement without needing to cross-reference many sections.
> - **Traceability:** `design.md` / `tasks.md` point back to a requirement using `Requirement N`, or `Requirement N.M` when needing to point to exactly one acceptance criterion. Requirement numbering stays stable — new requirements are appended, never renumbered.
> - **`[REQUIRED]` sections:** Must be filled in before creating `design.md`.
> - **Conditional sections:** Only add when applicable — don't leave an empty section as noise.
> - Before submitting for review: remove unfilled placeholders, template comments, unused sections.

---

## 1. Introduction `[REQUIRED]`

<!--
Continuous prose (2-10 sentences): what this feature does (goal), which layer/scope it
belongs to, and the biggest constraint to respect. NO bullets, NO sub-headings.
The dev can write a draft; the AI expands from here into the whole file.

Example: "Add an Organization management screen to the frontend SPA, replace the
'Projects' header with a 'Workspaces' dropdown, permissions based on the memberships
model. The feature is in the frontend layer — it only consumes the existing Admin API,
no new backend endpoint is created."
-->



**Upstream source** *(remove this line and the block below if there's no SRS/Basic Design as input)*

<!--
Only fill in when the input is an approved, stable document with fixed IDs (not a draft ticket/note).
From here, each requirement uses a `**Rules:**` line pointing to the source document's ID,
without rewriting the logic/cases already there.
-->

- **Document:** [SRS / Basic Design] — [file path, e.g.: `docs/srs/{spec-name}/srs.md`]
- **Scope slice:** [which part of the source document this spec implements — e.g.: only the Admin role, only FR-03/FR-05, excluding mobile]

---

## 2. Glossary `[REQUIRED if the feature has its own terms/actors/components]`

<!--
Define terms and COMPONENT NAMES used throughout the document — the purpose is
to keep acceptance criteria short without being ambiguous.
Name components in Pascal_Snake_Case so criteria can refer to them directly.

Should include: the app/system, each screen/page/component appearing in criteria, actor/role,
fields or config flags that control behavior.

Example:
- **Frontend_App**: The client-side SPA application
- **Organization_List_Page**: Page displaying the list of organizations
- **effective_relation_type**: Field from the API response, representing the user's actual permission on the entity
- **allow_member_invite**: Flag in project settings, controls the permission to invite members

Terms already in product.md Section 3 (Glossary) should NOT be redefined here.
Remove the entire section if the feature has no terms of its own.
-->

- **{Term}**: {1-line definition}

---

## 3. Scope `[REQUIRED]`

<!--
Only list what is in scope. Everything not on this list
is considered out of scope — no need for an Out-of-scope section.
If there's an item likely to be mistaken as in-scope but is actually not being done, state it clearly in the
Introduction (constraints) or Open Questions.
-->

-

---

## 4. Requirements `[REQUIRED]`

<!--
STRUCTURE OF EACH REQUIREMENT (in this exact order):
  ### Requirement N: <title>
  **Rules:**            ← only when there's an Upstream source; drop this line if not
  **User Story:**       ← As a / I want to / so that
  #### Acceptance Criteria  ← numbered list, EARS, NOT wrapped in a code block

EARS SYNTAX:
  | Pattern         | Structure                                  | Used when                        |
  | --------------- | ----------------------------------------- | ------------------------------- |
  | Ubiquitous      | THE <component> SHALL <behavior>           | Always true, unconditional      |
  | Event-driven    | WHEN <event>, THE ... SHALL ...         | Reacting to an action      |
  | State-driven    | WHILE <state>, THE ... SHALL ...     | True throughout a state  |
  | Unwanted event  | IF <error condition>, THEN THE ... SHALL ...| Error handling, edge cases            |
  | Optional feature| WHERE <feature present>, THE ... SHALL ... | Configuration-dependent behavior      |

  <component> takes the exact name defined in Section 2 (Glossary).

Every criterion must be testable without guessing: state the condition, component,
and observable outcome. Include field-level validation (required, format,
min/max) — write it directly in the criterion, don't split into a separate section.
-->

### Requirement 1: [Requirement title]

**Rules:** <!-- ONLY when there's an Upstream source (Section 1). E.g.: SRS:FR-03, SRS:BR-002, SRS:VAL-01. Content already fully specified at these IDs should not be rewritten into Acceptance Criteria. Drop this line entirely if there's no upstream. -->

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
Only feature-specific NFRs. General NFRs are already in tech.md.
Remove the section if there's no special NFR.
Refs column: state which requirement the NFR applies to (e.g.: Requirement 3, Requirement 5.2)
— to avoid the AI applying it broadly across the whole feature when design.md designs performance/caching/security.
If there's an Upstream source: NFRs already in the source document (PERF-XX/SEC-XX) should
reference the ID with a 1-line summary, without rewriting detail.
-->

| Type | Requirement | How to measure | Refs |
| ---- | -------- | ------------ | ---- |
|      |          |              |      |

---

## 6. External Integrations `[OPTIONAL]`

<!--
Remove this section if the feature doesn't call/receive from an external system.
Only write at the business level: which system, for what purpose, call direction. Endpoint/retry/timeout belong to design.md.
-->

| System | Purpose | Call direction | Refs |
| ------ | -------- | ---------- | ---- |
|        |          |            |      |

---

## 7. Open Questions `[REQUIRED]`

<!--
Questions that need user confirmation before approval.
If there are none: write "None."
-->

-
