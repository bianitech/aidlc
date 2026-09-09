# BD Flow — Workflow tạo và cập nhật Basic Design

> File này chứa toàn bộ quy trình BD. Được đọc bởi `SKILL.md` khi routing vào BD mode.

## Mục đích BD

BD trả lời: **Dev/technical đề xuất giải pháp như thế nào?** — ở mức tổng quan, đủ để team bắt đầu Detailed Design mà không còn câu hỏi lớn nào treo lơ lửng.

**Kiểm tra nhanh BD đủ tốt:** Nếu 1 dev mới đọc BD xong có thể bắt đầu Detailed Design mà không còn câu hỏi kiến trúc lớn nào → BD đủ tốt. Nếu vẫn còn câu hỏi → BD thiếu. Nếu BD đã quy định cả tên biến/hàm → BD quá chi tiết.

## Ranh giới BD vs Detailed Design

| Câu hỏi | Tài liệu |
|---------|----------|
| Khách hàng muốn gì? | SRS |
| Dev đề xuất giải pháp tổng quan gì? | **Basic Design (BD)** |
| Dev implement cụ thể như thế nào? | Detailed Design |
| Code đã đúng chưa? | Test / Review |

## Phạm vi

- **Đầu vào:** File SRS đã có tại `docs/specs/{spec-name}/SRS.md` + yêu cầu BD từ user.
- **Đầu ra:** File `docs/specs/{spec-name}/BD.md`, cùng thư mục với SRS.
- **Đơn vị:** 1 BD map 1:1 với 1 SRS. Mỗi file BD đối ứng 1 file SRS cụ thể.

---

## Tự động xác định mode — KHÔNG HỎI user

Khi BD mode được kích hoạt:

1. Xác định `{spec-name}` từ yêu cầu user.
2. Kiểm tra `docs/specs/{spec-name}/SRS.md` — phải tồn tại. Nếu không → thông báo và dừng.
3. Kiểm tra `docs/specs/{spec-name}/BD.md`:
   - Nếu **chưa có** → Mode **Tạo mới** → bắt đầu workflow 3 bước
   - Nếu **đã có** → Mode **Edit** → chuyển sang Mode Edit BD (xem cuối file)

---

## Red Flags — DỪNG NGAY nếu vi phạm

**A — Quy trình:**
- Viết BD mà chưa đọc SRS tương ứng
- Hỏi user về kiến trúc tổng thể thay vì đề xuất giải pháp
- Bỏ qua section bắt buộc (Architecture, Process Flow, Data Design, Transaction, Error Handling, Risk)
- Bỏ qua STEP 1 (brainstorm & mapping SRS → BD)

**B — Nội dung:**
- BD mô tả lại requirement từ SRS thay vì đề xuất giải pháp kỹ thuật
- Section bắt buộc thiếu nội dung thực chất (chỉ có heading trống)
- Section có điều kiện được viết khi không có trigger
- Section có điều kiện không có trigger bị bỏ qua khi trigger xuất hiện
- Data Design xuống level physical (tên cột vật lý, index, partition) — đó là Detailed Design
- API Design liệt kê full JSON schema / OpenAPI spec — đó là Detailed Design
- BD-RISK, BD-OI không có ID
- Không có cross-reference `srs-ref` về SRS file tương ứng

**C — Giới hạn level:**
- Architecture: chỉ tổng quan, không config chi tiết từng service
- Data Design: chỉ logical ER — không schema vật lý
- API Design: endpoint list + field list, không full JSON schema
- Transaction: boundary + commit/rollback policy, không lock implementation cụ thể
- Security: giải pháp tổng quan, không key management chi tiết

---

## Workflow — 3 bước

```
STEP 0 ──→ STEP 1 ──→ STEP 2 ──→ STEP 3
  │           │           │           │
GATE 0     GATE 1     GATE 2     GATE 3
(SRS       (BD plan)  (content   (output
 loaded)               quality)   quality)
```

---

### STEP 0: Đọc SRS & Xác định scope BD

> **BẮT BUỘC.** BD không thể tạo mà không có SRS.

1. **Đọc SRS** tại `docs/specs/{spec-name}/SRS.md`. Load toàn bộ nội dung.
2. **Trích xuất từ SRS:**
   - FR list → xác định process flow cần thiết kế
   - BR list → xác định business constraint ảnh hưởng thiết kế
   - NFR/SEC/PERF → xác định non-functional solution cần thiết kế
   - Data entities (từ mục Data Model nếu có) → xác định Data Design scope
3. **Xác định trigger cho từng section có điều kiện:**
   - External interface? → Section 5 cần viết
   - Batch/job? → Section 5.3 cần viết
   - SEC-NN trong NFR? → Section 8 cần viết
   - NFR có metric? → Section 9 cần viết
   - Race condition risk? → Section 6.3 cần viết
   - Hệ thống legacy cần migrate? → Section 4.4 cần viết
   - Module phức tạp nhiều layer? → Section 2 cần viết

**GATE 0:** SRS đã đọc. Trigger cho section có điều kiện đã xác định.

---

### STEP 1: Brainstorm & Lập kế hoạch BD

> **BẮT BUỘC.** Không skip.

1. **Propose kiến trúc tổng thể:**
   - Component/service nào cần thiết?
   - Tech stack phù hợp với requirement?
   - Deployment environment?
2. **Map FR → Process Flow:**
   - Mỗi FR chính → 1 flow (happy path + exception path)
   - Identify system interaction points
3. **Draft Entity model:**
   - Entities từ SRS + entities kỹ thuật (session, log, job...)
   - Relationship và cardinality tổng quan
   - Entity nào có state machine phức tạp?
4. **Phác thảo Transaction boundaries:**
   - Write operation nào cần transaction?
   - Partial failure scenario nào cần xử lý?
5. **Identify open questions BD-level:**
   - Điểm kiến trúc chưa quyết định
   - Điểm cần PoC hoặc confirm với team

**GATE 1:** Kiến trúc tổng thể propose. FR mapping xác định. Entity model draft. Open issues list.

---

### STEP 2: Generate BD

> **BẮT BUỘC.** Output PHẢI khớp cấu trúc template. Template = CONTRACT.

Đọc template `./templates/bd.md` → generate nội dung.

Frontmatter:
- `srs-ref`: đường dẫn file SRS tương ứng (VD: `docs/specs/{spec-name}/SRS.md`)
- `name`: `bd-{spec-name}` (kebab-case)
- `version`: kế thừa từ template khi tạo mới

#### Section 1 — Kiến trúc hệ thống [BẮT BUỘC]

- **1.1 System Configuration Diagram:** Sơ đồ kiến trúc tổng thể (Mermaid). Nếu feature không thêm component mới → ghi cross-reference đến BD liên quan thay vì lặp lại diagram.
- **1.2 Component / Service List:** Danh sách component/service/hệ thống liên quan, mục đích từng component.
- **1.3 Tech Stack:** Framework, platform, thư viện chính.
- **1.4 Deployment Environment:** On-premise/cloud, server/client, môi trường triển khai.

#### Section 2 — Phân rã module [CÓ ĐIỀU KIỆN: module phức tạp nhiều layer]

- **2.1 Layer Architecture:** Sơ đồ layer (Presentation / Application / Domain / Infrastructure...)
- **2.2 Component Responsibilities:** Bảng component → trách nhiệm chính. Trả lời: layer nào xử lý phần nào?

#### Section 3 — Thiết kế luồng xử lý [BẮT BUỘC]

Mỗi FR chính → 1 flow. Dùng Mermaid flowchart hoặc sequence diagram.

- **3.1 Business Flow (Happy Path):** Luồng chính cho từng use case.
- **3.2 Exception Flow:** Xử lý lỗi, retry, fallback cho các failure scenario quan trọng.

Phân biệt rõ: happy path flow vs exception flow. Không gộp vào 1 diagram nếu phức tạp.

#### Section 4 — Thiết kế dữ liệu [BẮT BUỘC]

**Giới hạn BD:** Chỉ ở mức logical — không cần tên cột vật lý, index, partition. Đó là Detailed Design.

- **4.1 Entity Relationship Diagram (Logical) [BẮT BUỘC]:** ER diagram mức logic (Mermaid erDiagram). Entity, relationship, cardinality.
- **4.2 Table List (tổng quan) [BẮT BUỘC]:** Bảng liệt kê entity/table với mô tả ngắn và column chính (tên + kiểu logic, không cần kiểu DB cụ thể).
- **4.3 State Machine [CÓ ĐIỀU KIỆN: entity có trạng thái phức tạp]:** State machine cho entity có nhiều trạng thái. Dùng Mermaid stateDiagram.
- **4.4 Migration Strategy [CÓ ĐIỀU KIỆN: có hệ thống cũ cần migrate]:**
  - Chiến lược migrate (big bang / phased / parallel run)
  - Mapping entity cũ → mới ở mức tổng quan
  - Rủi ro và điểm cần validate sau migrate

#### Section 5 — Thiết kế giao diện kết nối [CÓ ĐIỀU KIỆN: có external interface]

- **5.1 External Interface List:** Danh sách interface giữa các hệ thống. Giao thức (REST, SOAP, batch file, message queue...). Authentication method tổng quan (OAuth2, API key, mTLS...).
- **5.2 API Design [CÓ ĐIỀU KIỆN: có REST/SOAP]:**
  - Endpoint list (method + path + mục đích)
  - Request/response shape ở mức field list (tên field, kiểu, bắt buộc/tùy chọn)
  - Auth mechanism (loại, flow ngắn)
  - Error code list (code + category)
  - **Để lại Detailed Design:** Full JSON schema / OpenAPI spec; validation rule từng field; rate limiting config; full error message text
- **5.3 Batch/Job Design [CÓ ĐIỀU KIỆN: có batch/job]:**
  - Danh sách batch job với mục đích
  - Schedule (cron expression tổng quan)
  - Input source → Output destination
  - Retry policy tổng quan

#### Section 6 — Transaction Design [BẮT BUỘC]

- **6.1 Transaction Boundary:** Transaction boundary cho từng use case có write operation. Commit/rollback policy tổng quan.
- **6.2 Partial Failure Handling:** Xử lý partial failure (VD: ghi DB thành công nhưng gửi event thất bại).
- **6.3 Concurrency Strategy [CÓ ĐIỀU KIỆN: có race condition risk]:**
  - Xác định vùng có concurrency risk (booking, inventory, balance...)
  - Chiến lược xử lý tổng quan (optimistic lock, pessimistic lock, queue, idempotency key...)
  - **Để lại Detailed Design:** Lock implementation cụ thể, isolation level config

#### Section 7 — Error Handling [BẮT BUỘC]

- **7.1 Error Classification:** Phân loại lỗi: user error / system error / external error / data error.
- **7.2 Error Response Format:** Cấu trúc response khi lỗi (field list tổng quan, không cần từng error message).
- **7.3 Retry & Fallback Strategy:** Có retry không? Max retry? Backoff type? Fallback khi hết retry?

#### Section 8 — Security Solution [CÓ ĐIỀU KIỆN: SRS có SEC-NN]

BD security là **giải pháp** — không phải requirement list. Khác với NFR trong SRS.

- **8.1 Authentication / Authorization Flow:** Giải pháp auth. Flow tổng quan (token type, scope, expiry policy).
- **8.2 Data Protection:** Encryption approach (algorithm family — không cần key management chi tiết). PII handling, masking, retention policy.
- **8.3 Input Validation Strategy:** Validation layer, sanitization approach tổng quan.

#### Section 9 — Non-functional Solution [CÓ ĐIỀU KIỆN: SRS có NFR có metric]

Map từng NFR metric trong SRS → giải pháp kỹ thuật cụ thể.

Ví dụ:
- SRS `PERF-01: Response time ≤ 2s` → BD: "Cache layer Redis TTL 5 phút; read replica cho query phức tạp"
- SRS `AVL-01: Uptime ≥ 99.9%` → BD: "Multi-AZ deployment; health check + auto-restart"

- **9.1 Performance Solution:** Giải pháp cho từng PERF-NN.
- **9.2 Scalability & Availability Solution:** Giải pháp cho từng AVL-NN, scaling strategy.

#### Section 10 — Risk & Open Issues [BẮT BUỘC]

- **10.1 Technical Risks (BD-RISK-NN):** Rủi ro kỹ thuật — performance, integration risk, third-party dependency...
- **10.2 Open Issues (BD-OI-NN):** Điểm chưa quyết định về technical (cần PoC, cần confirm). Điểm cần clarify với khách hàng từ góc độ technical.
- **10.3 External Dependencies:** Dependencies với team/system khác ảnh hưởng đến implementation.

**GATE 2:** Content quality checklist passed.

---

### STEP 3: Verify & Review

> **BẮT BUỘC.**

Chạy BD Quality Gate:

1. **Template match** — output khớp đúng 10 section?
2. **Section bắt buộc đầy đủ** — Architecture, Process Flow, Data Design, Transaction, Error Handling, Risk có nội dung thực chất?
3. **Section có điều kiện đúng trigger** — section xuất hiện ↔ trigger có trong SRS?
4. **Level phù hợp** — không xuống Detailed Design level?
5. **SRS coverage** — mỗi FR chính có flow? mỗi SEC-NN có solution? mỗi NFR metric có giải pháp?
6. **ID nhất quán** — BD-RISK-NN, BD-OI-NN, BD-IF-NN đúng format?
7. **Cross-ref SRS** — tham chiếu về FR-NN, BR-NNN, SEC-NN trong SRS đúng ID không?
8. **Không còn placeholder** — không `[TODO]`, `[TBD]`?

Nếu có issues → fix → chạy lại. Nếu PASS → trình output cho user.

**GATE 3:** User approved.

---

## BD Quality Gates — Chi tiết

### Input Quality Gate (GATE 0 + GATE 1)

| # | Tiêu chí |
|---|----------|
| 1 | **SRS đã đọc** — load toàn bộ SRS trước khi bắt đầu |
| 2 | **Trigger đã xác định** — biết section nào cần viết, section nào skip |
| 3 | **Kiến trúc tổng thể propose** — component list, tech stack draft |
| 4 | **FR → Flow mapping** — biết FR nào cần flow diagram |
| 5 | **Open BD issues list** — phát hiện điểm kiến trúc chưa rõ |

### Content Quality Gate (GATE 2)

| # | Tiêu chí |
|---|----------|
| 6 | **Architecture diagram có sẵn** — system configuration diagram tồn tại |
| 7 | **Mỗi FR chính có flow** — happy path + exception path |
| 8 | **ER diagram có sẵn** — logical ER cho toàn bộ entity trong scope |
| 9 | **Table list đầy đủ** — mọi entity có entry trong table list |
| 10 | **Transaction boundary xác định** — write operation nào nằm trong transaction |
| 11 | **Error classification rõ** — phân loại lỗi đầy đủ |
| 12 | **Section có điều kiện trigger-based** — xuất hiện đúng khi trigger |
| 13 | **BD level không vượt** — không xuống schema vật lý, không full JSON schema |
| 14 | **SRS SEC-NN → Security Solution** — mỗi SEC-NN có giải pháp tương ứng |
| 15 | **SRS NFR metric → Non-functional Solution** — mỗi metric có giải pháp cụ thể |

### Output Quality Gate (GATE 3)

| # | Tiêu chí |
|---|----------|
| 16 | **Template match** — 10 section đúng thứ tự, section skip được ghi chú rõ |
| 17 | **Không còn placeholder** — không `[TODO]`, `[TBD]` trong output cuối |
| 18 | **Cross-ref integrity** — mọi ID SRS tham chiếu đều tồn tại trong SRS |
| 19 | **BD-ID format nhất quán** — BD-RISK-NN, BD-OI-NN, BD-IF-NN |
| 20 | **srs-ref đúng** — frontmatter trỏ đúng file SRS |
| 21 | **Diagram render được** — Mermaid syntax hợp lệ |

---

## Mode Edit — Sửa BD đã có

Khi skill detect `docs/specs/{spec-name}/BD.md` đã tồn tại, hoặc user yêu cầu sửa/cập nhật BD:

### Quy trình Edit

1. **Đọc BD và SRS hiện tại** — load cả hai file.
2. **Xác định scope sửa** — từ yêu cầu user hoặc từ SRS đã update.
3. **Phân tích impact:**
   - SRS thêm/sửa FR → cần update Process Flow, có thể cần update Data Design
   - SRS thêm SEC-NN → cần thêm/update Security Solution
   - SRS thêm NFR metric → cần thêm/update Non-functional Solution
   - Architecture thay đổi → check cascade sang Transaction Design, Error Handling
4. **Thực hiện sửa** — chỉ sửa phần liên quan.
5. **Verify cross-ref** — SRS ID trong BD còn đúng không?
6. **Báo cáo changes** — liệt kê mục đã sửa và mục bị ảnh hưởng.

### Quy tắc Edit

- **Update trực tiếp** file hiện tại. Không tạo version mới trừ khi user yêu cầu.
- **KHÔNG sửa mục không liên quan.**
- **PHẢI check SRS sync** — nếu SRS đã thay đổi, kiểm tra BD có cần update theo không.
- **PHẢI giữ nguyên ID** — BD-RISK-NN, BD-OI-NN không đổi. Thêm mới → tiếp tục numbering.
