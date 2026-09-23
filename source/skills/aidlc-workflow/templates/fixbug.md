---
name: fixbug-{bug-name, kebab-case}
version: 1.0.0
description: {Tóm tắt 1 câu bug này là gì — triệu chứng chính}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# Fix Bug: {Mô tả bug ngắn gọn}

## Triệu chứng

**Hành vi hiện tại:** {Mô tả bug xảy ra như thế nào — input, action, output thực tế}

**Hành vi mong đợi:** {Đáng lẽ phải xảy ra điều gì}

**Cách tái hiện:**
1. {Bước 1}
2. {Bước 2}
3. → Bug xuất hiện

_(Bỏ nếu bug xảy ra liên tục không cần tái hiện.)_

---

## Root cause

{Nguyên nhân gốc rễ sau khi đọc code — cụ thể đến file và dòng code. Không
ghi chung chung "do logic sai".}

**File liên quan:** `{path/to/file.ts}:{line}`

---

## Giải pháp

{Cách fix — mô tả thay đổi sẽ làm. Nếu có nhiều cách, giải thích tại sao
chọn cách này.}

---

## File thay đổi

| File | Thao tác | Mô tả |
| --- | --- | --- |
| `path/to/file.ts` | Sửa | {Thay đổi cụ thể} |

---

## Các bước fix

- [ ] **1.** {Tên bước}
  - **File:** `path/to/file.ts`
  - **Làm gì:** {Mô tả cụ thể}
  - **Verify:** {Làm sao biết bước này đúng}

- [ ] **2.** {Tên bước tiếp theo nếu cần}
  - **File:** `path/to/file.ts`
  - **Làm gì:** {Mô tả}
  - **Verify:** {Tiêu chí}

---

## Kiểm tra sau fix

- [ ] {Tái hiện bug theo các bước trên — bug không còn xảy ra}
- [ ] {Hành vi mong đợi đã đúng}
- [ ] {Không có regression ở chức năng liên quan}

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

- {Q1: Mô tả điểm chưa rõ — e.g. "Behavior expected khi X là gì?"}
- {Q2: ...}
