# Steering Flow (khởi tạo → bảo trì)

> **Paths:** `{steering_dir}`, `{spec_dir}`, `{detail_dir}` — xem `shared/conventions.md` § Cấu trúc thư mục spec.

## Phạm vi

Steering files ghi lại kiến thức toàn dự án giúp định hướng hành vi AI trên tất cả các tính năng:

```
{steering_dir}/
├── product.md    # Kiến thức domain & nghiệp vụ
├── tech.md       # Tech stack & tiêu chuẩn coding
└── structure.md  # Kiến trúc & cấu trúc thư mục
```

**Dialect của repo:** Nếu `{steering_dir}/` đã có file, hãy bắt chước **ngôn ngữ**, **độ sâu section**, **cách đặt tên**, và **cấu trúc** từ các file hiện có. Thích nghi với độ phức tạp thực tế của dự án; **không** áp đặt template một cách cứng nhắc.

**Chọn phase** (sau Phase 0 — Discovery):

| Tình huống | Phase |
|------------|-------|
| `{steering_dir}/` chưa có file, hoặc user yêu cầu tạo lại cả bộ | **Phase A** — soạn từng file, có gate |
| Đã có steering, cần cập nhật (thuật ngữ, rule, lệnh, kiến trúc) | **Mode Cập nhật** — chỉ sửa section liên quan |
| Đã có nhưng thiếu một trong ba file | **Phase A** cho file còn thiếu, Mode Cập nhật cho file cần đối chiếu theo |

Kết thúc mọi phase bằng § Thông báo kết quả.

---

## Phase 0 — Discovery

Trước khi tạo hoặc cập nhật steering, xác định **workspace root** (root repo hiện tại), rồi đọc tối thiểu:

- `README*`, docs tổng quan, package/config files (`package.json`, `pubspec.yaml`, `pyproject.toml`, `go.mod`, `Cargo.toml`, v.v.)
- Cấu trúc thư mục cấp cao (`src/`, `lib/`, `app/`, `server/`, `test/`, `docs/`, v.v.)
- Các file `{steering_dir}/*.md` hiện có nếu có
- Các spec trong `{specs_dir}/` khi cần đối chiếu thuật ngữ hoặc flow đã được duyệt

Nếu steering hiện có mâu thuẫn với code hoặc tài liệu hiện hữu, **không tự chọn bên thắng**. Ghi nhận mismatch, nêu bằng chứng ngắn gọn, rồi hỏi người dùng hoặc cập nhật steering khi người dùng đã xác nhận hướng đúng.

---

## Phase A — Soạn thảo (có gating)

> Mỗi bước dưới đây dừng ở gate theo SKILL.md § Nguyên tắc gating.

**Ngoại lệ one-shot draft:** Nếu người dùng yêu cầu rõ ràng tạo cả ba file trong một lượt hoặc chấp nhận "draft trước, review sau", có thể tạo `product.md`, `tech.md`, và `structure.md` cùng lúc. Khi đó phải đánh dấu giả định trong `Open Questions` và không coi bộ steering là approved cho đến khi người dùng xác nhận.

**Perspective:** Trước bước 1, đọc `{perspective_dir}/steering.md` (nếu có) và áp dụng cho cả 3 file theo `shared/conventions.md` § Perspective.

| Bước | Hành động của Agent | Hành động của Người dùng |
|------|---------------------|--------------------------|
| 1 | Tạo/cập nhật `product.md`. | Review, trả lời câu hỏi mở. **Xác nhận trước khi sang tech.md.** |
| 2 | Tạo/cập nhật `tech.md` từ `product.md` đã xác nhận. | Review, trả lời câu hỏi mở. **Xác nhận trước khi sang structure.md.** |
| 3 | Tạo/cập nhật `structure.md` từ `tech.md` đã xác nhận. | Review. **Xác nhận khi sẵn sàng.** |

> **Cổng chất lượng (sau mỗi bước):** Chạy self-review theo `references/cross-model-review.md`, truyền `references/steering-quality-checklist.md` làm checklist. Bắt buộc với large complexity, khuyến nghị với medium. Ghi chú issues đã giải quyết trước khi trình người dùng.

---

### product.md — *cái gì* và *tại sao*

**Mục đích:** Business domain, entities, actors và ngôn ngữ thống nhất mà AI phải dùng. Steering ở mức toàn dự án — không đi vào detail của từng tính năng.

**Template:** `templates/product.md` — nguồn sự thật duy nhất cho cấu trúc section và hướng dẫn từng mục.

**Tiêu chuẩn chất lượng:** Bảng thuật ngữ là chuẩn duy nhất; entity map chỉ có tên, lifecycle state và relationship; global rules (`GBR-XXX`) áp dụng xuyên suốt nhiều feature — không ghi rule chỉ áp dụng cho một feature.

---

### tech.md — *code như thế nào*

**Mục đích:** Stack, tiêu chuẩn coding, forbidden patterns, quy tắc security — ràng buộc cho toàn bộ code.

**Template:** `templates/tech.md` — nguồn sự thật duy nhất cho cấu trúc section và hướng dẫn từng mục.

**Tiêu chuẩn chất lượng:** Ví dụ phải là pattern tổng quát, không phải thiết kế của feature. Forbidden patterns ghi cụ thể — không phải nguyên tắc trừu tượng.

---

### structure.md — *ở đâu*

**Mục đích:** Kiến trúc, cấu trúc thư mục, trách nhiệm module, quy tắc import và dependency direction.

**Template:** `templates/structure.md` — nguồn sự thật duy nhất cho cấu trúc section và hướng dẫn từng mục.

**Tiêu chuẩn chất lượng:** Liệt kê folder skeleton và file infrastructure cốt lõi — không liệt kê file của từng feature. Feature scaffolding là placement pattern, không phải implementation plan; `tasks.md` là source of truth cho công việc cụ thể.

---

## Mode Cập nhật — sửa steering đã có

Dùng khi steering đã tồn tại và cần cập nhật do refactor, tính năng mới, hoặc quyết định team. Sửa tại chỗ, không sinh lại cả file — steering được nạp như project rule cho mọi phiên sau, và spec trỏ vào thuật ngữ / `GBR-XXX` hiện có.

1. **Đọc hiện trạng** — cả ba file, `version` và `status` của từng file.
2. **Xác định thay đổi** — phạm vi **nhỏ** (thêm thuật ngữ/rule/command) hay **lớn** (kiến trúc mới/tái cấu trúc lớn). Phân loại từng điểm: sửa item có sẵn · thêm mới · bỏ. Điểm chưa rõ → hỏi một lượt, hoặc ghi Open Questions.
3. **Sửa tại chỗ** — chỉ section liên quan, giữ nguyên dialect hiện có. Hỏi trước khi xoá nội dung steering.
   - Giữ nguyên số `GBR-XXX`; item mới đánh số nối tiếp; item bỏ giữ số, ghi `[REMOVED] — {lý do}`, không đánh số lại item phía sau.
   - Tăng `version` theo `references/output-conventions.md` §2; `status` về `draft`.
4. **Lan thay đổi** — kiểm tra tính nhất quán giữa `product.md`, `tech.md`, và `structure.md`. Đổi/bỏ thuật ngữ canonical hoặc `GBR-XXX` → grep trong `{specs_dir}/`, liệt kê spec bị ảnh hưởng (không tự sửa spec — sửa spec theo `spec-flow.md` § Mode Cập nhật khi user yêu cầu).
5. **Gate** — trình phần thay đổi và danh sách spec bị ảnh hưởng; dừng theo SKILL.md § Nguyên tắc gating. Thay đổi lớn: chạy self-review theo `references/cross-model-review.md` (truyền `references/steering-quality-checklist.md` làm checklist) trước khi trình.

---

## Thông báo kết quả

Thông báo ngắn sau gate cuối (Phase A hoặc Mode Cập nhật):

1. File đã tạo/sửa và section thay đổi chính. Mode Cập nhật: version mới, spec bị ảnh hưởng cần cập nhật theo.
2. Open Questions còn mở; mismatch steering ↔ code đã ghi nhận ở Phase 0 mà chưa được user chốt.
3. Gợi ý bước tiếp nếu user đang chuẩn bị làm feature: Spec Flow hoặc Quick Flow (`SKILL.md` § Quy trình).
