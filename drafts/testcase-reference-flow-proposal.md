# Đề xuất: Flow sinh test case theo cấu trúc testcase.md

## Cấu trúc output (theo testcase.md)

Test case được sinh và tổ chức theo thứ tự:

```
1. Navigation          (nếu có)
2. Permission          (nếu có)
3. UI                  (nếu có)
   └─ Element (type, text, style, state, animation, condition, hint, datalist, responsive)
4. Logic
   ├─ Case invalid     (invalid general + case biên + case exception)
   │   └─ Mỗi input: invalid classes (EP) → biên (BVA) → exception (EG)
   ├─ Case error        (blocking / flow-breaking errors)
   ├─ State Flow        (transitions, data persistence)
   └─ Happy case        (tổ hợp valid input, full flow)
5. Performance         (nếu có)
6. Security            (nếu có)
7. Impact              (nếu có)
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

---

#### Nhóm: Navigation, Permission, UI, Performance, Security, Impact

```
Nguồn: Requirement + Suggestion file
Không cần chạy 4 methods — suggestion file đã cover các case generic

├─ Navigation → navigation-cases.md
├─ Permission → permission-cases.md
├─ Performance → performance-cases.md
├─ Security → security-cases.md
├─ Impact → impact-cases.md
└─ UI > Element → đọc trực tiếp từ spec/mockup (list element, state, condition)
```

> Suggestion file là pre-generated EG cases cho các domain không phụ thuộc
> vào giá trị cụ thể của requirement.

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

#### Nhóm: Logic > State Flow

```
Nguồn: ST (basic flow + alternate flow)

ST xác định từ requirement:
  ├─ Basic flow: luồng chính thành công (A → B → C → Done)
  ├─ Alternate flow: nhánh hợp lệ thay thế (A → B' → C → Done)
  └─ Exception flow: nhánh lỗi (A → B → fail → xử lý)

Với mỗi transition, kiểm tra:
  ├─ Trạng thái trước / sau mỗi thao tác
  ├─ Dữ liệu được giữ hay reset khi chuyển bước
  └─ Transition không hợp lệ (ví dụ: Approved → Draft bị chặn)
```

---

#### Nhóm: Logic > Happy case

```
Bước 1 — EP: phân tích valid classes

  Đọc requirement → với mỗi input field, xác định:
    ├─ Lớp valid 1: giá trị tiêu biểu trong range thông thường
    ├─ Lớp valid 2: giá trị đặc biệt vẫn hợp lệ (nếu có)
    └─ ... (N lớp valid)

  Số happy case = tích số lớp valid của tất cả input
  Ví dụ: Input A có 2 lớp valid, Input B có 1, Input C có 1 → 2×1×1 = 2 happy cases

Bước 2 — ST: viết scenario cho từng happy case

  Mỗi happy case là 1 ST basic flow / alternate flow:
    ├─ Precondition: trạng thái ban đầu
    ├─ Steps: nhập đủ tất cả input với giá trị đại diện của lớp đã chọn
    ├─ Expected result: verify màn hình kết quả + DB (tùy scope)
    └─ Nếu có nhiều bước → Step test + Expected result mô tả từng bước

  Lưu ý: min và max (từ BVA) là boundary của valid class
  → Thêm 2 happy case biên: case với giá trị đúng min, case với giá trị đúng max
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

### Phase 3 — Deduplication

```
Nguồn: deduplication-rules.md
Load 1 lần sau Phase 2
1 pass qua toàn bộ case: merge trùng, loại bỏ semantic duplicate
Quality check 5 câu hỏi cuối
```

---

### Phase 4 — Quality Gate Checklist

```
□ Coverage ≥ 95% — mỗi requirement có ≥1 test case
□ 7 nhóm đã được xem xét (có case hoặc ghi lý do bỏ qua)
□ Mỗi input field đã qua EP (invalid classes) + BVA (biên)
□ Mỗi flow đã qua ST (basic + alternate + exception)
□ P0 trong khoảng 10–15%
□ Không có placeholder trong Test Data
□ Số bước (Test Steps) = Số expected result
□ Không có case trùng lặp semantic
```

---

## Phân công đầy đủ

| Nhóm | Method | Suggestion file | Ghi chú |
|------|--------|----------------|---------|
| Navigation | — | `navigation-cases.md` | |
| Permission | — | `permission-cases.md` | |
| UI | — | spec/mockup | |
| Case invalid (classes) | **EP** | `invalid-cases.md` (completeness check) | EP là primary |
| Case biên | **BVA** (sau EP) | `boundary-cases.md` (value lookup) | BVA phụ thuộc EP |
| Case exception | **EG** | `invalid-cases.md` (exception section) | |
| Case error (có steps) | **ST** exception flow | `abnormal-cases.md` | |
| Case error (trigger) | **EG** | `abnormal-cases.md` | |
| State Flow | **ST** basic/alternate | | |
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
| `test-design-methods.md` | Phase 1 | Định nghĩa + quy tắc 4 methods |
| `invalid-cases.md` | Phase 1 | Completeness check EP + EG exception (per field type) |
| `boundary-cases.md` | Phase 1 | Value lookup cho BVA |
| `abnormal-cases.md` | Phase 1 | Suggestion cases cho Logic > Case error |
| `navigation-cases.md` | Phase 1 | Navigation cases |
| `permission-cases.md` | Phase 1 | Permission (auth, role-based, workflow, resource-level) cases |
| `performance-cases.md` | Phase 1 | Performance cases |
| `security-cases.md` | Phase 1 | Security cases |
| `impact-cases.md` | Phase 1 | Impact + Logic API/Data Flow + Logic File Upload & Search flows |
| `test-priority.md` | Phase 2 | Gán priority |
| `deduplication-rules.md` | Phase 3 | Loại trùng |
