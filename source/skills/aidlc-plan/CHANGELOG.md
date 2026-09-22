# Changelog — aidlc-plan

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
