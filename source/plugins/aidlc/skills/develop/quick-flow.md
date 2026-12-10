# Quick Flow (một file plan → triển khai)

> **Paths:** `{steering_dir}`, `{spec_dir}`, `{detail_dir}` — xem `shared/conventions.md` § Cấu trúc thư mục spec.

## Phạm vi

Quick Flow thay thế luồng đầy đủ `requirements.md` + `design.md` + `tasks.md` của Spec Flow bằng **một file plan duy nhất** cho task nhỏ. Có 3 luồng:

| Luồng | Khi nào | File output | Template |
| --- | --- | --- | --- |
| **fixbug** | Bug/lỗi/crash trong chức năng hiện có | `{detail_dir}/fixbug_{bug}.md` | `templates/fixbug.md` |
| **cr** | Change request nhỏ (≤ ~30% logic chức năng đã có) | `{detail_dir}/cr_{cr}.md` | `templates/cr.md` |
| **plan** | Tính năng mới nhỏ, chưa có spec, không cần luồng đầy đủ | `{detail_dir}/plan_{plan}.md` | `templates/plan.md` |

Tên `{plan}` / `{cr}` / `{bug}` (kebab-case) duy nhất trong cả spec: trước khi tạo, kiểm tra `{spec_dir}/details/*/` chưa có file cùng tên (`shared/conventions.md` § Biến dẫn xuất).

AI dừng lại sau khi tạo file plan, chờ người dùng duyệt trước khi code (approval gate ở Q2).

> **Điều kiện vào:** sub-flow đã chốt ở SKILL.md bước 3 (làm rõ + khám phá theo sub-flow: SKILL.md § Quick Flow theo sub-flow). File này lo soạn plan → duyệt → triển khai → thông báo. File plan đã có → § Mode Cập nhật.

---

## Quy trình chung (áp dụng cho cả 3 luồng)

```
[SKILL.md bước 2–3: Các bước tiền đề + chốt sub-flow]
  → Q1 — Soạn file plan theo template tương ứng
  → Q2 — Approval gate
  → Q3 — Triển khai sau khi được approve
  → Q4 — Kiểm tra cuối
  → Q5 — Thông báo kết quả
```

---

### Q1 — Soạn file plan

Trước khi soạn, đọc perspective của luồng đang chạy (nếu có): `{perspective_dir}/spec/fixbug.md`, `{perspective_dir}/spec/cr.md` hoặc `{perspective_dir}/spec/plan.md` — áp dụng theo `shared/conventions.md` § Perspective.

**Góc nhìn và người đọc** theo luồng:
- `plan`: viết ở góc nhìn dev đề xuất cách làm. Người đọc chính: người duyệt plan (phụ: AI thực thi) — dùng để duyệt cách làm rồi thực thi. Họ biết codebase và yêu cầu, chưa biết cách làm được chọn.
- `fixbug`: viết ở góc nhìn dev điều tra, theo mạch hiện tượng → nguyên nhân → cách sửa. Người đọc chính: tech lead review (phụ: QA retest) — dùng để duyệt cách sửa; QA biết retest gì và vùng ảnh hưởng. Họ biết hệ thống, chưa biết bug này và nguyên nhân.
- `cr`: viết ở góc nhìn BA / dev mô tả thay đổi so với bản gốc. Người đọc chính: người duyệt CR — PM, khách hàng (phụ: dev, QA) — dùng để quyết định duyệt; dev, QA biết cái gì đổi. Họ biết spec gốc, chưa biết nội dung thay đổi.

Điền đầy đủ template tương ứng với luồng. Không để placeholder chưa điền.

Plan thay đổi code của nhiều project → theo `shared/conventions.md` § Tài liệu xuyên project: một file plan ở detail của project chính, nhãn `[{project}]` cho từng bước, `pointers` trong frontmatter, tạo file trỏ trong cùng lượt.

Trước khi trình cho người dùng, tự đối chiếu file plan với `references/plan-quality-checklist.md` ngay trong session — không spawn sub-agent (file plan nhỏ, chạy thường xuyên). Nếu có mục không pass — sửa file plan trước, không trình khi chưa sạch.

---

### Q2 — Approval gate (bắt buộc)

Sau khi file plan sạch, thông báo:

> _"Đã soạn xong `{đường dẫn file}`. Xem qua và cho tôi biết có thể bắt đầu không?"_

**Dừng tại đây** cho đến khi người dùng confirm. Không viết code trước.

Nếu người dùng yêu cầu chỉnh sửa plan → cập nhật file → thông báo lại → tiếp tục chờ.

---

### Q3 — Triển khai

> Chỉ thực hiện sau khi người dùng approve. File plan là nguồn sự thật duy nhất — không improvise ngoài plan.

1. Đọc lại file plan một lần trước khi bắt đầu.
2. Làm từng bước theo thứ tự đã ghi.
3. Đánh `- [x]` trong file plan sau mỗi bước hoàn thành.
4. Tại mỗi **Checkpoint**, verify theo điều kiện đã ghi trước khi sang bước tiếp theo.
5. Nếu gặp vấn đề hoặc plan không khả thi khi triển khai thực tế: ghi vào `Ghi chú` trong file plan và hỏi người dùng — không tự thay đổi approach.
6. Nếu phát hiện plan yêu cầu phá steering (naming, stack, folder, security): dừng, ghi conflict, hỏi người dùng.
7. Nếu phát hiện scope lớn hơn dự kiến: dừng, hỏi có nên chuyển sang Spec Flow không.

---

### Q4 — Kiểm tra cuối

Sau khi tất cả bước xong, trước khi báo hoàn thành:

1. Rà lại từng bước trong plan — xác nhận đã implement đúng.
2. Chạy lệnh verify cuối nếu plan có ghi (lint, test, build).
3. Nếu có deviation khỏi plan đã approved → thông báo người dùng trước khi đóng task.

---

### Q5 — Thông báo kết quả

Thông báo ngắn, một lần cuối lượt chạy — sau Q4, hoặc sau Q2 nếu người dùng chưa cho triển khai:

1. File plan, file trỏ đã tạo/sửa/xoá (nếu có) và các file code đã sửa.
2. Kết quả verify ở Q4 (lint, test, build); điểm lệch khỏi plan đã approved (nếu có).
3. Gợi ý bước tiếp (nếu skill có trong project), chỉ nêu bước chưa làm:
   - Review bằng `aidlc:review` ở **phiên mới** để có lượt kiểm độc lập.
   - Sinh test case bằng `aidlc:testcase` từ file plan — fixbug/cr: test tái hiện bug (regression) và phạm vi ảnh hưởng; plan: test cho tính năng mới.

---

## Mode Cập nhật — sửa file plan đã có

Dùng khi `fixbug_{bug}.md` / `cr_{cr}.md` / `plan_{plan}.md` đã tồn tại và người dùng muốn sửa plan, đổi yêu cầu, hoặc báo fix chưa đạt. Sửa tại chỗ — không tạo file plan mới cho cùng bug/CR, để lịch sử quyết định nằm ở một chỗ.

1. **Đọc file plan hiện tại** — các bước đã `[x]`, `Ghi chú`, `status`.
2. **Kiểm tra ngưỡng** — thay đổi chạm § Tiêu chí phân loại tính năng mới (SKILL.md), hoặc CR vượt ~30% logic chức năng hiện có (không tính code test) → dừng, hỏi có chuyển sang Spec Flow không.
3. **Sửa plan** — bước đã `[x]` bị ảnh hưởng → bỏ tick, ghi lý do vào `Ghi chú`. Tăng `version` theo `references/output-conventions.md` §2; `status` về `draft`. Plan xuyên project, hoặc thay đổi làm plan đụng thêm/bớt project → đồng bộ file trỏ (`shared/conventions.md` § Tài liệu xuyên project, bước 5).
4. **Tiếp tục quy trình chung** — self-review như Q1 → Q2 (approval gate) → Q3 từ bước chưa tick đầu tiên → Q4 → Q5.
