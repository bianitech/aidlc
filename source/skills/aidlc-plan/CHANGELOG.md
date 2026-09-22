# Changelog — aidlc-plan

## [3.1.0] — 2026-09-22

### Changed
- Bổ sung Bước 1 (làm rõ yêu cầu) vào quy trình chung: hỏi 1 lần nếu
  thiếu context tối thiểu, ghi giả định vào file nếu user không cung cấp
- Bổ sung thứ tự tool trong Bước 2 (khám phá): find/ls → grep → Read,
  nguyên tắc tiết kiệm token với offset+limit
- Bổ sung self-review checklist vào Bước 3 trước khi trình plan
- Bổ sung xử lý revision vào Bước 4 (approval gate)
- Bổ sung 4 điểm chi tiết vào Bước 5 (triển khai): đọc lại file trước khi
  bắt đầu, checkpoint handling, xử lý plan không khả thi, xử lý steering
  conflict, xử lý scope vượt dự kiến
- Bổ sung Bước 6 (kiểm tra cuối): rà lại từng bước, chạy lệnh verify,
  thông báo deviation trước khi đóng task

## [3.0.0] — 2026-09-22

### Changed
- Thiết kế lại hoàn toàn: 3 luồng cụ thể (fixbug, cr, quick-spec) thay
  thế luồng generic
- Mỗi luồng ra một file duy nhất thay vì requirements + design + tasks
- Dùng chung `specs_dir` với aidlc-workflow
- 3 template riêng: fixbug.md, cr.md, quick-spec.md
- Bỏ templates/plan.md cũ

## [2.0.0] — 2026-09-22

### Changed
- Bỏ EnterPlanMode / ExitPlanMode — skill chạy được trên mọi agent
- Approval gate đơn giản: viết file → thông báo → chờ "ok" → code

## [1.0.0] — 2026-09-22

### Added
- SKILL.md: Quy trình plan mode đầy đủ 6 phase (khám phá → thiết kế → soạn
  plan → trình duyệt → triển khai → quality gate)
- templates/plan.md: Template chuẩn cho plan file với Meta, Overview,
  Approach, Danh sách thay đổi, Implementation Steps, Verification Checklist,
  Permissions, Rollback Plan, Notes/Deviations
- references/plan-quality-checklist.md: Checklist self-review trước khi gọi
  ExitPlanMode
- Tích hợp EnterPlanMode / ExitPlanMode với `allowedPrompts`
- Cấu hình đường dẫn qua `aidlc.config.yml` (key: `aidlc-plan.plans_dir`)
