# Review workflow các skill AIDLC

- **Phạm vi:** `source/plugins/aidlc/skills/` — `review`, `spec`, `testcase`, `workflow`
- **Ngày:** 2026-11-05
- **Phương pháp:** Đọc `SKILL.md`, các flow file, template và reference. **Chưa chạy eval** — mọi đánh giá tác động là suy luận từ cách viết skill, chưa quan sát trên lần chạy thật.

## Nguyên tắc refactor

Áp dụng cho toàn bộ đợt refactor các skill trong báo cáo này. Đây là nguyên tắc cho người sửa skill, không phải nội dung để chép vào skill. Chỉ đưa vào skill khi agent thực sự cần nó để làm đúng.

1. **Mỗi step trong workflow thực hiện công việc cụ thể, không overlap chức năng nhau.**
   - Mỗi step có một mục đích riêng, đầu ra rõ ràng, ví dụ: thu thập context, phân tích, sinh nội dung, kiểm tra, trình duyệt.
   - Một loại việc chỉ nằm ở một step. Ví dụ: kiểm tra chất lượng chỉ chạy ở một step, không rải ở GATE của step sinh nội dung rồi chạy lại ở step sau.
   - Gate cuối mỗi step chỉ ghi điều kiện để sang step tiếp theo, không chứa checklist riêng.
2. **Hạn chế trùng lặp.** Mỗi quy tắc hoặc checklist chỉ có một nơi định nghĩa; nơi khác tham chiếu tới, không chép lại. Trước khi thêm nội dung, kiểm tra xem nó đã có ở file khác chưa. Nếu một file reference đã được phản ánh hết vào file khác thì gộp phần còn thiếu rồi xoá file đó.

## Kết luận chung

Cả 4 skill đều có workflow, không skill nào thiếu hẳn. Mức độ rõ ràng khác nhau nhiều.

| Skill | Mức rõ ràng | Vấn đề chính |
|---|---|---|
| **review** | 🔴 Kém nhất | Thứ tự bước rải ở 8 section, 3 cách đánh số khác nhau, một số nhánh không dẫn tới đâu — ✅ đã sửa (`4.0.0`: điều tra, diễn đạt, workflow) |
| **workflow** | 🟡 Trung bình | Bước bên trong từng flow rõ; phần chọn flow có 3 chỗ cùng ghi "làm trước tiên" — ✅ đã sửa |
| **spec** | 🟡 Trung bình | Tạo mới chặt chẽ (STEP + GATE); Mode Edit sơ sài — ✅ đã sửa |
| **testcase** | 🟢 Tốt nhất | Chạy tuần tự Chuẩn bị → Phase 1–4 → Output; chỉ thiếu luồng cập nhật file đã có — ✅ đã sửa |

Thứ tự ưu tiên điều chỉnh: **review → workflow → spec (Mode Edit) → testcase (luồng cập nhật)**. Không cần viết lại skill nào — chỉ cần thêm khung quy trình rõ ràng và vá các nhánh đứt.

---

## 1. review

> Thảo luận về cách điều tra, diễn đạt và trình bày report: [aidlc-review-skill-discussion.md](aidlc-review-skill-discussion.md).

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

### Trạng thái: ✅ Đã sửa (2026-11-05, workflow `4.1.0`, review `2.1.0`) — chưa commit, chưa sync `dict/`, chưa chạy eval

Sửa theo § Nguyên tắc refactor.

- **Trình tự chọn flow:** thêm `### Trình tự chọn flow` (5 bước) ở đầu `## Điều hướng flow`, đúng theo đề xuất. Bỏ các blockquote ghi thời điểm chạy ở Cây quyết định, Scale và Các bước tiền đề. Bỏ nhánh "là steering?" trong Cây quyết định, vì bước 1 của trình tự đã tách steering ra. Bỏ blockquote về chốt sub-flow, vì trùng với trình tự và `quick-flow.md`.
- **Vibe code:** thêm `## Vibe code` gồm sửa code → chạy lint/test → báo user 2–3 dòng. Nếu đang sửa mà thấy không còn là light change thì dừng và chốt lại flow.
- **Tiêu chí Light change:** tạo `shared/light-change.md`. Workflow và review đều tham chiếu bằng dòng `Đọc ../../shared/light-change.md`, đúng quy ước để `content-sync` chèn nội dung khi sync. Nguyên tắc phán đoán của review được gộp vào file này.
- **Gỡ trùng lặp khác trong skill workflow** (theo nguyên tắc 2):
  - Gating: § Nguyên tắc gating trong SKILL.md là nơi định nghĩa duy nhất (thêm "Draft chưa xác nhận → dừng hỏi" và "user muốn bỏ gate → cảnh báo"). `spec-flow.md` và `steering-flow.md` chỉ còn tham chiếu.
  - Làm rõ yêu cầu: bỏ đoạn "Context tối thiểu" trong `spec-flow.md`, vì trùng § Các bước tiền đề.
  - Perspective: bỏ chỉ dẫn chung ở Setup; mỗi flow file đã ghi bước đọc.
  - `quick-flow.md`: rút gọn "Điều kiện vào". Phần làm rõ và khám phá của từng luồng đổi tên thành "(bước tiền đề)" để thấy rõ chúng chạy trước khi chốt flow. Bỏ các bullet tự quyết escalate trong phần khám phá của `cr`/`plan`, vì việc chốt flow thuộc Cây quyết định.
  - Sửa tham chiếu "Bước 0" không tồn tại trong Các bước tiền đề.
- **File đã sửa:** workflow `SKILL.md`, `spec-flow.md`, `steering-flow.md`, `quick-flow.md`, `README.md`, `CHANGELOG.md`; review `SKILL.md`, `CHANGELOG.md`; thêm `shared/light-change.md`.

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

### Trạng thái: ✅ Đã sửa (2026-11-05, spec `5.2.0`) — chưa commit, chưa sync `dict/`, chưa chạy eval

Sửa theo § Nguyên tắc refactor.

- **Mode Edit (SRS và BD):** viết lại thành 7 bước theo cùng một khuôn: đọc context → xác định thay đổi → phân tích impact → sửa → kiểm tra → tăng version → trình user + GATE duyệt.
  - Bước kiểm tra dùng lại checklist có sẵn (SRS: § Checklist chất lượng; BD: checklist STEP 3), không viết thêm danh sách mới.
  - SRS: khi có requirement mới thì chạy STEP 1B + STEP 2 cho riêng phần thêm.
  - "Quy tắc Edit" được gộp vào các bước tương ứng.
- **Chỉ còn một lượt kiểm tra:**
  - SRS: GATE 3 chỉ còn là điều kiện "đã sinh đủ 8 mục"; STEP 4 là lượt kiểm tra duy nhất. Xoá Nhóm 1/Nhóm 2 (trùng GATE 0–2 và phần kiểm tra outline ở STEP 2), bỏ 4 mục trùng trong Nhóm 4, bỏ danh sách 11 mục lặp lại ở STEP 4.
  - BD: "3 bước" → "4 bước". GATE 2 chỉ còn là điều kiện "đã sinh đủ section". Checklist STEP 3 là nguồn duy nhất, bổ sung 3 mục chỉ có ở bảng chi tiết (#31–#33). Xoá "BD Quality Gates — Chi tiết".
- **`srs-perspectives.md`: đã xoá.** Đối chiếu 27 mục thì gần như toàn bộ đã có trong `srs-flow.md` và `br-fr-guidelines.md`; riêng §25 (đánh số lại ID) mâu thuẫn với Mode Edit. Vài ý chưa có ở nơi khác được chuyển vào bảng chuyển đổi và STEP 0 của `srs-flow.md`.
- **Tóm tắt quy trình ở đầu srs-flow: không thêm**, vì sẽ lặp lại sơ đồ "Workflow — 5 bước". Thay vào đó, đưa phần "Tự động xác định mode" lên đầu file làm điều hướng (tạo mới → STEP 0–4, đã có file → Mode Edit).
- **Phần còn trùng chưa xử lý:** Red Flags B, bảng chuyển đổi và Anti-rationalization trong `srs-flow.md` vẫn nói lại cùng một số quy tắc (user-facing cleanliness, enum, tên field…). Chưa gộp vì nằm ngoài phạm vi đề xuất.
- **File đã sửa:** `srs-flow.md`, `bd-flow.md`, `SKILL.md`, `references/br-fr-guidelines.md`, `CHANGELOG.md`; xoá `references/srs-perspectives.md`.

---

## 4. testcase

### Vấn đề

Cập nhật file đã có ([SKILL.md:39](../source/plugins/aidlc/skills/testcase/SKILL.md#L39)) chỉ ghi "tạo version mới". Không nói sinh lại toàn bộ hay chỉ phần thay đổi, không nói giữ TC ID.

### Tác động

**Thấp đến trung bình**, chỉ khi cập nhật. Nếu ID bị đánh lại, kết quả tester đã ghi (Status, Actual Result) ở bản cũ không còn khớp bản mới.

### Đề xuất

Thêm mục "Cập nhật test case đã có": đọc bản cũ → so sánh requirement mới với cũ → chỉ sinh / sửa / đánh dấu bỏ TC bị ảnh hưởng → giữ TC ID cũ, đánh số tiếp cho TC mới → tăng version theo `output-conventions.md`.

### Trạng thái: ✅ Đã sửa (2026-11-05, testcase `5.0.0`) — chưa commit, chưa sync `dict/`, chưa chạy eval

- **Luồng cập nhật:** thêm `### Cập nhật test case đã có` (6 bước: đọc → so sánh requirement → sửa TC bị ảnh hưởng → cập nhật phần chung → kiểm tra → báo cáo; ban đầu viết 10 bước, sau gộp các quy tắc ID / execution fields / đánh dấu bỏ / Phase 2–3 vào bước "sửa TC" theo § Nguyên tắc refactor) vào Workflow trong [SKILL.md](../source/plugins/aidlc/skills/testcase/SKILL.md), làm đúng theo đề xuất. Thêm các chi tiết:
  - Kết quả tester được giữ lại cho TC không đổi. TC bị sửa thì Status quay về `Not Run`.
  - TC bị bỏ không xoá: thêm `[REMOVED]` vào đầu title, đặt `Status: Skipped`. Script xuất Excel không cần sửa.
  - Notes của từng TC ghi `Added` / `Updated` / `Removed in v{version}`.
  - Phase 2–3 chỉ chạy cho TC mới hoặc đã sửa.
- **Mở rộng ngoài đề xuất ban đầu:** khi bàn tiếp, phát hiện cơ chế "mỗi lần cập nhật sinh một file `{name}-{version}.md`" làm AI và người đọc dễ mở nhầm bản lạc hậu. Ví dụ: so tên file như chuỗi thì `1.10.0` bị xếp trước `1.9.0`. Đã đổi như sau:
  - File markdown chỉ còn `{spec_dir}/testcases/{name}.md`, sửa trực tiếp khi cập nhật. Version chỉ ghi trong frontmatter, lịch sử xem qua git.
  - File Excel vẫn là `{name}-{version}.xlsx` (phương án A), vì đây là bản chụp gửi tester.
  - File kiểu cũ: chọn bản mới nhất bằng cách so semver theo từng phần số, rồi đổi tên thành `{name}.md`. Bản cũ còn lại chỉ xoá khi user xác nhận.
  - File chưa có trong git: hỏi user trước khi ghi đè. Không tạo file `.bak` trong `testcases/`, vì nó lại thành một bản cũ dễ đọc nhầm.
- **File liên quan đã sửa theo:** testcase `README.md`, `CHANGELOG.md`, `docs/excel-template-guide.md`, docstring của 2 script export, plugin `README.md`, rule `source/rules/aidlc-testcase-trigger.md` (`1.3.1`).

---

## Bước tiếp theo đề xuất

Làm `review` trước: sửa trong `source/`, chạy 3 test case cho các nhánh "không lỗi", "AI fix", "dev tự fix rồi review lại", so với bản hiện tại để kiểm chứng.
