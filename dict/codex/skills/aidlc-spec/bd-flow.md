# BD Flow — Basic Design Creation and Update Workflow

> This file contains the complete BD workflow. Read by `SKILL.md` when routing into BD mode.

## Purpose of BD

BD answers: **How does the dev propose to solve the requirements?** — presented as a solution narrative: requirements → problems → high-level solution → processing flows → technical design → risks.

**Quick check — is BD good enough?**
- The customer can read Parts I and II and understand how the system solves the problem.
- The BrSE can read the flows and understand how the system operates, where data flows, and how errors are handled.
- A new dev can read the BD and start Detailed Design without major architecture questions remaining.
- If architecture questions remain → BD is incomplete. If BD already specifies class/method/variable names → BD is too detailed.

## BD Mindset

```
SRS             = What the customer wants
BD              = Dev understands requirements → identifies problems → proposes solution → proves with flows/design
Detailed Design = How the dev will code it specifically
```

BD is a **solution narrative**, not a collection of independent technical blocks:

```
Requirements
  ↓
Tasks to perform
  ↓
Challenges / problems to solve
  ↓
High-level solution
  ↓
Processing flows
  ↓
Technical details of each flow
```

Within each flow:

```
Happy Case
  ↓
Related data
  ↓
API / Batch / Service
  ↓
Transaction / Exception / Concurrency / Retry / Fallback
  ↓
Error Cases
```

**Do not present technical details before the reader understands what problem the system is solving.**

## BD vs Detailed Design Boundary

| Question | Document |
|----------|----------|
| What does the customer want? | SRS |
| What high-level solution does the dev propose? | **Basic Design (BD)** |
| How does the dev implement it specifically? | Detailed Design |
| Is the code correct? | Test / Review |

### What BD may describe

| Content | BD |
|---------|----|
| System architecture | ✓ |
| Component responsibility | ✓ |
| Business flow | ✓ |
| Sequence / flow diagram | ✓ |
| Logical entity | ✓ |
| Entity relationship | ✓ |
| API endpoint | ✓ |
| Key API fields | ✓ |
| Transaction boundary | ✓ |
| Retry / fallback strategy | ✓ |
| Concurrency strategy | ✓ |
| Security solution | ✓ |
| Performance solution | ✓ |
| Exact class | ✗ |
| Exact method | ✗ |
| Variable name | ✗ |
| SQL | ✗ |
| Physical DB index | ✗ |
| Partition detail | ✗ |
| Full OpenAPI schema | ✗ |
| Full JSON schema | ✗ |
| Lock implementation code | ✗ |
| Detailed algorithm | ✗ |

## Scope

- **Input:** SRS file at `docs/specs/{spec-name}/SRS.md` + BD request from user.
- **Output:** File `docs/specs/{spec-name}/BD.md`, same directory as SRS.
- **Unit:** 1 BD maps 1:1 with 1 SRS.

---

## Auto mode detection — DO NOT ASK user

When BD mode is activated:

1. Identify `{spec-name}` from user request.
2. Check `docs/specs/{spec-name}/SRS.md` — must exist. If not → notify and stop.
3. Check `docs/specs/{spec-name}/BD.md`:
   - If **not present** → **Create** mode → begin 3-step workflow
   - If **present** → **Edit** mode → switch to Edit Mode BD (see end of file)

---

## Red Flags — STOP IMMEDIATELY if violated

**A — Process:**
- Writing BD without reading the corresponding SRS
- Asking user about overall architecture instead of proposing a solution
- Skipping STEP 1 (identifying tasks, problems, high-level solution)

**B — Structure:**
- Presenting Technical Design (Part III) before Solution Overview (Part II)
- Transaction, Concurrency, Error Cases of a flow split into independent chapters instead of residing within that flow (II.4.x)
- Creating section headings with no actual content (no empty sections with N/A)

**C — Content:**
- BD restates requirements from SRS instead of proposing a solution
- Jumping from requirement to technology without explaining the problem in I.2
- Putting solutions into I.2 (Challenges / Problems) — solutions belong in Part II only
- Using `${CONFIG}`, `[TODO]`, `[TBD]` for known values
- Using placeholders instead of actual values (e.g., `TTL = ${CACHE_TTL}` instead of `cache 5 minutes`)
- Undecided values not added to Open Issues
- Business terminology inconsistent with SRS
- Repeating the same information in multiple sections

**D — Level:**
- DB Design goes to physical level (physical schema, indexes, partitions) — belongs in Detailed Design
- API Design lists full JSON schema / OpenAPI spec — belongs in Detailed Design
- Class, method, or variable names in BD diagrams or descriptions
- BD-RISK, BD-OI items missing IDs

---

## Workflow — 3 Steps

```
STEP 0 ──→ STEP 1 ──→ STEP 2 ──→ STEP 3
  │           │           │           │
GATE 0     GATE 1     GATE 2     GATE 3
(SRS       (BD plan)  (content   (output
 loaded)               quality)   quality)
```

---

### STEP 0: Read SRS & Define BD Scope

> **MANDATORY.** BD cannot be created without SRS.

1. **Read SRS** at `docs/specs/{spec-name}/SRS.md`. Load full content.
2. **Extract from SRS:**
   - FR list → identify tasks to perform and flows to design
   - BR list → identify business constraints affecting the solution
   - NFR/SEC/PERF → identify non-functional requirements needing solutions
   - Data entities → define DB Design scope
3. **Identify triggers for conditional sections:**
   - Feature has technical/business challenge? → Write I.2 (Challenges / Problems)
   - Complex module with multiple layers? → Write III.1 (Layer Architecture)
   - Significant DB changes/usage? → Write III.2 (DB Design)
   - New or changed APIs? → Write III.3 (API Design)
   - Batch/job present? → Write III.4 (Batch / Job Design)
   - External service dependency? → Write III.5 (Other Services)
   - SEC-NN in NFR? → Write V.2 (Security Notes / Solutions)
   - NFR with performance metric? → Write V.3 (Performance Notes / Solutions)
   - NFR with availability/scalability metric? → Write V.4 (Scalability & Availability)
   - Legacy system migration? → Write Migration Strategy in III.2
   - Flow has transaction/partial failure risk? → Write 4.x.6 (Transaction Design) within that flow
   - Flow has concurrency risk? → Write Concurrency Strategy in 4.x.6 of that flow

**GATE 0:** SRS read. Triggers for conditional sections identified.

---

### STEP 1: Brainstorm & BD Planning

> **MANDATORY.** Do not skip.

1. **Identify tasks to perform:**
   - List by business function, not implementation
   - Use business terminology from SRS
   - Do not write API calls, DB inserts here

2. **Identify challenges / problems:**
   - What is difficult or carries technical risk?
   - What requires a special solution (concurrency, distributed transactions, async...)?
   - Simple CRUD with no challenges → skip section I.2

3. **Propose high-level solution:**
   - How does the system solve this overall?
   - Which components/services are involved?
   - Where does data flow?
   - How is each problem from I.2 solved?

4. **Map FR → Flow:**
   - Each major FR → 1 flow in II.4
   - Identify Happy Cases and important Error/Exception scenarios
   - Identify flows with transaction/concurrency risk

5. **Draft entity model:**
   - Entities from SRS + technical entities (session, log, job...)
   - Which entities have complex state machines?

6. **Identify Open Issues:**
   - Undecided architecture points
   - Specific values not yet determined (timeout, retry count...)
   - Points needing confirmation from customer or other teams

**GATE 1:** Tasks identified. Problems recognized. High-level solution drafted. Flow list. Open issues.

---

### STEP 2: Generate BD

> **MANDATORY.** Output MUST match template structure. Template = CONTRACT.

Read template `./templates/BD.md` → generate content.

Frontmatter — following conventions at `./references/output-conventions.md`:
- `srs-ref`: path to corresponding SRS file (e.g., `{specs_dir}/{spec-name}/SRS.md`)
- `name`: `bd-{spec-name}` (kebab-case)

**Generation order must go from general → specific:**

```
I. Overview
  ↓
II. Solution
  ↓
III. Design
  ↓
V. Risks
```

#### I. Overview [MANDATORY]

**I.1 Tasks to perform [MANDATORY]:**
- List by business function, using terminology from SRS
- Each item is 1 business task under 200 characters
- No implementation details (no API calls, DB inserts, service calls)

**I.2 Challenges / Problems [CONDITIONAL: feature has technical/business challenge]:**
- Only create when the feature has problems requiring technical solutions
- Skip for simple CRUD features with no significant challenges
- Describe the PROBLEM — what is difficult, why a solution is needed
- Do not include solutions here; solutions belong in Part II

#### II. Solution [MANDATORY]

**II.1 High-level solution [MANDATORY]:**

This is the most important section for customers and BrSE — answers "given the requirements and problems above, how will the dev solve this overall?"

- **II.1.1 Solution Overview:** Mermaid diagram showing architecture and how components collaborate. Must show: who initiates processing, key components involved, where data flows, which external systems are called, which DBs/messages/batches participate. No class/method/variable names in diagrams.
- **II.1.2 Solution description:** Brief description of how the system operates. Focus on how it solves the problem, not repeating requirements from SRS.
- **II.1.3 Flow overview:** Table summarizing flows to be detailed in II.4. Each flow traceable back to its corresponding FR when needed.

**II.2 Deployment platform [MANDATORY]:**

Describe what is needed for the solution to run. Not just a technology list — must answer "what does this solution need to operate?"

- Application/server to deploy
- Database to use
- Cache/message queue/storage if any
- External services to connect
- Relevant environments
- Important technical configuration with real values (no `${CONFIG}`)
- If value not yet decided → add to Open Issues instead of placeholder

**II.3 Data object list [MANDATORY]:**

Table listing participating entities, their roles, and changes in the feature. Each entity references DB Design or API Design if applicable. No need to repeat full structure — just reference.

**II.4 Processing flow details [MANDATORY]:**

Each flow is an independent unit. All flow-related information (data, transaction, errors) resides within that flow, not split into separate chapters.

**4.x.1 Purpose:**
- Describe what business problem this flow solves
- Reference FR/BR if needed (e.g., `SRS: FR-01, BR-02`)

**4.x.2 Happy Case [MANDATORY]:**
- Mermaid `sequenceDiagram` (when showing interaction) or `flowchart` (when showing decisions)
- After diagram, briefly explain key steps
- Do not narrate every line from the diagram

**4.x.3 Related data [MANDATORY]:**
- Only describe data that changes in this flow
- Table: Object / Before processing / After processing
- Use real business values (not `${STATUS}` — write `CONFIRMED`)
- State Machine: only when entity truly has complex states or notable state transitions

**4.x.4 Related APIs [CONDITIONAL: flow has API calls]:**
- Only APIs actually used in this flow
- Table: API / Method / Purpose
- Important fields if clarification needed (not full schema)

**4.x.5 Related Batch / Job [CONDITIONAL: flow has batch/job]:**
- What the job does, when it runs, input, output, key retry/error handling

**4.x.6 Transaction Design [CONDITIONAL: flow has transaction or partial failure risk]:**

- **Transaction Boundary:** Describe transaction scope in plain language — specify which operations are in the same transaction and consequences of failure.
- **Exception Flow:** Which steps can fail, what state data is in on failure, how the system handles it.
- **Retry / Fallback [only if applicable]:** With specific values if already decided; if not → add to Open Issues.
- **Concurrency Strategy [only if race condition risk]:** Describe the specific problem first (two requests updating the same resource), then explain how it's solved. Don't just name the technique — explain why it solves the problem.

**4.x.7 Error Cases [MANDATORY]:**
- List only important errors affecting the flow
- Table: Scenario / Cause / Handling
- If error handling is complex → add description or link to separate flow

**GATE 2:** Content quality checklist passed.

---

### STEP 3: Verify & Review

> **MANDATORY.**

Run BD Quality Gate:

**Structure:**
1. All required sections present (I, II, III if content exists, V if risks exist)?
2. Sections with no content omitted (no empty headings)?
3. Order from general → specific?
4. Happy Case appears before Error Cases in each flow?

**Understandability:**
5. Can the customer understand the solution from Parts I and II without reading Part III?
6. Can the BrSE understand the system flow without knowing implementation?
7. Technical terms concentrated in Part III, not overused in overview Parts I and II?

**Solution:**
8. BD describes solution, not copied requirements from SRS?
9. Each problem in I.2 has a corresponding solution in Part II?
10. Each key flow has a diagram?
11. Flow shows key systems/components?

**Data:**
12. Participating entities listed in II.3?
13. Data changes in each flow described?
14. State Machine used only when truly necessary?
15. No physical DB design?

**Error / Transaction:**
16. Transaction/Exception/Concurrency within flows (4.x.6), not split into independent chapters?
17. Happy Case and Error Cases clearly separated in each flow?
18. Transaction boundary defined when flow has write operations?
19. Partial failure handled when likely to occur?
20. Retry / fallback has specific values if already decided?

**Clarity:**
21. No `${CONFIG}` for known values?
22. No `[TODO]`, `[TBD]` in final output?
23. Undecided issues added to Open Issues?
24. Business terminology consistent with SRS?
25. No information repeated across multiple sections?

**Diagram:**
26. All diagrams use Mermaid?
27. Mermaid syntax valid?
28. Diagrams show only necessary information?
29. No class/method/variable names in BD diagrams?
30. SRS cross-refs: FR-NN, BR-NNN, SEC-NN IDs correct?

If issues found → fix → re-run. If PASS → present output to user.

**GATE 3:** User approved.

---

## BD Quality Gates — Detail

### Input Quality Gate (GATE 0 + GATE 1)

| # | Criterion |
|---|-----------|
| 1 | **SRS read** — full SRS loaded before starting |
| 2 | **Triggers identified** — know which sections to write and which to skip |
| 3 | **Tasks identified** — by business function, not implementation |
| 4 | **Problems recognized** — distinguished simple CRUD vs. has challenges |
| 5 | **High-level solution proposed** — component list, collaboration approach, data flow |
| 6 | **FR → Flow mapping** — know which FRs need flow diagrams |
| 7 | **Open BD issues list** — identified undecided points |

### Content Quality Gate (GATE 2)

| # | Criterion |
|---|-----------|
| 8  | **Part I clear** — tasks and problems understandable for both customers and BrSE |
| 9  | **Solution Overview diagram present** — shows overall architecture |
| 10 | **Each flow has Happy Case diagram** |
| 11 | **Data changes described within each flow (4.x.3)** |
| 12 | **Transaction/Exception/Concurrency within flows (4.x.6)** — not split into chapters |
| 13 | **Error Cases (4.x.7) separated from Happy Case** in each flow |
| 14 | **Conditional sections trigger-based** — appear when triggered, omitted when not |
| 15 | **BD level not exceeded** — no physical schema, no full JSON schema |
| 16 | **No placeholder values** — real values or added to Open Issues |
| 17 | **SRS coverage** — each major FR has a flow, each SEC-NN has a solution, each NFR metric has a solution |

### Output Quality Gate (GATE 3)

| # | Criterion |
|---|-----------|
| 18 | **Natural reading order** — I → II → III → V |
| 19 | **No placeholders** — no `[TODO]`, `[TBD]` in final output |
| 20 | **Cross-ref integrity** — all SRS IDs referenced exist in SRS |
| 21 | **BD-ID format consistent** — BD-RISK-NN, BD-OI-NN |
| 22 | **srs-ref correct** — frontmatter points to correct SRS file |
| 23 | **Diagrams renderable** — Mermaid syntax valid |
| 24 | **No empty section headings** |

---

## Edit Mode — Updating an Existing BD

When the skill detects `docs/specs/{spec-name}/BD.md` already exists, or user requests edit/update:

### Edit Process

1. **Read current BD and SRS** — load both files.
2. **Identify edit scope** — from user request or updated SRS.
3. **Analyze impact:**
   - SRS adds/changes FR → update/add flow in II.4
   - Flow has new edge case → update 4.x.6/4.x.7 in that flow
   - Architecture changes → update II.1 and possibly III
   - SRS adds SEC-NN → add/update V.2
   - SRS adds NFR metric → add/update V.3 or V.4
4. **Execute changes** — only edit relevant sections.
5. **Verify cross-refs** — are SRS IDs in BD still correct?
6. **Report changes** — list edited sections and affected sections.

### Edit Rules

- **Update in-place.** Do not create new versions unless user requests.
- **DO NOT edit unrelated sections.**
- **MUST check SRS sync** — if SRS has changed, verify whether BD needs to be updated accordingly.
- **MUST preserve IDs** — BD-RISK-NN, BD-OI-NN unchanged. Adding new → continue numbering.
