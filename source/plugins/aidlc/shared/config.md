# AIDLC — Đọc config dùng chung

Mọi skill trong plugin `aidlc` đọc file này trước khi làm việc.

## Quy tắc

1. Tìm `aidlc.config.yml` ở project root.
2. Không có file hoặc thiếu key → dùng giá trị mặc định ở bảng dưới. Không tự tạo file config.3. Mọi đường dẫn tính từ project root.
4. Mỗi skill tự gán key sang biến `{...}` của mình (xem mục "Biến đường dẫn" trong SKILL.md), rồi dùng biến đó cho toàn bộ skill và các flow file đi kèm.

## Key và giá trị mặc định

| Key | Mặc định | Ý nghĩa |
|-----|----------|---------|
| `workflow.steering_dir` | `context/steering` | Steering cấp dự án (`product.md`, `tech.md`, `structure.md`) |
| `workflow.specs_dir` | `context/specs` | Spec theo feature (`requirements.md`, `design.md`, `tasks.md`) |
| `spec.specs_dir` | `docs/specs` | SRS và BD |
| `testcase.cases_dir` | `docs/test/cases` | File test case output |
| `testcase.test_dir` | `docs/test` | `template.xlsx` |
| `review.reviews_dir` | `context/reviews` | Review report output |
| `improvement.perspective_dir` | `docs/perspectives` | File quan điểm (perspective) của dự án, dùng chung cho mọi skill → biến `{perspective_dir}` |

## Perspective (quan điểm dự án)

### Dùng để làm gì

Perspective là quan điểm riêng của dự án về **cách làm** một loại artifact, do team viết và tích luỹ dần: nên tập trung vào đâu, mức chi tiết, thuật ngữ, quy ước đặt tên, lỗi hay gặp cần tránh, những gì dự án này luôn/không bao giờ làm.

Perspective **không phải** nguồn requirement: không thêm, bớt hay sửa yêu cầu nghiệp vụ dựa trên perspective.

### File theo artifact

| Artifact | Skill / flow | File perspective |
|----------|--------------|------------------|
| Review report | `review` | `{perspective_dir}/review.md` |
| Test case | `testcase` | `{perspective_dir}/testcase.md` |
| Steering (`product.md`, `tech.md`, `structure.md`) | `workflow` — steering flow | `{perspective_dir}/steering.md` |
| SRS | `spec` — SRS mode | `{perspective_dir}/SRS.md` |
| BD | `spec` — BD mode | `{perspective_dir}/BD.md` |
| `requirements.md` | `workflow` — spec flow | `{perspective_dir}/spec/requirements.md` |
| `design.md` | `workflow` — spec flow | `{perspective_dir}/spec/design.md` |
| `tasks.md` | `workflow` — spec flow | `{perspective_dir}/spec/task.md` |
| Plan | `workflow` — quick flow `plan` | `{perspective_dir}/spec/plan.md` |
| Change request | `workflow` — quick flow `cr` | `{perspective_dir}/spec/cr.md` |
| Fix bug | `workflow` — quick flow `fixbug` | `{perspective_dir}/spec/fixbug.md` |

### Khi nào đọc

- Đọc **ngay trước khi soạn** artifact, sau khi đã đọc input (requirement, spec, steering, code cần review). Không đọc từ đầu phiên.
- Flow tạo nhiều artifact (vd. `requirements.md` → `design.md` → `tasks.md`): đọc file perspective của **từng** artifact ngay trước artifact đó.
- Cập nhật artifact đã có: vẫn đọc perspective, nhưng chỉ áp dụng cho phần đang sửa — không viết lại phần khác chỉ để khớp perspective.
- File không tồn tại → bỏ qua, không hỏi user, không tự tạo.

### Thứ tự ưu tiên khi mâu thuẫn

1. Yêu cầu trực tiếp của user trong phiên hiện tại.
2. Quy tắc bắt buộc của skill: Red Flags, Gate, format và cấu trúc output, template.
3. Nguồn sự thật của feature: requirement, SRS/BD, spec đã approved, steering.
4. **Perspective.**
5. Hướng dẫn mặc định và best practice trong `references/` của skill.

Perspective chỉ ghi đè mục 5. Khi bỏ qua một điểm trong perspective vì mâu thuẫn với mục 1–3, ghi ngắn lý do vào phần Open Questions / ghi chú của artifact.

### Cách áp dụng

- Điều chỉnh cho đúng feature đang làm, không chép nguyên văn perspective vào artifact.
- Điểm nào trong perspective không liên quan đến feature hiện tại → bỏ qua.
- Perspective có mục checklist → dùng như checklist bổ sung trong bước self-review / quality gate của skill.

## Ví dụ `aidlc.config.yml`

File mẫu đầy đủ: `aidlc.config.yml` (cùng thư mục với file này). Chỉ cần khai báo key muốn đổi:

```yaml
workflow:
  specs_dir: docs/features
review:
  reviews_dir: docs/reviews
```
