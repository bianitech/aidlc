# Đề xuất: Flow sinh test case theo cấu trúc testcase.md

## Cấu trúc output (theo testcase.md)

Test case được sinh và tổ chức theo thứ tự:

```
1. Navigation          (nếu có)
2. Permission          (nếu có)
3. UI                  (nếu có)
   └─ Element (type, text, style, state, animation, condition, hint, datalist, responsive)
4. State / Flow        (nếu có)
   ├─ Trạng thái trước / sau mỗi thao tác
   ├─ Transition giữa các trạng thái (VD: chọn radio type → input đổi theo)
   └─ Giữ / reset dữ liệu khi chuyển trạng thái hoặc quay lại bước trước
5. Logic
   ├─ Case invalid     (invalid general + case biên + case exception)
   │   └─ Mỗi input: invalid classes (EP) → biên (BVA) → exception (EG)
   ├─ Case error        (blocking / flow-breaking errors)
   └─ Happy case        (tổ hợp valid input, full flow)
6. Performance         (nếu có)
7. Security            (nếu có)
8. Impact              (nếu có)
```

---

## Vai trò của 4 methods

Hiểu đúng vai trò trước khi đọc flow:

| Method | Câu hỏi trả lời | Output |
|--------|----------------|--------|
| **EP** | *"Requirement này có những lớp input nào?"* | Danh sách lớp valid + invalid (requirement-specific) |
| **BVA** | *"Tại ranh giới mỗi lớp, giá trị cụ thể nào cần test?"* | Điểm biên: min-1, min, max, max+1 |
| **ST** | *"Người dùng thực tế sẽ đi qua những luồng nào?"* | Scenario từng bước: precondition → steps → expected |
| **EG** | *"Dựa trên kinh nghiệm, nơi nào dễ vỡ mà 3 method trên không nghĩ tới?"* | Case bổ sung ngoài EP/BVA/ST |

**Nguyên tắc quan trọng:**
- EP và BVA là cặp: EP xác định boundary → BVA test điểm tại boundary đó
- EP và ST là cặp: EP đếm số lớp → ST viết scenario cho từng lớp
- EG **không thay thế** EP/BVA/ST — chỉ bổ sung sau khi 3 method kia đã chạy

---

## Flow 4 phase

### Phase 1 — Sinh test case (theo thứ tự 7 nhóm)

**Bước 0 — Đọc `writing-principles.md` (1 lần, trước khi viết bất kỳ case nào)**

Áp dụng xuyên suốt toàn bộ Phase 1.

---

#### Nhóm: Navigation, Permission, UI, State / Flow, Performance, Security, Impact

```
Nguồn: Requirement + Suggestion file
Không cần chạy 4 methods — suggestion file đã cover các case generic

├─ Navigation → navigation-cases.md
├─ Permission → permission-cases.md
├─ UI > Element → 1 test case / (element × state)
│    Mỗi state / biến thể khác nhau của 1 element = 1 test case riêng
│    VD: Button [default] → 1 case; Button [disabled] → 1 case khác
│    Step test: mở màn hình / trigger đúng state, quan sát element
│    Expected result: liệt kê từng hạng mục có áp dụng:
│      Type, text/default value, style, state, animation,
│      điều kiện hiển thị, hint/tooltip, datalist, responsive
├─ State / Flow → đọc requirement / mockup: xác định transition, state change, data persistence
├─ Performance → performance-cases.md
├─ Security → security-cases.md
└─ Impact → impact-cases.md
```

> Suggestion file là pre-generated EG cases cho các domain không phụ thuộc
> vào giá trị cụ thể của requirement.
>
> State / Flow không có suggestion file — nội dung phụ thuộc hoàn toàn vào
> business flow của từng requirement (state machine, wizard step, conditional display).

---

#### Nhóm: Logic > Case invalid

**Bước 1 — EP: xác định invalid classes (requirement-specific)**

```
Đọc requirement → với mỗi input field, phân lớp:
  ├─ Lớp invalid 1: rỗng / thiếu (nếu required)
  ├─ Lớp invalid 2: sai kiểu dữ liệu
  ├─ Lớp invalid 3: sai format (email, phone, date...)
  ├─ Lớp invalid 4: ngoài range cho phép (< min hoặc > max)
  └─ Lớp invalid N: vi phạm business rule cụ thể của requirement

Mỗi lớp invalid → 1 test case riêng (isolate nguyên nhân)
```

**Bước 2 — Suggestion file làm completeness check**

```
Sau EP, đối chiếu với invalid-cases.md:
  "Có loại invalid nào phổ biến mà EP chưa nhận ra không?"
→ Bổ sung nếu thiếu, bỏ qua nếu đã có
```

**Bước 3 — BVA: case biên cho mỗi lớp có range**

```
Với mỗi lớp invalid có boundary (min/max từ requirement):
  Lấy giá trị biên từ boundary-cases.md theo loại field
  → 4 điểm: min-1, min, max, max+1
  → min-1 và max+1 → Case biên invalid
  → min và max → Happy case (valid)
```

**Bước 4 — EG: case exception**

```
Bổ sung sau EP+BVA, chỉ những case kinh nghiệm biết dễ vỡ:
  ├─ Injection: SQL, XSS (nếu field nhận user input)
  ├─ Unicode, emoji, chuỗi cực dài
  ├─ Precision lỗi, overflow số
  └─ Edge case đặc thù business domain
Tham khảo: invalid-cases.md (phần Case exception)
```

---

#### Nhóm: State / Flow

```
Nguồn: ST (basic flow + alternate flow) — đọc từ requirement / mockup

ST xác định từ requirement:
  ├─ Trạng thái trước / sau mỗi thao tác
  │   VD: chọn radio "Có" → input bổ sung hiện ra; chọn "Không" → ẩn đi
  ├─ Transition giữa các trạng thái
  │   VD: button Submit chỉ enabled khi form hợp lệ; status Draft → Pending → Approved
  └─ Giữ / reset dữ liệu khi chuyển trạng thái hoặc quay lại bước trước
      VD: back về step 2 trong wizard → dữ liệu step 2 còn không?
```

> State / Flow không có suggestion file — nội dung hoàn toàn phụ thuộc vào
> business logic cụ thể của requirement.

---

#### Nhóm: Logic > Case error

```
Nguồn: abnormal-cases.md + ST (exception flow) + EG

  Tham khảo toàn bộ danh sách tại abnormal-cases.md.
  Mỗi item đã được gán loại ST hoặc EG.

  ST — exception flow (có thứ tự bước rõ ràng):
    Refresh/Back giữa form, session timeout, slow network,
    skip bước workflow, transition không hợp lệ...

  EG — trigger đơn lẻ (không có bước tuần tự):
    Double-click submit, concurrent edit, disable JavaScript...
```

> Phân biệt: nếu case có **thứ tự bước cụ thể** → ST exception flow.
> Nếu case chỉ là **trigger một lần** → EG.

---

#### Nhóm: Logic > Happy case

```
Bước 1 — EP: xác định valid classes theo từng flow

  Xác định flow — mỗi flow là 1 tập input khác nhau:
    ├─ Flow 1 (basic): tập input chuẩn
    ├─ Flow 2 (alternate): thay thế 1 input bằng input khác (nếu requirement có nhánh)
    └─ ... (N flow)

  Với mỗi flow, với mỗi input, xác định các lớp valid:
    ├─ Lớp tiêu biểu trong range thông thường
    ├─ Lớp đặc biệt vẫn hợp lệ (nếu có)
    ├─ Biên min (từ BVA — giá trị đúng bằng min)
    └─ Biên max (từ BVA — giá trị đúng bằng max)

  → Kết quả EP: danh sách tổ hợp (valid class₁ × valid class₂ × ...) cần test
    Mỗi tổ hợp = 1 happy case; tổng = Σ(flow) × tích số lớp/input trong flow

Bước 2 — ST: viết scenario cho từng happy case

  Mỗi happy case được mô tả thành một scenario hoàn chỉnh:
    ├─ Precondition: trạng thái ban đầu
    ├─ Steps: nhập các input với giá trị đại diện của valid class đã chọn
    └─ Expected result: verify kết quả theo scope test (UI, DB, resource...)

  Nếu có nhiều bước → Step test + Expected result mô tả từng bước.
  Nếu case chỉ thay đổi value của 1 field → chỉ ghi điều chỉnh field đó,
  các field còn lại không cần lặp lại.
```

---

### Phase 2 — Priority Assignment

```
Nguồn: test-priority.md
Load 1 lần sau khi tất cả case đã sinh xong
Gán P0/P1/P2/P3 cho toàn bộ case trong 1 pass

Priority mặc định theo method:
  EP valid core → P0/P1
  BVA (min, max valid) → P1
  ST basic flow → P0
  ST alternate flow → P1
  ST/EP invalid class → P1/P2
  BVA (min-1, max+1 invalid) → P1/P2
  ST exception flow → P2
  EG common → P2
  EG edge → P3

Kiểm tra phân bổ: P0 10–15%, P1 30–40%, P2 30–40%, P3 10–15%
```

---

### Phase 3 — Deduplication (Light Sanity Check)

```
Nguồn: deduplication-rules.md
Không quét toàn bộ — chỉ kiểm tra tại 3 vùng giao đã biết trước:

  Vùng 1 — EP ↔ BVA (trong Logic > Case invalid):
    EP "lớp invalid ngoài range" vs BVA "min-1 / max+1" cho cùng 1 field
    → Nếu trùng: giữ BVA (có giá trị cụ thể), bỏ EP class chung

  Vùng 2 — Permission ↔ Security:
    Session expired / IDOR xuất hiện ở cả 2 nhóm
    → Kiểm tra angle: Permission = user hợp lệ bị từ chối;
                      Security = attacker cố bypass
    → Nếu angle khác nhau → giữ cả 2; nếu giống → merge

  Vùng 3 — Happy case ↔ Impact:
    Happy case "lưu thành công → hiển thị đúng ở màn kết quả"
    vs Impact "lưu thành công → module B phản ánh data mới"
    → Scope khác nhau → thường giữ cả 2; chỉ merge nếu expected result trùng

Sau khi xử lý 3 vùng, áp dụng Quality Check 5 câu hỏi
cho toàn bộ case còn lại (xem deduplication-rules.md).
```

---

### Phase 4 — Quality Gate Checklist

```
Nguồn: perspectives/quality-gate.md
Chạy toàn bộ checklist sau khi Phase 3 xong.
Nếu phát hiện vấn đề → sửa trước khi output, không ghi kết quả vào file output.
```

---

## Phân công đầy đủ

| Nhóm | Method | Suggestion file | Ghi chú |
|------|--------|----------------|---------|
| Navigation | — | `navigation-cases.md` | |
| Permission | — | `permission-cases.md` | |
| UI | — | spec/mockup | 1 test case / (element × state); nếu element có 2 biến thể → 2 test case |
| State / Flow | **ST** basic/alternate | requirement / mockup | State machine, conditional display, wizard step |
| Case invalid (classes) | **EP** | `invalid-cases.md` (completeness check) | EP là primary |
| Case biên | **BVA** (sau EP) | `boundary-cases.md` (value lookup) | BVA phụ thuộc EP |
| Case exception | **EG** | `invalid-cases.md` (exception section) | |
| Case error (có steps) | **ST** exception flow | `abnormal-cases.md` | |
| Case error (trigger) | **EG** | `abnormal-cases.md` | |
| Happy case (đếm) | **EP** valid classes | | |
| Happy case (viết) | **ST** basic flow | | EP→ST là cặp |
| Performance | — | `performance-cases.md` | |
| Security | — | `security-cases.md` | |
| Impact | — | `impact-cases.md` | |
| Priority | `test-priority.md` | | Phase 2 |
| Dedup | `deduplication-rules.md` | | Phase 3 |

---

## Danh sách file reference

| File | Dùng ở phase | Dùng cho |
|------|-------------|---------|
| `writing-principles.md` | **Đầu Phase 1 — 1 lần** | Nguyên tắc viết test case, áp dụng cho toàn bộ output |
| `test-design-methods.md` | Phase 1 | Định nghĩa + quy tắc 4 methods |
| `invalid-cases.md` | Phase 1 | Completeness check EP + EG exception (per field type) |
| `boundary-cases.md` | Phase 1 | Value lookup cho BVA |
| `abnormal-cases.md` | Phase 1 | Suggestion cases cho Logic > Case error |
| `navigation-cases.md` | Phase 1 | Navigation cases |
| `permission-cases.md` | Phase 1 | Permission (auth, role-based, workflow, resource-level) cases |
| `performance-cases.md` | Phase 1 | Performance cases |
| `security-cases.md` | Phase 1 | Security cases |
| `impact-cases.md` | Phase 1 | Impact cross-module: data propagation, permission propagation, config & cache, side effects |
| `test-priority.md` | Phase 2 | Gán priority |
| `deduplication-rules.md` | Phase 3 | Loại trùng |
| `quality-gate.md` | Phase 4 | Quality gate checklist — bổ sung quan điểm tại đây |
