# Changelog

Ghi lại các thay đổi đáng chú ý của skill `aidlc-review`. Định dạng dựa trên [Keep a Changelog](https://keepachangelog.com/), version theo [Semantic Versioning](https://semver.org/).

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
