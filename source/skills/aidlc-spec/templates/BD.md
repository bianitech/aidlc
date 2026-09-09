---
name: bd-{tên màn hình / chức năng, kebab-case}
version: 1.0.0
description: "{Tóm tắt 1 câu về phạm vi và mục đích BD này}"
srs-ref: docs/specs/{spec-name}/SRS.md
author: "{username}"
created-at: "{YYYY-MM-DD}"
updated-at: "{YYYY-MM-DD}"
reviewer: ""
reviewed-at: ""
---

# BD: {Tên màn hình / chức năng}

---

## 1. Kiến trúc hệ thống (System Architecture)

### 1.1 System Configuration Diagram

```mermaid
graph TD
    A[Client] --> B[API Gateway]
    B --> C[Service A]
    B --> D[Service B]
    C --> E[(Database)]
```

> _(Thay thế diagram này bằng kiến trúc thực tế của feature. Nếu feature không thêm component mới, ghi cross-reference: "Xem [spec-name]/BD.md — Section 1" thay vì lặp lại diagram.)_

### 1.2 Component / Service List

| Component / Service | Mục đích | Ghi chú |
|--------------------|----------|---------|
| | | |

### 1.3 Tech Stack

| Layer | Technology | Ghi chú |
|-------|-----------|---------|
| | | |

### 1.4 Deployment Environment

| Môi trường | Mô tả |
|-----------|-------|
| Development | |
| Staging | |
| Production | |

---

## 2. Phân rã module (Module Decomposition)

> **[CÓ ĐIỀU KIỆN]** Viết khi module có nhiều component nội tại hoặc implement nhiều layer phức tạp. Ẩn section này nếu không có trigger.

### 2.1 Layer Architecture

```mermaid
graph TD
    A[Presentation Layer] --> B[Application Layer]
    B --> C[Domain Layer]
    C --> D[Infrastructure Layer]
```

### 2.2 Component Responsibilities

| Component | Layer | Trách nhiệm chính |
|-----------|-------|------------------|
| | | |

---

## 3. Thiết kế luồng xử lý (Process Flow)

### 3.1 Business Flow (Happy Path)

> _Mỗi FR chính → 1 flow. Thêm subsection nếu có nhiều flow._

#### Flow: {Tên use case / FR-NN}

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

> _Liệt kê các failure scenario quan trọng và cách xử lý._

| Scenario | Trigger | Xử lý | Fallback |
|----------|---------|-------|---------|
| | | | |

---

## 4. Thiết kế dữ liệu (Data Design)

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

> _Chỉ ở mức logical — không cần tên cột vật lý, index, partition. Đó là Detailed Design._

### 4.2 Table List (tổng quan)

| Entity / Table | Mô tả | Columns chính | Ghi chú |
|---------------|-------|--------------|---------|
| | | | |

### 4.3 State Machine

> **[CÓ ĐIỀU KIỆN]** Viết khi có entity có trạng thái phức tạp. Ẩn section này nếu không có trigger.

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

> **[CÓ ĐIỀU KIỆN]** Viết khi dự án thay thế hệ thống cũ hoặc có data migration. Ẩn section này nếu không có trigger.

| Hạng mục | Nội dung |
|----------|---------|
| Chiến lược | big bang / phased / parallel run |
| Mapping entity cũ → mới | |
| Rủi ro chính | |
| Điểm validate sau migrate | |

---

## 5. Thiết kế giao diện kết nối (Interface Design)

> **[CÓ ĐIỀU KIỆN]** Viết khi feature có tích hợp external system hoặc expose API. Ẩn section này nếu không có trigger.

### 5.1 External Interface List

| ID | System | Giao thức | Auth | Hướng | Mô tả |
|----|--------|----------|------|-------|-------|
| BD-IF-01 | | REST / SOAP / MQ / Batch | OAuth2 / API Key / mTLS | In / Out | |

### 5.2 API Design

> **[CÓ ĐIỀU KIỆN]** Viết khi 5.1 có ít nhất 1 REST/SOAP interface.
> BD level: endpoint list + field list. Full JSON schema / OpenAPI spec → Detailed Design.

#### Endpoint List

| Method | Path | Mục đích | Auth |
|--------|------|----------|------|
| GET | /api/v1/... | | |
| POST | /api/v1/... | | |

#### Request / Response Shape

**`POST /api/v1/{resource}`**

Request:

| Field | Type | Required | Mô tả |
|-------|------|----------|-------|
| | | | |

Response (200):

| Field | Type | Mô tả |
|-------|------|-------|
| | | |

#### Error Code List

| Code | HTTP Status | Category | Mô tả |
|------|------------|---------|-------|
| | | user_error / system_error / external_error | |

### 5.3 Batch/Job Design

> **[CÓ ĐIỀU KIỆN]** Viết khi feature có background job hoặc scheduled processing.

| Job Name | Mục đích | Schedule | Input | Output | Retry Policy |
|----------|---------|---------|-------|--------|-------------|
| | | `0 2 * * *` | | | max 3, exponential backoff |

---

## 6. Transaction Design

### 6.1 Transaction Boundary

| Use Case | Write Operations | Transaction Scope | Commit / Rollback Policy |
|----------|-----------------|------------------|------------------------|
| | | Single DB / Distributed | |

### 6.2 Partial Failure Handling

| Scenario | Bước thành công | Bước thất bại | Xử lý |
|----------|----------------|--------------|-------|
| | | | compensating transaction / retry / manual intervention |

### 6.3 Concurrency Strategy

> **[CÓ ĐIỀU KIỆN]** Viết khi có race condition rõ ràng (booking, inventory, balance update) hoặc shared resource với concurrent access.

| Resource | Risk | Chiến lược xử lý |
|----------|------|-----------------|
| | | optimistic lock / pessimistic lock / queue / idempotency key |

> _Lock implementation cụ thể (SELECT FOR UPDATE vs optimistic locking), isolation level config → Detailed Design._

---

## 7. Error Handling

### 7.1 Error Classification

| Category | Mô tả | Ví dụ |
|----------|-------|-------|
| User Error | Lỗi do input không hợp lệ từ phía user | Validation fail, required field missing |
| System Error | Lỗi nội tại của hệ thống | Database connection fail, OOM |
| External Error | Lỗi từ hệ thống bên ngoài | Third-party API timeout, payment gateway error |
| Data Error | Lỗi dữ liệu không nhất quán | Duplicate key, foreign key violation |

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

| Error Category | Có retry? | Max Retry | Backoff | Fallback |
|---------------|----------|---------|---------|---------|
| User Error | Không | — | — | Trả về lỗi ngay |
| System Error | Có | 3 | Exponential | Circuit breaker / queue |
| External Error | Có | 3 | Exponential + jitter | Fallback response / queue |
| Data Error | Không | — | — | Alert + manual intervention |

---

## 8. Security Solution

> **[CÓ ĐIỀU KIỆN]** Viết khi SRS có ít nhất 1 SEC-NN trong NFR. Ẩn section này nếu không có trigger.

_BD security là giải pháp kỹ thuật — không phải requirement list. Các SEC-NN là requirement; section này trả lời "giải pháp là gì"._

### 8.1 Authentication / Authorization Flow

| SRS Ref | Giải pháp |
|---------|----------|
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

| Hạng mục | Giải pháp |
|----------|----------|
| Encryption at rest | Algorithm family (VD: AES-256) |
| Encryption in transit | TLS version |
| PII fields | Masking approach |
| Data retention | Retention policy |

### 8.3 Input Validation Strategy

| Layer | Validation | Mô tả |
|-------|-----------|-------|
| Client | Frontend validation | Format, required check |
| API | Request validation | Schema validation, sanitization |
| Service | Business validation | Business rule check |

---

## 9. Non-functional Solution

> **[CÓ ĐIỀU KIỆN]** Viết khi SRS có ít nhất 1 NFR với metric đo được. Ẩn section này nếu không có trigger.

### 9.1 Performance Solution

| SRS Ref | Requirement | Giải pháp |
|---------|------------|----------|
| PERF-NN | Response time ≤ Xs | Cache layer (Redis, TTL X phút); read replica; query optimization |

### 9.2 Scalability & Availability Solution

| SRS Ref | Requirement | Giải pháp |
|---------|------------|----------|
| AVL-NN | Uptime ≥ X% | Multi-AZ; health check + auto-restart; failover strategy |

---

## 10. Risk & Open Issues

### 10.1 Technical Risks

| ID | Rủi ro | Mức độ | Mitigation |
|----|--------|--------|-----------|
| BD-RISK-01 | | High / Medium / Low | |

### 10.2 Open Issues

| ID | Vấn đề | Cần từ | Deadline |
|----|--------|--------|---------|
| BD-OI-01 | | Dev / Khách hàng / Team khác | |

### 10.3 External Dependencies

| Dependency | Team / System | Ảnh hưởng | Status |
|-----------|--------------|----------|--------|
| | | | Pending / Confirmed / Blocked |
