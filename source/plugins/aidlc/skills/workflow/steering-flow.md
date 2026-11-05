# Steering Flow (khởi tạo → bảo trì)

> **Paths:** `{steering_dir}`, `{spec_dir}`, `{detail_dir}` — xem `shared/config.md` § Cấu trúc thư mục spec.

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
| Đã có steering, cần cập nhật (thuật ngữ, rule, lệnh, kiến trúc) | **Phase B** — chỉ sửa section liên quan |
| Đã có nhưng thiếu một trong ba file | **Phase A** cho file còn thiếu, Phase B cho file cần đối chiếu theo |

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

**Perspective:** Trước bước 1, đọc `{perspective_dir}/steering.md` (nếu có) và áp dụng cho cả 3 file theo `shared/config.md` § Perspective.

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

## Phase B — Bảo trì

Dùng khi steering đã tồn tại và cần cập nhật do refactor, tính năng mới, hoặc quyết định team.

1. Xác định phạm vi: **nhỏ** (thêm thuật ngữ/rule/command) hay **lớn** (kiến trúc mới/tái cấu trúc lớn).
2. Chỉ cập nhật sections liên quan; giữ nguyên dialect hiện có.
3. Hỏi trước khi xóa nội dung steering.
4. Kiểm tra tính nhất quán giữa `product.md`, `tech.md`, và `structure.md`.
5. Cho thay đổi lớn, chạy self-review theo `references/cross-model-review.md` (truyền `references/steering-quality-checklist.md` làm checklist) sau khi cập nhật.

---

## Thông báo kết quả

Thông báo ngắn sau gate cuối (Phase A) hoặc sau khi cập nhật xong (Phase B):

1. File đã tạo/sửa và section thay đổi chính.
2. Open Questions còn mở; mismatch steering ↔ code đã ghi nhận ở Phase 0 mà chưa được user chốt.
3. Gợi ý bước tiếp nếu user đang chuẩn bị làm feature: Spec Flow hoặc Quick Flow (`SKILL.md` § Điều hướng flow).
