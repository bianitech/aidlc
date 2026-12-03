# Steering Flow (khởi tạo → bảo trì)

> **Paths:** `{steering_dir}`, `{project_steering_dir}`, `{spec_dir}`, `{detail_dir}` — xem `shared/conventions.md` § Cấu trúc thư mục steering, § Cấu trúc thư mục spec.

## Phạm vi

Steering files ghi lại kiến thức xuyên feature giúp định hướng hành vi AI. Một bộ tài liệu có thể phục vụ nhiều project, nên steering chia hai tầng:

```
{steering_dir}/
├── overview.md        # Toàn hệ thống — dưới 100 dòng
└── {project}/         # = {project_steering_dir}, một thư mục cho mỗi project
    ├── product.md     # Điểm vào: domain & nghiệp vụ + bản đồ steering (Section 0)
    ├── tech.md        # Tech stack & tiêu chuẩn coding — đọc khi cần
    ├── structure.md   # Kiến trúc & cấu trúc thư mục — đọc khi cần
    └── details/       # Tùy chọn: steering cho case cụ thể (§ Steering chi tiết) — đọc khi cần
```

**Điểm vào là `product.md`:** `tech.md`, `structure.md` và `details/` là các phần tách ra từ `product.md`. Agent luôn đọc `overview.md` + `product.md`; file khác chỉ đọc khi việc đang làm khớp cột "Khi nào đọc" ở `product.md` Section 0 (Bản đồ steering). Bảng này phải liệt kê đủ mọi file steering của project.

**Phạm vi nội dung:** Đúng cho mọi project (hoặc là quan hệ giữa các project) → `overview.md`. Chỉ đúng cho một project → `{project}/`. Không chép cùng nội dung vào nhiều `{project}/` — nếu nhiều project dùng chung, đưa lên `overview.md` dạng một dòng.

**Dialect của repo:** Nếu `{steering_dir}/` đã có file, hãy bắt chước **ngôn ngữ**, **độ sâu section**, **cách đặt tên**, và **cấu trúc** từ các file hiện có. Thích nghi với độ phức tạp thực tế của dự án; **không** áp đặt template một cách cứng nhắc.

**Chọn phase** (sau Phase 0 — Discovery):

| Tình huống | Phase |
|------------|-------|
| `{steering_dir}/` chưa có file, hoặc user yêu cầu tạo lại cả bộ | **Phase A** — `overview.md` rồi từng project, có gate |
| Thêm project mới vào hệ thống đã có `overview.md` | **Phase A** cho `{project}/` + **Mode Cập nhật** `overview.md` (danh sách project, quan hệ) |
| Đã có steering, cần cập nhật (thuật ngữ, rule, lệnh, kiến trúc) | **Mode Cập nhật** — chỉ sửa section liên quan |
| Đã có nhưng thiếu file (`overview.md` hoặc một trong ba file của project) | **Phase A** cho file còn thiếu, Mode Cập nhật cho file cần đối chiếu theo |
| Steering cũ dạng phẳng (`product.md`, `tech.md`, `structure.md` ngay trong `{steering_dir}/` hoặc `docs/steering/`) | Hỏi user tên project → chuyển 3 file vào `{project}/`, rồi Phase A cho `overview.md`. Chỉ di chuyển file khi user xác nhận |

Kết thúc mọi phase bằng § Thông báo kết quả.

---

## Khái quát hóa — tiêu chí quan trọng nhất

Steering mô tả **quy luật**, không mô tả **hiện trạng từng case**. Phép thử: triển khai một feature mới theo đúng steering thì steering **vẫn đúng mà không phải bổ sung**. Feature mới buộc phải sửa steering để có chỗ đứng → steering chưa khái quát hóa, viết lại ở mức quy luật.

- **Viết bằng pattern, không liệt kê:** mô tả loại thành phần (feature module, shared, core, layer…), vai trò, quy tắc đặt tên, chiều dependency. Không liệt kê từng feature, module, màn hình, file đang có. Dùng placeholder (`[feature]/`, `[domain]/`); tên thật chỉ dùng làm ví dụ minh họa cho một quy luật.
- **Cấu trúc source code nhìn tổng thể, dài hạn:** phải trả lời được "thêm feature / module / loại thành phần mới thì đặt ở đâu, được phụ thuộc vào gì" — kể cả loại chưa xuất hiện trong code hiện tại. Không mô tả cấu trúc dựa trên các case đang có.
- **Suy quy luật từ code, không chép code:** đọc nhiều case để rút ra điểm chung. Case lệch quy luật không được nâng thành quy luật: ngoại lệ có chủ đích → § Steering chi tiết; nghi là nợ kỹ thuật → Open Questions.
- **Code chưa có pattern rõ hoặc chưa nhất quán:** đề xuất quy luật theo hướng mở rộng, ghi giả định vào Open Questions để user chốt.

### Steering chi tiết — `{project_steering_dir}/details/`

Case cụ thể nhưng là hướng dẫn quan trọng (thiếu thì AI làm sai) — vd. cơ chế đặc thù của một module, tích hợp hệ thống ngoài, ngoại lệ có chủ đích so với quy luật — tách thành file riêng trong `details/`, không đưa vào file chính.

- Một file một chủ đề, tên kebab-case theo chủ đề (vd. `payment-gateway.md`). Frontmatter như file steering chính; `description` nêu rõ khi nào cần đọc.
- Danh mục tăng theo số feature (entity, flow, code mẫu…) hoặc chi tiết vận hành (deployment) cũng thuộc `details/`, không để ở file chính. Template sẵn trong `templates/details/`: `entity-map.md`, `core-flows.md`, `code-examples.md`, `deployment.md` — chỉ tạo file khi project có nội dung tương ứng.
- Mỗi file được liệt kê ở `product.md` Section 0 (file + nội dung + khi nào đọc); file chính chỉ trỏ tới, không chép nội dung.
- Nội dung `details/` không mâu thuẫn quy luật ở file chính; ngoại lệ ghi rõ là ngoại lệ, kèm lý do.
- Không dùng `details/` cho chi tiết của một feature (endpoint, DTO, file list, thứ tự task) — phần đó thuộc spec.

---

## Phase 0 — Discovery

Trước khi tạo hoặc cập nhật steering, xác định **workspace root** (root repo hiện tại) và **project** đang làm:

- Danh sách project: lấy từ `overview.md` nếu đã có; chưa có → suy từ cấu trúc workspace (mỗi app/service có package/config riêng là một project) rồi hỏi user xác nhận tên (kebab-case, không chứa `_`) và đường dẫn code của từng project. Code nằm ngoài workspace → hỏi đường dẫn; không đọc được → ghi Open Questions.
- `{project}` cần soạn/cập nhật: theo `shared/conventions.md` § Xác định `{project}`. Thay đổi chỉ ở `overview.md` thì không cần `{project}`.

Rồi đọc tối thiểu, **trong đường dẫn code của project** đang làm (soạn `overview.md` → đọc lướt từng project):

- `README*`, docs tổng quan, package/config files (`package.json`, `pubspec.yaml`, `pyproject.toml`, `go.mod`, `Cargo.toml`, v.v.)
- Cấu trúc thư mục cấp cao (`src/`, `lib/`, `app/`, `server/`, `test/`, `docs/`, v.v.)
- `{steering_dir}/overview.md`, `{project_steering_dir}/*.md` và `{project_steering_dir}/details/*.md` hiện có nếu có
- Các spec trong `{specs_dir}/` khi cần đối chiếu thuật ngữ hoặc flow đã được duyệt

Nếu steering hiện có mâu thuẫn với code hoặc tài liệu hiện hữu, **không tự chọn bên thắng**. Ghi nhận mismatch, nêu bằng chứng ngắn gọn, rồi hỏi người dùng hoặc cập nhật steering khi người dùng đã xác nhận hướng đúng.

---

## Phase A — Soạn thảo (có gating)

> Mỗi bước dưới đây dừng ở gate theo SKILL.md § Nguyên tắc gating.

**Ngoại lệ one-shot draft:** Nếu người dùng yêu cầu rõ ràng tạo cả ba file trong một lượt hoặc chấp nhận "draft trước, review sau", có thể tạo `product.md`, `tech.md`, và `structure.md` cùng lúc. Khi đó phải đánh dấu giả định trong `Open Questions` và không coi bộ steering là approved cho đến khi người dùng xác nhận.

**Perspective:** Trước bước 0, đọc `{perspective_dir}/steering.md` (nếu có) và áp dụng cho mọi file steering theo `shared/conventions.md` § Perspective.

**Góc nhìn và người đọc:**
- Viết ở góc nhìn: tech lead / architect mô tả hiện trạng (`overview.md`, `tech.md`, `structure.md`); BA / PO mô tả nghiệp vụ (`product.md`).
- Người đọc chính: dev. Phụ: AI agent, tech lead project khác, QA.
- Dùng để: nắm hệ thống, nghiệp vụ và quy ước để code đúng chuẩn dự án.
- Đã biết: dev mới vào dự án — biết stack; chưa biết domain, kiến trúc và quy ước của dự án.
- Mỗi quy ước kèm lý do ngắn. Quy tắc phải cụ thể và kiểm tra được, vì AI agent cũng áp dụng.

| Bước | Hành động của Agent | Hành động của Người dùng |
|------|---------------------|--------------------------|
| 0 | Tạo/cập nhật `{steering_dir}/overview.md` (bỏ qua nếu đã có và không cần sửa). | Review danh sách project, quan hệ. **Xác nhận trước khi sang project.** |
| 1 | Tạo/cập nhật `{project_steering_dir}/product.md`. | Review, trả lời câu hỏi mở. **Xác nhận trước khi sang tech.md.** |
| 2 | Tạo/cập nhật `{project_steering_dir}/tech.md` từ `product.md` đã xác nhận. | Review, trả lời câu hỏi mở. **Xác nhận trước khi sang structure.md.** |
| 3 | Tạo/cập nhật `{project_steering_dir}/structure.md` từ `tech.md` đã xác nhận. | Review. **Xác nhận khi sẵn sàng.** |

Nhiều project → lặp bước 1–3 cho từng project, theo thứ tự trong `overview.md` trừ khi user chỉ định khác.

Bước nào có case cần tách theo § Steering chi tiết → tạo file `details/` trong cùng bước, trình cùng file chính, và thêm dòng vào `product.md` Section 0.

> **Cổng chất lượng (sau mỗi bước):** Chạy self-review theo `references/cross-model-review.md`, truyền `references/steering-quality-checklist.md` làm checklist. Bắt buộc với large complexity, khuyến nghị với medium. Ghi chú issues đã giải quyết trước khi trình người dùng.

---

### overview.md — *bức tranh tổng*

**Mục đích:** Cho AI biết hệ thống có những project nào, mỗi project làm gì, nằm ở đâu, nói chuyện với nhau ra sao — đủ để chọn đúng `{project}/` mà đọc tiếp.

**Template:** `templates/overview.md`.

**Tiêu chuẩn chất lượng:** **Dưới 100 dòng** tính cả frontmatter — vượt thì đưa chi tiết xuống `{project}/`, không cắt bớt danh sách project. Chỉ chứa nội dung đúng cho nhiều project hoặc mô tả quan hệ giữa chúng: không stack chi tiết, cây thư mục, coding standards hay entity map của riêng một project.

---

### product.md — *cái gì* và *tại sao*

**Mục đích:** Điểm vào steering của project (Section 0 — Bản đồ steering) và business domain, actors, ngôn ngữ thống nhất mà AI phải dùng trong project. Steering ở mức project — không đi vào detail của từng tính năng. Thuật ngữ và `GBR-XXX` đã có ở `overview.md` thì trỏ tới, không định nghĩa lại.

**Template:** `templates/product.md` — nguồn sự thật duy nhất cho cấu trúc section và hướng dẫn từng mục.

**Tiêu chuẩn chất lượng:** Bản đồ steering liệt kê đủ mọi file steering khác của project; bảng thuật ngữ là chuẩn duy nhất, chỉ chứa thuật ngữ cốt lõi; entity map, core flow (nếu có) nằm ở `details/`; global rules (`GBR-XXX`) áp dụng xuyên suốt nhiều feature — không ghi rule chỉ áp dụng cho một feature.

---

### tech.md — *code như thế nào*

**Mục đích:** Stack, tiêu chuẩn coding, forbidden patterns, quy tắc security — ràng buộc cho toàn bộ code.

**Template:** `templates/tech.md` — nguồn sự thật duy nhất cho cấu trúc section và hướng dẫn từng mục.

**Tiêu chuẩn chất lượng:** Ví dụ phải là pattern tổng quát, không phải thiết kế của feature. Forbidden patterns ghi cụ thể — không phải nguyên tắc trừu tượng.

---

### structure.md — *ở đâu*

**Mục đích:** Kiến trúc, cấu trúc thư mục, trách nhiệm module, quy tắc import và dependency direction.

**Template:** `templates/structure.md` — nguồn sự thật duy nhất cho cấu trúc section và hướng dẫn từng mục.

**Tiêu chuẩn chất lượng:** Đạt § Khái quát hóa — đây là file dễ sa vào chi tiết nhất. Mô tả cấu trúc bằng loại module / layer / placeholder và quy tắc đặt file, không liệt kê module hay feature đang có; chỉ liệt kê file infrastructure cốt lõi. Feature scaffolding là placement pattern, không phải implementation plan; `tasks.md` là source of truth cho công việc cụ thể.

---

## Mode Cập nhật — sửa steering đã có

Dùng khi steering đã tồn tại và cần cập nhật do refactor, tính năng mới, hoặc quyết định team. Sửa tại chỗ, không sinh lại cả file — steering được nạp như project rule cho mọi phiên sau, và spec trỏ vào thuật ngữ / `GBR-XXX` hiện có.

1. **Đọc hiện trạng** — `overview.md` và cả ba file của `{project}` liên quan, `version` và `status` của từng file. Xác định thay đổi thuộc `overview.md` hay `{project}/` theo § Phạm vi.
2. **Xác định thay đổi** — phạm vi **nhỏ** (thêm thuật ngữ/rule/command) hay **lớn** (kiến trúc mới/tái cấu trúc lớn). Phân loại từng điểm: sửa item có sẵn · thêm mới · bỏ. Điểm chưa rõ → hỏi một lượt, hoặc ghi Open Questions.
   - Cần sửa steering vì có feature mới → xét lại § Khái quát hóa: ưu tiên nâng quy luật cho bao được feature đó, không thêm case vào file chính. Case quan trọng cần ghi riêng → § Steering chi tiết.
   - Thêm/bỏ/đổi tên file `details/` → cập nhật `product.md` Section 0 cùng lượt.
3. **Sửa tại chỗ** — chỉ section liên quan, giữ nguyên dialect hiện có. Hỏi trước khi xoá nội dung steering.
   - Giữ nguyên số `GBR-XXX`; item mới đánh số nối tiếp; item bỏ giữ số, ghi `[REMOVED] — {lý do}`, không đánh số lại item phía sau.
   - Tăng `version` theo `references/output-conventions.md` §2; `status` về `draft`.
4. **Lan thay đổi** — kiểm tra tính nhất quán giữa `product.md`, `tech.md`, `structure.md` của project, và với `overview.md` (danh sách project, quan hệ, thuật ngữ chung). Sửa `overview.md` → kiểm tra các `{project}/` có trỏ tới phần bị đổi. Sửa xong `overview.md` vẫn phải dưới 100 dòng. Đổi/bỏ thuật ngữ canonical hoặc `GBR-XXX` → grep trong `{specs_dir}/`, liệt kê spec bị ảnh hưởng (không tự sửa spec — sửa spec theo `spec-flow.md` § Mode Cập nhật khi user yêu cầu).
5. **Gate** — trình phần thay đổi và danh sách spec bị ảnh hưởng; dừng theo SKILL.md § Nguyên tắc gating. Thay đổi lớn: chạy self-review theo `references/cross-model-review.md` (truyền `references/steering-quality-checklist.md` làm checklist) trước khi trình.

---

## Thông báo kết quả

Thông báo ngắn sau gate cuối (Phase A hoặc Mode Cập nhật):

1. File đã tạo/sửa và section thay đổi chính. Mode Cập nhật: version mới, spec bị ảnh hưởng cần cập nhật theo.
2. Open Questions còn mở; mismatch steering ↔ code đã ghi nhận ở Phase 0 mà chưa được user chốt.
3. Gợi ý bước tiếp nếu user đang chuẩn bị làm feature: Spec Flow hoặc Quick Flow (`SKILL.md` § Quy trình).
