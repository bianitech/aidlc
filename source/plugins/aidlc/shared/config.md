# AIDLC — Đọc config dùng chung

Mọi skill trong plugin `aidlc` đọc file này trước khi làm việc.

## Quy tắc

1. Tìm `aidlc.config.yml` ở project root.
2. Không có file hoặc thiếu key → dùng giá trị mặc định ở bảng dưới. Không tự tạo file config.
3. Mọi đường dẫn tính từ project root.
4. Mỗi skill tự gán key sang biến `{...}` của mình (xem mục "Biến đường dẫn" trong SKILL.md), rồi dùng biến đó cho toàn bộ skill và các flow file đi kèm.

## Key và giá trị mặc định

| Key | Mặc định | Ý nghĩa |
|-----|----------|---------|
| `aidlc-workflow.steering_dir` | `context/steering` | Steering cấp dự án (`product.md`, `tech.md`, `structure.md`) |
| `aidlc-workflow.specs_dir` | `context/specs` | Spec theo feature (`requirements.md`, `design.md`, `tasks.md`) |
| `aidlc-spec.specs_dir` | `docs/specs` | SRS và BD |
| `aidlc-testcase.cases_dir` | `docs/test/cases` | File test case output |
| `aidlc-testcase.test_dir` | `docs/test` | `perspective.md` và `template.xlsx` |
| `aidlc-review.reviews_dir` | `context/reviews` | Review report output |

## Ví dụ `aidlc.config.yml`

File mẫu đầy đủ: `aidlc.config.yml` (cùng thư mục với file này). Chỉ cần khai báo key muốn đổi:

```yaml
aidlc-workflow:
  specs_dir: docs/features
aidlc-review:
  reviews_dir: docs/reviews
```
