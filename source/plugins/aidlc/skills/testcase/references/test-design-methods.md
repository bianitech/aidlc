# 4 phương pháp thiết kế test case

## Thứ tự áp dụng

```
EP → BVA → ST → EG
```

Mỗi phương pháp bổ sung cho phương pháp trước. Áp dụng tuần tự, không bỏ bước.

---

## 1. EP — Equivalence Partitioning (Phân lớp tương đương)

### Định nghĩa

Chia miền đầu vào thành các nhóm (lớp) mà trong cùng 1 lớp, mọi giá trị đều có hiệu quả phát hiện lỗi tương đương. Chỉ cần test 1 đại diện/lớp.

### Phân loại

- **Lớp hợp lệ (Valid)**: giá trị hệ thống phải xử lý đúng
- **Lớp không hợp lệ (Invalid)**: giá trị hệ thống phải reject + thông báo lỗi

### Quy tắc phân lớp

| Điều kiện input | Lớp hợp lệ | Lớp không hợp lệ |
|-----------------|-------------|-------------------|
| Phạm vi [a, b] | Giá trị trong [a, b] | < a, > b |
| Tập hợp {A, B, C} | Mỗi phần tử | Ngoài tập hợp |
| Boolean | true, false | Non-boolean |
| Format (VD: email) | Đúng format | Sai format |
| Bắt buộc | Có giá trị hợp lệ | Rỗng, null, undefined |
| Độ dài [m, n] | Trong [m, n] | < m hoặc > n |

### Nguyên tắc sinh case

- Nhiều lớp hợp lệ → gộp 1 test case (giảm số lượng)
- Mỗi lớp không hợp lệ → **riêng** 1 test case (isolate nguyên nhân)

### Nhận diện từ requirement

Keyword: `phạm vi`, `trong khoảng`, `không vượt quá`, `tối thiểu`, `chỉ chấp nhận`, `bắt buộc`, `format`, `định dạng`

---

## 2. BVA — Boundary Value Analysis (Phân tích giá trị biên)

### Định nghĩa

Tập trung test tại ranh giới giữa các lớp tương đương — nơi lỗi xảy ra nhiều nhất.

### 3 loại điểm

- **On Point**: ngay trên biên
- **Off Point**: sát biên phía ngoài
- **In Point**: điểm bất kỳ trong miền

### Bảng giá trị test

| Loại biên | Điểm test | Ví dụ (range 1-100) |
|-----------|-----------|---------------------|
| [a, b] đóng | a-1, a, b, b+1 | 0, 1, 100, 101 |
| (a, b) mở | a, a+1, b-1, b | 1, 2, 99, 100 |
| Độ dài max N | N-1, N, N+1 | — |
| Độ dài min M | M-1, M, M+1 | — |

### Quan hệ với EP

BVA luôn sau EP — lấy biên từ mỗi lớp tương đương rồi test điểm xung quanh.

### Nhận diện từ requirement

Keyword: `tối thiểu`, `tối đa`, `không quá`, `ít nhất`, `≤`, `≥`, `<`, `>`, `ký tự`, `độ dài`, `số lượng`

---

## 3. ST — Scenario Testing (Phương pháp kịch bản)

### Định nghĩa

Mô phỏng luồng sử dụng thực tế end-to-end.

### 3 loại luồng

| Loại | Định nghĩa | Priority mặc định |
|------|-----------|-------------------|
| **Basic Flow** | Happy path — luồng chính thành công | P0 |
| **Alternate Flow** | Đường thay thế hợp lệ, vẫn đạt mục tiêu | P1 |
| **Exception Flow** | Luồng lỗi, xử lý ngoại lệ | P2 |

### Cách xác định luồng

1. Từ requirement extract: user story, precondition, postcondition, steps
2. Nhận diện nhánh: `khi`, `nếu...thì`, `ngược lại`, `hoặc`, `thất bại khi`
3. Mỗi nhánh = 1 scenario test case

### Quy tắc sinh case

| Loại scenario | Yêu cầu |
|---------------|----------|
| Basic flow | ≥1 case cover toàn bộ luồng chính |
| Alternate flow | Basic flow + nhánh thay thế |
| Exception flow | Trigger point + xử lý lỗi |

### Nhận diện từ requirement

Keyword: `bước`, `quy trình`, `flow`, `khi...thì`, `nếu...thì`, `sau khi`, `trước khi`, `điều kiện`

---

## 4. EG — Error Guessing (Suy đoán lỗi)

### Định nghĩa

Dựa trên kinh nghiệm, đoán hệ thống có thể fail ở đâu. Bổ sung cho 3 phương pháp trên.

### Mẫu lỗi phổ biến

#### Input đặc biệt

| Loại | Test data |
|------|-----------|
| Rỗng | null, undefined, "", spaces only |
| Ký tự đặc biệt | `' " < > & \ / # @ ! $ % ^ * ( )` |
| Cực đoan | 0, -1, MAX_INT, chuỗi 10000+ ký tự |
| Injection | `' OR 1=1 --`, `<script>alert(1)</script>` |
| Unicode | Tiếng Việt, 日本語, emoji 🔥, ký tự đặc biệt Unicode |

#### Thao tác bất thường

| Loại | Scenario |
|------|----------|
| Double submit | Click nút submit liên tiếp nhanh |
| Concurrent | 2 tab/user edit cùng 1 record |
| Interrupt | Refresh, đóng browser giữa chừng |
| Skip step | Truy cập trực tiếp URL bước sau |
| Back button | Nhấn back sau khi submit thành công |

#### Dữ liệu cạnh

| Loại | Scenario |
|------|----------|
| Empty list | Trang không có dữ liệu |
| First/Last record | Record đầu tiên, cuối cùng |
| Duplicate | Submit dữ liệu trùng |
| Referenced data | Xoá record đang được tham chiếu |
| Expired data | Dữ liệu hết hạn |

### Trigger condition

- Module high risk (history defect nhiều)
- Input có thể chứa user-generated content
- Feature liên quan payment/security
- Có concurrent access

---

## Mapping phương pháp → Priority

| Priority | Nguồn |
|----------|-------|
| P0 | Basic flow (ST) + core valid class (EP) |
| P1 | Alternate flow (ST) + BVA + main invalid class (EP) |
| P2 | Exception flow (ST) + common EG + negative cases |
| P3 | Edge EG + compatibility + minor UX |

## Design Method Tag

Mỗi test case ghi tag phương pháp đã dùng:
- `EP` — Equivalence Partitioning
- `BVA` — Boundary Value Analysis
- `ST` — Scenario Testing
- `EG` — Error Guessing
- Kết hợp: `EP+BVA`, `ST+EG`, v.v.
