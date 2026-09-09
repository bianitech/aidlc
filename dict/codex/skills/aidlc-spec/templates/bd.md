---
name: bd-{screen / feature name, kebab-case}
version: 1.0.0
description: "{One-sentence summary of the scope and purpose of this BD}"
srs-ref: docs/specs/{spec-name}/SRS.md
author: "{username}"
created-at: "{YYYY-MM-DD}"
updated-at: "{YYYY-MM-DD}"
reviewer: ""
reviewed-at: ""
---

# BD: {Screen / feature name}

---

## 1. System Architecture

### 1.1 System Configuration Diagram

```mermaid
graph TD
    A[Client] --> B[API Gateway]
    B --> C[Service A]
    B --> D[Service B]
    C --> E[(Database)]
```

> _(Replace this diagram with the actual architecture for the feature. If the feature adds no new components, write a cross-reference: "See [spec-name]/bd.md — Section 1" instead of repeating the diagram.)_

### 1.2 Component / Service List

| Component / Service | Purpose | Notes |
|--------------------|---------|-------|
| | | |

### 1.3 Tech Stack

| Layer | Technology | Notes |
|-------|-----------|-------|
| | | |

### 1.4 Deployment Environment

| Environment | Description |
|------------|-------------|
| Development | |
| Staging | |
| Production | |

---

## 2. Module Decomposition

> **[CONDITIONAL]** Write when the module has multiple internal components or implements complex multi-layer architecture. Hide this section if there is no trigger.

### 2.1 Layer Architecture

```mermaid
graph TD
    A[Presentation Layer] --> B[Application Layer]
    B --> C[Domain Layer]
    C --> D[Infrastructure Layer]
```

### 2.2 Component Responsibilities

| Component | Layer | Primary Responsibility |
|-----------|-------|----------------------|
| | | |

---

## 3. Process Flow Design

### 3.1 Business Flow (Happy Path)

> _Each main FR → 1 flow. Add subsections for multiple flows._

#### Flow: {Use case name / FR-NN}

```mermaid
sequenceDiagram
    actor User
    participant Frontend
    participant API
    participant Service
    participant DB

    User->>Frontend: Action
    Frontend->>API: Request
    API->>Service: Process
    Service->>DB: Query
    DB-->>Service: Result
    Service-->>API: Response
    API-->>Frontend: Response
    Frontend-->>User: Display
```

### 3.2 Exception Flow

> _List the important failure scenarios and how they are handled._

| Scenario | Trigger | Handling | Fallback |
|----------|---------|---------|---------|
| | | | |

---

## 4. Data Design

### 4.1 Entity Relationship Diagram (Logical)

```mermaid
erDiagram
    ENTITY_A {
        id int
        name string
        status string
    }
    ENTITY_B {
        id int
        entity_a_id int
    }
    ENTITY_A ||--o{ ENTITY_B : "has"
```

> _Logical level only — no physical column names, indexes, or partitions. That's Detailed Design._

### 4.2 Table List (overview)

| Entity / Table | Description | Key Columns | Notes |
|---------------|-------------|------------|-------|
| | | | |

### 4.3 State Machine

> **[CONDITIONAL]** Write when there is an entity with complex states. Hide this section if there is no trigger.

```mermaid
stateDiagram-v2
    [*] --> DRAFT
    DRAFT --> PENDING: Submit
    PENDING --> APPROVED: Approve
    PENDING --> REJECTED: Reject
    APPROVED --> [*]
    REJECTED --> [*]
```

### 4.4 Migration Strategy

> **[CONDITIONAL]** Write when the project replaces a legacy system or has data migration. Hide this section if there is no trigger.

| Item | Content |
|------|---------|
| Strategy | big bang / phased / parallel run |
| Old → new entity mapping | |
| Key risks | |
| Post-migration validation points | |

---

## 5. Interface Design

> **[CONDITIONAL]** Write when the feature integrates with an external system or exposes an API. Hide this section if there is no trigger.

### 5.1 External Interface List

| ID | System | Protocol | Auth | Direction | Description |
|----|--------|---------|------|-----------|-------------|
| BD-IF-01 | | REST / SOAP / MQ / Batch | OAuth2 / API Key / mTLS | In / Out | |

### 5.2 API Design

> **[CONDITIONAL]** Write when 5.1 has at least 1 REST/SOAP interface.
> BD level: endpoint list + field list. Full JSON schema / OpenAPI spec → Detailed Design.

#### Endpoint List

| Method | Path | Purpose | Auth |
|--------|------|---------|------|
| GET | /api/v1/... | | |
| POST | /api/v1/... | | |

#### Request / Response Shape

**`POST /api/v1/{resource}`**

Request:

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| | | | |

Response (200):

| Field | Type | Description |
|-------|------|-------------|
| | | |

#### Error Code List

| Code | HTTP Status | Category | Description |
|------|------------|---------|-------------|
| | | user_error / system_error / external_error | |

### 5.3 Batch/Job Design

> **[CONDITIONAL]** Write when the feature has a background job or scheduled processing.

| Job Name | Purpose | Schedule | Input | Output | Retry Policy |
|----------|---------|---------|-------|--------|-------------|
| | | `0 2 * * *` | | | max 3, exponential backoff |

---

## 6. Transaction Design

### 6.1 Transaction Boundary

| Use Case | Write Operations | Transaction Scope | Commit / Rollback Policy |
|----------|-----------------|------------------|------------------------|
| | | Single DB / Distributed | |

### 6.2 Partial Failure Handling

| Scenario | Successful Steps | Failed Step | Handling |
|----------|-----------------|------------|---------|
| | | | compensating transaction / retry / manual intervention |

### 6.3 Concurrency Strategy

> **[CONDITIONAL]** Write when there is a clear race condition (booking, inventory, balance update) or a shared resource with concurrent access.

| Resource | Risk | Strategy |
|----------|------|---------|
| | | optimistic lock / pessimistic lock / queue / idempotency key |

> _Specific lock implementation (SELECT FOR UPDATE vs optimistic locking), isolation level config → Detailed Design._

---

## 7. Error Handling

### 7.1 Error Classification

| Category | Description | Example |
|----------|-------------|---------|
| User Error | Invalid input from the user side | Validation fail, required field missing |
| System Error | Internal system error | Database connection fail, OOM |
| External Error | Error from an external system | Third-party API timeout, payment gateway error |
| Data Error | Data inconsistency | Duplicate key, foreign key violation |

### 7.2 Error Response Format

```json
{
  "code": "ERR_CODE",
  "category": "user_error | system_error | external_error | data_error",
  "message": "Human-readable message",
  "detail": {}
}
```

### 7.3 Retry & Fallback Strategy

| Error Category | Retry? | Max Retry | Backoff | Fallback |
|---------------|--------|---------|---------|---------|
| User Error | No | — | — | Return error immediately |
| System Error | Yes | 3 | Exponential | Circuit breaker / queue |
| External Error | Yes | 3 | Exponential + jitter | Fallback response / queue |
| Data Error | No | — | — | Alert + manual intervention |

---

## 8. Security Solution

> **[CONDITIONAL]** Write when the SRS has at least 1 SEC-NN in NFR. Hide this section if there is no trigger.

_BD security is a technical solution — not a requirement list. SEC-NNs are requirements; this section answers "what is the solution"._

### 8.1 Authentication / Authorization Flow

| SRS Ref | Solution |
|---------|---------|
| SEC-NN | Token type, flow, scope, expiry policy |

```mermaid
sequenceDiagram
    actor User
    participant Client
    participant AuthServer
    participant API

    User->>Client: Login
    Client->>AuthServer: Authenticate
    AuthServer-->>Client: JWT Token
    Client->>API: Request + Bearer Token
    API->>API: Validate Token
    API-->>Client: Response
```

### 8.2 Data Protection

| Item | Solution |
|------|---------|
| Encryption at rest | Algorithm family (e.g., AES-256) |
| Encryption in transit | TLS version |
| PII fields | Masking approach |
| Data retention | Retention policy |

### 8.3 Input Validation Strategy

| Layer | Validation | Description |
|-------|-----------|-------------|
| Client | Frontend validation | Format, required check |
| API | Request validation | Schema validation, sanitization |
| Service | Business validation | Business rule check |

---

## 9. Non-functional Solution

> **[CONDITIONAL]** Write when the SRS has at least 1 NFR with a measurable metric. Hide this section if there is no trigger.

### 9.1 Performance Solution

| SRS Ref | Requirement | Solution |
|---------|------------|---------|
| PERF-NN | Response time ≤ Xs | Cache layer (Redis, TTL X min); read replica; query optimization |

### 9.2 Scalability & Availability Solution

| SRS Ref | Requirement | Solution |
|---------|------------|---------|
| AVL-NN | Uptime ≥ X% | Multi-AZ; health check + auto-restart; failover strategy |

---

## 10. Risk & Open Issues

### 10.1 Technical Risks

| ID | Risk | Severity | Mitigation |
|----|------|---------|-----------|
| BD-RISK-01 | | High / Medium / Low | |

### 10.2 Open Issues

| ID | Issue | Needed from | Deadline |
|----|-------|------------|---------|
| BD-OI-01 | | Dev / Customer / Other team | |

### 10.3 External Dependencies

| Dependency | Team / System | Impact | Status |
|-----------|--------------|--------|--------|
| | | | Pending / Confirmed / Blocked |
