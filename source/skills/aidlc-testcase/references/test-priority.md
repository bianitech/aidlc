# Test Priority & Distribution

## Định nghĩa Priority

| Level | Tên | Định nghĩa | Ảnh hưởng khi phát hiện defect |
|-------|-----|-----------|-------------------------------|
| **P0** | Blocking | Core function, không dùng được = hệ thống chết | Block release |
| **P1** | Critical | Chức năng chính, ảnh hưởng business flow | Phải fix trước release |
| **P2** | Major | Chức năng phụ, không ảnh hưởng luồng chính | Có thể release kèm known issue |
| **P3** | Minor | UX, edge case, cosmetic | Fix khi có resource |

## Tỷ lệ phân bổ mục tiêu

| Priority | Tỷ lệ | Quá cao nghĩa là | Quá thấp nghĩa là |
|----------|--------|-------------------|-------------------|
| P0 | 10–15% | Lạm phát priority | Thiếu case core |
| P1 | 30–40% | — | — |
| P2 | 30–40% | — | — |
| P3 | 10–15% | Quá nhiều edge case | — |

### Tín hiệu mất cân bằng

- P0 > 25% → đánh priority quá cao, cần hạ
- P0 < 5% → thiếu case cho core flow, cần bổ sung
- P3 > 30% → quá nhiều edge case, cần cắt

## Quy tắc gán Priority

### Bước 1: Priority mặc định theo test design method

| Nguồn case | Priority mặc định |
|------------|-------------------|
| Basic flow (ST) | P0 |
| Valid equivalence class — core input (EP) | P0/P1 |
| Boundary value (BVA) | P1 |
| Alternate flow (ST) | P1 |
| Invalid equivalence class (EP) | P1/P2 |
| Exception flow (ST) | P2 |
| Error guessing — common (EG) | P2 |
| Error guessing — edge (EG) | P3 |

### Bước 2: Điều kiện TĂNG priority (+1 cấp)

| Điều kiện | Ví dụ |
|-----------|-------|
| Liên quan tiền bạc | Thanh toán, hoàn tiền, tính toán số dư |
| Liên quan bảo mật | Login, phân quyền, dữ liệu nhạy cảm |
| Chức năng cao tần | Đăng nhập, tìm kiếm, đặt hàng |
| Module có history defect | Dựa trên kinh nghiệm/log bug |
| Liên quan external dependency | Payment gateway, SMS service |

### Bước 3: Điều kiện GIẢM priority (-1 cấp)

| Điều kiện | Ví dụ |
|-----------|-------|
| Chức năng ít dùng | Advanced settings, export nâng cao |
| Có fallback khi fail | Recommendation fail → dùng default list |
| Chỉ ảnh hưởng UX | Animation, spacing, cosmetic |

### Bước 4: Clamp

- Tối đa: P0
- Tối thiểu: P3

## Regression Test Mapping

| Priority | Regression Set | Khi nào chạy |
|----------|---------------|--------------|
| P0 | Smoke Test | Mỗi build |
| P0 + P1 | Core Regression | Mỗi ngày / mỗi lần submit test |
| All | Full Regression | Trước release |

## Quality Gate Check

Trước khi output, kiểm tra:

1. Tính P0% = số case P0 / tổng case
2. Nếu P0% ngoài [10%, 15%] → điều chỉnh
3. Tương tự cho P1, P2, P3
4. Nếu tổng case < 10 → cho phép linh hoạt hơn (±5%)
5. Ghi kết quả vào Quality Gate Results section
