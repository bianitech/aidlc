# Data Model Workflow — Data Modeling Process for SRS

## Purpose

Supplementary guidance when screen/feature is **data-complex** — multiple entities, cross-relationships, state transitions. This workflow runs **after STEP 1** (actors + preliminary entities already identified) and feeds results into STEP 2 for tighter data sections in SRS output.

> **When to activate:** Not mandatory for every SRS. Only activate when:
> - Screen has ≥ 3 entities with complex relationships (1:N, N:N, inheritance)
> - Has clear state machine (e.g., order with multiple statuses)
> - CRUD behavior is non-trivial (entity created in this screen, edited in another)
> - User explicitly requests detailed data model

---

## Phase 1: Entity Deep Dive

### 1.1 Data Dictionary (Requirements-level)

Expand entity table from STEP 1 (elicit-workflow) into detailed data dictionary:

| Entity | Attribute | Type/Format | Required? | Rules/Constraints | Source |
|--------|-----------|-------------|-----------|-------------------|--------|
| Transfer | amount | number, #,###.## | Yes | min: 10,000; max: 500,000,000 | BR-001 |
| Transfer | status | enum | Yes | pending → confirmed → completed / failed | [Inference] |
| Transfer | created_at | datetime, ISO 8601 | Yes | auto-generated | [Inference] |

**Rules:**
- Type at requirements level (number, string, enum, datetime, boolean, file), not DB types (VARCHAR(255), BIGINT)
- Rules/Constraints link to BR-ID or VAL-ID when applicable
- Source = input citation or `[Inference]`
- Do not add implementation-only fields (created_by, updated_at) unless there's a clear requirement (audit trail, logging)

### 1.2 Entity Relationships

| Entity A | Relationship | Entity B | Cardinality | Constraint | Source |
|----------|-------------|----------|-------------|------------|--------|
| User | owns | Account | 1:N | User must have ≥ 1 account | URD |
| Transfer | from | Account | N:1 | — | User request |
| Transfer | to | Account | N:1 | Different from source account (BR-003) | [Inference] |

**Rules:**
- Only describe relationships **relevant to this screen**
- Relationships out of scope → mark `[CROSS-REF: {screen}]`
- If cardinality unclear → mark `[PROVISIONAL]` + OQ

---

## Phase 2: State Modeling

### 2.1 State Identification

Only applies when entity has clear lifecycle (≥ 3 states):

| Entity | States | Source |
|--------|--------|--------|
| Transfer | `pending` → `otp_sent` → `confirmed` → `processing` → `completed` / `failed` | [Inferred from flow] |

### 2.2 State Transition Table

| From State | Event/Trigger | To State | Guard Condition | Action | FR Reference |
|------------|---------------|----------|-----------------|--------|--------------|
| pending | User submits form | otp_sent | All validations pass | Send OTP | FR-01 step 3 |
| otp_sent | User enters correct OTP | confirmed | OTP matches + not expired | — | FR-01 step 4 |
| otp_sent | OTP expires (5 min) | failed | Timer expired | Display ERR-005 | FR-01 error path |
| confirmed | System processes | completed | Sufficient balance, no error | Debit + credit | FR-01 step 5 |
| confirmed | System error | failed | Exception | Log error, notify user | FR-01 error path |

**Rules:**
- Every transition must have guard condition (condition to transition)
- Every transition must link to FR step or error path
- Terminal states (completed, failed, cancelled) have no outgoing transitions
- If transition unclear → mark `[PROVISIONAL]` + OQ

### 2.3 State Diagram (text-based)

Use simple text diagram, no PlantUML required:

```
[pending] ──submit──→ [otp_sent] ──OTP correct──→ [confirmed] ──success──→ [completed]
                          │                            │
                      OTP expired                  System error
                          ↓                            ↓
                      [failed]                     [failed]
```

---

## Phase 3: CRUD Accountability

### 3.1 CRUD Matrix for this screen

| Entity | Create | Read | Update | Delete/Archive | Note |
|--------|--------|------|--------|----------------|------|
| Transfer | ✅ (FR-01) | ✅ (FR-02: view receipt) | ❌ | ❌ | Immutable after creation |
| Account (balance) | ❌ | ✅ (display balance) | ✅ (debit/credit) | ❌ | Update only via Transfer |
| OTP | ✅ (auto) | ❌ | ❌ | ✅ (auto expire) | Self-managed lifecycle |

**Rules:**
- Each ✅ must link to FR-ID
- If entity appears but has no CRUD in this screen → mark `[CROSS-REF]`
- Delete/Archive unclear → OQ (data retention policy)

### 3.2 Data Integrity Rules

List constraints affecting SRS:

| Rule | Type | Entities | Impact | Write in SRS |
|------|------|----------|--------|--------------|
| Source acct ≠ dest acct | Business constraint | Transfer, Account | BR-003, VAL-xx | BR + Validation |
| Balance ≥ transfer amount | Business constraint | Transfer, Account | BR-004, VAL-xx | BR + Validation |
| Transfer immutable | Data policy | Transfer | No edit/delete allowed | FR note |

---

## Phase 4: Feed into SRS

Results from this workflow feed into SRS sections:

| Output | Feeds into SRS section |
|--------|------------------------|
| Data Dictionary attributes | Section 3 (UI Components — Value, Format, Boundary) |
| Entity Relationships | Section 1.1 (Product Perspective) + Section 2 (BR) |
| State Transitions | Section 4 (FR — Main Flow steps + Alternative/Error) |
| CRUD Matrix | Section 4 (FR — confirm sufficient functionality) |
| Data Integrity Rules | Section 2 (BR) + Section 3 (Validations) |
| Unknowns | Section 7 (Open Questions) |

---

## Notes

- This workflow is **supplementary**, does not replace STEP 2 SRS generation
- Output is internal analysis tables — AI uses them to generate SRS more accurately, not output separately to user (unless user requests)
- If screen is simple (1-2 entities, no state machine) → **skip this workflow**, run STEP 2 directly
