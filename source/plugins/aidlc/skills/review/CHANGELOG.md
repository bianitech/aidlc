# Changelog

Ghi lại các thay đổi đáng chú ý của skill `aidlc-review`. Định dạng dựa trên [Keep a Changelog](https://keepachangelog.com/), version theo [Semantic Versioning](https://semver.org/).

## [8.0.0]

### Changed

- **BREAKING — Tên report theo plan Quick Flow có tên plan** (`SKILL.md` § Xác định `{task}`): file plan đổi `plan.md` → `plan_{plan}.md` (skill `develop` 9.0.0) nên `{task}` đổi `plan` → `plan-{plan}` (vd. `plan-export-csv-260920-1435.md`). Report `plan-YYMMDD-HHmm.md` cũ không còn được tìm thấy khi re-review.

### Added

- **Tài liệu xuyên project** (`shared/conventions.md` § Xác định `{detail}`, § Tài liệu xuyên project): code thuộc tài liệu mà một file trỏ `ref_*.md` trỏ tới → report đặt ở `reviews/` của detail chứa tài liệu chính (theo field `ref`; nhiều tài liệu → chọn tài liệu khớp việc đang review, không rõ → hỏi user), tài liệu spec cũng đọc từ detail đó. Thư mục chỉ chứa file trỏ không được chọn làm detail.

## [7.0.0]

### Changed

- **BREAKING — Tên file report bỏ prefix `report-`:** `{detail_dir}/reviews/report-{task}-YYMMDD-HHmm.md` → `{detail_dir}/reviews/{task}-YYMMDD-HHmm.md`. Report cũ có prefix không còn được tìm thấy khi re-review.

## [6.0.0]

### Changed

- **BREAKING — Đổi tên 3 phần report theo nội dung review, không theo người làm** (dự án không có MR thì dev làm cả phần 2 và 3): AI Review → **Code Review**, Dev Self-Review → **Domain Review**, Tech Review → **Architecture Review**. Đổi tên file: `references/ai-review-criteria.md` → `code-review-criteria.md`, `dev-review-guide.md` → `domain-review-guide.md`, `tech-review-guide.md` → `architecture-review-guide.md`. Re-review report cũ: đổi heading sang tên mới.
- **Architecture Review dùng checkbox** giống Code Review và Domain Review: `- [ ] #{n}: {câu hỏi}` + **Action**, số thứ tự tiếp nối. Người review (tech lead hoặc dev) tick `[x]` thay vì chỉ comment trên MR.
- **Architecture Review không gắn với tech lead / MR:** mô tả, bảng người đọc, guide và dòng Gate viết cho "người review" — tech lead trên MR, hoặc dev khi dự án không dùng MR.
- **Domain Review không gắn với MR:** điều kiện hoàn thành là "trước khi tạo MR hoặc merge" thay cho "để tạo MR".

## [5.4.0]

### Changed

- **Bước 3.4 — Kiểm chứng và hiệu chỉnh:** mỗi finding phải đạt 3 câu hỏi (Evidence, Rủi ro thật, Đáng thời gian người đọc); không đạt → bỏ, hạ mức hoặc chuyển sang Dev Self-Review / Tech Review. Giảm finding không quan trọng hoặc bị đánh giá sai mức.
- **Bước 3.5:** mức độ gán theo hậu quả thật; tối đa 5 finding ⚠️ (Consider + Nit + FYI).

### Fixed

- **Re-review nâng mức finding:** finding cũ giữ nguyên mức, chỉ đổi khi có evidence mới và ghi lý do vào History; finding ⚠️ dev đã từ chối kèm lý do hợp lý → coi là đạt, không nêu lại; finding mới phải đạt 3 câu hỏi ở bước 3.4.

## [5.3.0]

### Changed

- **Light review theo yêu cầu user:** user chỉ định Light review → chạy Light review, không xét tiêu chí light change. Trước đây skill chỉ dựa vào tiêu chí nên có thể tự chuyển sang Full review và vẫn sinh Dev Self-Review / Tech Review.

### Fixed

- **Re-review report Light:** bước 0 không coi placeholder Light review là "còn placeholder"; bước R.5 giữ luồng theo dòng **Luồng** trong report, không sinh Dev Self-Review / Tech Review cho report Light.

## [5.2.1]

### Changed

- **Không đếm file/code test** khi chọn Light review (`shared/light-change.md`) và ở ngưỡng diff > ~1000 dòng đề xuất tách thay đổi.

## [5.2.0]

### Added

- **`references/writing-principles.md` § 2:** bảng người đọc của từng phần report (AI Review, Dev Self-Review, Tech Review): viết ở góc nhìn của ai, ai đọc, dùng để làm gì, đã biết gì.

## [5.1.0]

### Changed

- **Đọc steering theo project:** `overview.md` + steering của `{project}` (`shared/conventions.md` § Đọc steering) thay cho đọc toàn bộ `{steering_dir}/`. Tên detail đổi `{platform}[_{subspec}]` → `{project}[_{subspec}]`.

## [5.0.0]

### Changed

- **BREAKING — Vị trí report:** `{detail_dir}/review/` → `{detail_dir}/reviews/` (mặc định `docs/specs/{spec}/details/{detail}/reviews/`). Report cũ trong `review/` cần chuyển sang `reviews/` để re-review tìm thấy.

## [4.1.0]

### Added

- **Bước 1.7 — Tải dự kiến:** xác định mức tải (một người chạy script hay nhiều user/process) từ steering/README/deploy config, ghi vào dòng **Tải giả định** trong header report. Finding performance/concurrency đánh giá theo mức tải này.
- **Bước 3.3 — Grep caller:** thay đổi đổi signature, giá trị trả về hoặc hành vi của hàm → grep mọi caller, kể cả ngoài scope; fix ở một caller mà hàm dùng chung vẫn sai → finding.
- **Dòng `Chưa kiểm`** trong report: điều quan trọng nhưng không kiểm được (code ngoài workspace, thiếu môi trường…). Cập nhật khi re-review, nêu trong thông báo kết quả.
- **`ai-review-criteria.md`:** §3 thêm câu hỏi về thư viện chuẩn/nền tảng và hàm làm nhiều việc; §6 thêm check-then-write race, việc lặp ở mọi process, state riêng từng process / bộ nhớ chỉ tăng, và quy tắc mức độ theo tải giả định.

### Changed

- **Bước 3.4 — Finding ❌ phải có tình huống cụ thể** (input/trạng thái nào → kết quả sai nào). Câu hỏi chưa đủ evidence không ghi thành finding mà chuyển sang mục động Dev Self-Review hoặc Tech Review. Cập nhật tương ứng `writing-principles.md` §5.

## [4.0.2]

### Changed

- **Đổi tên file dùng chung `shared/config.md` → `shared/conventions.md`** (file chứa cả config, cấu trúc thư mục spec và quy tắc perspective, không chỉ config). Nội dung không đổi.

## [4.0.1]

### Fixed

- **Bước 0 — Xác định mode:** xác định `{spec}`, `{detail}`, `{task}` (bước 1.2–1.3) trước khi tìm report. Trước đây bước 0 tìm `{detail_dir}/review/report-{task}-*.md` khi chưa có hai biến này → có thể không thấy report cũ, tạo report mới thay vì re-review. Bước 1 dùng lại giá trị đã xác định.

## [4.0.0]

Sửa workflow theo `audits/aidlc-review-skill-discussion.md` mục 9.

### Added

- **§ Quy trình:** mục điều hướng duy nhất (bước 0–7 + R); các section chi tiết đánh số theo bước.
- **Bước 0 — Xác định mode:** tìm report mới nhất cùng `{task}`; còn ❌ chưa resolve hoặc phần Dev/Tech còn placeholder, và user yêu cầu review lại → Re-review.
- **Config `review_impact_analysis`** (mặc định `false`): bật/tắt phân tích phạm vi ảnh hưởng, bảng "Phạm vi ảnh hưởng" và mục dev xác nhận.
- **Dòng `Commit`** trong header report — re-review đọc diff từ commit này tới HEAD.
- **Kiểm kích thước thay đổi:** diff > ~1000 dòng → finding ⚠️ Consider đề xuất tách.
- **Chuyển report format cũ** (< 3.0) sang format mới khi re-review, giữ Action/History/trạng thái/số thứ tự.

### Changed

- **BREAKING — Đổi tên Peer Review → Tech Review:** phần report, section SKILL.md, `references/peer-review-guide.md` → `references/tech-review-guide.md`. Bỏ cách gọi "Step 1/2/3"; dùng tên phần AI Review / Dev Self-Review / Tech Review.
- **Nhánh AI fix:** sửa → hỏi trước khi xoá code không còn dùng → chạy lại test/lint → cập nhật từng finding (Action, History `AI fix`, resolve) → còn ❌ thì hỏi lại.
- **Nhánh dev tự fix:** re-review hết ❌ thì sinh phần Dev Self-Review / Tech Review còn placeholder.
- **Light review:** vẫn qua bước xử lý finding ❌, chỉ bỏ sinh hai phần sau.
- **Re-review:** kiểm finding ❌ chưa resolve, finding ⚠️ đã có Action và phần code mới trong diff; cập nhật Commit/Kiểm chứng/tóm tắt.
- **Design drift:** chuyển từ mục riêng trong re-review sang câu hỏi soi code §1 (`ai-review-criteria.md`) — kiểm cả lần review đầu; lệch → ❌ Required.
- **Thông báo kết quả:** một lần cuối lượt chạy; khuyến nghị re-review ở phiên mới khi AI đã fix finding ❌ Critical.
- **Gộp "Trước khi bắt đầu" và bước "Hiểu ý định"** thành bước 1. Placeholder chỉ định nghĩa ở § Tạo file report; template trỏ về.

## [3.0.0]

Điều chỉnh cách điều tra và diễn đạt, tham khảo `agent-skills:code-review-and-quality`. Workflow (các nhánh fix, re-review) chưa đổi — xem `audits/aidlc-review-skill-discussion.md`.

### Changed

- **BREAKING — Format report:**
  - Mức độ ❌ Fail / ⚠️ Warning / N/A → ❌ **Critical**, ❌ **Required** (sửa trước merge); ⚠️ **Consider**, ⚠️ **Nit**, ⚠️ **FYI** (không bắt buộc).
  - Finding 5 field (Hiện trạng / Vấn đề–Rủi ro / Vị trí / Đề xuất / Action) → title nói vấn đề + một link + 1–3 câu giải thích + **Sửa** + **Action**.
  - Bỏ bảng đếm theo tiêu chí; dòng tóm tắt đếm finding theo mức độ.
  - Thêm dòng **Kiểm chứng** (kết quả test/lint).
  - Header bỏ danh sách file, thay bằng một dòng Scope; thêm dòng **Luồng**.
- **AI Review — trình tự điều tra:** hiểu ý định → đọc test và chạy test/lint → phân tích phạm vi ảnh hưởng → soi code theo góc nhìn → kiểm chứng từng finding với caller/guard/test → phân loại và sắp xếp (quan trọng lên trước) → ghi report. Lỗi có sẵn gắn `[có sẵn]`. Không có finding là kết quả hợp lệ.
- **Link đến code:** text hiển thị ngắn (`file.ext:line`, `Class.method`), URL tương đối từ report; mỗi finding chỉ link nơi vấn đề bắt nguồn. Bỏ quy tắc bắt buộc đường dẫn đầy đủ trong text.
- **`references/ai-review-criteria.md`:** checklist ~30 tiêu chí có mã (`CONV-01`…) → câu hỏi gợi ý theo 8 góc nhìn, mỗi góc có "AI hay sai ở đâu". Thêm góc Performance. Format/style chỉ ghi ⚠️ Nit khi repo không có linter.
- **`references/writing-principles.md`:** 533 → ~80 dòng. Bỏ phần trùng nhau (cấu trúc finding, title/summary, self-check) và phần format đã nằm ở `SKILL.md`; thêm danh sách cách tái cấu trúc cụ thể cho đề xuất sửa; ví dụ viết lại theo format mới.
- **`references/impact-analysis-strategy.md`:** cột `Refer` dùng link text ngắn theo quy tắc link chung.
- **Dev Self-Review:** format gọn — mục cần xác nhận + một đoạn quan sát/rủi ro/cách verify + Action.
- **Re-review:** cập nhật theo format finding mới (resolve → `[x]` và icon ✅).

## [2.1.0]

### Changed

- **Tiêu chí Light review:** thay danh sách tiêu chí và nguyên tắc phán đoán bằng tham chiếu `shared/light-change.md` (dùng chung với skill `workflow`). Nội dung tiêu chí không đổi.

## [2.0.0]

### Changed

- **BREAKING — Chuyển vào plugin `aidlc`:** skill đổi tên `aidlc-review` → `review`, nằm tại `source/plugins/aidlc/skills/review/`, gọi bằng `/aidlc:review`.
- **BREAKING — Vị trí report:** `{reviews_dir}/{scope-name}/review-report-YYMMDD-HHmm.md` → `{detail_dir}/review/report-{task}-YYMMDD-HHmm.md` (mặc định `docs/specs/{spec}/details/{detail}/review/`). Report luôn gắn với một spec và một detail; không có spec phù hợp thì tạo mới.
- **BREAKING — Đặt tên report:** bỏ `scope-name` (lấy từ tên spec / PR / branch), thay bằng `{task}`: tên chức năng, `full`, `plan`, `cr-{cr}` hoặc `fixbug-{bug}`.
- **Đọc config:** dùng file chung `../../shared/config.md` thay cho phần đọc `aidlc.config.yml` viết riêng trong skill. Key config phẳng: `specs_dir`, `steering_dir`, `perspective_dir` (bỏ prefix `aidlc-` và section theo skill).
- **Giá trị mặc định:** `steering_dir` đổi từ `context/steering` → `docs/steering`.
- **Markdown link trong report:** prefix ra project root tính theo `{specs_dir}/{spec}/details/{detail}/review` (6 cấp với mặc định); link ID trỏ tương đối tới `../requirements.md` hoặc `../../../SRS.md`.
- **Đầu vào review:** đọc thêm `{spec_dir}/SRS.md`, `{spec_dir}/BD.md` ngoài `requirements.md`, `design.md` của detail; lấy danh sách file từ `tasks.md` / `plan.md` / `cr_*.md` / `fixbug_*.md`.
- **`templates/review-report.md`:** tiêu đề đổi thành `Review Report — {spec} / {detail} — {task}`.

### Added

- **Perspective:** bước 6 trong "Trước khi bắt đầu" — đọc `{perspective_dir}/review.md` (nếu có) trước AI Review; checklist trong perspective bổ sung vào checklist AI Review.

### Removed

- **Key `reviews_dir`** — report luôn nằm trong thư mục detail của spec.

## [1.5.0]

### Changed

- **Format entry ❌/⚠️** — bỏ ID tiêu chí (`[CORR-03 (edge cases)]`) khỏi header, thay bằng số thứ tự `#{n}`. Entry giờ là danh sách checkbox `- [ ] #{n} {❌/⚠️}: {Tên tiêu chí}` thay vì heading `####`.
- **Trường entry** — đổi `Vấn đề` → `Hiện trạng` (chỉ fact), đổi `Hệ quả` → `Vấn đề / Rủi ro` (chỉ inference), đổi `Gợi ý fix` → `Đề xuất`; thêm hai trường mới `Feedback` và `Action` cho dev/agent điền khi fix.
- **Trường Vị trí** — bắt buộc dùng đường dẫn đầy đủ từ project root dạng markdown link có số dòng (ví dụ: `[src/file.go:42](src/file.go#L42)`).
- **Dev Self-Review format** — checklist item dùng `- [ ] #{n}: {tiêu chí}` thay cho `- [ ] [DEV-A01] ...`.
- **Re-review flow** — cập nhật entry bằng cách tick `[x]` và ghi kết quả vào Feedback/Action; bỏ trường `Lịch sử re-review`.
- **Quy tắc viết output** — cập nhật ví dụ trích dẫn ID (giữ lại BR-xxx, bỏ SCOPE-01/DEV-A03); cập nhật mô tả cấu trúc entry.

## [1.3.0]

### Added

- **Section "Quy tắc viết output"** — quy tắc giọng văn, cách trích dẫn ID kèm mô tả, cấu trúc entry 3 trường tách biệt (Vấn đề / Hệ quả / Gợi ý fix).

### Changed

- **Instruction ẩn pass groups** — đổi từ "không cần ghi" (mềm) sang "KHÔNG in ra bất kỳ nhóm hay tiêu chí nào có kết quả ✅ Pass" (cứng) để AI không output phần thừa.
- **Format entry ❌/⚠️** — tách `Chú thích` thành hai trường riêng: `Hệ quả` và `Gợi ý fix`, ngăn AI nhồi vấn đề + hệ quả + fix vào một câu duy nhất.
- **Template review-report.md** — cập nhật entry template phù hợp với format entry mới.

## [1.2.0]

### Changed

- **Light review — Step 2 & 3 trong report** — khi chạy Light review, mục Step 2 và Step 3 trong file report giờ được thay bằng note giải thích rõ lý do bỏ qua thay vì để trống, giúp member không nhầm AI quên điền.
- **Template review-report.md** — thêm placeholder instruction cho trường hợp Light review vào cả Step 2 và Step 3.

### Fixed

- **Section "Review flow classification" bị thiếu** trong tất cả dict platform (claude/cursor/codex/kiro) — đã bổ sung đầy đủ khi sync lần này.

## [1.1.0]

### Added

- **Light review flow** — bảng phân loại luồng review: Full review (Step 1 → 2 → 3) vs Light review (chỉ Step 1). Bao gồm tiêu chí bản chất thay đổi và phạm vi ảnh hưởng.
- **`aidlc-review-trigger.md` rule** — rule luôn bật, đề xuất dùng `aidlc-review` sau bất kỳ thay đổi code đáng kể nào, độc lập với mọi workflow.
- **Re-review flow** — hướng dẫn review lại sau khi fix: chỉ kiểm tra tiêu chí ❌ Fail, cập nhật file report gốc, phát hiện design drift.
- **Impact analysis strategy** — tách riêng ra `references/impact-analysis-strategy.md`, dùng `git diff` + `grep` để trace thay vì quét toàn bộ source.
