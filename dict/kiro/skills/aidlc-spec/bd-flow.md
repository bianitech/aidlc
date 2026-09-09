# BD Flow — Basic Design Creation and Update Workflow

> This file contains the complete BD process. Read by `SKILL.md` when routing into BD mode.

## Purpose of BD

BD answers: **What technical solution does the dev/technical team propose?** — at a high level, sufficient for the team to begin Detailed Design without any major open questions hanging.

**Quick check — is BD good enough?** If a new dev can read the BD and start Detailed Design without any major architecture questions → BD is good enough. If questions remain → BD is incomplete. If BD already specifies variable/function names → BD is too detailed.

## BD vs Detailed Design boundary

| Question | Document |
|----------|----------|
| What does the customer want? | SRS |
| What technical solution does the dev propose at a high level? | **Basic Design (BD)** |
| How does the dev implement it specifically? | Detailed Design |
| Is the code correct? | Test / Review |

## Scope

- **Input:** An existing SRS at `docs/specs/{spec-name}/SRS.md` + BD request from the user.
- **Output:** File `docs/specs/{spec-name}/BD.md`, in the same directory as the SRS.
- **Unit:** 1 BD maps 1:1 with 1 SRS. Each BD file corresponds to exactly 1 SRS file.

---

## Automatic mode detection — DO NOT ASK the user

When BD mode activates:

1. Determine `{spec-name}` from the user's request.
2. Check `docs/specs/{spec-name}/SRS.md` — must exist. If it doesn't → notify the user and stop.
3. Check `docs/specs/{spec-name}/BD.md`:
   - If it **doesn't exist** → **Create** mode → start the 3-step workflow
   - If it **already exists** → **Edit** mode → switch to Edit Mode (see end of file)

---

## Red Flags — STOP IMMEDIATELY if violated

**A — Process:**
- Writing BD without reading the corresponding SRS first
- Asking the user about overall architecture instead of proposing a solution
- Skipping a mandatory section (Architecture, Process Flow, Data Design, Transaction, Error Handling, Risk)
- Skipping STEP 1 (brainstorm & SRS → BD mapping)

**B — Content:**
- BD re-describes requirements from the SRS instead of proposing a technical solution
- A mandatory section is empty (only a heading, no substance)
- A conditional section is written when its trigger is absent
- A conditional section is omitted when its trigger is present
- Data Design goes to physical level (physical column names, indexes, partitions) — that's Detailed Design
- API Design lists full JSON schema / OpenAPI spec — that's Detailed Design
- BD-RISK, BD-OI items have no ID
- No `srs-ref` cross-reference to the corresponding SRS file

**C — Level constraints:**
- Architecture: high-level overview only, no detailed per-service config
- Data Design: logical ER only — no physical schema
- API Design: endpoint list + field list, no full JSON schema
- Transaction: boundary + commit/rollback policy, no specific lock implementation
- Security: high-level solution, no key management details

---

## Workflow — 3 steps

```
STEP 0 ──→ STEP 1 ──→ STEP 2 ──→ STEP 3
  │           │           │           │
GATE 0     GATE 1     GATE 2     GATE 3
(SRS       (BD plan)  (content   (output
 loaded)               quality)   quality)
```

---

### STEP 0: Read SRS & Determine BD scope

> **MANDATORY.** BD cannot be created without an SRS.

1. **Read the SRS** at `docs/specs/{spec-name}/SRS.md`. Load the full content.
2. **Extract from SRS:**
   - FR list → identify the process flows that need to be designed
   - BR list → identify business constraints that affect the design
   - NFR/SEC/PERF → identify non-functional solutions to design
   - Data entities (from the Data Model section if present) → identify Data Design scope
3. **Determine triggers for each conditional section:**
   - External interface? → Section 5 must be written
   - Batch/job? → Section 5.3 must be written
   - SEC-NN in NFR? → Section 8 must be written
   - NFR with metric? → Section 9 must be written
   - Race condition risk? → Section 6.3 must be written
   - Legacy system needing migration? → Section 4.4 must be written
   - Complex module with multiple layers? → Section 2 must be written

**GATE 0:** SRS read. Triggers for conditional sections determined.

---

### STEP 1: Brainstorm & Plan BD

> **MANDATORY.** Do not skip.

1. **Propose overall architecture:**
   - Which components/services are needed?
   - Which tech stack fits the requirements?
   - Deployment environment?
2. **Map FR → Process Flow:**
   - Each main FR → 1 flow (happy path + exception path)
   - Identify system interaction points
3. **Draft Entity model:**
   - Entities from SRS + technical entities (session, log, job...)
   - Relationships and cardinality at a high level
   - Which entities have complex state machines?
4. **Outline Transaction boundaries:**
   - Which write operations need transactions?
   - Which partial failure scenarios need handling?
5. **Identify BD-level open questions:**
   - Architecture decisions not yet made
   - Points needing PoC or team confirmation

**GATE 1:** Overall architecture proposed. FR mapping determined. Entity model drafted. Open issues list ready.

---

### STEP 2: Generate BD

> **MANDATORY.** Output MUST match the template structure. Template = CONTRACT.

Read template `./templates/BD.md` → generate content.

Frontmatter:
- `srs-ref`: path to the corresponding SRS file (e.g., `docs/specs/{spec-name}/SRS.md`)
- `name`: `bd-{spec-name}` (kebab-case)
- `version`: inherit from template when creating new

#### Section 1 — System Architecture [MANDATORY]

- **1.1 System Configuration Diagram:** Overall architecture diagram (Mermaid). If the feature adds no new components → write a cross-reference to the relevant BD instead of repeating the diagram.
- **1.2 Component / Service List:** List of components/services/systems involved, with each component's purpose.
- **1.3 Tech Stack:** Framework, platform, key libraries.
- **1.4 Deployment Environment:** On-premise/cloud, server/client, deployment environment.

#### Section 2 — Module Decomposition [CONDITIONAL: complex module with multiple layers]

- **2.1 Layer Architecture:** Layer diagram (Presentation / Application / Domain / Infrastructure...)
- **2.2 Component Responsibilities:** Table of component → primary responsibility. Answers: which layer handles what?

#### Section 3 — Process Flow Design [MANDATORY]

Each main FR → 1 flow. Use Mermaid flowchart or sequence diagram.

- **3.1 Business Flow (Happy Path):** Main flow for each use case.
- **3.2 Exception Flow:** Error handling, retry, fallback for important failure scenarios.

Clearly distinguish happy path vs exception flow. Do not merge into 1 diagram if complex.

#### Section 4 — Data Design [MANDATORY]

**BD limit:** Logical level only — no physical column names, indexes, or partitions. That's Detailed Design.

- **4.1 Entity Relationship Diagram (Logical) [MANDATORY]:** Logical-level ER diagram (Mermaid erDiagram). Entity, relationship, cardinality.
- **4.2 Table List (overview) [MANDATORY]:** Table listing each entity/table with a short description and key columns (logical name + logical type, no DB-specific types needed).
- **4.3 State Machine [CONDITIONAL: entity with complex states]:** State machine for entities with multiple states. Use Mermaid stateDiagram.
- **4.4 Migration Strategy [CONDITIONAL: legacy system needing migration]:**
  - Migration strategy (big bang / phased / parallel run)
  - Old → new entity mapping at a high level
  - Risks and post-migration validation points

#### Section 5 — Interface Design [CONDITIONAL: has external interface]

- **5.1 External Interface List:** List of interfaces between systems. Protocol (REST, SOAP, batch file, message queue...). Authentication method overview (OAuth2, API key, mTLS...).
- **5.2 API Design [CONDITIONAL: has REST/SOAP]:**
  - Endpoint list (method + path + purpose)
  - Request/response shape at field-list level (field name, type, required/optional)
  - Auth mechanism (type, short flow)
  - Error code list (code + category)
  - **Leave to Detailed Design:** Full JSON schema / OpenAPI spec; per-field validation rules; rate limiting config; full error message text
- **5.3 Batch/Job Design [CONDITIONAL: has batch/job]:**
  - List of batch jobs with their purpose
  - Schedule (cron expression overview)
  - Input source → Output destination
  - Retry policy overview

#### Section 6 — Transaction Design [MANDATORY]

- **6.1 Transaction Boundary:** Transaction boundary for each use case with write operations. Commit/rollback policy overview.
- **6.2 Partial Failure Handling:** Handling partial failure (e.g., DB write succeeds but event publishing fails).
- **6.3 Concurrency Strategy [CONDITIONAL: has race condition risk]:**
  - Identify areas with concurrency risk (booking, inventory, balance...)
  - High-level strategy (optimistic lock, pessimistic lock, queue, idempotency key...)
  - **Leave to Detailed Design:** Specific lock implementation, isolation level config

#### Section 7 — Error Handling [MANDATORY]

- **7.1 Error Classification:** Classify errors: user error / system error / external error / data error.
- **7.2 Error Response Format:** Response structure on error (field list overview, no per-error messages needed).
- **7.3 Retry & Fallback Strategy:** Is there a retry? Max retry? Backoff type? Fallback when retries exhausted?

#### Section 8 — Security Solution [CONDITIONAL: SRS has SEC-NN]

BD security is a **solution** — not a requirement list. Different from NFR in SRS.

- **8.1 Authentication / Authorization Flow:** Auth solution. High-level flow (token type, scope, expiry policy).
- **8.2 Data Protection:** Encryption approach (algorithm family — no key management details). PII handling, masking, retention policy.
- **8.3 Input Validation Strategy:** Validation layer, sanitization approach overview.

#### Section 9 — Non-functional Solution [CONDITIONAL: SRS has NFR with metric]

Map each NFR metric in SRS → specific technical solution.

Example:
- SRS `PERF-01: Response time ≤ 2s` → BD: "Redis cache layer TTL 5 min; read replica for complex queries"
- SRS `AVL-01: Uptime ≥ 99.9%` → BD: "Multi-AZ deployment; health check + auto-restart"

- **9.1 Performance Solution:** Solution for each PERF-NN.
- **9.2 Scalability & Availability Solution:** Solution for each AVL-NN, scaling strategy.

#### Section 10 — Risk & Open Issues [MANDATORY]

- **10.1 Technical Risks (BD-RISK-NN):** Technical risks — performance, integration risk, third-party dependency...
- **10.2 Open Issues (BD-OI-NN):** Undecided technical points (needing PoC, team confirmation). Points requiring customer clarification from a technical perspective.
- **10.3 External Dependencies:** Dependencies on other teams/systems that affect implementation.

**GATE 2:** Content quality checklist passed.

---

### STEP 3: Verify & Review

> **MANDATORY.**

Run the BD Quality Gate:

1. **Template match** — does the output match all 10 sections?
2. **Mandatory sections complete** — Architecture, Process Flow, Data Design, Transaction, Error Handling, Risk have substantive content?
3. **Conditional sections trigger-correct** — section present ↔ trigger exists in SRS?
4. **Appropriate level** — not descending to Detailed Design level?
5. **SRS coverage** — each main FR has a flow? each SEC-NN has a solution? each NFR metric has a solution?
6. **Consistent IDs** — BD-RISK-NN, BD-OI-NN, BD-IF-NN in correct format?
7. **Cross-ref SRS** — references to FR-NN, BR-NNN, SEC-NN in SRS use correct IDs?
8. **No placeholders remain** — no `[TODO]`, `[TBD]`?

If issues → fix → re-run. If PASS → present the output to the user.

**GATE 3:** User approved.

---

## BD Quality Gates — Detail

### Input Quality Gate (GATE 0 + GATE 1)

| # | Criterion |
|---|-----------|
| 1 | **SRS read** — full SRS loaded before starting |
| 2 | **Triggers determined** — know which sections to write, which to skip |
| 3 | **Overall architecture proposed** — component list, tech stack draft |
| 4 | **FR → Flow mapping** — know which FRs need a flow diagram |
| 5 | **Open BD issues list** — uncovered architecture unknowns identified |

### Content Quality Gate (GATE 2)

| # | Criterion |
|---|-----------|
| 6 | **Architecture diagram present** — system configuration diagram exists |
| 7 | **Each main FR has a flow** — happy path + exception path |
| 8 | **ER diagram present** — logical ER for all entities in scope |
| 9 | **Table list complete** — every entity has an entry in the table list |
| 10 | **Transaction boundary determined** — which write operations are in a transaction |
| 11 | **Error classification clear** — full error categorization |
| 12 | **Conditional sections are trigger-based** — appear only when triggered |
| 13 | **BD level not exceeded** — no physical schema, no full JSON schema |
| 14 | **SRS SEC-NN → Security Solution** — each SEC-NN has a corresponding solution |
| 15 | **SRS NFR metric → Non-functional Solution** — each metric has a specific solution |

### Output Quality Gate (GATE 3)

| # | Criterion |
|---|-----------|
| 16 | **Template match** — 10 sections in order, skipped sections clearly noted |
| 17 | **No placeholders remain** — no `[TODO]`, `[TBD]` in the final output |
| 18 | **Cross-ref integrity** — every SRS ID referenced actually exists in the SRS |
| 19 | **BD-ID format consistent** — BD-RISK-NN, BD-OI-NN, BD-IF-NN |
| 20 | **srs-ref correct** — frontmatter points to the correct SRS file |
| 21 | **Diagrams renderable** — Mermaid syntax is valid |

---

## Edit Mode — Modifying an existing BD

When the skill detects that `docs/specs/{spec-name}/BD.md` already exists, or the user requests editing/updating the BD:

### Edit Process

1. **Read both BD and SRS** — load both files.
2. **Determine the edit scope** — from the user's request or from an updated SRS.
3. **Analyze impact:**
   - SRS adds/edits FR → need to update Process Flow, may need to update Data Design
   - SRS adds SEC-NN → need to add/update Security Solution
   - SRS adds NFR metric → need to add/update Non-functional Solution
   - Architecture changes → check cascade to Transaction Design, Error Handling
4. **Perform the edit** — only touch the relevant parts.
5. **Verify cross-ref** — are SRS IDs in BD still correct?
6. **Report changes** — list edited sections and affected sections.

### Edit Rules

- **Update the current file directly.** Do not create a new version unless the user explicitly requests it.
- **DO NOT edit unrelated sections.**
- **MUST check SRS sync** — if SRS has changed, check whether BD needs to be updated accordingly.
- **MUST preserve IDs** — BD-RISK-NN, BD-OI-NN do not change. New items → continue the numbering.
