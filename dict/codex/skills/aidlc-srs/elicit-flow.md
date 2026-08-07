# Elicit Workflow — Requirements Analysis & Extraction Process

## Purpose

Detailed guidance for STEP 0 + STEP 1 of `aidlc-srs`. This file enriches the first two steps with structured elicitation techniques, helping AI agent analyze input more deeply **without asking user multiple rounds of questions**.

> **Core principle:** Extract maximum information from available input → infer → mark uncertainty → present once for user review. Do not turn chat into an interview.

---

## Phase 1: Context Extraction (STEP 0 enriched)

### 1.1 Read & Classify Input

When receiving input from user, classify by richness level:

| Level | Description | Action |
|-------|-------------|--------|
| **Rich** | URD + mockup + user stories | Run directly, few assumptions |
| **Medium** | Ticket/business description, no mockup | Infer UI, mark `[ASSUMPTION]` |
| **Lean** | 1-2 sentence description | Infer maximally, many OQs, may ask 1 single question if screen name cannot be determined |
| **Insufficient** | Not enough to infer any business logic | Ask clarification (rare exception) |

### 1.2 Context Ledger

Initialize trace table from the start. This table tracks all decisions and will feed into SRS sections:

| Source | Decision | Target IDs | Status | Risk |
|--------|----------|------------|--------|------|
| URD section 2.1 | User must register via email | BR-001, FR-01, UI-01 | proposed | — |
| Mockup v2 | Form has 4 fields | UI-01→UI-04 | proposed | — |
| *[Inference]* | Email unique in system | BR-002 | assumption | Needs confirmation |

**Ledger rules:**
- Each row = 1 requirements decision (BR, FR, UI, VAL, NFR)
- `Source` = specific citation from input, or `[Inference]` if AI self-inferred
- `Status`: `proposed` (from input) | `assumption` (AI inferred) | `approved` (user confirmed) | `rejected`
- `Risk`: brief note if ambiguity or contradiction exists
- Ledger is internal for AI agent, **not output to final SRS file** — but trace info is converted to `Source` field in BR/FR

### 1.3 System Boundary (simplified)

Define system boundaries at **screen/feature** level, no DOT diagram needed:

```
┌─────────────────────────────────────────┐
│ In scope (this screen/feature):         │
│ - ...                                   │
│ - ...                                   │
└─────────────────────────────────────────┘

Out of scope (interacts but not specified):
- [CROSS-REF: {other screen name}]
- External system: ...
```

---

## Phase 2: Structured Analysis (STEP 1 enriched)

### 2.1 Actor Classification

List and classify all related actors:

| Actor | Type | Role with this screen | Source |
|-------|------|------------------------|--------|
| End user | Primary | Direct interaction | URD |
| Admin | Secondary | Configuration management | [Inference] |
| Payment Gateway | External system | Payment processing | URD section 4 |

**Actor types:**
- `Primary` — directly interacts with screen
- `Secondary` — indirect interaction or administration
- `External system` — external system exchanging data
- `Timer/Scheduler` — automatic trigger

### 2.2 Entity & Data Identification

Identify data entities this screen processes:

| Entity | Key attributes | CRUD in this screen | Source |
|--------|---------------|---------------------|--------|
| User Account | email, password, full_name, status | Create | URD |
| Session | token, expires_at | Create, Read | [Inference] |

**Rules:**
- Only list entities **directly related** to this screen
- Document attributes at requirements level (not DB schema)
- CRUD = this screen's behavior on entity (Create/Read/Update/Delete)

### 2.3 Uncertainty Classification

Classify all unclear points by severity:

| ID | Unclear point | Level | Handling |
|----|---------------|-------|----------|
| U-01 | Does email need verification? | `assumption` | Assume yes → BR-003, add OQ |
| U-02 | Specific password policy? | `provisional` | Use default (8 chars, 1 uppercase, 1 number) → add OQ |
| U-03 | SSO integration? | `missing` | Insufficient data to guess → add OQ, mark MH-### |

**Uncertainty levels:**
- `assumption` — AI has reasonable inference basis, mark `[ASSUMPTION]` in SRS
- `provisional` — Use reasonable default value, mark `[PROVISIONAL]` + add OQ
- `missing` — Insufficient data, use placeholder `Missing - OI-###` + mandatory OQ

### 2.4 Glossary Building

Build glossary from analysis results:

| Term | Definition | Source |
|------|------------|--------|
| {term} | {definition} | Input / [Inference] |

**Rules:**
- Prefer stakeholder/input terminology
- If input doesn't clearly define → AI defines + mark source as `[Inference]`
- Glossary feeds directly into SRS section 1.3 Definitions

---

## Phase 3: Pre-generation Checklist

Before proceeding to STEP 2 (Generate SRS), verify:

- [ ] Screen/feature name determined
- [ ] Context ledger has ≥ 1 row for each SRS section to be written (BR, UI, FR)
- [ ] System boundary clearly identifies in/out of scope
- [ ] Actors fully classified
- [ ] Key entities identified
- [ ] All uncertainty has classification (assumption/provisional/missing)
- [ ] Glossary covers domain terminology
- [ ] Domain detection complete (or using `general`)

**If any item is lacking** → supplement via inference + mark accordingly, do not ask user (except Insufficient input exception).

---

## Application Example

### Input (Medium level):

> "Create SRS for internal fund transfer screen. User selects source account, enters amount, selects destination account, confirms OTP, completes."

### Context Ledger (excerpt):

| Source | Decision | Target IDs | Status | Risk |
|--------|----------|------------|--------|------|
| User request | Screen: Internal Fund Transfer | — | proposed | — |
| User request | Flow: select source acct → enter amount → select dest acct → OTP → complete | FR-01 | proposed | — |
| [Inference] | Domain: finance | NFR inject | assumption | — |
| [Inference] | Amount has min/max limit | BR-001, VAL-01 | assumption | Need to confirm specific limits |
| [Inference] | OTP via SMS, expires in 5 minutes | BR-002, FR-01 step 4 | assumption | Could be email/app |
| [Inference] | Cannot transfer to self | BR-003 | assumption | — |

### Uncertainty:

| ID | Unclear point | Level | Handling |
|----|---------------|-------|----------|
| U-01 | Min/max transfer amount? | provisional | Default: min 10,000 VND, max 500,000,000 VND → OQ |
| U-02 | OTP via which channel? | assumption | Assume SMS → OQ |
| U-03 | Transfer fee? | missing | Insufficient data → mandatory OQ |
| U-04 | Receipt after transfer? | assumption | Assume receipt exists → FR adds step |

→ After Phase 3, proceed to STEP 2 to generate SRS with full context, no additional questions needed.
