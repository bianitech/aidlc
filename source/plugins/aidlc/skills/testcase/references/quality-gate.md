# Quality Gate Checklist

Chạy toàn bộ checklist ở bước 5 của Workflow (sau bước 4 — Loại trùng). Nếu phát hiện vấn đề → **sửa trước khi output**, không ghi kết quả vào file output.

---

## A. Coverage

```
□ Coverage ≥ 95% — mỗi requirement có ≥1 test case
□ 8 nhóm test đã được xem xét (có case hoặc ghi rõ lý do bỏ qua):
    □ Navigation
    □ Permission
    □ UI
    □ State / Flow
    □ Logic > Case invalid
    □ Logic > Case error
    □ Logic > Happy case
    □ Performance / Security / Impact (những nhóm áp dụng)
□ Mỗi requirement được cover bởi ≥1 phương pháp thiết kế (EP/BVA/ST/EG)
□ Không có test case "bịa" ngoài requirement
□ Requirement không được cover → đã đưa vào Open Questions
```

---

## B. Priority & Distribution

```
□ P0 trong khoảng 10–15%
□ P1 trong khoảng 30–40%
□ P2 trong khoảng 30–40%
□ P3 trong khoảng 10–15%
□ Không có case nào thiếu Priority
□ P0 chỉ gán cho basic flow cốt lõi hoặc security/money critical
    (Không gán P0 cho mọi case "quan trọng")
```

---

## C. Test Case Format

```
□ Không có placeholder: {email}, {username}, {password}, {value}... — phải dùng dữ liệu cụ thể
□ Số lượng Test Steps = Số lượng Expected Results (cho từng case)
□ Mỗi step chỉ chứa 1 action (không gộp action + verify)
□ Expected Results: observable + verifiable (không "hệ thống xử lý đúng")
□ Title: mô tả hành vi cụ thể (không "test login đúng", "kiểm tra hợp lệ")
□ Mỗi test case có đúng 1 mục đích rõ ràng
```

---

## D. Category & Organisation

```
□ Mỗi test case có Category hợp lệ (không trống, đúng format Level1 > Level2)
□ Test case cùng Category được đặt liền kề trong output
□ Category nhóm được ≥2 test case (không có category lẻ 1 case)
□ Category tên tiếng Anh, Title Case
□ Thứ tự trong cùng Category: case chính → case thay đổi → theo độ phổ biến → luồng tự nhiên
```

---

## E. Traceability

```
□ Mỗi test case có field Requirement trỏ đúng về requirement nguồn
□ Traceability matrix: mỗi requirement ID ↔ list test case ID đầy đủ
□ Không có test case mồ côi (không trỏ về requirement nào)
```

---

## F. Deduplication (spot-check)

```
□ Không có test case có title khác nhau nhưng kiểm tra cùng 1 behavior
□ 3 vùng giao đã kiểm tra:
    □ EP ↔ BVA trong Logic > Case invalid
    □ Permission ↔ Security
    □ Happy case ↔ Impact
□ Các case gộp dữ liệu (VD: nhiều invalid email format gộp 1 case) được gộp đúng
```

---

## Xử lý khi phát hiện vấn đề

| Mức độ | Vấn đề | Hành động |
|--------|--------|-----------|
| **Nghiêm trọng** | Coverage < 80%, còn placeholder, thiếu traceability | Sửa ngay trước output |
| **Trung bình** | Distribution P0 > 20% hoặc < 5%, category lỗi | Sửa trước output |
| **Nhẹ** | Vài case title chưa cụ thể, thứ tự category | Sửa nếu có thể, ghi chú nếu không |

Kết quả quality gate **không ghi vào file output**.
