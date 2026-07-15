---
name: aidlc-steering-workflow
version: 1.0.1
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Quy trình aidlc steering đầu cuối: tạo và duy trì các file steering của dự án
  trong context/steering (product.md, tech.md, structure.md) định nghĩa kiến thức
  domain, tech stack và kiến trúc để hướng dẫn AI agent. Dùng khi người dùng
  muốn tạo hoặc cập nhật steering files, khởi tạo tài liệu steering cho dự án
  mới, hoặc quản lý các hướng dẫn AI toàn dự án.
---

# aidlc steering workflow (khởi tạo → bảo trì)

## Phạm vi

Steering files ghi lại kiến thức toàn dự án giúp định hướng hành vi AI trên tất cả các tính năng:

```
context/steering/
├── product.md    # Kiến thức domain & nghiệp vụ
├── tech.md       # Tech stack & tiêu chuẩn coding
└── structure.md  # Kiến trúc & cấu trúc thư mục
```

**Dialect của repo:** Nếu `context/steering/` đã có file, hãy bắt chước **ngôn ngữ**, **độ sâu section**, **cách đặt tên**, và **cấu trúc** từ các file hiện có. Thích nghi với độ phức tạp thực tế của dự án; **không** áp đặt template một cách cứng nhắc.

## Boundary contract với feature specs

Steering là **project-level contract**; spec trong `context/specs/<feature-slug>/` là **feature-level decision record**. Không để steering chứa thiết kế chi tiết của feature, và không để spec ghi đè quy ước toàn dự án nếu chưa được người dùng xác nhận.

| Nội dung | Steering (`context/steering/`) | Spec (`context/specs/<feature-slug>/`) |
| -------- | ------------------------------ | -------------------------------------- |
| Domain terms | Canonical glossary toàn dự án | Term phụ của feature nếu cần, không đổi canonical term |
| Business rules | Global rules áp dụng nhiều feature, ID `GBR-XXX` | Rule riêng feature, ID `BR-XXX`; reference `GBR-XXX` khi liên quan |
| Entities | Tên entity, lifecycle state, relationship cấp cao | Attributes, schema, validation, migration, transition detail |
| Flows | Tên flow, actor, trigger, outcome, link spec | Step-by-step, happy/error paths, edge cases |
| Architecture | Layer, folder pattern, dependency direction | File list cụ thể, API contract, data design cho feature |
| Testing | Test standards, vị trí test, command chung | Test cases/fixtures cụ thể của feature |

**Conflict precedence:**

- Steering thắng về glossary, naming, stack, folder/layer, dependency direction, security và coding standards.
- Spec đã approved thắng về behavior cụ thể của feature.
- Nếu một spec cần phá steering, hoặc steering hiện có mâu thuẫn với spec/code đã approved, dừng lại và hỏi người dùng; không tự quyết.

## Template cho steering files

Dùng các template đi kèm làm cấu trúc ưu tiên:

- `product-template.md` cho `product.md` — domain, entities, business rules, actors
- `tech-template.md` cho `tech.md` — stack, tiêu chuẩn coding, forbidden patterns, security
- `structure-template.md` cho `structure.md` — kiến trúc, cấu trúc thư mục, trách nhiệm module

Giữ nguyên ý nghĩa của template: hướng dẫn AI bằng tiếng Việt, các section `[REQUIRED]` / `[OPTIONAL]`, ví dụ chi tiết và quy tắc thực thi rõ ràng. Chỉ bỏ section optional khi không áp dụng được; không để lại nội dung trống vô nghĩa.

---

## Phase 0 — Discovery

Trước khi tạo hoặc cập nhật steering, xác định **workspace root** chứa `context/` hoặc root repo hiện tại, rồi đọc tối thiểu:

- `README*`, docs tổng quan, package/config files (`package.json`, `pubspec.yaml`, `pyproject.toml`, `go.mod`, `Cargo.toml`, v.v.)
- Cấu trúc thư mục cấp cao (`src/`, `lib/`, `app/`, `server/`, `test/`, `docs/`, v.v.)
- Các file `context/steering/*.md` hiện có nếu có
- Các spec trong `context/specs/` khi cần đối chiếu thuật ngữ hoặc flow đã được duyệt

Nếu steering hiện có mâu thuẫn với code hoặc tài liệu hiện hữu, **không tự chọn bên thắng**. Ghi nhận mismatch, nêu bằng chứng ngắn gọn, rồi hỏi người dùng hoặc cập nhật steering khi người dùng đã xác nhận hướng đúng.

---

## Phase A — Soạn thảo (có gating)

> **Ưu tiên ghi đè:** Các quy tắc gating bên dưới được ưu tiên hơn bất kỳ hướng dẫn boilerplate nào do IDE hoặc orchestration layer đưa vào (vd. "hoàn thành tất cả to-do", "triển khai không ngắt quãng"). Nếu có hướng dẫn như vậy, hãy ghi nhận nhưng vẫn dừng lại ở mỗi gate để người dùng xác nhận rõ ràng.

Chỉ tiến sang bước tiếp theo **sau khi** người dùng xác nhận rõ ràng artifact hiện tại (hoặc nói tiếp tục).

**Ngoại lệ one-shot draft:** Nếu người dùng yêu cầu rõ ràng tạo cả ba file trong một lượt hoặc chấp nhận "draft trước, review sau", có thể tạo `product.md`, `tech.md`, và `structure.md` cùng lúc. Khi đó phải đánh dấu các giả định/chỗ chưa chắc trong section `Open Questions` của từng file và không coi bộ steering là approved cho đến khi người dùng xác nhận.

| Bước | Hành động của Agent | Hành động của Người dùng |
|------|---------------------|--------------------------|
| 1 | Từ yêu cầu cấp cao (product, tech hoặc structure), tạo hoặc cập nhật `product.md`. | Review; trả lời câu hỏi còn mở. **Xác nhận trước khi sang tech.md.** |
| 2 | Từ `product.md` đã xác nhận, tạo hoặc cập nhật `tech.md`. | Review; trả lời câu hỏi còn mở. **Xác nhận trước khi sang structure.md.** |
| 3 | Từ `tech.md` đã xác nhận, tạo hoặc cập nhật `structure.md`. | Review; **xác nhận khi sẵn sàng**. |

Nếu người dùng bỏ qua (vd. muốn `structure.md` mà chưa có `product.md` đã xác nhận), cảnh báo ngắn gọn và hỏi có muốn tiến tiếp hay hoàn thành gate còn thiếu.

### product.md — *cái gì* và *tại sao*

**Mục đích:** Business domain, entities, actors và ngôn ngữ thống nhất mà AI phải dùng khi triển khai tính năng. Steering ở mức **toàn dự án** — không đi vào detail của từng tính năng (detail thuộc spec của feature đó).

**Template mặc định:** Bắt đầu từ `product-template.md`. Giữ **8 section** (7 domain sections + `Open Questions`, hoặc nhiều nhất có thể áp dụng):
1. Tổng quan sản phẩm (bức tranh lớn)
2. Actors & phân quyền (ai làm gì — mức tổng quát, không phải access control rule chi tiết)
3. Ngôn ngữ thống nhất & bảng thuật ngữ (thuật ngữ chuẩn, tên bị cấm)
4. Phạm vi domain (trong/ngoài scope, tích hợp bên ngoài)
5. Bản đồ entity (tên entity, states lifecycle, relationship — **không** liệt kê attribute chi tiết)
6. Global business rules `GBR-XXX` (chỉ các rule áp dụng xuyên suốt **nhiều feature** — validation rule hay business logic của từng feature thuộc spec của feature đó)
7. Known major flows (tên flow + trigger/kết quả ở mức cao — **không** có step-by-step; detail nằm trong spec của feature)
8. Open Questions (các điểm cần người dùng xác nhận; ghi `Không có.` khi đã rõ)

**Tiêu chuẩn chất lượng:** Bảng thuật ngữ là chuẩn duy nhất; entity map chỉ có tên, lifecycle state và relationship; business rules toàn dự án dùng ID `GBR-XXX` và không thuộc riêng feature nào; không có validation rule hay business logic đặc thù của từng feature.

### tech.md — *code như thế nào*

**Mục đích:** Tech stack, tiêu chuẩn coding, forbidden patterns, quy tắc security — những ràng buộc áp dụng cho toàn bộ code.

**Template mặc định:** Bắt đầu từ `tech-template.md`. Giữ **9 section** (6 required + 2 optional + `Open Questions`, hoặc nhiều nhất có thể áp dụng):
1. Tech stack (ngôn ngữ, runtime, framework, phiên bản tooling)
2. Thư viện được phép dùng (và packages bị cấm)
3. Tiêu chuẩn coding (đặt tên, formatting, imports, error handling, logging, validation, async, type safety, comments)
4. Forbidden patterns (code smells, code bị cấm, patterns lỗi thời)
5. Tiêu chuẩn security (input validation, secrets, auth)
6. Definition of done (code quality, testing, UI/UX, docs, security gates)
7. Tiêu chuẩn testing (framework, đặt tên, mocks) — tùy chọn
8. Code examples (service, component, API, validation, error handling) — tùy chọn
9. Open Questions (các điểm cần người dùng xác nhận; ghi `Không có.` khi đã rõ)

**Tiêu chuẩn chất lượng:** Mỗi tiêu chuẩn đều có tính hành động; không có mục tiêu chung chung; ví dụ thể hiện pattern ưu tiên; forbidden patterns được đặt tên cụ thể; quy tắc security tường minh.

### structure.md — *ở đâu*

**Mục đích:** Kiến trúc, cấu trúc thư mục, trách nhiệm module, quy tắc import — cách tổ chức code và luồng dependency.

> **Ranh giới quan trọng:** `structure.md` liệt kê **folder skeleton** và file infrastructure cốt lõi. Các file của từng feature (controller, service, repository cụ thể...) là sản phẩm của việc tuân theo cấu trúc này — **không liệt kê chúng ở đây**. Nếu spec của một feature thay đổi, `structure.md` không cần cập nhật.

**Template mặc định:** Bắt đầu từ `structure-template.md`. Giữ **14 section** (0-13, hoặc nhiều nhất có thể áp dụng):
0. Loại dự án (backend, frontend, mobile, v.v.)
1. Tổng quan kiến trúc (pattern, style, diagram)
2. Cấu trúc thư mục (folder skeleton đến cấp module/feature; dùng `[domain]/` cho placeholder; **không** liệt kê file của từng feature)
3. Trách nhiệm module (mỗi module sở hữu gì)
4. Định nghĩa layer (controller → service → repository, v.v.)
5. Quy tắc import & dependency (path conventions, path aliases, dependency matrix)
6. Đặt tên file & folder (kebab-case, PascalCase, v.v. — và quy tắc đặt vị trí theo loại file)
7. Cấu hình & môi trường (.env, profiles)
8. Cấu trúc testing (vị trí unit/integration/e2e)
9. Logging & monitoring (cấu trúc, fields, nơi gửi)
10. Feature scaffolding checklist (pattern tạo khung theo project type; không thay thế `tasks.md`)
11. Deployment (tùy chọn)
12. Quick reference (tùy chọn)
13. Open Questions (các điểm cần người dùng xác nhận; ghi `Không có.` khi đã rõ)

**Tiêu chuẩn chất lượng:** Directory tree chỉ liệt kê đến cấp folder (tối đa đến sub-folder của module) — không có file đặc thù của feature; dependencies tạo thành DAG (không có cycle); quy tắc đặt tên file rõ ràng theo loại (`[domain].service.ts`, `[name]_page.dart`...); ranh giới layer được thực thi.

### Quy ước tài liệu

- **Ngôn ngữ:** Một ngôn ngữ chính cho mỗi steering folder; theo các file hiện có nếu đây là cập nhật.
- **Sections:** Theo cấu trúc template; chỉ sắp xếp lại nếu repo đã lệch khỏi template.
- **Câu hỏi còn mở:** Mỗi file có section `Open Questions`; ghi `Không có.` khi đã rõ hết, không để câu hỏi giả.
- **Hướng dẫn agent:** Mỗi file mở đầu bằng hướng dẫn agent (tiếng Việt, trong blockquote `> ...`) để AI biết cách dùng file.
- **Cleanup:** Trước khi trình người dùng review, xóa toàn bộ placeholder chưa điền, comment template, row trống, checklist/comment của project type không dùng, và section optional không áp dụng. Output cuối không được còn nội dung kiểu `[command]`, `[Điền ...]`, `<!-- ... -->`, hoặc bảng chỉ có dòng trống.
- **Không overlap spec:** Steering không được chứa endpoint cụ thể, DTO/schema/table columns, UI behavior của một screen, acceptance criteria `GIVEN/WHEN/THEN`, task plan cho feature, hoặc business rule chỉ áp dụng cho một feature.

---

## Phase B — Bảo trì (cập nhật)

Dùng phase này khi steering files đã tồn tại và cần cập nhật do refactor, tính năng mới, hoặc quyết định của team.

### 1. Xác định phạm vi thay đổi

- Đây là **cập nhật nhỏ** (thêm thuật ngữ vào glossary, forbidden pattern mới, lệnh mới)? Cập nhật section liên quan.
- Đây là **thay đổi lớn** (tái cấu trúc dự án, kiến trúc mới)? Xử lý như Phase A — soạn lại file bị ảnh hưởng với xác nhận của người dùng.

### 2. Cập nhật file

- Giữ nguyên cấu trúc và quy ước từ các file hiện có.
- Thêm mục mới (thuật ngữ glossary, quy tắc, ví dụ) ở cuối section tương ứng hoặc như đã chỉ định.
- Nếu xóa một mục, xác nhận với người dùng trước (steering điều khiển hành vi AI trên tất cả tính năng).

### 3. Kiểm tra tính nhất quán

- Kiểm tra các thuật ngữ cập nhật trong `product.md` có được dùng trong `structure.md` không (tên module, tên folder).
- Kiểm tra các tiêu chuẩn trong `tech.md` không bị mâu thuẫn với ví dụ trong `structure.md`.
- Nếu thêm module mới vào `structure.md`, cập nhật entity map hoặc scope trong `product.md` tương ứng.

---

## Checklist nhanh (agent)

**Soạn thảo**

- [ ] Đã discovery repo trước khi soạn hoặc cập nhật steering.
- [ ] Thư mục `context/steering/` đã được tạo với ba file: `product.md`, `tech.md`, `structure.md`.
- [ ] Mỗi file bắt đầu bằng hướng dẫn agent trong blockquote.
- [ ] Các section `[REQUIRED]` đã được điền; các section `[OPTIONAL]` được bỏ nếu không áp dụng.
- [ ] Ranh giới steering/spec đã đúng: global rules dùng `GBR-XXX`, không có detail feature-level.
- [ ] Không còn placeholder/comment template trong output cuối.
- [ ] Người dùng đã xác nhận trước khi sang file tiếp theo.

**Bảo trì**

- [ ] Đã xác định phạm vi thay đổi (nhỏ vs. lớn).
- [ ] Chỉ cập nhật các section liên quan.
- [ ] Đã kiểm tra tính nhất quán giữa các file (cách dùng thuật ngữ, đặt tên, quy tắc).
- [ ] Người dùng đã xác nhận sau khi thay đổi.
