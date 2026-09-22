---
name: aidlc-plan
version: 3.1.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Tạo nhanh một file plan duy nhất cho task nhỏ — thay thế luồng đầy đủ
  requirements.md + design.md + tasks.md của aidlc-workflow. Có 3 luồng:
  (1) fixbug → fixbug-{bug}.md khi có bug cần fix; (2) cr → cr-{name}.md
  khi có change request nhỏ (≤30% thay đổi chức năng hiện có); (3)
  quick-spec → quick-spec.md khi thêm tính năng nhỏ chưa có spec. AI dừng
  lại sau khi tạo file, chờ người dùng duyệt trước khi code. Kích hoạt khi
  người dùng đề cập: "fix bug", "có bug", "lỗi X", "CR", "change request",
  "thay đổi nhỏ", "thêm tính năng nhỏ", "quick spec", hoặc hỏi "dùng
  aidlc-plan".
---

# aidlc-plan

## Khi nào dùng skill này vs aidlc-workflow

| Task | Dùng skill nào |
| --- | --- |
| Bug trong chức năng hiện có | **aidlc-plan** → luồng `fixbug` |
| Change request ≤ 30% code chức năng hiện có | **aidlc-plan** → luồng `cr` |
| Tính năng nhỏ, mới, chưa có spec | **aidlc-plan** → luồng `quick-spec` |
| Tính năng lớn, nhiều module, thay đổi schema/API | **aidlc-workflow** |
| Cần requirements + design + tasks đầy đủ | **aidlc-workflow** |

---

## Cấu hình đường dẫn

Đọc `aidlc.config.yml` ở project root nếu có:

```yaml
aidlc-workflow:
  specs_dir: context/specs   # dùng chung với aidlc-workflow
```

Mặc định: `specs_dir = context/specs`. Dùng `{specs_dir}` cho toàn bộ
đường dẫn trong skill này.

---

## Điều hướng luồng

| Ý định người dùng | Luồng | File output |
| --- | --- | --- |
| Bug, lỗi, fix, crash, không hoạt động | **fixbug** | `{specs_dir}/{spec}/fixbug-{bug}.md` |
| CR, change request, thay đổi chức năng hiện có | **cr** | `{specs_dir}/{spec}/cr-{cr}.md` |
| Thêm tính năng nhỏ, quick feature, chưa có spec | **quick-spec** | `{specs_dir}/{spec}/quick-spec.md` |

**Nếu không rõ luồng:** Hỏi người dùng một câu — đây là bug, CR hay tính
năng mới?

---

## Quy trình chung (áp dụng cho cả 3 luồng)

```
Xác định luồng
  → Làm rõ yêu cầu (hỏi nếu thiếu context tối thiểu)
  → Khám phá code liên quan (đọc, không sửa)
  → Soạn file plan theo template tương ứng
  → Self-review theo checklist
  → Thông báo và DỪNG chờ người dùng duyệt
  → Triển khai sau khi được approve
  → Kiểm tra cuối
```

---

### Bước 1 — Làm rõ yêu cầu

Nếu thiếu ít nhất một trong các thông tin sau — hỏi **một lần** trước khi
khám phá code:

- Triệu chứng / yêu cầu cụ thể là gì
- Component / feature / module liên quan
- Constraint đặc biệt (performance, security, backward compat)

Nếu người dùng không cung cấp thêm, nêu rõ giả định đã dùng ngay trong
phần đầu file plan.

---

### Bước 2 — Khám phá code

> Chỉ đọc, không sửa. Mục tiêu: hiểu đủ để điền plan chính xác.

Dùng theo thứ tự ưu tiên — dừng khi đã đủ context:

```
find / ls   → Hiểu cấu trúc thư mục liên quan
grep        → Tìm symbol, pattern, nơi sử dụng
Read        → Đọc file cụ thể (chỉ phần cần thiết)
```

- Đọc steering nếu có (`context/steering/*.md`) — lấy coding convention,
  tech stack, cấu trúc thư mục.
- `grep` để xác định file liên quan trước, sau đó mới `Read` — không đọc
  toàn bộ codebase.
- Nếu file dài, chỉ đọc phần liên quan bằng `offset` + `limit`.

---

### Bước 3 — Soạn file plan

Điền đầy đủ template tương ứng với luồng. Không để placeholder chưa điền.

Trước khi trình cho người dùng, self-review theo
`references/plan-quality-checklist.md`. Nếu có mục không pass — sửa file
plan trước, không trình khi chưa sạch.

---

### Bước 4 — Approval gate (bắt buộc)

Sau khi file plan sạch, thông báo:

> _"Đã soạn xong `{đường dẫn file}`. Xem qua và cho tôi biết có thể bắt
> đầu không?"_

**Dừng tại đây** cho đến khi người dùng confirm. Không viết code trước.

Nếu người dùng yêu cầu chỉnh sửa plan → cập nhật file → thông báo lại →
tiếp tục chờ.

---

### Bước 5 — Triển khai

> Chỉ thực hiện sau khi người dùng approve. File plan là nguồn sự thật duy
> nhất — không improvise ngoài plan.

1. Đọc lại file plan một lần trước khi bắt đầu.
2. Làm từng bước theo thứ tự đã ghi.
3. Đánh `- [x]` trong file plan sau mỗi bước hoàn thành.
4. Tại mỗi **Checkpoint**, verify theo điều kiện đã ghi trước khi sang
   bước tiếp theo.
5. Nếu gặp vấn đề hoặc plan không khả thi khi triển khai thực tế: ghi vào
   `Ghi chú` trong file plan và hỏi người dùng — không tự thay đổi
   approach.
6. Nếu phát hiện plan yêu cầu phá steering (naming, stack, folder,
   security): dừng, ghi conflict, hỏi người dùng.
7. Nếu phát hiện scope lớn hơn dự kiến: dừng, hỏi có nên chuyển sang
   aidlc-workflow không.

---

### Bước 6 — Kiểm tra cuối

Sau khi tất cả bước xong, trước khi báo hoàn thành:

1. Rà lại từng bước trong plan — xác nhận đã implement đúng.
2. Chạy lệnh verify cuối nếu plan có ghi (lint, test, build).
3. Nếu có deviation khỏi plan đã approved → thông báo người dùng trước
   khi đóng task.

---

## Luồng 1 — fixbug

**Kích hoạt:** Người dùng báo có bug, lỗi, crash, behavior sai.

**Thu thập thông tin trước khi soạn:**
- Triệu chứng: bug xảy ra như thế nào, khi nào, input/output thực tế
- Môi trường (nếu cần): browser, OS, version
- Spec/feature liên quan: để xác định `{spec}` trong đường dẫn

**Khám phá code:**
- Trace từ triệu chứng → tìm root cause trong code
- Xác định file cần sửa và dòng code cụ thể

**File output:** `{specs_dir}/{spec}/fixbug-{bug}.md`  
**Template:** `templates/fixbug.md`

---

## Luồng 2 — cr (Change Request)

**Kích hoạt:** Thay đổi ≤ 30% logic chức năng đã có, không cần thiết kế lại
toàn bộ.

**Thu thập thông tin trước khi soạn:**
- Yêu cầu thay đổi cụ thể là gì
- Chức năng / component nào bị ảnh hưởng
- Có breaking change với phần khác không

**Khám phá code:**
- Đọc chức năng hiện có để hiểu cấu trúc
- Xác định phạm vi thay đổi — nếu > 30% hoặc cần thay đổi nhiều module,
  gợi ý dùng aidlc-workflow thay thế

**File output:** `{specs_dir}/{spec}/cr-{cr}.md`  
**Template:** `templates/cr.md`

---

## Luồng 3 — quick-spec

**Kích hoạt:** Tính năng mới nhỏ, chưa có spec, không cần luồng đầy đủ.

**Thu thập thông tin trước khi soạn:**
- Tính năng làm gì, cho ai
- Constraint hoặc yêu cầu kỹ thuật đặc biệt
- Tích hợp với phần nào trong hệ thống hiện có

**Khám phá code:**
- Tìm module liên quan, hiểu pattern hiện có
- Xác định chỗ cần thêm code mới

**Giới hạn quick-spec:** Nếu tính năng cần thay đổi schema DB, nhiều module,
hoặc thiết kế API mới phức tạp → gợi ý dùng aidlc-workflow.

**File output:** `{specs_dir}/{spec}/quick-spec.md`  
**Template:** `templates/quick-spec.md`
