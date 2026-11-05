# Boundary Cases — Suggestion File

Dùng để **tra cứu giá trị biên cụ thể** cho từng loại field ở bước 2.5 — Case invalid, mục c (BVA).

**Cách dùng**: Xác định loại field và boundary từ requirement → Tra bảng → Lấy 4 điểm biên: `min-1`, `min`, `max`, `max+1`.

- `min-1` và `max+1` → **Case biên invalid** (nằm trong nhóm Logic > Case invalid)
- `min` và `max` → **Happy case** (nằm trong nhóm Logic > Happy case)

---

## Number (Integer)

| Scenario | min-1 | min | max | max+1 |
|----------|-------|-----|-----|-------|
| Range [1, 100] | `0` | `1` | `100` | `101` |
| Range [0, 999] | `-1` | `0` | `999` | `1000` |
| Range [-10, 10] | `-11` | `-10` | `10` | `11` |
| Positive only (>0) | `0` | `1` | Từ spec | — |
| Non-negative (≥0) | `-1` | `0` | Từ spec | — |

**Điểm đặc biệt cần test thêm (nếu không nằm trong range trên):**
- `0` (zero)
- `-1` (negative one)
- `2147483647` (INT_MAX)
- `2147483648` (INT_MAX + 1, overflow)
- `-2147483648` (INT_MIN)

---

## Number (Decimal / Float)

| Scenario | min-1 | min | max | max+1 |
|----------|-------|-----|-----|-------|
| Range [0.0, 100.0] | `-0.01` | `0.0` | `100.0` | `100.01` |
| Range [0.01, 99.99] | `0.00` | `0.01` | `99.99` | `100.00` |
| Precision 2 chữ số | `min - 0.01` | `min` | `max` | `max + 0.01` |

**Điểm đặc biệt:**
- `0.1 + 0.2 = 0.30000000000000004` (floating point precision)
- Giá trị âm nhỏ: `-0.01`
- Rất nhiều chữ số thập phân: `1.123456789`

---

## String Length

| Scenario | min-1 | min | max | max+1 |
|----------|-------|-----|-----|-------|
| Length [3, 50] | 2 ký tự | 3 ký tự | 50 ký tự | 51 ký tự |
| Length [0, 255] | — | 0 ký tự (empty) | 255 ký tự | 256 ký tự |
| Length [1, 100] | 0 ký tự (empty) | 1 ký tự | 100 ký tự | 101 ký tự |

**Ghi chú:**
- String độ dài min = giá trị biên min: test với đúng số ký tự đó
- Dùng ký tự đại diện thông thường (a-z, A-Z, 0-9) cho dữ liệu biên
- Test thêm với ký tự multi-byte (tiếng Việt, tiếng Nhật) nếu field hỗ trợ Unicode — 1 ký tự Unicode có thể chiếm 2-4 byte nhưng thường tính là 1 character

---

## Date Range

| Scenario | min-1 | min | max | max+1 |
|----------|-------|-----|-----|-------|
| Ngày [2024-01-01, 2024-12-31] | `2023-12-31` | `2024-01-01` | `2024-12-31` | `2025-01-01` |
| Từ hôm nay trở đi | Hôm qua | Hôm nay | Từ spec hoặc không giới hạn | — |
| Không chấp nhận tương lai | — | — | Hôm nay | Ngày mai |

**Ngày đặc biệt cần test:**
- Ngày cuối tháng: 28, 29, 30, 31 (tùy tháng)
- Ngày cuối tháng 2: `2024-02-29` (năm nhuận), `2023-02-28` (không nhuận)
- Ngày đầu/cuối năm: `2024-01-01`, `2024-12-31`
- Múi giờ boundary: ngày bao gồm thay đổi múi giờ (nếu hệ thống multi-timezone)

---

## Time (giờ:phút)

| Scenario | min-1 | min | max | max+1 |
|----------|-------|-----|-----|-------|
| [08:00, 17:00] | `07:59` | `08:00` | `17:00` | `17:01` |
| [00:00, 23:59] | — | `00:00` | `23:59` | — |

**Điểm đặc biệt:**
- `24:00` (không hợp lệ theo ISO)
- `12:00 AM` vs `12:00 PM` (khi dùng 12h format)
- Midnight: `00:00` và `24:00`

---

## Quantity / Count

| Scenario | min-1 | min | max | max+1 |
|----------|-------|-----|-----|-------|
| Giỏ hàng [1, 99] items | `0` | `1` | `99` | `100` |
| Upload [1, 10] files | `0` | `1` | `10` | `11` |

---

## Percentage

| Scenario | min-1 | min | max | max+1 |
|----------|-------|-----|-----|-------|
| [0%, 100%] | `-1%` | `0%` | `100%` | `101%` |
| [1%, 99%] | `0%` | `1%` | `99%` | `100%` |

---

## File Size

| Scenario | min-1 | min | max | max+1 |
|----------|-------|-----|-----|-------|
| Max 10 MB | 9.99 MB | — | 10 MB (10,240 KB) | 10 MB + 1 byte |
| Max 5 MB | 4.99 MB | — | 5 MB (5,120 KB) | 5 MB + 1 byte |
| Min 1 KB (không chấp nhận file rỗng) | 0 byte | 1 KB | — | — |

**Ghi chú:** 1 MB = 1,024 KB = 1,048,576 bytes (binary) hoặc 1,000,000 bytes (decimal) — kiểm tra spec để biết hệ thống dùng định nghĩa nào.

---

## Pagination

| Scenario | min-1 | min | max | max+1 |
|----------|-------|-----|-----|-------|
| Page size [10, 100] | `9` | `10` | `100` | `101` |
| Page number bắt đầu từ 1 | `0` | `1` | Tổng số trang | Tổng số trang + 1 |

---

## Cách áp dụng

1. Xác định field có range/length/size constraint từ requirement
2. Tra bảng phù hợp → lấy 4 giá trị biên
3. Tạo test case invalid cho `min-1` và `max+1`
4. Tạo test case happy case cho `min` và `max` (nằm trong bước 2.5 — Happy case)
5. Gán tag `BVA` cho Design Method của các case này
