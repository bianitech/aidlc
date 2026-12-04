# Review Report — {spec} / {detail} — {task}

**Scope:** {tên feature / PR / ticket} — {commit range hoặc branch}, {N} file
**Commit:** `{hash HEAD lúc review — cập nhật mỗi lần re-review}`
**Ngày review:** {YYYY-MM-DD HH:MM}
**AI Reviewer:** {model-name}
**Luồng:** {Full review | Light review — Domain Review và Architecture Review bỏ qua (thay đổi nhỏ, rủi ro thấp).}
**Tải giả định:** {VD: một người chạy script | API nhiều user, 3 replica — nguồn: `tech.md` / deploy config / AI tự giả định}

---

## Code Review

**Kiểm chứng:** {VD: `npm test` pass (124 test) · `npm run lint` pass | Không chạy: {lý do}}
**Chưa kiểm:** {điều quan trọng nhưng không kiểm được — VD: caller ở repo `billing-service` nằm ngoài workspace. Không có → xoá dòng này.}

### Phạm vi ảnh hưởng

_{Chỉ có khi `review_impact_analysis: true`; `false` → xoá cả mục này.}_

> AI phân tích dựa trên evidence từ codebase. Dev xác nhận ở phần Domain Review.

| # | Chức năng bị ảnh hưởng | Refer |
|---|------------------------|-------|
| 1 | {`Tên màn hình (Url)` hoặc `Tên API (HTTP Method /endpoint)`} > {Tên logic bị ảnh hưởng} | [{file}:{line}]({url}) → [{file evidence}:{line}]({url}) |

_{Không tìm thấy impact: thay bảng bằng "Không xác định được dependency nào bị ảnh hưởng từ code change dựa trên evidence hiện có."}_

### Kết quả review

**Tóm tắt:** {VD: ❌ 1 Critical · ❌ 2 Required · ⚠️ 3 Consider — chỉ đếm finding chưa resolve, bỏ mức bằng 0}

_{Không có finding: thay dòng tóm tắt và phần bên dưới bằng **"✅ Không phát hiện vấn đề."**}_

_{Finding theo SKILL.md § Format finding, sắp theo mức độ (❌ Critical → ❌ Required → ⚠️ Consider → ⚠️ Nit → ⚠️ FYI), đánh số #1, #2… Mỗi finding chỉ link nơi vấn đề bắt nguồn.}_

> Dev hoặc agent thực hiện fix phải ghi rõ **Action**; reviewer chỉ chuyển `[ ]` → `[x]` sau khi verify.

- [ ] #1 ❌ **Required** — {vấn đề / hậu quả} · [{file}:{line}]({url})
  {1–3 câu: code đang làm gì → vì sao là vấn đề, hậu quả gì.}
  **Sửa:** {cách sửa cụ thể}
  **Action:** _(dev/agent ghi: hành động — lý do)_

---

## Domain Review

_{Nội dung thật, hoặc một placeholder theo SKILL.md § Tạo file report.}_

> Tick **[x]** khi bạn đã verify từng mục. Đây là điều kiện trước khi tạo MR hoặc merge.

### Xác nhận phạm vi ảnh hưởng

_{Chỉ có khi `review_impact_analysis: true`; `false` → xoá cả mục này.}_

- [ ] Phạm vi ảnh hưởng AI phân tích ở phần Code Review là chính xác và đầy đủ
  - **Đính chính:** _{để trống nếu đồng ý}_

_{Checklist theo SKILL.md § 5. Domain Review — lọc theo scope, tối đa 10 mục, số thứ tự tiếp nối phần Code Review.}_

{checklist}

---

## Architecture Review

_{Nội dung thật, hoặc một placeholder theo SKILL.md § Tạo file report.}_

> Gợi ý focus point ở góc nhìn hệ thống cho người review. Tick **[x]** và ghi **Action** khi đã xem xét từng mục.

**Gate (kiểm trước):** thay đổi đủ deliverable theo quy định team, CI pass, Domain Review xong, các bên liên quan đã xác nhận (có MR → thêm workflow MR theo quy định team, VD linked ticket). Nếu chưa đủ → hoàn thiện trước, không review tiếp.

_{AI chọn 2–4 câu hỏi cụ thể dựa trên diff — xem `references/architecture-review-guide.md`. Format theo SKILL.md § 6. Architecture Review, số thứ tự tiếp nối phần Domain Review.}_

{checklist}
