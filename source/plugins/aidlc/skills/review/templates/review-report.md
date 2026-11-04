# Review Report — {spec} / {detail} — {task}

**Scope:** {mô tả ngắn — tên feature, PR, ticket}
**Ngày review:** {YYYY-MM-DD HH:MM}
**AI Reviewer:** {model-name}
**File trong scope:**
- `{file-path-1}`
- `{file-path-2}`
- _(thêm dòng nếu cần)_

---

## AI Review

### Phạm vi ảnh hưởng

> AI phân tích dựa trên evidence từ codebase. Dev xác nhận ở Step 2.

| # | Chức năng bị ảnh hưởng | Refer |
|---|------------------------|-------|
| 1 | {`Tên màn hình (Url)` hoặc `Tên API (HTTP Method /endpoint)`} > {Tên logic bị ảnh hưởng} | `{file thay đổi}:{line}` → `{file evidence}:{line}` |

_{Nếu không tìm thấy impact: thay bảng bằng "Không xác định được dependency nào bị ảnh hưởng từ code change dựa trên evidence hiện có."}_

### Kết quả review

**Tóm tắt:** ✅ X &nbsp;|&nbsp; ❌ Y &nbsp;|&nbsp; ⚠️ Z &nbsp;|&nbsp; N/A W

_{Nếu tất cả pass: thay phần bên dưới bằng **"AI review pass — không có vấn đề cần xử lý."**}_

_{Chỉ liệt kê tiêu chí đã từng ❌ hoặc ⚠️. KHÔNG in ra tiêu chí ✅ Pass. Mỗi vấn đề = một entry độc lập, đánh số thứ tự #1, #2, … từ đầu report. Một tiêu chí nhiều vấn đề → nhiều entry, mỗi entry mang số riêng._

> Dev hoặc agent thực hiện fix phải ghi rõ **Action**; reviewer chỉ chuyển `[ ]` → `[x]` sau khi verify.

- [ ] #{n} {❌/⚠️}: {Tên tiêu chí}
  - **Hiện trạng:** {mô tả sự thật quan sát được — chỉ fact}
  - **Vấn đề / Rủi ro:** {hệ quả hoặc rủi ro — chỉ inference}
  - **Vị trí:** [`path/to/file.go:line`]({relative-prefix}/path/to/file.go#Lline), [`path/to/file.go:line`]({relative-prefix}/path/to/file.go#Lline)
  - **Đề xuất:** {đề xuất fix cụ thể | "Dev tự xác nhận" | để trống nếu không có}
  - **Action:** _(Ghi: **hành động** — **lý do**. Ví dụ: "Thêm null check ở line 42 — tránh panic khi value rỗng")_

---

## Dev Self-Review

> Tick **[x]** khi bạn đã verify từng mục. Đây là điều kiện để push MR.
>
> _{Nếu Light review: thay toàn bộ nội dung section này bằng `_(Bỏ qua — Light review: thay đổi nhỏ, rủi ro thấp. Chỉ cần AI Review là đủ để merge.)_`}_
>
> _{Nếu dev đang tự fix lỗi từ Step 1: thay toàn bộ nội dung section này bằng `_(Chưa thực hiện — dev đang tự fix. Chạy lại review sau khi fix xong.)_`}_

### Xác nhận phạm vi ảnh hưởng

- [ ] Phạm vi ảnh hưởng AI phân tích ở Step 1 là chính xác và đầy đủ
  - **Đính chính:** _{để trống nếu đồng ý}_

_{AI sinh checklist bên dưới dựa trên dev-review-guide.md, lọc theo scope thực tế. Mỗi mục dùng cùng format với entry AI Review — số thứ tự tiếp nối, AI điền sẵn Hiện trạng/Vị trí/Đề xuất, dev tự điền Action._

{checklist}

---

## Peer Review

> Gợi ý focus point cho tech lead khi review MR. Feedback comment trực tiếp trên MR — không cần tick vào file này.
>
> _{Nếu Light review: thay toàn bộ nội dung section này bằng `_(Bỏ qua — Light review: thay đổi nhỏ, rủi ro thấp. Chỉ cần AI Review là đủ để merge.)_`}_
>
> _{Nếu dev đang tự fix lỗi từ Step 1: thay toàn bộ nội dung section này bằng dòng `> _(Chưa thực hiện — chạy lại review sau khi fix xong.)_`}_

**Gate (kiểm trước):** MR đủ deliverable theo quy định team, workflow đúng (CI pass, self-review Step 2 xong, linked ticket…), các bên liên quan đã xác nhận. Nếu chưa đủ → trả lại dev, không review tiếp.

_{AI chọn 2–4 câu hỏi cụ thể dựa trên diff — xem peer-review-guide.md}_

- {Gợi ý 1}
- {Gợi ý 2}
- {Gợi ý 3}
