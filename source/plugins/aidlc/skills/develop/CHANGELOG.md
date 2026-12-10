# Changelog

Ghi lại các thay đổi đáng chú ý của skill `aidlc-develop` (trước 5.0.0: `aidlc-workflow`), bắt đầu từ version hiện tại (`version` trong frontmatter `SKILL.md`). Định dạng dựa trên [Keep a Changelog](https://keepachangelog.com/), version theo [Semantic Versioning](https://semver.org/).

## [9.0.0]

### Changed

- **BREAKING — File plan Quick Flow có tên riêng** (`quick-flow.md`, `SKILL.md`, `README.md`, `shared/conventions.md`): `{detail_dir}/plan.md` → `{detail_dir}/plan_{plan}.md`. Tên `{plan}` / `{cr}` / `{bug}` duy nhất trong cả spec (kiểm tra `{spec_dir}/details/*/` trước khi tạo). File `plan.md` cũ: đổi tên thành `plan_{plan}.md` để Mode Cập nhật, `aidlc:review`, `aidlc:testcase` tìm thấy.

### Added

- **Tài liệu xuyên project** (`shared/conventions.md` § Tài liệu xuyên project, `templates/ref.md`): bộ spec, plan, CR, fixbug đụng nhiều project vẫn là một tài liệu, đặt ở detail của project chính. Mỗi bước/subtask gắn nhãn `[{project}]`. Mỗi project khác bị đụng có file trỏ cùng spec, cùng subspec, tên là `ref_` + tên file tài liệu chính (`pwa/plan_export-csv.md` → `desktop/ref_plan_export-csv.md`; bộ spec → `ref_spec.md`), chỉ gồm frontmatter `name`, `ref` và link; `ref` luôn là list để một file trỏ dùng chung cho mọi tài liệu chính cùng tên file (vd. `ref_spec.md` khi hai bộ spec ở hai detail cùng đụng một project). Tài liệu chính liệt kê file trỏ ở field `pointers` (bộ spec khai báo ở `design.md`); mỗi lần tạo/cập nhật thì đồng bộ file trỏ với các project bị đụng (tạo file trỏ / thêm vào `ref` / bỏ khỏi `ref`, `ref` rỗng thì xoá file); đọc steering của mọi project bị đụng (thêm vào `hooks/session-context.md`). § Xác định `{detail}`: việc thuộc tài liệu được trỏ → dùng detail của tài liệu chính, bỏ qua thư mục chỉ chứa file trỏ. Cập nhật `quick-flow.md` (Q1, Mode Cập nhật, Q5), `spec-flow.md` (Tên spec và detail, Mode Cập nhật, Thông báo kết quả), `references/output-conventions.md` (field `pointers`, ngoại lệ frontmatter file trỏ), `references/plan-quality-checklist.md`, `references/spec-quality-checklist.md`, `SKILL.md`, `README.md`.

## [8.0.1]

### Changed

- **Nhấn mạnh trong Acceptance Criteria chỉ in đậm, không viết hoa** (`references/requirements-criteria.md` C14): cập nhật ví dụ ở C17, § 2.7 và `templates/requirements.md`.

## [8.0.0]

### Changed

- **BREAKING — Bỏ EARS; tài liệu không phải tiếng Anh bỏ khuôn "As a / I want to / so that":** User Story và Acceptance Criteria viết câu tự nhiên của ngôn ngữ tài liệu, theo bộ tiêu chí nội dung mới `references/requirements-criteria.md` (thay `references/ears-patterns.md`): User Story U1–U5 (actor + muốn gì + để đạt được gì, WHY bắt buộc và tự kiểm được); Acceptance Criteria C1–C20 (điều kiện → chủ thể → kết quả; một điều kiện/chủ thể/kết quả; mỗi loại điều kiện một từ đánh dấu đặt theo ngữ pháp ngôn ngữ, viết thường; điều kiện là mệnh đề đầy đủ; kết quả quan sát được; bỏ "PHẢI/SHALL"; chỉ nhấn mạnh (VIẾT HOA in đậm) cụm mang một đơn vị nghĩa cần kiểm tra trong phần kết quả, mật độ thường 1–3 cụm kèm dấu hiệu nhận biết nhấn mạnh tràn lan). Gợi ý edge case giữ nguyên ở § 3. Cập nhật `templates/requirements.md`, `references/spec-quality-checklist.md`, `spec-flow.md`, `SKILL.md`.

### Removed

- **BREAKING — Bộ từ khóa EARS trong perspective:** không còn đọc/ghi mục `Từ khóa EARS` trong `{perspective_dir}/spec/requirements.md`; tính nhất quán lấy từ `requirements.md` đã có của dự án (tiêu chí C20). Bỏ mục "Perspective đã ghi" trong `spec-flow.md` § Thông báo kết quả, ngoại lệ dịch từ khóa trong `references/writing-principles.md`, ví dụ tương ứng trong `shared/conventions.md` và README mục 6.

## [7.1.0]

### Added

- **Từ khóa EARS theo ngôn ngữ tài liệu** (`references/ears-patterns.md` § 2): tài liệu không phải tiếng Anh dịch từ khóa EARS sang ngôn ngữ tài liệu, viết HOA (in đậm nếu ngôn ngữ không có chữ hoa), không trộn từ khóa tiếng Anh. Bộ từ khóa lưu ở mục `Từ khóa EARS` của `{perspective_dir}/spec/requirements.md`; chưa có thì lấy từ `requirements.md` đã có của dự án và điều chỉnh lại theo quy tắc chọn từ khóa, không có nữa thì AI tự chọn; user chỉ định từ khóa khác thì sửa theo user — sau đó ghi vào perspective và báo user trong § Thông báo kết quả. Cập nhật `templates/requirements.md`, `references/spec-quality-checklist.md`, `references/writing-principles.md` (ngoại lệ cho từ khóa EARS), `spec-flow.md` § Thông báo kết quả.

### Changed

- **`shared/conventions.md` § Perspective:** skill được tạo/sửa perspective khi cần (không chỉ `retro`); file mới dùng heading `# Perspective — {artifact}`; sau khi ghi phải báo user. README mục 6 cập nhật tương ứng.

## [7.0.0]

### Added

- **Khái quát hóa là tiêu chí quan trọng nhất của steering** (`steering-flow.md` § Khái quát hóa): steering mô tả quy luật, không mô tả hiện trạng từng case. Phép thử: triển khai feature mới theo steering thì steering vẫn đúng, không phải bổ sung. Cấu trúc source code nhìn tổng thể, dài hạn — mô tả theo loại module / layer / placeholder. Thêm mục tương ứng trong `references/steering-quality-checklist.md`.
- **Steering chi tiết `{project_steering_dir}/details/`:** case cụ thể nhưng quan trọng, danh mục tăng theo feature và chi tiết vận hành tách thành file riêng (mỗi chủ đề một file). Template sẵn trong `templates/details/`: `entity-map.md`, `core-flows.md`, `code-examples.md`, `deployment.md`.

### Changed

- **BREAKING — `product.md` là điểm vào steering:** Section 0 mới (Bản đồ steering) liệt kê `tech.md`, `structure.md`, mọi file `details/` kèm "Khi nào đọc". Agent luôn đọc `overview.md` + `product.md`; viết/sửa code thì luôn đọc thêm `tech.md` và `structure.md`; `details/` chỉ đọc khi khớp (`shared/conventions.md` § Đọc steering, hook `session-context.md`, `spec-flow.md`, `templates/design.md`).
- **BREAKING — Chuyển section sang `details/`:** `product.md` Entity Map, Core Business Flows; `tech.md` Code Examples; `structure.md` Deployment. Đánh số lại: `product.md` Global Business Rules 6 → 5, Open Questions → 6; `tech.md` Open Questions → 8; `structure.md` Quick Reference → 11, Open Questions → 12.
- **`templates/product.md` Glossary:** chỉ thuật ngữ cốt lõi dùng xuyên nhiều feature; thuật ngữ riêng feature thuộc `requirements.md`.
- **`templates/structure.md`:** Module Responsibilities, Dependency Graph, Dependency Matrix theo loại module thay vì từng module; bỏ bảng Module ↔ Business Domain (tên module = term trong Glossary).

## [6.2.1]

### Changed

- **Quick Flow self-review không spawn sub-agent** (`quick-flow.md` § Q1): file plan (fixbug / cr / plan) tự đối chiếu `references/plan-quality-checklist.md` ngay trong session, không qua `references/cross-model-review.md`. Spec Flow và Steering Flow giữ nguyên cổng cross-model (bắt buộc large, khuyến nghị medium).

## [6.2.0]

### Changed

- **Đọc steering là bước đầu bắt buộc** (bước 2 Khám phá ngữ cảnh, bước 0): áp dụng mọi flow, kể cả light change, làm theo mockup, Vibe code; không tự xếp yêu cầu là "nhỏ" để bỏ qua. Vibe code bước 1 nhắc đọc steering trước khi chọn giải pháp.

## [6.1.1]

### Changed

- **Không đếm file/code test** (unit, integration, e2e, fixture, mock…) khi phân loại: ngưỡng ≤ 2 file / ≤ ~20 dòng của Tiêu chí Light change (`shared/light-change.md`), ước lượng phạm vi ở bước Khám phá ngữ cảnh, ngưỡng CR ~30% (cây quyết định, `quick-flow.md` kiểm tra ngưỡng).

## [6.1.0]

### Added

- **Góc nhìn và người đọc:** mỗi artifact có chỉ dẫn viết ở góc nhìn của ai, người đọc chính/phụ, họ dùng để làm gì và đã biết gì — `steering-flow.md` (steering; người đọc chính là dev), `spec-flow.md` (`requirements.md`, `design.md`, `tasks.md`), `quick-flow.md` § Q1 (`plan`, `fixbug`, `cr`).

## [6.0.0]

### Changed

- **BREAKING — Steering hai tầng cho nhiều project:** `{steering_dir}/` gồm `overview.md` (toàn hệ thống: danh sách project, đường dẫn code, quan hệ, thuật ngữ và `GBR-XXX` dùng chung — **dưới 100 dòng**) và `{project}/` chứa `product.md`, `tech.md`, `structure.md` riêng từng project. Trước đây mọi project dùng chung một bộ 3 file. Thêm template `templates/overview.md`, mục checklist cho `overview.md` và kiểm tra đúng tầng.
- **BREAKING — Mặc định `steering_dir`:** `docs/steering` → `docs/steerings`.
- **BREAKING — Tên detail `{platform}[_{subspec}]` → `{project}[_{subspec}]`:** một platform có thể có nhiều project. `{project}` trùng tên thư mục steering, dùng để chọn đúng steering khi soạn spec, triển khai, review.
- **Đọc steering:** `overview.md` + `{project_steering_dir}/*.md` theo `shared/conventions.md` § Đọc steering, thay cho đọc mọi file trong `{steering_dir}/`. `{project}/` mâu thuẫn `overview.md` → `{project}/` thắng.
- **Steering Flow:** Phase 0 xác định danh sách project và `{project}`; Phase A thêm bước 0 soạn `overview.md`, lặp bước 1–3 cho từng project; thêm tình huống thêm project mới và chuyển steering phẳng cũ vào `{project}/` (chỉ khi user xác nhận).

## [5.0.2]

### Fixed

- **`templates/tasks.md`:** NFR trỏ đúng `requirements.md` Section 5 (trước đó ghi nhầm Section 6 — External Integrations).
- **`templates/design.md`:** thêm `> ` còn thiếu ở dòng "Dùng PHẢI vs NÊN" — blockquote "Cách dùng file này" không còn bị ngắt.

## [5.0.1]

### Changed

- **Đổi tên file dùng chung `shared/config.md` → `shared/conventions.md`** (file chứa cả config, cấu trúc thư mục spec và quy tắc perspective, không chỉ config). Nội dung không đổi.

## [5.0.0]

### Changed

- **Đổi tên skill `workflow` → `develop`** (`/aidlc:develop`, bản dict `aidlc-develop`). Rule `aidlc-workflow-trigger` → `aidlc-develop-trigger`. Cập nhật tham chiếu ở `hooks/session-context.md`, `shared/config.md`, README plugin, skill `spec`, `testcase` và rule `aidlc-testcase-trigger`, `aidlc-review-trigger`. Breaking: lệnh `/aidlc:workflow` không còn.
- **`requirements.md` dạng delta khi có tài liệu base-on:** dự án có SRS/BD hoặc tài liệu requirement khác đã hoàn thiện → `requirements.md` chỉ ghi requirement chưa có trong base-on (`Bổ sung`) hoặc khác base-on (`Khác {ID}`); phần base-on giữ nguyên chỉ liệt kê ID ở scope slice. Dòng `**Rules:**` → `**Base-on:**`; Scope, NFR, Integrations cũng chỉ ghi phần delta. Trước đây vẫn viết mỗi requirement kèm user story, chỉ bớt criteria — file dài, khó thấy điểm mới so với SRS.
- **`design.md`, `tasks.md`, Phase B đọc thêm phần base-on trong scope slice** và trace tới ID base-on; Final Verification Checklist ghi mỗi ID base-on một dòng, không chép criteria.
- **`references/writing-principles.md` — thêm nguyên tắc "Ngắn để dễ đọc":** ngắn là tiêu chí quan trọng; nội dung đã có ở tài liệu khác thì trỏ tới, không chép lại.

## [4.4.1]

### Changed

- **Đánh số bước trong flow file có tiền tố riêng**, tránh trùng với bước 0–5 của SKILL.md: Quick Flow `Bước 1–5` → `Q1–Q5`; Spec Flow Phase B `1–5` → `B1–B5`. Cập nhật tham chiếu ở SKILL.md bước 0 và `references/code-criteria.md`. Bỏ chú thích "bước 5 của Vibe code" ở § Vibe code.

### Fixed

- **Gợi ý test case sau fix bug thống nhất "hỏi một lần":** bỏ dòng "Fix bug xong → tạo test case, không cần hỏi" trong `hooks/session-context.md` — mâu thuẫn với SKILL.md bước 5 và `quick-flow.md` Q5.

## [4.4.0]

### Changed

- **`steering-flow.md` — Phase B — Bảo trì → § Mode Cập nhật**, cùng khuôn với `spec-flow.md` / `quick-flow.md`: đọc hiện trạng → xác định thay đổi → sửa tại chỗ (giữ số `GBR-XXX`, item bỏ ghi `[REMOVED]`, tăng `version`, `status` về `draft`) → lan thay đổi (grep `{specs_dir}/` khi đổi/bỏ thuật ngữ canonical hoặc `GBR-XXX`, liệt kê spec bị ảnh hưởng) → gate. Trước đây cập nhật steering không có gate và không đổi `status` — steering được hook nạp như project rule, nên bản chưa duyệt ảnh hưởng mọi phiên sau.
- **Tên "Phase B"** giờ chỉ dùng cho Spec Flow (triển khai); SKILL.md bước 0 trỏ tới `steering-flow.md` § Mode Cập nhật.

## [4.3.0]

### Added

- **SKILL.md — § Quy trình (bước 0–5)**, cùng khuôn với skill `review`, `testcase`, `spec`: Xác định mode → chọn flow tạm → bước tiền đề → chốt flow + scale → chạy flow → thông báo kết quả. Mỗi bước có section cùng số; thay cho § Trình tự chọn flow.
- **SKILL.md — bước 0 Xác định mode:** Tạo mới · Cập nhật artifact đã có · Triển khai từ artifact đã duyệt. Mode Cập nhật / Triển khai bỏ bước chốt flow (flow đã xác định bởi artifact có sẵn).
- **`spec-flow.md` — § Mode Cập nhật:** sửa tại chỗ từ file sớm nhất bị chạm, giữ số `Requirement N` / `GBR-XXX`, item bỏ ghi `[REMOVED]`; file phía sau bị ảnh hưởng về `draft`, task đã `[x]` bị ảnh hưởng bỏ tick; đổi yêu cầu giữa Phase B → dừng code, cập nhật spec, qua gate rồi mới tiếp. Trước đây Phase A chỉ ghi "tạo hoặc cập nhật", không có quy trình — sửa requirements xong design/tasks vẫn giữ Approved bản cũ.
- **`quick-flow.md` — § Mode Cập nhật:** sửa file plan đã có tại chỗ (đổi yêu cầu, fix chưa đạt), kiểm tra ngưỡng escalate, quay lại approval gate.
- **`spec-flow.md`, `quick-flow.md` — § Thông báo kết quả:** file đã đổi, kết quả lint/test, điểm lệch, gợi ý `aidlc:review` ở phiên mới và `aidlc:testcase`. Thay § Sau khi hoàn thành workflow — Đề xuất review của `spec-flow.md`.
- **`spec-flow.md` — sau gate `tasks.md`:** hỏi người dùng có bắt đầu triển khai không trước khi vào Phase B.

### Changed

- **Làm rõ / Trọng tâm khám phá theo sub-flow Quick Flow:** chuyển từ `quick-flow.md` (Luồng 1–3) lên SKILL.md § Quick Flow theo sub-flow — nội dung này dùng trước khi chốt flow, nên đặt cùng chỗ với § Các bước tiền đề, bỏ một lần nhảy file.
- **`tasks.md` khi Scale Small bỏ design:** đầu vào chỉ còn `requirements.md` đã approved, dòng `Design:` trong Meta ghi lý do bỏ qua (`spec-flow.md`, `templates/tasks.md`). Trước đây Scale cho phép bỏ design nhưng `tasks.md` vẫn bắt buộc design đã approved.

## [4.2.0]

### Added

- **`steering-flow.md` — Chọn phase:** bảng chọn Phase A (chưa có steering / tạo lại cả bộ / file còn thiếu) hay Phase B (cập nhật steering đã có). Trước đây Phase A ghi "tạo/cập nhật" nên trùng với Phase B, dễ chạy đủ 3 gate chỉ để thêm một thuật ngữ.
- **`steering-flow.md` — § Thông báo kết quả:** file/section đã đổi, Open Questions và mismatch chưa chốt, gợi ý bước tiếp.

## [4.1.0]

### Added

- **§ Trình tự chọn flow** (SKILL.md): một danh sách đánh số duy nhất — chọn flow tạm → chạy Các bước tiền đề → chốt flow theo Cây quyết định → xác định Scale → vào flow. Thay cho các blockquote "Khi áp dụng" ở Cây quyết định, Scale, Các bước tiền đề (trước đây cùng ghi "ngay khi nhận yêu cầu").
- **§ Vibe code** (SKILL.md): sửa code → chạy lint/test liên quan → báo user 2–3 dòng; phát hiện không còn là light change → dừng, chốt lại flow.

### Changed

- **Tiêu chí Light change:** chuyển sang `shared/light-change.md`, dùng chung với skill `review`.
- **Cây quyết định:** bỏ nhánh "là steering?" (đã xử lý ở bước chọn flow tạm); bỏ blockquote về chốt sub-flow (trùng Trình tự chọn flow và `quick-flow.md`).
- **Các bước tiền đề:** đổi "Spec Flow & Quick Flow" → "Yêu cầu code (Spec Flow, Quick Flow, Vibe code)"; bỏ blockquote mở đầu (có tham chiếu "Bước 0" không tồn tại); Quick Flow lấy nội dung làm rõ và trọng tâm khám phá từ `quick-flow.md` § Luồng tương ứng.
- **Nguyên tắc gating:** là nơi định nghĩa duy nhất — thêm "Draft/Reviewed chưa xác nhận → dừng hỏi" và "user muốn bỏ qua gate → cảnh báo, hỏi". `spec-flow.md`, `steering-flow.md` thay đoạn gating/cảnh báo bỏ gate bằng tham chiếu.
- **`spec-flow.md`:** bỏ "Context tối thiểu trước khi soạn draft" (trùng § Các bước tiền đề > Làm rõ yêu cầu).
- **`quick-flow.md`:** rút gọn "Điều kiện vào"; "Thu thập thông tin trước khi soạn" → "Làm rõ (bước tiền đề)"; bỏ bullet tự chốt escalate trong phần khám phá của `cr`/`plan` (việc chốt thuộc Cây quyết định), `cr` giữ bullet ước lượng tỷ lệ logic thay đổi.
- **Setup:** bỏ chỉ dẫn đọc perspective chung (từng flow file đã ghi bước đọc), thay bằng ghi chú.
- **README:** Vibe code trỏ tới tiêu chí dùng chung, thêm bước lint/test và báo cáo.

## [4.0.0]

### Changed

- **BREAKING — Chuyển vào plugin `aidlc`:** skill đổi tên `aidlc-workflow` → `workflow`, nằm tại `source/plugins/aidlc/skills/workflow/`, gọi bằng `/aidlc:workflow`.
- **BREAKING — Vị trí spec và quick flow:** `{specs_dir}/<slug>/` → `{detail_dir}/` = `{specs_dir}/{spec}/details/{platform}[_{subspec}]/`. Một spec có thể có nhiều detail (theo platform, hoặc một platform chia nhiều bộ để triển khai dần); SRS/BD nằm ở tầng spec, dùng chung cho mọi detail.
- **BREAKING — Tên file quick flow:** `fixbug-{bug}.md` → `fixbug_{bug}.md`, `cr-{cr}.md` → `cr_{cr}.md`.
- **BREAKING — Key config và mặc định:** `aidlc-workflow.steering_dir` / `aidlc-workflow.specs_dir` → `steering_dir` / `specs_dir` (key phẳng); mặc định đổi từ `context/steering`, `context/specs` → `docs/steering`, `docs/specs`.
- **Đọc config:** dùng file chung `../../shared/config.md`; cách xác định `{spec}` và `{detail}` theo § Xác định `{spec}` / § Xác định `{detail}`.
- **Spec flow — đầu vào `requirements.md`:** trích BR/FR từ `{spec_dir}/SRS.md` / `BD.md` (giữ trace ID) cho phạm vi detail; được thêm yêu cầu kỹ thuật riêng của platform nhưng phải đánh dấu và ghi Open Questions để báo team cập nhật SRS. Không có SRS/BD → soạn trực tiếp từ yêu cầu user.
- **Template `requirements.md`, `design.md`, `tasks.md`:** frontmatter `name` đổi `{feature-slug}` → `{spec}-{detail}` để không trùng khi một spec có nhiều detail.
- **`README.md`, `templates/product.md`, `templates/structure.md`, `references/steering-quality-checklist.md`:** cập nhật đường dẫn theo cấu trúc mới.

### Added

- **Perspective:** đọc file perspective ngay trước khi soạn từng artifact — `{perspective_dir}/steering.md` (steering flow), `spec/requirements.md`, `spec/design.md`, `spec/task.md` (spec flow), `spec/plan.md`, `spec/cr.md`, `spec/fixbug.md` (quick flow).

### Fixed

- **`spec-flow.md`, `steering-flow.md`:** tham chiếu mục `SKILL.md § Đọc config` không tồn tại → trỏ đúng mục cấu hình đường dẫn.
- **`spec-flow.md`:** đường dẫn SRS cũ `docs/srs/<feature-slug>/srs.md` và tên skill `aidlc-srs` (không còn tồn tại) → `{spec_dir}/SRS.md`, skill `aidlc:spec`.

## [3.7.1]

### Fixed

- **`references/writing-principles.md`** — sửa 2 nguyên tắc diễn đạt sai:
  - "Đầy đủ nhưng không dư thừa": trước đây diễn đạt như đánh đổi giữa rõ ràng và đầy đủ ("ưu tiên hiểu đúng hơn là cung cấp nhiều thông tin"); sửa lại đúng ý: tài liệu phải đủ với mục đích/phạm vi của nó, chỉ loại bỏ phần dư thừa/trùng lặp/không liên quan — không cắt nội dung cần thiết để lấy ngắn gọn.
  - "Đi thẳng vào trọng tâm" → đổi thành "Dẫn dắt để đi đến trọng tâm, không đi vòng": nguyên tắc cũ xung đột với "Theo flow logic" vì bỏ qua bước dẫn dắt/context khi nội dung cần nó. Sửa lại: chỉ bỏ dẫn dắt khi người đọc đã có đủ context; nếu nội dung phụ thuộc bối cảnh/vấn đề/mục tiêu thì phải dẫn dắt trước.

## [3.7.0]

### Added

- **Quick Flow** — gộp skill `aidlc-plan` vào `aidlc-workflow` thành flow thứ ba: một file plan duy nhất cho task nhỏ với 3 luồng `fixbug` / `cr` / `plan`. Thêm `quick-flow.md` (Bước 1–4: Soạn plan → Approval gate → Triển khai → Kiểm tra cuối), 3 template (`templates/fixbug.md`, `cr.md`, `plan.md`) và `references/plan-quality-checklist.md`. Việc chọn sub-flow (`fixbug`/`cr`/`plan`) và quyết định escalate đều nằm ở SKILL.md § Điều hướng flow (sau Các bước tiền đề); flow file bắt đầu khi luồng đã được xác định — không lặp bước route/clarify/explore.
- **Vibe code** — nhánh cho light change: sửa thẳng, không tạo file tài liệu. `SKILL.md` § Điều hướng flow bổ sung "Tiêu chí Light change" (bản chất thay đổi + phạm vi ảnh hưởng).
- **Cây quyết định** trong `SKILL.md` § Điều hướng flow: Steering → Vibe code → Quick Flow → Spec Flow, kèm "Tiêu chí phân loại tính năng mới" (9 điều kiện escalate lên Spec Flow, chuyển từ `aidlc-plan`).

### Changed

- **Description** — mở rộng: hai flow → ba flow, bổ sung trigger `fix bug`, `CR nhỏ`, `thêm tính năng nhỏ`.
- **`SKILL.md` § Templates & Tham chiếu** — thêm nhóm template Quick Flow, danh sách flow files, và `references/plan-quality-checklist.md`.
- **`SKILL.md` § Các bước tiền đề** — đổi "Spec Flow" thành "Spec Flow & Quick Flow", áp dụng bước Làm rõ yêu cầu + Khám phá ngữ cảnh cho cả Quick Flow và Vibe code. Nêu rõ đây là điều kiện để chốt điều hướng: phải ước lượng phạm vi thực tế trước mới đánh giá được tiêu chí Light change / phân loại tính năng mới. Cây quyết định bổ sung ghi chú route sơ bộ chỉ là tạm thời. Thêm "Thủ thuật — thứ tự tool" (`find/ls → grep → Read`, offset+limit) dùng chung (chuyển từ quick-flow cũ).

### Removed

- **Skill `aidlc-plan`** — nội dung đã gộp toàn bộ vào `aidlc-workflow` (Quick Flow). Không mất hành vi nào.

## [3.6.0]

### Changed

- **`SKILL.md` — tái cấu trúc theo danh mục hành động:** Mục đích / Setup / Điều hướng flow / Các bước tiền đề / Nguyên tắc cần áp dụng / Quality gate / Templates & Tham chiếu. Mỗi nguyên tắc nay có nhãn rõ "Khi áp dụng:" để AI biết khi nào cần dùng: Scale (khi nhận yêu cầu), Ranh giới (khi phân vân nội dung thuộc đâu), Gating (tại mỗi gate), Quy ước (khi soạn + trước review), Quality gate (sau mỗi artifact).

## [3.5.0]

### Changed

- **`SKILL.md` — tái cấu trúc toàn bộ** theo flow Vấn đề → Giải pháp → Cấu hình → Điều hướng → Tiền đề → Ranh giới → Scale → Gating → Quy ước → Chất lượng → Templates. Thêm section "Vấn đề" giải thích nguyên nhân cần pipeline; gộp "Cổng chất lượng cross-model" với link checklist vào một section; bổ sung danh sách đầy đủ references ở cuối.

## [3.4.0]

### Added

- **Section "Bước tiền đề — Spec Flow"** trong `SKILL.md` — hai bước bắt buộc trước khi bắt đầu bất kỳ phase nào của Spec Flow (A hoặc B): (1) **Làm rõ yêu cầu** — hỏi tối đa 3–5 câu khi brief thiếu context; (2) **Khám phá code** — đọc file/module liên quan, nắm interface/pattern thực tế, dừng hỏi nếu phát hiện mâu thuẫn. Mức độ khám phá tăng dần: sơ bộ trước requirements → chi tiết trước design → toàn diện trước triển khai.

### Changed

- **`spec-flow.md` Phase A** — xóa Step 0 "Làm rõ yêu cầu" khỏi bảng (đã chuyển lên `SKILL.md` làm bước tiền đề).
- **`spec-flow.md` Phase B** — xóa Step 3 "Khám phá code" (đã chuyển lên `SKILL.md`); đánh số lại về 1–5.

## [3.3.0]

### Added

- **Section "Sau khi hoàn thành workflow — Đề xuất review"** trong `spec-flow.md` — sau khi Giai đoạn A và B hoàn tất, đề xuất người dùng dùng skill `aidlc-review` (nhắc mở session mới để tránh thiên kiến).

### Removed

- **Bước kích hoạt `aidlc-checklist`** — xóa bước 3 trong Quality Gate của `spec-flow.md` và dòng checkbox trong `spec-quality-checklist.md` (skill `aidlc-checklist` đã được loại bỏ khỏi bộ công cụ).

### Changed

- **`spec-quality-checklist.md`** — cập nhật tham chiếu `code-checklist.md` → `code-criteria.md`.

## [3.2.0]

### Added

- **`references/design-criteria.md`** — Bộ tiêu chí nhúng vào khi soạn `design.md`
  (truy vết requirements, SRP/SoC, contract tường minh, chiến lược lỗi/retry/concurrency,
  security kiến trúc, logging, backward compatibility). "Shift-left": áp dụng khi thiết kế,
  không để phát hiện ở cổng cuối.
- **`references/code-criteria.md`** — Thay thế `code-checklist.md`. Bộ tiêu chí dùng ở hai
  điểm: khi viết code (Phase B bước 3) và final check (bước 4). Bỏ checkbox, gọn hơn, gồm
  mục "Clean code" (SRP mức hàm, DRY, KISS/YAGNI).

### Changed

- **`spec-flow.md`** — Mục `design.md` tham chiếu `design-criteria.md`. Phase B bước 3
  yêu cầu đọc `code-criteria.md` và code theo tiêu chí ngay từ đầu; bước 4 đổi thành
  "final check" (rà cuối), bỏ vòng lặp "chạy lại toàn bộ checklist".

### Removed

- **`references/code-checklist.md`** — Thay bằng cặp `design-criteria.md` + `code-criteria.md`.

## [3.1.0]

### Changed

- **Description** — Mở rộng để bao phủ nhiều trigger keyword hơn (viết requirement,
  tạo tasks, update steering, làm theo tasks.md, bắt đầu feature mới, v.v.) và
  tăng độ "pushy" để tránh undertriggering.
- **Routing table** — Tách dòng "Spec Flow" thành hai dòng riêng: "Spec Flow — Phase A"
  (soạn thảo spec) và "Spec Flow — Phase B" (triển khai từ tasks.md đã có), giúp
  agent route chính xác hơn khi người dùng chỉ muốn implement mà không soạn lại spec.
- **Conventions section** — Làm rõ mô tả bullet "Upstream document" để giảm mơ hồ
  về đường dẫn tài liệu tham chiếu.

## [3.0.0]

### Changed

- **BREAKING** — `SKILL.md` tách phần chi tiết (frontmatter/versioning convention, quy trình
  cross-model review, checklist thao tác) sang các file `references/*.md` mới; SKILL.md chỉ
  giữ vai trò điều hướng + tóm tắt.
- `spec-flow.md` tách bảng pattern EARS và gợi ý thứ tự task sang `references/`.
- `templates/design.md` Section 1 đổi sang decision documentation pattern
  (Bối cảnh/Phương án/Quyết định/Lý do) cho quyết định thiết kế quan trọng.
- `templates/tasks.md` tách khối "gợi ý thứ tự task theo loại dự án" sang
  `references/task-sequencing.md`.

### Added

- `references/output-conventions.md`, `references/cross-model-review.md`,
  `references/spec-quality-checklist.md`, `references/steering-quality-checklist.md`,
  `references/ears-patterns.md`, `references/task-sequencing.md`,
  `references/troubleshooting.md`.
- Hướng dẫn xử lý khi spec lệch thực tế hoặc task bị block bởi dependency
  (`references/troubleshooting.md`), tham chiếu từ `templates/tasks.md` § Notes/Deviations.
- Gợi ý edge case khi viết acceptance criteria (`references/ears-patterns.md`).

### Removed

- Không loại bỏ hành vi nào đã xác nhận — mọi nội dung bị "bỏ" khỏi vị trí cũ đều được
  di chuyển nguyên vẹn sang file `references/` mới (xem `design.md` của spec
  `aidlc-workflow-optimization` để đối chiếu chi tiết).

## [2.0.0]

### Changed

- **BREAKING — cấu trúc `requirements.md`:** Tài liệu chỉ còn tập trung vào requirement.
  - `1. Brief` (với các sub-heading Mục tiêu / Người dùng liên quan / Mô tả ngắn / Constraints) → `1. Introduction` viết văn xuôi liền mạch: mục tiêu, phạm vi layer, ràng buộc lớn. Không bullet, không sub-heading.
  - Thêm `2. Glossary` định nghĩa thuật ngữ và tên component dùng xuyên suốt document (VD `Frontend_App`, `Organization_List_Page`, `effective_relation_type`) để acceptance criteria viết ngắn mà không mơ hồ. Term đã có trong `product.md` không định nghĩa lại.
  - `3. Scope` chỉ còn In-scope — mọi thứ ngoài danh sách được coi là out-of-scope.
  - `3. User Stories` → `4. Requirements`. Heading mỗi requirement đổi từ `### US-XXX: <tên>` sang `### Requirement N: <tiêu đề>`; thứ tự nội dung: `Rules` (chỉ khi có upstream) → `User Story` → `Acceptance Criteria`.
  - Acceptance criteria chuyển từ Gherkin `GIVEN/WHEN/THEN` trong code block sang **EARS** dạng list đánh số, không bọc code block. Template ghi rõ 5 pattern: Ubiquitous, Event-driven, State-driven, Unwanted event, Optional feature.
- Quy ước truy vết: bỏ `US-XXX` và `BR-XXX`; `design.md` / `tasks.md` trace về `Requirement N` (hoặc `Requirement N.M` khi cần trỏ đúng một criterion), `GBR-XXX`, hoặc ID upstream (`SRS:FR-XX`, `SRS:BR-XXX`). Template `design.md` `1.2.0`, `tasks.md` `1.2.0`, `product.md` `1.0.1`.
- `**Rules:**` đổi vai trò: không còn khai báo `BR-XXX` riêng của feature, chỉ dùng để reference Business Rule / Functional Requirement / Validation của tài liệu cha khi có Upstream source. Nội dung đã đặc tả đủ logic/case ở tài liệu gốc thì không viết lại vào acceptance criteria. Không có upstream thì bỏ hẳn dòng này.

### Removed

- `BR-XXX` cho rule riêng của feature — rule riêng nay diễn đạt trực tiếp thành acceptance criteria, loại bỏ tình trạng Rules và Acceptance Criteria nói lại cùng một nội dung.
- Section `Out-of-scope`, `Data Requirements` (gồm Entities / Validation / Lifecycle), và `Traceability Matrix` khỏi `requirements.md`. Field-level validation nay viết trực tiếp trong acceptance criteria; schema/data design thuộc `design.md`.

## [1.2.0]

### Added

- Quality Gate sau khi coding: agent tự chấm code theo `references/code-checklist.md`, sửa đến khi toàn bộ checklist pass rồi mới báo hoàn thành, sau đó kích hoạt skill `aidlc-checklist` để sinh checklist review.
- Cơ chế reference tài liệu upstream (SRS từ skill `aidlc-srs` / Basic Design đã approved) trong `requirements.md` qua cú pháp `{SRC}:{ID} (ref)`, tránh rewrite lại nội dung đã review.

### Changed

- `design.md` / `tasks.md`: tách rõ 3 tầng verify không lặp nội dung — Verify (mỗi subtask), Checkpoint (mỗi task group, xác nhận code đã viết xong/chạy được), Final Verification Checklist (xác nhận hành vi thật của toàn bộ feature). Error case tại Section 3/4 chỉ reference Error Code từ Section 6 (single source of truth).
- Quy ước truy vết đổi từ `FR-XXX` sang `US-XXX` khi liên kết `design.md` với requirements.
- Đổi tên field frontmatter trong template và file output: `artifact` → `based-on`, `created at` → `created-at`, `reviewed at` → `reviewed-at`.
