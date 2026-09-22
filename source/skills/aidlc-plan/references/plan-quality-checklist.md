# Plan Quality Checklist

Dùng để self-review trước khi trình file plan cho người dùng. Áp dụng cho
cả 3 loại: fixbug, cr, quick-spec.

---

## Cấu trúc

- [ ] Frontmatter đầy đủ: `type`, `spec`, `created`, `status`
- [ ] Không còn placeholder chưa điền: `{...}`
- [ ] Không có comment template còn sót trong output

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

### quick-spec
- [ ] Out of scope được ghi rõ — tránh scope creep
- [ ] Thiết kế ghi rõ các quyết định quan trọng

---

## Chung (áp dụng cho cả 3 loại)

- [ ] Danh sách file thay đổi đầy đủ — không bỏ sót file nào
- [ ] Mỗi bước có `Làm gì` cụ thể và `Verify` có thể kiểm tra được
- [ ] Thứ tự bước đúng dependency
- [ ] Kiểm tra kết quả dựa trên hành vi quan sát được, không phải "đã code xong"
- [ ] Không mở rộng scope ngoài yêu cầu

---

Nếu có mục không pass: sửa file plan trước khi thông báo cho người dùng.
