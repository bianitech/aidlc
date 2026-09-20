# Review Report — {scope-name}

**Scope:** {mô tả ngắn — tên feature, PR, ticket}
**Ngày review:** {YYYY-MM-DD HH:MM}
**AI Reviewer:** {model-name}
**File trong scope:**
- `{file-path-1}`
- `{file-path-2}`
- _(thêm dòng nếu cần)_

---

## Step 1 — AI Review

### Phạm vi ảnh hưởng

> AI phân tích dựa trên code. Dev xác nhận ở Step 2.

| Loại | Nội dung | Nguyên nhân | Ghi chú |
|------|----------|-------------|---------|
| App/Web — màn hình & chức năng | {Tên màn hình — tên chức năng bị ảnh hưởng} | {VD: "Do update hàm `validateProductId` đang được màn hình X, Y cùng sử dụng"} | N/A nếu không có |
| API — endpoint & logic | {`METHOD /path` — logic bị ảnh hưởng} | {VD: "Do thay đổi response shape của `ProductService.create`"} | breaking / non-breaking / N/A nếu không có |
| Thay đổi DB | {schema, migration, index, constraint} | {VD: "Migration thêm cột `sku` vào bảng `products`"} | N/A nếu không có |
| Cross-team / cross-service | {team hoặc service khác có thể bị ảnh hưởng} | {VD: "Service inventory đang subscribe event `product.created`"} | N/A nếu không có |

### Kết quả review

**Tóm tắt:** ✅ X &nbsp;|&nbsp; ❌ Y &nbsp;|&nbsp; ⚠️ Z &nbsp;|&nbsp; N/A W

_{Nếu tất cả pass: thay phần bên dưới bằng **"AI review pass — không có vấn đề cần xử lý."**}_

_{Chỉ liệt kê tiêu chí đã từng ❌ hoặc ⚠️. Mỗi vấn đề = một entry độc lập — cùng ID có thể xuất hiện nhiều entry nếu có nhiều vấn đề riêng biệt. Tiêu chí động dùng ID `DYN-01`, `DYN-02`…_

#### {❌/⚠️} [{ID}] {Tên tiêu chí}
- **Vấn đề:** {mô tả rõ tại sao sai và tác động}
- **Vị trí:** `{file:line}`, `{file:line}`
- **Chú thích:** {đề xuất fix | lý do N/A | design drift | để trống nếu không có}
- **Lịch sử re-review:** _(để trống ở lần review đầu)_
  - Lần 2 (YYYY-MM-DD HH:mm): {kết quả}
  - Lần 3 (YYYY-MM-DD HH:mm): {kết quả}

---

## Step 2 — Dev Self-Review

> Tick **[x]** khi bạn đã verify từng mục. Đây là điều kiện để push MR.
>
> _{Nếu Light review: thay toàn bộ nội dung section này bằng `_(Bỏ qua — Light review: thay đổi nhỏ, rủi ro thấp. Chỉ cần AI review (Step 1) là đủ để merge.)_`}_
>
> _{Nếu dev đang tự fix lỗi từ Step 1: thay toàn bộ nội dung section này bằng `_(Chưa thực hiện — dev đang tự fix. Chạy lại review sau khi fix xong.)_`}_

### Xác nhận phạm vi ảnh hưởng

- [ ] Phạm vi ảnh hưởng AI phân tích ở Step 1 là chính xác và đầy đủ
  - **Đính chính:** _{để trống nếu đồng ý}_

_{AI sinh checklist bên dưới dựa trên dev-review-guide.md, lọc theo scope thực tế}_

{checklist}

---

## Step 3 — Pair Review (Tech Lead trên MR)

> Gợi ý focus point cho tech lead khi review MR. Feedback comment trực tiếp trên MR — không cần tick vào file này.
>
> _{Nếu Light review: thay toàn bộ nội dung section này bằng `_(Bỏ qua — Light review: thay đổi nhỏ, rủi ro thấp. Chỉ cần AI review (Step 1) là đủ để merge.)_`}_
>
> _{Nếu dev đang tự fix lỗi từ Step 1: thay toàn bộ nội dung section này bằng dòng `> _(Chưa thực hiện — chạy lại review sau khi fix xong.)_`}_

**Gate (kiểm trước):** MR đủ deliverable theo quy định team, workflow đúng (CI pass, self-review Step 2 xong, linked ticket…), các bên liên quan đã xác nhận. Nếu chưa đủ → trả lại dev, không review tiếp.

_{AI chọn 2–4 câu hỏi cụ thể dựa trên diff — xem pair-review-guide.md}_

- {Gợi ý 1}
- {Gợi ý 2}
- {Gợi ý 3}
