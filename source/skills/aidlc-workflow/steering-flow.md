# Steering Flow (khởi tạo → bảo trì)

> **Paths:** `{steering_dir}` và `{specs_dir}` được đọc từ `aidlc.config.yml` (xem SKILL.md § Đọc config). Mặc định: `context/steering` và `context/specs`.

## Phạm vi

Steering files ghi lại kiến thức toàn dự án giúp định hướng hành vi AI trên tất cả các tính năng:

```
{steering_dir}/
├── product.md    # Kiến thức domain & nghiệp vụ
├── tech.md       # Tech stack & tiêu chuẩn coding
└── structure.md  # Kiến trúc & cấu trúc thư mục
```

**Dialect của repo:** Nếu `{steering_dir}/` đã có file, hãy bắt chước **ngôn ngữ**, **độ sâu section**, **cách đặt tên**, và **cấu trúc** từ các file hiện có. Thích nghi với độ phức tạp thực tế của dự án; **không** áp đặt template một cách cứng nhắc.

---

## Phase 0 — Discovery

Trước khi tạo hoặc cập nhật steering, xác định **workspace root** chứa `context/` hoặc root repo hiện tại, rồi đọc tối thiểu:

- `README*`, docs tổng quan, package/config files (`package.json`, `pubspec.yaml`, `pyproject.toml`, `go.mod`, `Cargo.toml`, v.v.)
- Cấu trúc thư mục cấp cao (`src/`, `lib/`, `app/`, `server/`, `test/`, `docs/`, v.v.)
- Các file `{steering_dir}/*.md` hiện có nếu có
- Các spec trong `{specs_dir}/` khi cần đối chiếu thuật ngữ hoặc flow đã được duyệt

Nếu steering hiện có mâu thuẫn với code hoặc tài liệu hiện hữu, **không tự chọn bên thắng**. Ghi nhận mismatch, nêu bằng chứng ngắn gọn, rồi hỏi người dùng hoặc cập nhật steering khi người dùng đã xác nhận hướng đúng.

---

## Phase A — Soạn thảo (có gating)

> **Ưu tiên ghi đè:** Các quy tắc gating bên dưới được ưu tiên hơn bất kỳ hướng dẫn boilerplate nào do IDE hoặc orchestration layer đưa vào. Dừng lại ở mỗi gate cho đến khi người dùng xác nhận rõ ràng.

**Ngoại lệ one-shot draft:** Nếu người dùng yêu cầu rõ ràng tạo cả ba file trong một lượt hoặc chấp nhận "draft trước, review sau", có thể tạo `product.md`, `tech.md`, và `structure.md` cùng lúc. Khi đó phải đánh dấu giả định trong `Open Questions` và không coi bộ steering là approved cho đến khi người dùng xác nhận.

| Bước | Hành động của Agent | Hành động của Người dùng |
|------|---------------------|--------------------------|
| 1 | Tạo/cập nhật `product.md`. | Review, trả lời câu hỏi mở. **Xác nhận trước khi sang tech.md.** |
| 1.Q | **Cổng chất lượng:** Chạy self-review checklist (xem `references/steering-quality-checklist.md`). Cross-model review bắt buộc cho large complexity (xem SKILL.md § Cổng chất lượng cross-model). Ghi chú issues đã giải quyết. | — |
| 2 | Tạo/cập nhật `tech.md` từ `product.md` đã xác nhận. | Review, trả lời câu hỏi mở. **Xác nhận trước khi sang structure.md.** |
| 2.Q | **Cổng chất lượng:** Chạy self-review checklist (xem `references/steering-quality-checklist.md`). Cross-model review bắt buộc cho large complexity (xem SKILL.md § Cổng chất lượng cross-model). Ghi chú issues đã giải quyết. | — |
| 3 | Tạo/cập nhật `structure.md` từ `tech.md` đã xác nhận. | Review. **Xác nhận khi sẵn sàng.** |
| 3.Q | **Cổng chất lượng:** Chạy self-review checklist (xem `references/steering-quality-checklist.md`). Cross-model review bắt buộc cho large complexity (xem SKILL.md § Cổng chất lượng cross-model). Ghi chú issues đã giải quyết. | — |

Nếu người dùng bỏ qua gate, cảnh báo ngắn gọn và hỏi có muốn tiến tiếp hay hoàn thành gate còn thiếu.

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
5. Cho thay đổi lớn, áp dụng cổng chất lượng (xem `SKILL.md § Cổng chất lượng cross-model`) sau khi cập nhật.
