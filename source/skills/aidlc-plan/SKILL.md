---
name: aidlc-plan
version: 3.0.0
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
  → Thu thập thông tin còn thiếu (hỏi nếu cần)
  → Khám phá code liên quan
  → Soạn file plan theo template tương ứng
  → Thông báo và DỪNG chờ người dùng duyệt
  → Triển khai sau khi được approve
```

### Khám phá code

Trước khi soạn file, đọc code liên quan:
- Đọc steering nếu có (`context/steering/*.md`)
- Tìm file liên quan bằng `grep` trước, sau đó mới `Read`
- Với fixbug: tìm chỗ xảy ra bug, trace nguyên nhân
- Với CR/quick-spec: tìm module liên quan, hiểu cấu trúc hiện có

### Approval gate

Sau khi tạo xong file, thông báo:

> _"Đã soạn xong `{đường dẫn file}`. Xem qua và cho tôi biết có thể bắt đầu không?"_

**Dừng tại đây** cho đến khi người dùng confirm. Không viết code trước.

### Triển khai

- Làm từng bước theo thứ tự trong file
- Đánh `[x]` sau mỗi bước hoàn thành
- Ghi vào `Ghi chú` nếu phải làm khác plan — không tự đổi approach
- Nếu phát hiện scope lớn hơn dự kiến: dừng, hỏi có nên chuyển sang
  aidlc-workflow không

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
- Xác định phạm vi thay đổi — nếu > 30% hoặc cần thay đổi nhiều module, gợi ý dùng aidlc-workflow thay thế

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
