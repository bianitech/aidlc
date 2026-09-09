# Đề xuất: Nội dung Basic Design (BD)

> Draft ngày 2026-09-09 — để review trước khi tích hợp vào SKILL.md và template BD.
> Decisions ghi nhận ngày 2026-09-09.

---

## 1. Bối cảnh & mục tiêu

SRS (hiện tại) trả lời: **Khách hàng muốn gì?** — mô tả chi tiết từng element, từng màn hình, từng rule nghiệp vụ.

BD cần trả lời: **Dev/technical đề xuất giải pháp như thế nào?** — ở mức tổng quan, đủ để team bắt đầu Detailed Design và triển khai mà không còn câu hỏi lớn nào treo lơ lửng.

---

## 2. Phạm vi tài liệu BD

> **✅ DECISION: Per-feature (Option B)** — BD map 1:1 với SRS. Mỗi file BD đối ứng 1 file SRS cụ thể.

| Option | Mô tả | Ưu | Nhược |
|--------|-------|-----|-------|
| A — Per-module | 1 BD cho 1 module/feature group | Architecture, ER không lặp | Cần mapping rõ SRS → BD |
| **B — Per-feature** ✅ | 1 BD tương ứng 1:1 với 1 SRS | Truy vết trực tiếp; đơn giản | Architecture/ER có thể lặp qua nhiều BD |
| C — Per-system | 1 BD duy nhất cho toàn hệ thống | Nhất quán tuyệt đối | Quá lớn, khó maintain |

**Hệ quả của quyết định per-feature:**
- Output BD: `docs/srs/{spec-name}/bd.md` — đặt cạnh `srs.md` trong cùng thư mục
- Section 1 (Architecture) và 4 (Data Design) sẽ lặp lại qua nhiều BD — chấp nhận được vì mỗi feature nhìn từ góc độ riêng của nó; cũng có thể cross-reference sang BD khác thay vì lặp toàn bộ nội dung

---

## 3. Đánh giá từng section đề xuất

### 3.1 Kiến trúc hệ thống (System Architecture) ✅ BẮT BUỘC

Nội dung phù hợp:
- Sơ đồ kiến trúc tổng thể (system configuration diagram)
- Danh sách component/service/hệ thống liên quan
- Môi trường triển khai (on-premise/cloud, server/client)
- Tech stack tổng thể (framework, platform, thư viện chính)

**Lưu ý per-feature:** Nếu feature này không thêm component mới, có thể cross-reference BD của feature liên quan thay vì lặp lại toàn bộ diagram.

---

### 3.2 Thiết kế luồng xử lý (Process Flow) ✅ BẮT BUỘC

Nội dung phù hợp:
- Business flow chính dạng flowchart/sequence diagram (mermaid)
- Luồng xử lý giữa các module/hệ thống (system interaction flow)

Phân biệt rõ:
- **Happy path flow** — luồng chính
- **Exception flow** — xử lý lỗi, retry, fallback

---

### 3.3 Thiết kế dữ liệu (Data Design — mức logic) ✅ BẮT BUỘC

Nội dung phù hợp:
- ER Diagram mức logic (entity, relationship, cardinality)
- Table list với column/type tổng quan
- State machine cho entity có trạng thái phức tạp [CÓ ĐIỀU KIỆN]

**Giới hạn BD:** Chỉ ở mức logical — không cần tên cột vật lý, index, partition. Đó là Detailed Design.

---

### 3.4 Migration/Chuyển đổi dữ liệu ✅ CÓ ĐIỀU KIỆN

Trigger: Chỉ viết khi dự án thay thế hệ thống cũ hoặc có data migration yêu cầu.

Nội dung phù hợp:
- Chiến lược migrate (big bang / phased / parallel run)
- Mapping dữ liệu cũ → mới ở mức entity
- Rủi ro và điểm cần validate sau migrate

---

### 3.5 Thiết kế giao diện kết nối (Interface Design) ✅ CÓ ĐIỀU KIỆN

Trigger: Khi feature có tích hợp external system hoặc expose API.

Nội dung phù hợp:
- Danh sách API/interface giữa các hệ thống (external interface list)
- Giao thức kết nối (REST, SOAP, batch file, message queue...)
- Authentication method tổng quan (OAuth2, API key, mTLS...)

---

### 3.6 API Design (request/response/auth/error) ✅ CÓ ĐIỀU KIỆN

> **✅ DECISION:** Giữ ở mức endpoint list + request/response shape. Không xuống full JSON schema.

Trigger: Khi section 3.5 có ít nhất 1 REST/SOAP interface.

**Trong BD:**
- Endpoint list (method + path + mục đích)
- Request/response shape ở mức field list (tên field, kiểu, bắt buộc/tùy chọn)
- Auth mechanism (loại, flow ngắn)
- Error code list (code + category)

**Để lại cho Detailed Design:**
- Full JSON schema / OpenAPI spec
- Validation rule từng field
- Rate limiting config
- Full error message text

---

### 3.7 Batch/Job Design ✅ CÓ ĐIỀU KIỆN

Trigger: Khi feature có background job hoặc scheduled processing.

Nội dung phù hợp:
- Danh sách batch job với mục đích
- Schedule (cron expression tổng quan)
- Input source → Output destination
- Retry policy tổng quan

---

### 3.8 Transaction Design ✅ BẮT BUỘC

Nội dung phù hợp cho BD:
- Transaction boundary cho từng use case có write operation
- Commit/rollback policy tổng quan
- Xử lý partial failure (ghi DB thành công nhưng gửi event thất bại)

**Để lại cho Detailed Design:** Lock implementation cụ thể (SELECT FOR UPDATE vs optimistic locking), isolation level config.

---

### 3.9 Concurrency ✅ CÓ ĐIỀU KIỆN

Trigger: Có race condition rõ ràng (booking, inventory, balance update) hoặc shared resource với concurrent access.

Nội dung BD-level:
- Xác định vùng có concurrency risk
- Chiến lược xử lý (optimistic lock, pessimistic lock, queue, idempotency key...)

Không cần đi vào implementation cụ thể trong BD.

---

### 3.10 Security Solution ✅ CÓ ĐIỀU KIỆN

> **Vị trí đề xuất gốc:** Section này đánh số 12 trong đề xuất gốc — đã đặt lại thành section 8 trong cấu trúc BD.

Trigger: SRS có ít nhất 1 SEC-NN trong mục NFR.

Nội dung phù hợp:
- Giải pháp cho từng vấn đề security được SRS đặt ra
- Authentication/authorization design (flow, token type, scope)
- Data protection approach (encryption algorithm family — không cần key management chi tiết)
- Input validation strategy tổng quan
- Sensitive data handling (PII, masking, retention)

**Lưu ý quan trọng:** BD security là **solution** — không phải requirement list. Khác với NFR trong SRS.

---

### 3.11 Error Handling ✅ BẮT BUỘC

Nội dung phù hợp:
- Error classification (user error / system error / external error / data error)
- Error response format tổng quan (cấu trúc, không cần từng error code)
- Retry strategy (có retry không? max retry? backoff type?)
- Logging trigger conditions (khi nào log error, warning)

---

### 3.12 Risk & Open Issues ✅ BẮT BUỘC

Nội dung phù hợp:
- Rủi ro kỹ thuật (performance, integration risk, third-party dependency...)
- Điểm chưa quyết định về technical (cần PoC, cần confirm)
- Điểm cần clarify với khách hàng từ góc độ technical
- Dependencies với team/system khác

---

## 4. Sections bổ sung (không có trong đề xuất gốc)

### 4.1 Module/Component Decomposition ✅ CÓ ĐIỀU KIỆN

Trigger: Module có nhiều component nội tại, hoặc feature implement nhiều layer phức tạp.

Sơ đồ/bảng phân rã module → component → trách nhiệm chính. Trả lời: layer nào xử lý phần nào?

### 4.2 Non-functional Solution ✅ CÓ ĐIỀU KIỆN

Trigger: SRS có ít nhất 1 NFR có metric (PERF-NN, AVL-NN...).

Khác với NFR trong SRS (là requirement), phần này trả lời **giải pháp kỹ thuật**:
- SRS `PERF-01: Response time ≤ 2s` → BD: "Cache layer Redis TTL 5 phút; read replica cho query phức tạp"
- SRS `AVL-01: Uptime ≥ 99.9%` → BD: "Multi-AZ deployment; health check + auto-restart"

---

## 5. Cấu trúc BD đã được phê duyệt

> **✅ DECISION:** Cấu trúc dưới đây đã được review và chấp thuận.

```
BD: {Tên màn hình / chức năng}

1. Kiến trúc hệ thống (System Architecture)          [BẮT BUỘC]
   1.1. System Configuration Diagram
   1.2. Component / Service List
   1.3. Tech Stack
   1.4. Deployment Environment

2. Phân rã module (Module Decomposition)              [CÓ ĐIỀU KIỆN]
   2.1. Layer Architecture
   2.2. Component Responsibilities

3. Thiết kế luồng xử lý (Process Flow)               [BẮT BUỘC]
   3.1. Business Flow (Happy Path)
   3.2. Exception Flow

4. Thiết kế dữ liệu (Data Design)                    [BẮT BUỘC]
   4.1. Entity Relationship Diagram (Logical)         [BẮT BUỘC]
   4.2. Table List (tổng quan)                        [BẮT BUỘC]
   4.3. State Machine                                 [CÓ ĐIỀU KIỆN: entity có state]
   4.4. Migration Strategy                            [CÓ ĐIỀU KIỆN: có hệ thống cũ]

5. Thiết kế giao diện kết nối (Interface Design)     [CÓ ĐIỀU KIỆN: có external interface]
   5.1. External Interface List
   5.2. API Design                                    [CÓ ĐIỀU KIỆN: có REST/SOAP]
   5.3. Batch/Job Design                              [CÓ ĐIỀU KIỆN: có batch/job]

6. Transaction Design                                 [BẮT BUỘC]
   6.1. Transaction Boundary
   6.2. Partial Failure Handling
   6.3. Concurrency Strategy                          [CÓ ĐIỀU KIỆN: có race condition risk]

7. Error Handling                                     [BẮT BUỘC]
   7.1. Error Classification
   7.2. Error Response Format
   7.3. Retry & Fallback Strategy

8. Security Solution                                  [CÓ ĐIỀU KIỆN: SRS có SEC-NN]
   8.1. Authentication / Authorization Flow
   8.2. Data Protection
   8.3. Input Validation Strategy

9. Non-functional Solution                            [CÓ ĐIỀU KIỆN: SRS có NFR có metric]
   9.1. Performance Solution
   9.2. Scalability & Availability Solution

10. Risk & Open Issues                                [BẮT BUỘC]
    10.1. Technical Risks
    10.2. Open Issues (cần confirm)
    10.3. External Dependencies
```

---

## 6. Ranh giới BD vs SRS vs Detailed Design

| Câu hỏi | Tài liệu |
|---------|----------|
| Khách hàng muốn gì? | SRS |
| Dev đề xuất giải pháp tổng quan gì? | **Basic Design (BD)** |
| Dev implement cụ thể như thế nào? | Detailed Design |
| Code đã đúng chưa? | Test / Review |

**Kiểm tra nhanh BD đủ tốt:** Nếu 1 dev mới đọc BD xong có thể bắt đầu Detailed Design mà không còn câu hỏi lớn nào → BD đủ tốt. Nếu vẫn còn câu hỏi lớn → BD thiếu. Nếu BD đã quy định cả tên biến/hàm → BD quá chi tiết.

---

## 7. Quyết định đã chốt

| # | Câu hỏi | Quyết định |
|---|---------|------------|
| 1 | BD ở cấp độ per-module hay per-feature? | **Per-feature — 1 BD map 1:1 với 1 SRS** |
| 2 | Section nào bắt buộc, nào có điều kiện? | **Theo đề xuất trong bd-proposal (xem Section 5)** |
| 3 | API Design đến level nào? | **Endpoint list + request/response field list. Full schema → Detailed Design** |
| 4 | BD có template riêng hay lồng SKILL.md? | **Template riêng: `templates/bd.md`** |
| 5 | Output format? | **Primary: `.md`. DOCX là dẫn xuất — giống SRS** |
| 6 | Skill flow: tách riêng hay workflow phụ? | **Workflow phụ trong `aidlc-spec` (sau khi rename từ `aidlc-srs`)** |

---

## 8. Kiến trúc skill sau khi implement

> **✅ DECISION:** Cấu trúc dưới đây đã được phê duyệt.

### 8.1 Rename skill

```
source/skills/aidlc-srs/  →  source/skills/aidlc-spec/
```

### 8.2 Cấu trúc file sau khi tái tổ chức

```
source/skills/aidlc-spec/
├── SKILL.md                          ← Orchestrator (gọn): routing SRS vs BD, shared conventions
├── srs-flow.md                       ← Toàn bộ SRS workflow (extract từ SKILL.md hiện tại)
├── bd-flow.md                        ← BD workflow (mới)
├── templates/
│   ├── srs.md                        ← Giữ nguyên
│   └── bd.md                         ← Mới: BD template
├── references/
│   ├── domains/                      ← Giữ nguyên
│   ├── srs-examples.md               ← Rename examples.md → srs-examples.md
│   └── srs-extended-flows/           ← Thư mục mới (di chuyển từ root)
│       ├── elicit-flow.md
│       ├── data-model-flow.md
│       └── nfr-flow.md
├── scripts/                          ← Giữ nguyên
```

### 8.3 Phân chia trách nhiệm file

| File | Nội dung |
|------|----------|
| `SKILL.md` | Front matter; mục đích (SRS + BD); routing logic; output locations; DOCX export; shared ID convention; shared requirement language |
| `srs-flow.md` | SRS workflow (STEP 0–3); SRS Quality Gates; Mode Edit SRS; Red Flags SRS; Anti-slop; Anti-rationalization; Wireframe handling; Domain knowledge; Quy tắc SRS |
| `bd-flow.md` | BD workflow (STEP 0–3); BD Quality Gates; Mode Edit BD; Red Flags BD; BD-specific conventions |
| `references/srs-extended-flows/elicit-flow.md` | Elicitation techniques (dùng bởi srs-flow) |
| `references/srs-extended-flows/data-model-flow.md` | Data modeling chi tiết (dùng bởi srs-flow) |
| `references/srs-extended-flows/nfr-flow.md` | NFR writing với metric (dùng bởi srs-flow) |

### 8.4 Output location

| Tài liệu | Đường dẫn |
|----------|-----------|
| SRS | `docs/specs/{spec-name}/srs.md` |
| BD | `docs/specs/{spec-name}/bd.md` ← cùng thư mục với SRS |
| DOCX (SRS) | `docs/specs/{spec-name}/srs.docx` |
| DOCX (BD) | `docs/specs/{spec-name}/bd.docx` |

---

## 9. Điểm cần làm rõ thêm (open items)

- [ ] **ID Convention BD:** BD có ID riêng hay dùng chung với SRS? Đề xuất: thêm prefix `BD-` trước các ID BD-specific (VD: `BD-IF-01`, `BD-RISK-01`, `BD-OI-01`). Nếu reference đến SRS thì dùng nguyên ID SRS (FR-NN, BR-NNN...).
Trả lời: Theo đề xuất
- [ ] **Cross-reference SRS ↔ BD:** BD có field "SRS Reference" trỏ về file SRS không? Hay chỉ tham chiếu ID? Đề xuất: frontmatter BD có field `srs-ref: docs/specs/{spec-name}/srs.md`.
Trả lời: Theo đề xuất
- [ ] **BD cho feature không có external interface:** Section 5 skip toàn bộ — cần ghi `N/A` hay ẩn hẳn section?
Trả lời: Ẩn hẳn nếu không có
