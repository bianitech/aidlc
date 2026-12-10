# Plan Quality Checklist

Dùng để self-review trước khi trình file plan cho người dùng. Áp dụng cho
cả 3 loại: fixbug, cr, plan.

---

## Cấu trúc

- [ ] Frontmatter đầy đủ: `type`, `spec`, `created`, `status`
- [ ] Không còn placeholder chưa điền: `{...}`
- [ ] Không có comment template còn sót trong output
- [ ] Tất cả section bắt buộc đã có nội dung (không để trống)

---

## Nội dung theo loại

### fixbug
- [ ] Triệu chứng mô tả đủ để tái hiện bug (hoặc ghi rõ bug liên tục)
- [ ] Root cause chỉ đến file và dòng cụ thể — không chung chung
- [ ] Giải pháp rõ ràng, không mơ hồ

### cr
- [ ] Behavior hiện tại vs behavior sau CR được phân biệt rõ
- [ ] Breaking change đã được xác định (Có/Không)
- [ ] Thiết kế thay đổi đủ chi tiết để implement

### plan
- [ ] Out of scope được ghi rõ — tránh scope creep
- [ ] Thiết kế ghi rõ các quyết định quan trọng

---

## Danh sách file thay đổi

- [ ] Liệt kê đủ tất cả file sẽ bị tác động — không bỏ sót
- [ ] Mô tả thay đổi đủ cụ thể để developer hiểu scope (không ghi chung chung)
- [ ] Đã xét downstream dependency — không chỉ liệt kê file trực tiếp
- [ ] Plan đụng nhiều project: mỗi bước có nhãn `[{project}]`; `pointers` khớp các project khác bị đụng, file trỏ đã tạo/sửa/xoá tương ứng (`shared/conventions.md` § Tài liệu xuyên project)

---

## Các bước triển khai

- [ ] Mỗi bước có `Làm gì` cụ thể và `Verify` có thể quan sát được
- [ ] Thứ tự bước đúng dependency
- [ ] Checkpoint cuối có điều kiện cụ thể để xác nhận "DONE" — không phải "implement xong"
- [ ] Không có bước nào vượt scope đã nêu trong plan

---

## Kiểm tra kết quả

- [ ] Dựa trên hành vi quan sát được — không phải "đã code xong"
- [ ] Bao phủ happy path
- [ ] Bao phủ error/edge case chính (nếu applicable)

---

## Open Questions

- [ ] Nếu có câu hỏi: mô tả đủ rõ để người dùng trả lời ngay, không hỏi chung chung
- [ ] Nếu không có câu hỏi: ghi `Không có.` — không để trống section

---

## Scope và rủi ro

- [ ] Không có bước nào phá steering (naming, stack, folder, security) — nếu có, ghi rõ thành câu hỏi cần xác nhận
- [ ] Rollback plan có nếu CR thay đổi API hoặc DB _(chỉ check khi applicable)_

---

Nếu có mục không pass: sửa file plan trước khi thông báo cho người dùng.
