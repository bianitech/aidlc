# Quick Flow (một file plan → triển khai)

> **Paths:** `{specs_dir}` được đọc từ `aidlc.config.yml` (xem SKILL.md § Cấu hình đường dẫn). Mặc định: `context/specs`.

## Phạm vi

Quick Flow thay thế luồng đầy đủ `requirements.md` + `design.md` + `tasks.md` của Spec Flow bằng **một file plan duy nhất** cho task nhỏ. Có 3 luồng:

| Luồng | Khi nào | File output | Template |
| --- | --- | --- | --- |
| **fixbug** | Bug/lỗi/crash trong chức năng hiện có | `{specs_dir}/{spec}/fixbug-{bug}.md` | `templates/fixbug.md` |
| **cr** | Change request nhỏ (≤ ~30% logic chức năng đã có) | `{specs_dir}/{spec}/cr-{cr}.md` | `templates/cr.md` |
| **plan** | Tính năng mới nhỏ, chưa có spec, không cần luồng đầy đủ | `{specs_dir}/{spec}/plan.md` | `templates/plan.md` |

AI dừng lại sau khi tạo file plan, chờ người dùng duyệt trước khi code (approval gate ở Bước 2).

> **Điều kiện vào:** Sub-flow (`fixbug` / `cr` / `plan`) và quyết định *không* escalate đã được chốt ở **SKILL.md § Điều hướng flow** (sau khi chạy Các bước tiền đề để có phạm vi thực tế). Flow file này bắt đầu khi luồng đã xác định — chỉ lo soạn plan → duyệt → triển khai. Nếu trong lúc triển khai mới phát hiện scope vượt ngưỡng → xem Bước 3 mục escalate.

---

## Quy trình chung (áp dụng cho cả 3 luồng)

```
[SKILL.md § Điều hướng flow: chốt sub-flow + chạy Các bước tiền đề]
  → Bước 1 — Soạn file plan theo template tương ứng
  → Bước 2 — Approval gate
  → Bước 3 — Triển khai sau khi được approve
  → Bước 4 — Kiểm tra cuối
```

---

### Bước 1 — Soạn file plan

Trước khi soạn, đọc perspective của luồng đang chạy (nếu có): `{perspective_dir}/spec/fixbug.md`, `{perspective_dir}/spec/cr.md` hoặc `{perspective_dir}/spec/plan.md` — áp dụng theo `shared/config.md` § Perspective.

Điền đầy đủ template tương ứng với luồng. Không để placeholder chưa điền.

Trước khi trình cho người dùng, chạy self-review theo `references/cross-model-review.md`, truyền `references/plan-quality-checklist.md` làm checklist. Nếu có mục không pass — sửa file plan trước, không trình khi chưa sạch.

---

### Bước 2 — Approval gate (bắt buộc)

Sau khi file plan sạch, thông báo:

> _"Đã soạn xong `{đường dẫn file}`. Xem qua và cho tôi biết có thể bắt đầu không?"_

**Dừng tại đây** cho đến khi người dùng confirm. Không viết code trước.

Nếu người dùng yêu cầu chỉnh sửa plan → cập nhật file → thông báo lại → tiếp tục chờ.

---

### Bước 3 — Triển khai

> Chỉ thực hiện sau khi người dùng approve. File plan là nguồn sự thật duy nhất — không improvise ngoài plan.

1. Đọc lại file plan một lần trước khi bắt đầu.
2. Làm từng bước theo thứ tự đã ghi.
3. Đánh `- [x]` trong file plan sau mỗi bước hoàn thành.
4. Tại mỗi **Checkpoint**, verify theo điều kiện đã ghi trước khi sang bước tiếp theo.
5. Nếu gặp vấn đề hoặc plan không khả thi khi triển khai thực tế: ghi vào `Ghi chú` trong file plan và hỏi người dùng — không tự thay đổi approach.
6. Nếu phát hiện plan yêu cầu phá steering (naming, stack, folder, security): dừng, ghi conflict, hỏi người dùng.
7. Nếu phát hiện scope lớn hơn dự kiến: dừng, hỏi có nên chuyển sang Spec Flow không.

---

### Bước 4 — Kiểm tra cuối

Sau khi tất cả bước xong, trước khi báo hoàn thành:

1. Rà lại từng bước trong plan — xác nhận đã implement đúng.
2. Chạy lệnh verify cuối nếu plan có ghi (lint, test, build).
3. Nếu có deviation khỏi plan đã approved → thông báo người dùng trước khi đóng task.

---

## Luồng 1 — fixbug

**Kích hoạt:** Người dùng báo có bug, lỗi, crash, behavior sai.

**Thu thập thông tin trước khi soạn:**
- Triệu chứng: bug xảy ra như thế nào, khi nào, input/output thực tế
- Môi trường (nếu cần): browser, OS, version
- Spec/feature liên quan: để xác định `{spec}` trong đường dẫn

**Trọng tâm khám phá (bước tiền đề):**
- Trace từ triệu chứng → tìm root cause trong code
- Xác định file cần sửa và dòng code cụ thể

**File output:** `{specs_dir}/{spec}/fixbug-{bug}.md`
**Template:** `templates/fixbug.md`

---

## Luồng 2 — cr (Change Request)

**Kích hoạt:** Người dùng yêu cầu thay đổi chức năng đã có (CR, change request). Scope thực tế (≤ ~30% logic hiện có) đã được xác nhận ở SKILL.md § Điều hướng flow trước khi vào luồng này.

**Thu thập thông tin trước khi soạn:**
- Yêu cầu thay đổi cụ thể là gì
- Chức năng / component nào bị ảnh hưởng
- Có breaking change với phần khác không

**Trọng tâm khám phá (bước tiền đề):**
- Đọc chức năng hiện có để hiểu cấu trúc
- Xác nhận lại phạm vi thay đổi so với tổng logic hiện có (nếu vượt ~30% → dừng, đề xuất escalate Spec Flow)

**File output:** `{specs_dir}/{spec}/cr-{cr}.md`
**Template:** `templates/cr.md`

---

## Luồng 3 — plan

**Kích hoạt:** Tính năng mới nhỏ, chưa có spec, không cần luồng đầy đủ.

**Thu thập thông tin trước khi soạn:**
- Tính năng làm gì, cho ai
- Constraint hoặc yêu cầu kỹ thuật đặc biệt
- Tích hợp với phần nào trong hệ thống hiện có

**Trọng tâm khám phá (bước tiền đề):**
- Tìm module liên quan, hiểu pattern hiện có
- Xác định chỗ cần thêm code mới
- Xác nhận lại không chạm 9 tiêu chí phân loại tính năng mới (nếu chạm → dừng, đề xuất escalate Spec Flow)

**File output:** `{specs_dir}/{spec}/plan.md`
**Template:** `templates/plan.md`
