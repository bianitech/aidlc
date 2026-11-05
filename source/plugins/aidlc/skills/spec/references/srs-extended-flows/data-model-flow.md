# Data Model Workflow — Quy trình mô hình hóa dữ liệu cho SRS

## Mục đích

Hướng dẫn bổ sung khi MH/chức năng **phức tạp về dữ liệu** — nhiều entities, quan hệ chéo, state transitions. Workflow này chạy **sau STEP 1** (đã có actors + entities sơ bộ) và feed kết quả vào STEP 2 để SRS output có phần dữ liệu chặt chẽ hơn.

> **Khi nào kích hoạt:** Không bắt buộc cho mọi SRS. Chỉ kích hoạt khi:
> - MH có ≥ 3 entities với quan hệ phức tạp (1:N, N:N, inheritance)
> - Có state machine rõ ràng (VD: đơn hàng có nhiều trạng thái)
> - CRUD behavior không trivial (entity được tạo ở MH này, sửa ở MH khác)
> - User yêu cầu rõ ràng phần data model chi tiết

---

## Phase 1: Entity Deep Dive

### 1.1 Data Dictionary (Requirements-level)

Mở rộng bảng entities từ STEP 1 (elicit-workflow) thành data dictionary chi tiết:

| Entity | Attribute | Type/Format | Required? | Rules/Constraints | Source |
|--------|-----------|-------------|-----------|-------------------|--------|
| Transfer | amount | number, #,###.## | Yes | min: 10,000; max: 500,000,000 | BR-001 |
| Transfer | status | enum | Yes | pending → confirmed → completed / failed | [Suy luận] |
| Transfer | created_at | datetime, ISO 8601 | Yes | auto-generated | [Suy luận] |

**Quy tắc:**
- Type ở mức requirements (number, string, enum, datetime, boolean, file), không phải DB type (VARCHAR(255), BIGINT)
- Rules/Constraints link về BR-ID hoặc UI-ID (cột Validation) khi có
- Source = trích dẫn input hoặc `[Suy luận]`
- Không thêm implementation-only fields (created_by, updated_at) trừ khi có requirement rõ (audit trail, logging)

### 1.2 Entity Relationships

| Entity A | Relationship | Entity B | Cardinality | Constraint | Source |
|----------|-------------|----------|-------------|------------|--------|
| User | owns | Account | 1:N | User phải có ≥ 1 account | URD |
| Transfer | from | Account | N:1 | — | User request |
| Transfer | to | Account | N:1 | Khác account nguồn (BR-003) | [Suy luận] |

**Quy tắc:**
- Chỉ mô tả relationships **liên quan đến MH này**
- Relationships ngoài scope → ghi `[CROSS-REF: {MH}]`
- Nếu cardinality không rõ → đánh dấu `[PROVISIONAL]` + OQ

---

## Phase 2: State Modeling

### 2.1 State Identification

Chỉ áp dụng khi entity có lifecycle rõ ràng (≥ 3 states):

| Entity | States | Source |
|--------|--------|--------|
| Transfer | `pending` → `otp_sent` → `confirmed` → `processing` → `completed` / `failed` | [Suy luận từ flow] |

### 2.2 State Transition Table

| From State | Event/Trigger | To State | Guard Condition | Action | FR Reference |
|------------|---------------|----------|-----------------|--------|--------------|
| pending | User submit form | otp_sent | All validations pass | Gửi OTP | FR-01 step 3 |
| otp_sent | User nhập OTP đúng | confirmed | OTP match + chưa hết hạn | — | FR-01 step 4 |
| otp_sent | OTP hết hạn (5 min) | failed | Timer expired | Hiển thị ERR-005 | FR-01 error path |
| confirmed | System xử lý | completed | Đủ số dư, không lỗi | Trừ tiền + cộng tiền | FR-01 step 5 |
| confirmed | System lỗi | failed | Exception | Log error, notify user | FR-01 error path |

**Quy tắc:**
- Mọi transition phải có guard condition (điều kiện để chuyển)
- Mọi transition phải link về FR step hoặc error path
- Terminal states (completed, failed, cancelled) không có outgoing transition
- Nếu transition không rõ → đánh dấu `[PROVISIONAL]` + OQ

### 2.3 State Diagram (text-based)

Dùng text diagram đơn giản, không yêu cầu PlantUML:

```
[pending] ──submit──→ [otp_sent] ──OTP đúng──→ [confirmed] ──success──→ [completed]
                          │                         │
                      OTP expired                System error
                          ↓                         ↓
                      [failed]                  [failed]
```

---

## Phase 3: CRUD Accountability

### 3.1 CRUD Matrix cho MH này

| Entity | Create | Read | Update | Delete/Archive | Ghi chú |
|--------|--------|------|--------|----------------|---------|
| Transfer | ✅ (FR-01) | ✅ (FR-02: xem biên lai) | ❌ | ❌ | Immutable sau khi tạo |
| Account (balance) | ❌ | ✅ (hiển thị số dư) | ✅ (trừ/cộng tiền) | ❌ | Update chỉ qua Transfer |
| OTP | ✅ (auto) | ❌ | ❌ | ✅ (auto expire) | Lifecycle tự quản |

**Quy tắc:**
- Mỗi ✅ phải link về FR-ID
- Nếu entity xuất hiện nhưng không có CRUD trong MH này → ghi `[CROSS-REF]`
- Delete/Archive không rõ → OQ (data retention policy)

### 3.2 Data Integrity Rules

Liệt kê constraints ảnh hưởng đến SRS:

| Rule | Loại | Entities | Impact | Ghi trong SRS |
|------|------|----------|--------|---------------|
| TK nguồn ≠ TK đích | Business constraint | Transfer, Account | BR-003, UI-xx | BR + cột Validation |
| Số dư ≥ số tiền chuyển | Business constraint | Transfer, Account | BR-004, UI-xx | BR + cột Validation |
| Transfer immutable | Data policy | Transfer | Không cho sửa/xóa | FR note |

---

## Phase 4: Feed vào SRS

Kết quả từ workflow này feed vào các mục SRS:

| Output | Feed vào mục SRS |
|--------|-------------------|
| Data Dictionary attributes | Mục 3 (UI Components — Value, Format, Validation) |
| Entity Relationships | Mục 1.2 (Scope / Impact — hệ thống/module liên quan) + Mục 2 (BR) |
| State Transitions | Mục 3 (FR của màn hình tương ứng — Main Flow steps + Alternative/Error) |
| CRUD Matrix | Mục 3 (FR — xác nhận đủ chức năng) |
| Data Integrity Rules | Mục 2 (BR) + Mục 3 (cột Validation của UI Components) |
| Unknowns | Mục 7 (Open Questions) |

---

## Lưu ý

- Workflow này **bổ trợ**, không thay thế STEP 2 generate SRS
- Output ở dạng bảng phân tích nội bộ — AI dùng để generate SRS chính xác hơn, không output riêng cho user (trừ khi user request)
- Nếu MH đơn giản (1-2 entities, không state machine) → **bỏ qua workflow này**, chạy STEP 2 trực tiếp
