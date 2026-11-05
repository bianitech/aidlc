# Review workflow các skill AIDLC

- **Phạm vi:** `source/plugins/aidlc/skills/` — `review`, `spec`, `testcase`, `workflow`
- **Ngày:** 2026-11-05
- **Phương pháp:** Đọc `SKILL.md`, các flow file, template và reference. **Chưa chạy eval** — mọi đánh giá tác động là suy luận từ cách viết skill, chưa quan sát trên lần chạy thật.

## Kết luận chung

Cả 4 skill đều có workflow, không skill nào thiếu hẳn. Mức độ rõ ràng khác nhau nhiều.

| Skill | Mức rõ ràng | Vấn đề chính |
|---|---|---|
| **review** | 🔴 Kém nhất | Thứ tự bước rải ở 8 section, 3 cách đánh số khác nhau, một số nhánh không dẫn tới đâu |
| **workflow** | 🟡 Trung bình | Bước bên trong từng flow rõ; phần chọn flow có 3 chỗ cùng ghi "làm trước tiên" |
| **spec** | 🟡 Trung bình | Tạo mới chặt chẽ (STEP + GATE); Mode Edit sơ sài |
| **testcase** | 🟢 Tốt nhất | Chạy tuần tự Chuẩn bị → Phase 1–4 → Output; chỉ thiếu luồng cập nhật file đã có |

Thứ tự ưu tiên điều chỉnh: **review → workflow → spec (Mode Edit) → testcase (luồng cập nhật)**. Không cần viết lại skill nào — chỉ cần thêm khung quy trình rõ ràng và vá các nhánh đứt.

---

## 1. review

### Vấn đề

- **Dev tự fix rồi review lại:** khi dev chọn tự fix, Step 2/3 được ghi "Chưa thực hiện" ([SKILL.md:165](../source/plugins/aidlc/skills/review/SKILL.md#L165)). Phần Re-review ([SKILL.md:170](../source/plugins/aidlc/skills/review/SKILL.md#L170)) chỉ kiểm tra lại tiêu chí ❌, không nói phải sinh Step 2/3 sau khi hết lỗi → report không bao giờ có checklist Dev Self-Review, trong khi checklist này là điều kiện tạo MR.
- **AI fix:** sau khi AI sửa, skill chỉ ghi "tiếp tục Step 2 và Step 3" ([SKILL.md:166](../source/plugins/aidlc/skills/review/SKILL.md#L166)). Không có bước kiểm tra lại, không đánh `[x]`, không ghi Action → report vẫn hiện ❌ dù code đã sửa.
- **Không xác định report cần cập nhật:** "Cập nhật file report hiện tại" ([SKILL.md:188](../source/plugins/aidlc/skills/review/SKILL.md#L188)) nhưng không nói cách tìm file → agent dễ tạo file mới, mất History.
- **Chỉ dẫn mâu thuẫn:** một chỗ bảo tạo report ngay sau Step 1, chỗ khác bảo "không để trống bất kỳ section nào" ([SKILL.md:322](../source/plugins/aidlc/skills/review/SKILL.md#L322)).

### Tác động

**Đáng kể.** Các nhánh đứt rơi vào đúng tình huống hay gặp (có lỗi → sửa → review lại). Hệ quả: report sai trạng thái hoặc thiếu checklist, trong khi report dùng để quyết định merge.

### Đề xuất

Thêm section `## Quy trình` ngay sau phần config, làm mục lục điều hướng duy nhất; các section hiện có giữ làm phần chi tiết:

```
0. Xác định mode: tìm {detail_dir}/review/report-{task}-*.md mới nhất
   - Có report còn mục ❌ chưa [x] và user báo "fix xong / review lại" → Re-review
   - Còn lại → Review mới
1. Thu thập context (scope, spec/detail, task, steering, spec docs, perspective)
2. Phân loại Full / Light
3. AI Review → tạo report (header + AI Review; các section sau để placeholder)
4. Rẽ nhánh:
   - Light → bước 7
   - Không có ❌ → bước 5
   - Có ❌ → hỏi dev:
     a. Dev tự fix → ghi placeholder "Chưa thực hiện" cho Step 2/3 → thông báo → DỪNG
     b. AI fix → sửa → kiểm tra lại từng entry ([x], Action, History "Lần 1 – AI fix") → bước 5
5. Dev Self-Review → ghi vào report
6. Peer Review → ghi vào report
7. Thông báo kết quả
Re-review: kiểm tra mục ❌ cũ + code mới → cập nhật entry
   → còn ❌ thì quay lại bước 4; hết ❌ mà Step 2/3 còn placeholder thì chạy bước 5, 6 → bước 7
```

Sửa câu "không để trống bất kỳ section nào" thành "điền đủ trước khi thông báo kết quả cuối".

---

## 2. workflow

### Vấn đề

- Cây quyết định ([SKILL.md:73](../source/plugins/aidlc/skills/workflow/SKILL.md#L73)), Scale ([SKILL.md:126](../source/plugins/aidlc/skills/workflow/SKILL.md#L126)) và Các bước tiền đề ([SKILL.md:140](../source/plugins/aidlc/skills/workflow/SKILL.md#L140)) đều ghi "áp dụng ngay khi nhận yêu cầu". Thứ tự đúng (chọn tạm → làm rõ + khám phá → chốt flow + scale) chỉ nằm trong các blockquote, agent phải tự ghép.
- Nhánh Vibe code không có bước kiểm tra cuối (lint/test, báo lại thay đổi).
- Tiêu chí Light change chép nguyên văn ở cả `review` và `workflow` → dễ lệch khi sửa một bên.

### Tác động

**Trung bình.** Agent có thể chốt flow chỉ dựa vào lời user trước khi xem code — đúng điều skill muốn tránh. Ví dụ: chọn Vibe code cho thay đổi thực ra chạm DB.

### Đề xuất

- Thêm danh sách đánh số ở đầu `## Điều hướng flow`: (1) chọn flow tạm theo lời user, (2) chạy Các bước tiền đề, (3) chốt flow theo cây quyết định, (4) xác định Scale, (5) vào flow file. Bỏ các câu "ngay khi nhận yêu cầu" trùng nhau.
- Vibe code: code → lint/test → báo thay đổi trong 2–3 dòng.
- Chuyển tiêu chí Light change ra `shared/light-change.md`, để `review` và `workflow` cùng tham chiếu.

---

## 3. spec

### Vấn đề

- Mode Edit của SRS ([srs-flow.md:643](../source/plugins/aidlc/skills/spec/srs-flow.md#L643)) và BD ([bd-flow.md:424](../source/plugins/aidlc/skills/spec/bd-flow.md#L424)) chỉ có 6 bước: không đọc perspective, không đọc `br-fr-guidelines.md`, không chạy quality gate, không chờ user duyệt. Đây có thể là luồng dùng nhiều nhất.
- [bd-flow.md:143](../source/plugins/aidlc/skills/spec/bd-flow.md#L143) ghi "3 bước" nhưng thực tế có STEP 0–3. Checklist 30 mục ở STEP 3 trùng phần lớn với bảng 24 mục ở [bd-flow.md:381](../source/plugins/aidlc/skills/spec/bd-flow.md#L381).
- `references/srs-perspectives.md` (699 dòng) không có trong bảng file hỗ trợ của srs-flow; chỉ một dòng trong `br-fr-guidelines.md` nhắc tới → gần như không được đọc.
- srs-flow có khoảng 200 dòng nguyên tắc trước phần Workflow → agent phải đọc hết mới thấy các bước.

### Tác động

**Trung bình với Mode Edit** — SRS/BD sau khi sửa không qua kiểm tra chất lượng như lúc tạo mới. Các điểm còn lại chủ yếu làm tốn token.

### Đề xuất

- Mode Edit: đọc perspective + `br-fr-guidelines.md` → sửa → chạy checklist STEP 4 (SRS) / STEP 3 (BD) cho phần bị ảnh hưởng → chờ user duyệt.
- Sửa "3 bước" thành "4 bước"; gộp hai checklist trùng trong bd-flow.
- `srs-perspectives.md`: thêm vào bảng file hỗ trợ kèm điều kiện đọc (VD: khi reverse-engineer từ code), hoặc gộp phần cần thiết vào srs-flow rồi xoá.
- Thêm bản tóm tắt quy trình khoảng 10 dòng ở đầu srs-flow.

---

## 4. testcase

### Vấn đề

Cập nhật file đã có ([SKILL.md:39](../source/plugins/aidlc/skills/testcase/SKILL.md#L39)) chỉ ghi "tạo version mới". Không nói sinh lại toàn bộ hay chỉ phần thay đổi, không nói giữ TC ID.

### Tác động

**Thấp đến trung bình**, chỉ khi cập nhật. Nếu ID bị đánh lại, kết quả tester đã ghi (Status, Actual Result) ở bản cũ không còn khớp bản mới.

### Đề xuất

Thêm mục "Cập nhật test case đã có": đọc bản cũ → so sánh requirement mới với cũ → chỉ sinh / sửa / đánh dấu bỏ TC bị ảnh hưởng → giữ TC ID cũ, đánh số tiếp cho TC mới → tăng version theo `output-conventions.md`.

---

## Bước tiếp theo đề xuất

Làm `review` trước: sửa trong `source/`, chạy 3 test case cho các nhánh "không lỗi", "AI fix", "dev tự fix rồi review lại", so với bản hiện tại để kiểm chứng.
