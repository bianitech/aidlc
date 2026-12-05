---
name: plan-{tên tính năng, kebab-case}
version: 1.0.0
description: {Tóm tắt 1 câu tính năng này làm gì}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# Plan: {Tên tính năng}

## Mục đích

**Tính năng làm gì:** {Mô tả ngắn — đủ để hiểu WHY trước khi đọc phần còn lại}

**Người dùng / actor:** {Ai dùng tính năng này}

---

## Yêu cầu

{Danh sách yêu cầu ngắn gọn — những gì tính năng PHẢI làm. Không cần đầy đủ
như acceptance criteria của requirements.md, nhưng phải đủ để verify.}

- {Yêu cầu 1}
- {Yêu cầu 2}
- {Yêu cầu 3 — edge case chính nếu có}

**Out of scope:** {Những gì KHÔNG làm trong scope này — tránh scope creep}

---

## Thiết kế

{Cách implement — pattern, data flow, component chính. Đủ chi tiết để code
mà không cần đoán. Không cần viết dài như design.md — chỉ những quyết định
quan trọng.}

**Tích hợp với:** {Module / service hiện có sẽ kết nối}

---

## File thay đổi

| File | Thao tác | Mô tả |
| --- | --- | --- |
| `path/to/file.ts` | Tạo mới | {Nội dung / mục đích} |
| `path/to/file.ts` | Sửa | {Thay đổi cụ thể} |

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

**✓ Checkpoint:** {Điều kiện xác nhận tính năng đã implement xong}

---

## Kiểm tra kết quả

- [ ] {Yêu cầu 1 — mô tả cách verify bằng action thật}
- [ ] {Yêu cầu 2}
- [ ] {Edge case chính không bị lỗi}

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

- {Q1: Mô tả điểm chưa rõ — e.g. "Actor là user hay admin?"}
- {Q2: ...}
