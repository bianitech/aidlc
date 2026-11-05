# Elicit Workflow — Quy trình phân tích & khai thác requirements

## Mục đích

Hướng dẫn chi tiết cho STEP 0 + STEP 1 của `aidlc:spec` (SRS mode). File này enrich hai bước đầu bằng kỹ thuật elicitation có cấu trúc, giúp AI agent phân tích input sâu hơn mà **không cần hỏi user nhiều lượt**.

> **Nguyên tắc cốt lõi:** Thu thập tối đa thông tin từ input có sẵn → suy luận → đánh dấu uncertainty → trình 1 lần cho user review. Không biến chat thành phỏng vấn.

---

## Phase 1: Context Extraction (STEP 0 enriched)

### 1.1 Đọc & phân loại input

Khi nhận input từ user, phân loại theo mức độ phong phú:

| Mức | Mô tả | Hành động |
|-----|--------|-----------|
| **Rich** | URD + mockup + user stories | Chạy thẳng, ít assumption |
| **Medium** | Ticket/mô tả nghiệp vụ, không mockup | Suy luận UI, đánh dấu `[ASSUMPTION]` |
| **Lean** | 1-2 câu mô tả | Suy luận tối đa, nhiều OQ, có thể hỏi 1 câu duy nhất nếu không xác định được tên MH |
| **Insufficient** | Không đủ để suy luận bất kỳ business logic nào | Hỏi clarification (ngoại lệ hiếm) |

### 1.2 Context Ledger

Khởi tạo bảng trace ngay từ đầu. Bảng này theo dõi mọi quyết định và sẽ feed vào các mục SRS:

| Source | Decision | Target IDs | Status | Risk |
|--------|----------|------------|--------|------|
| URD mục 2.1 | User phải đăng ký bằng email | BR-001, FR-01, UI-01 | proposed | — |
| Mockup v2 | Form có 4 fields | UI-01→UI-04 | proposed | — |
| *[Suy luận]* | Email unique trong hệ thống | BR-002 | assumption | Cần xác nhận |

**Quy tắc ledger:**
- Mỗi row = 1 quyết định requirements (BR, FR, UI, VAL, NFR)
- `Source` = trích dẫn cụ thể từ input, hoặc `[Suy luận]` nếu AI tự đoán
- `Status`: `proposed` (từ input) | `assumption` (AI suy luận) | `approved` (user confirm) | `rejected`
- `Risk`: ghi ngắn nếu có ambiguity hoặc contradiction
- Ledger dùng nội bộ cho AI agent, **không output ra file SRS cuối** — nhưng thông tin trace được chuyển thành field `Source` trong BR/FR

### 1.3 System Boundary (simplified)

Xác định ranh giới hệ thống ở mức **screen/feature**, không cần DOT diagram:

```
┌─────────────────────────────────┐
│ Trong scope (MH/chức năng này): │
│ - ...                           │
│ - ...                           │
└─────────────────────────────────┘

Ngoài scope (tương tác nhưng không đặc tả):
- [CROSS-REF: {tên MH khác}]
- External system: ...
```

---

## Phase 2: Structured Analysis (STEP 1 enriched)

### 2.1 Actor Classification

Liệt kê và phân loại mọi actor liên quan:

| Actor | Loại | Vai trò với MH này | Source |
|-------|------|---------------------|--------|
| End user | Primary | Thao tác trực tiếp | URD |
| Admin | Secondary | Quản lý cấu hình | [Suy luận] |
| Payment Gateway | External system | Xử lý thanh toán | URD mục 4 |

**Loại actor:**
- `Primary` — tương tác trực tiếp với MH
- `Secondary` — tương tác gián tiếp hoặc quản trị
- `External system` — hệ thống bên ngoài trao đổi dữ liệu
- `Timer/Scheduler` — trigger tự động

### 2.2 Entity & Data Identification

Xác định data entities mà MH này xử lý:

| Entity | Thuộc tính chính | CRUD trong MH này | Source |
|--------|------------------|---------------------|--------|
| User Account | email, password, full_name, status | Create | URD |
| Session | token, expires_at | Create, Read | [Suy luận] |

**Quy tắc:**
- Chỉ liệt kê entities **trực tiếp liên quan** đến MH này
- Ghi thuộc tính ở mức requirements (không phải DB schema)
- CRUD = hành vi của MH này lên entity (Create/Read/Update/Delete)

### 2.3 Uncertainty Classification

Phân loại mọi điểm chưa rõ theo mức nghiêm trọng:

| ID | Điểm chưa rõ | Mức | Xử lý |
|----|--------------|-----|--------|
| U-01 | Email có cần verify không? | `assumption` | Giả định cần verify → BR-003, ghi OQ |
| U-02 | Password policy cụ thể? | `provisional` | Dùng default (8 chars, 1 uppercase, 1 number) → ghi OQ |
| U-03 | Tích hợp SSO? | `missing` | Không đủ data để đoán → ghi OQ, đánh dấu MH-### |

**Mức uncertainty:**
- `assumption` — AI có cơ sở suy luận hợp lý, đánh dấu `[ASSUMPTION]` trong SRS
- `provisional` — Dùng giá trị default hợp lý, đánh dấu `[PROVISIONAL]` + ghi OQ
- `missing` — Không đủ dữ liệu, dùng placeholder `Missing - OI-###` + ghi OQ bắt buộc

### 2.4 Glossary Building

Xây dựng glossary từ kết quả phân tích:

| Thuật ngữ | Định nghĩa | Nguồn |
|-----------|-------------|-------|
| {term} | {definition} | Input / [Suy luận] |

**Quy tắc:**
- Ưu tiên dùng từ ngữ của stakeholder/input
- Nếu input không định nghĩa rõ → AI định nghĩa + đánh dấu nguồn `[Suy luận]`
- Glossary feed trực tiếp vào mục 1.3 Definitions của SRS

---

## Phase 3: Pre-generation Checklist

Trước khi chuyển sang STEP 2 (Generate SRS), verify:

- [ ] Tên MH/chức năng đã xác định
- [ ] Context ledger có ≥ 1 row cho mỗi mục SRS sẽ viết (BR, UI, FR)
- [ ] System boundary xác định rõ trong/ngoài scope
- [ ] Actors phân loại đầy đủ
- [ ] Entities chính đã identify
- [ ] Mọi uncertainty có phân loại (assumption/provisional/missing)
- [ ] Glossary cover thuật ngữ domain
- [ ] Domain detect xong (hoặc dùng `general`)

**Nếu thiếu item nào** → bổ sung bằng suy luận + đánh dấu, không hỏi user (trừ ngoại lệ Insufficient input).

---

## Ví dụ áp dụng

### Input (Medium level):

> "Tạo SRS cho màn hình chuyển tiền nội bộ. User chọn tài khoản nguồn, nhập số tiền, chọn tài khoản đích, xác nhận OTP, hoàn tất."

### Context Ledger (trích):

| Source | Decision | Target IDs | Status | Risk |
|--------|----------|------------|--------|------|
| User request | MH: Chuyển tiền nội bộ | — | proposed | — |
| User request | Flow: chọn TK nguồn → nhập số tiền → chọn TK đích → OTP → hoàn tất | FR-01 | proposed | — |
| [Suy luận] | Domain: finance | NFR inject | assumption | — |
| [Suy luận] | Số tiền có min/max limit | BR-001, UI-xx (Validation) | assumption | Cần xác nhận limit cụ thể |
| [Suy luận] | OTP qua SMS, hết hạn 5 phút | BR-002, FR-01 step 4 | assumption | Có thể là email/app |
| [Suy luận] | Không cho chuyển cho chính mình | BR-003 | assumption | — |

### Uncertainty:

| ID | Điểm chưa rõ | Mức | Xử lý |
|----|--------------|-----|--------|
| U-01 | Min/max số tiền chuyển? | provisional | Default: min 10,000 VND, max 500,000,000 VND → OQ |
| U-02 | OTP qua kênh nào? | assumption | Giả định SMS → OQ |
| U-03 | Phí chuyển tiền? | missing | Không đủ data → OQ bắt buộc |
| U-04 | Biên lai sau chuyển? | assumption | Giả định có biên lai → FR thêm step |

→ Sau Phase 3, chuyển sang STEP 2 generate SRS với đầy đủ context, không cần hỏi thêm.
