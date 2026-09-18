# Boundary Cases — Danh sách case biên thường gặp

Dùng cho: **Logic > Case biên invalid** (BVA).
Chỉ chứa các điểm biên `min-1 / min / max / max+1`.
Case invalid general (sai format, wrong type...) → xem `invalid-cases.md`.

> Điền giá trị cụ thể từ requirement vào cột "Giá trị test". Bỏ qua loại không áp dụng.

---

## Text / String Length

| Điểm biên | Công thức | Ví dụ (min=2, max=50) | Expected |
|-----------|-----------|----------------------|----------|
| Dưới min | min - 1 ký tự | 1 ký tự | Invalid: quá ngắn |
| Đúng min | min ký tự | 2 ký tự | Valid |
| Đúng max | max ký tự | 50 ký tự | Valid |
| Vượt max | max + 1 ký tự | 51 ký tự | Invalid: quá dài |

Áp dụng cho: username, password, tên, mô tả, mã code, địa chỉ, ghi chú.

---

## Numeric Range

| Điểm biên | Công thức | Ví dụ (min=1, max=100) | Expected |
|-----------|-----------|------------------------|----------|
| Dưới min | min - 1 | 0 | Invalid |
| Đúng min | min | 1 | Valid |
| Đúng max | max | 100 | Valid |
| Vượt max | max + 1 | 101 | Invalid |

Áp dụng cho: số lượng, giá tiền, phần trăm, điểm số, tuổi, số trang.

**Lưu ý đặc biệt:**
- Số 0: không phải boundary — là case exception nếu 0 không hợp lệ theo business rule
- Số âm: không phải boundary — là invalid class

---

## Date Range (2 field: Start Date + End Date)

| Điểm biên | Điều kiện | Expected |
|-----------|-----------|----------|
| Start = End | Khoảng 0 ngày | Valid hoặc Invalid — tùy spec |
| Start + 1 ngày = End | Khoảng đúng 1 ngày | Valid |
| End - 1 ngày = Start | Giống dòng trên | Valid |
| Max range: Start và End cách nhau max ngày | VD: max range = 365 ngày | Valid |
| Vượt max range: max + 1 ngày | | Invalid |

**Biên tháng/năm thường gặp:**

| Ngày | Loại biên | Ghi chú |
|------|-----------|---------|
| 28/02 (năm thường) | Cuối tháng 2 | Hợp lệ |
| 29/02 (năm thường) | Off-point | Không tồn tại → Invalid |
| 29/02 (năm nhuận) | On-point | Hợp lệ — phải test riêng |
| 30/04, 30/06, 30/09, 30/11 | Cuối tháng 30 ngày | Hợp lệ |
| 31/04, 31/06, 31/09, 31/11 | Off-point | Không tồn tại → Invalid |
| 31/12 | Cuối năm | Hợp lệ |
| 01/01 | Đầu năm | Hợp lệ |

---

## Dropdown / Multi-select Count

| Điểm biên | Công thức | Ví dụ (max=5) | Expected |
|-----------|-----------|---------------|----------|
| Ít hơn max | max - 1 items | 4 items | Valid |
| Đúng max | max items | 5 items | Valid |
| Vượt max | max + 1 items | 6 items | Invalid |
| Chọn 0 | 0 items | (bỏ chọn hết) | Valid/Invalid tùy required |
| Chọn 1 | 1 item | (tối thiểu) | Valid nếu min=1 |

---

## File Size

| Điểm biên | Công thức | Ví dụ (max=5MB) | Expected |
|-----------|-----------|----------------|----------|
| File rỗng | 0 byte | 0 byte | Invalid (thường) |
| Nhỏ hơn max | Gần max | 4.9 MB | Valid |
| Đúng max | max size | 5.0 MB | Valid |
| Vượt max | max + nhỏ | 5.1 MB | Invalid |

---

## Pagination / List Count

| Điểm biên | Điều kiện | Expected |
|-----------|-----------|----------|
| 0 records | Danh sách rỗng | Empty state UI, không có trang nào |
| 1 record | Minimum có data | Single item, không có pagination |
| Đúng page_size records | Vừa đủ 1 trang | Trang duy nhất: Previous/Next đều disabled |
| page_size + 1 records | Tràn sang trang 2 | Trang 1 đầy, trang 2 có 1 record |
| Trang đầu (page 1) | First page | Nút Previous disabled |
| Trang cuối (page N) | Last page | Nút Next disabled |
| Trang trước trang cuối (page N-1) | | Cả Previous lẫn Next đều enabled |

---

## Password Length

| Điểm biên | Công thức | Ví dụ (min=8, max=32) | Expected |
|-----------|-----------|----------------------|----------|
| Dưới min | min - 1 ký tự | 7 ký tự | Invalid: quá ngắn |
| Đúng min | min ký tự | 8 ký tự | Valid (nếu đủ complexity) |
| Đúng max | max ký tự | 32 ký tự | Valid |
| Vượt max | max + 1 ký tự | 33 ký tự | Invalid: quá dài |
