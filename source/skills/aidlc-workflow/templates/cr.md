---
name: cr-{cr-name, kebab-case}
version: 1.0.0
description: {Tóm tắt 1 câu thay đổi này là gì và tại sao}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# Change Request: {Tên CR}

## Yêu cầu thay đổi

{Mô tả thay đổi: cần làm gì, tại sao, ai yêu cầu. 2–4 câu là đủ.}

---

## Phân tích ảnh hưởng

**Chức năng bị ảnh hưởng:** {Tên chức năng / component / flow}

**Behavior hiện tại:** {Mô tả cách hoạt động hiện tại}

**Behavior sau CR:** {Mô tả cách hoạt động sau khi thay đổi}

**Breaking change:** ☐ Có / ☐ Không
_(Nếu Có: mô tả phần nào bị ảnh hưởng và cần handle như thế nào)_

---

## Thiết kế thay đổi

{Cách implement CR — đủ chi tiết để code mà không cần đoán thêm. Ghi rõ:
pattern dùng, data flow, interface thay đổi nếu có.}

---

## File thay đổi

| File | Thao tác | Mô tả |
| --- | --- | --- |
| `path/to/file.ts` | Sửa | {Thay đổi cụ thể} |
| `path/to/file.ts` | Tạo mới | {Nội dung / mục đích} |

---

## Các bước triển khai

- [ ] **1.** {Tên bước}
  - **File:** `path/to/file.ts`
  - **Làm gì:** {Mô tả cụ thể}
  - **Verify:** {Làm sao biết bước này đúng}

- [ ] **2.** {Tên bước}
  - **File:** `path/to/file.ts`
  - **Làm gì:** {Mô tả}
  - **Verify:** {Tiêu chí}

**✓ Checkpoint:** {Điều kiện xác nhận CR đã implement xong — e.g. "Build ok, chức năng chạy đúng behavior mới"}

---

## Kiểm tra kết quả

- [ ] {Behavior mới hoạt động đúng — mô tả action và kết quả quan sát được}
- [ ] {Behavior cũ không bị regression — phần không thay đổi vẫn hoạt động}
- [ ] {Breaking change (nếu có) đã được xử lý}

**Lệnh test (nếu có):**
```bash
{lệnh chạy test liên quan}
```

---

## Ghi chú

| Ngày | Bước | Loại | Mô tả |
| --- | --- | --- | --- |
| | | DEVIATION / ISSUE / QUESTION | |

---

## Open Questions

{Những điểm chưa rõ phát hiện trong quá trình khám phá code — AI cần người
dùng xác nhận trước khi triển khai. Ghi `Không có.` nếu không có câu hỏi.}

- {Q1: Mô tả điểm chưa rõ — e.g. "Rule mới áp dụng cho user cũ hay chỉ user mới?"}
- {Q2: ...}
