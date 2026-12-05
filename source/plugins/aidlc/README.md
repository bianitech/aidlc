# aidlc — AI Development Lifecycle cho Claude Code

Plugin giúp Claude làm việc theo quy trình có tài liệu: hiểu dự án (steering) → đặc tả (SRS/BD) → thiết kế và chia task cho từng team → code → test case → review. Mọi tài liệu của một tính năng nằm chung một thư mục, nên BA, dev, tester và tech lead cùng đọc một nguồn.

| Skill | Lệnh | Dùng khi |
|-------|------|----------|
| `develop` | `/aidlc:develop` | Tạo steering; viết requirements → design → tasks rồi code; fix bug, change request, tính năng nhỏ |
| `spec` | `/aidlc:spec` | Viết SRS, BD cho màn hình/chức năng; xuất DOCX |
| `testcase` | `/aidlc:testcase` | Sinh test case từ SRS/BD/requirements; xuất Excel |
| `review` | `/aidlc:review` | Review code, sinh report có checklist cho dev và tech lead |
| `retro` | `/aidlc:retro` | Cập nhật perspective từ retro log (log tự ghi khi bạn sửa output của Claude); ghi feedback cho plugin owner |

Không bắt buộc gõ lệnh: nói tự nhiên ("viết SRS cho màn hình đăng nhập", "review code vừa sửa") thì Claude tự chọn skill phù hợp.

---

## 1. Cài đặt

**Yêu cầu**

- Node.js (hook của plugin chạy bằng Node).
- Python 3 — chỉ cần khi xuất file:
  - DOCX (SRS/BD): `pip install python-docx`
  - Excel (test case): `pip install openpyxl`
  - Đánh dấu wireframe HTML: `pip install beautifulsoup4`

### Chạy thử, không cài (một phiên)

`--plugin-dir` nhận thư mục gốc của plugin (thư mục chứa `.claude-plugin/plugin.json`), không nhận git URL:

```bash
# Bản tiếng Việt
claude --plugin-dir <ai-skills>/source/plugins/aidlc

# Bản tiếng Anh
claude --plugin-dir <ai-skills>/dict/claude/plugins/aidlc
```

### Cài ở scope project (CLI và VS Code extension)

Repo `ai-skills` là một marketplace tên `ai-skills` (khai báo ở `.claude-plugin/marketplace.json`, plugin lấy từ `dict/claude/plugins/aidlc`). Chọn một trong hai cách.

**Cách 1: dòng lệnh.** Chạy trong terminal, tại thư mục gốc của dự án cần dùng plugin:

```bash
claude plugin marketplace add <git-url-hoặc-đường-dẫn-tới-ai-skills> --scope project
claude plugin install aidlc@ai-skills --scope project
```

**Cách 2: giao diện.** Mở dự án cần dùng plugin, rồi:

1. Mở trình quản lý plugin (Manage Plugins, hoặc gõ `/plugins` trong phiên Claude).
2. Ở tab **Marketplaces**, thêm marketplace với giá trị là đường dẫn tới thư mục chứa `.claude-plugin/` (thư mục gốc repo `ai-skills`), hoặc git URL của repo.
3. Ở tab **Plugins**, chọn plugin `aidlc`, bấm **Install** và chọn scope **project**.

- Cấu hình được ghi vào `.claude/settings.json` của dự án. Commit file này để cả team dùng chung.
- Nên dùng git URL cho team. Đường dẫn local chỉ chạy được trên máy có đúng đường dẫn đó.
- Chỉ muốn dùng riêng cho bạn trong dự án này: thay `--scope project` bằng `--scope local` (ghi vào `.claude/settings.local.json`).
- Cài bằng terminal khi đang mở phiên Claude: gõ `/reload-plugins` để nạp plugin, không cần khởi động lại.
- Cập nhật khi plugin có bản mới: `claude plugin marketplace update ai-skills`. Marketplace thêm từ đường dẫn local được đọc tại chỗ, nên thay đổi có hiệu lực ở phiên sau hoặc sau `/reload-plugins`.

### Sau khi cài

Gõ `/aidlc:` để thấy 5 lệnh. Gõ `/hooks` để xác nhận hook của plugin đã được nạp.

---

## 2. Bắt đầu nhanh

1. **(Tuỳ chọn) Tạo config.** Copy [`shared/aidlc.config.yml`](shared/aidlc.config.yml) vào project root, chỉ giữ key cần đổi. Không có file → dùng mặc định.
2. **Tạo steering cho dự án** (một lần, cập nhật khi dự án thay đổi):
   ```text
   /aidlc:develop tạo steering cho dự án này
   ```
   Claude phân tích code/README, soạn lần lượt `product.md` → `tech.md` → `structure.md` ở mức quy luật (case cụ thể tách vào `details/`), dừng chờ bạn duyệt từng file.
3. **Làm tính năng đầu tiên** — xem [mục 5](#5-quy-trình-điển-hình).

---

## 3. Cấu hình — `aidlc.config.yml`

Đặt ở project root. Mọi đường dẫn tính từ project root.

| Key | Mặc định | Ý nghĩa |
|-----|----------|---------|
| `specs_dir` | `docs/specs` | Gốc chứa toàn bộ spec |
| `steering_dir` | `docs/steerings` | Steering: `overview.md` (toàn hệ thống, dưới 100 dòng) + `{project}/` (`product.md` là điểm vào, `tech.md`, `structure.md`, tùy chọn `details/`) |
| `template_dir` | `docs/templates` | Template của dự án: `testcase.xlsx` (export Excel), `testcase.md` (cấu trúc file test case) |
| `perspective_dir` | `docs/perspectives` | File quan điểm của dự án (xem [mục 6](#6-perspective--quan-điểm-của-dự-án)) |
| `retro_dir` | `docs/retro` | Retro log và feedback cho plugin owner (xem [mục 6.1](#61-retro--tự-cập-nhật-perspective)) |

Ví dụ chỉ đổi thư mục spec:

```yaml
specs_dir: specs
```

---

## 4. Cấu trúc thư mục spec

Mỗi tính năng là một thư mục spec. Tài liệu nghiệp vụ dùng chung ở tầng spec; thiết kế và triển khai tách theo **detail**.

```
{specs_dir}/
└── article-management/                  # một spec = một tính năng
    ├── SRS.md                           # dùng chung cho mọi team   (aidlc:spec)
    ├── BD.md                            # dùng chung cho mọi team   (aidlc:spec)
    ├── wireframes/
    ├── testcases/                       #                            (aidlc:testcase)
    └── details/
        ├── web/                         # một detail = một bộ triển khai
        │   ├── requirements.md          #                            (aidlc:develop)
        │   ├── design.md                # tương đương TDD / Detailed Design
        │   ├── tasks.md
        │   ├── plan.md                  # quick flow: tính năng nhỏ
        │   ├── fixbug_{bug}.md          # quick flow: fix bug
        │   ├── cr_{cr}.md               # quick flow: change request
        │   └── reviews/
        │       └── report-{task}-YYMMDD-HHmm.md   #                  (aidlc:review)
        ├── android/
        └── api_comment/
```

**Đặt tên detail:** `{project}` hoặc `{project}_{subspec}`. `{project}` trùng tên thư mục steering của project (`{steering_dir}/{project}/`), Claude dựa vào đó để đọc đúng steering.

- Một team làm cả tính năng → `web`, `android`, `api`.
- Một team chia tính năng thành nhiều đợt → thêm `_{subspec}`: `api_post`, `api_comment`.

**Quy tắc chung**

- Mọi tài liệu (kể cả test case, review, fix bug) luôn thuộc một spec. Bạn không nêu tên thì Claude tìm spec phù hợp, không có thì tạo spec mới và báo tên.
- Chưa nêu detail: spec chỉ có một detail thì dùng luôn; có nhiều thì Claude hỏi; chưa có thì Claude đề xuất tên để bạn xác nhận.
- Dự án không làm SRS/BD vẫn dùng được: `requirements.md` được viết thẳng trong detail.
- Có SRS: `requirements.md` của từng detail trích BR/FR từ SRS (giữ ID để truy vết). Detail được thêm yêu cầu kỹ thuật riêng của project; Claude đánh dấu các mục này để dev báo team cập nhật SRS.

---

## 5. Quy trình điển hình

### 5.1. Tính năng mới, nhiều team

```text
/aidlc:spec viết SRS cho chức năng quản lý bài viết, wireframe ở designs/article/
/aidlc:spec viết BD cho article-management
```

Sau khi SRS/BD được duyệt, mỗi team chạy cho detail của mình:

```text
/aidlc:develop tạo spec cho article-management, detail android
```

Claude soạn `requirements.md` → `design.md` → `tasks.md`, **dừng ở mỗi bước chờ bạn xác nhận**. Sau đó:

```text
/aidlc:develop triển khai tasks của article-management/android
```

### 5.2. Fix bug, change request, tính năng nhỏ (Quick Flow)

```text
fix bug: không lưu được bài viết khi tiêu đề có emoji
```

Claude soạn một file duy nhất (`fixbug_{bug}.md`, `cr_{cr}.md` hoặc `plan.md`) trong detail tương ứng, chờ bạn duyệt rồi mới code. Nếu phạm vi thực tế lớn hơn dự kiến, Claude đề xuất chuyển sang luồng spec đầy đủ.

Thay đổi rất nhỏ (đổi text, sửa một điều kiện rõ ràng) → Claude sửa thẳng, không tạo file.

### 5.3. Test case

```text
/aidlc:testcase viết test case cho article-management
/aidlc:testcase xuất excel test case article-management
```

Claude đọc theo thứ tự `SRS.md` → `BD.md` → `details/*/requirements.md`, ghi vào `{spec}/testcases/{name}.md` (sửa trực tiếp khi cập nhật; file Excel xuất ra là `{name}-{version}.xlsx`). Cách chia file (cả spec, theo detail, theo nhóm nghiệp vụ) do Claude chọn theo yêu cầu và báo lại. Có `{template_dir}/testcase.xlsx` thì Excel xuất theo mẫu đó.

### 5.4. Review

```text
/aidlc:review review code vừa làm cho article-management/web
```

Report gồm 3 phần: **Code Review** (lỗi AI tìm thấy), **Domain Review** (checklist cho dev tự kiểm), **Architecture Review** (checklist góc nhìn hệ thống cho tech lead, hoặc dev khi không dùng MR). Fix xong, nói "review lại" → Claude cập nhật đúng report đó và giữ lịch sử từng lần. Phân tích phạm vi ảnh hưởng tắt mặc định; bật bằng `review_impact_analysis: true` trong `aidlc.config.yml`. Tên file theo phạm vi review:

| Phạm vi | Tên file |
|---------|----------|
| Một chức năng | `report-{tên-chức-năng}-YYMMDD-HHmm.md` |
| Toàn bộ detail | `report-full-...` |
| Theo `plan.md` | `report-plan-...` |
| Theo CR / fix bug | `report-cr-{cr}-...` / `report-fixbug-{bug}-...` |

Nên review trong **một phiên mới**: phiên vừa viết code thường khó thấy lỗi của chính nó.

---

## 6. Perspective — quan điểm của dự án

Perspective là ghi chú của team về **cách làm** từng loại tài liệu: tập trung vào đâu, mức chi tiết, thuật ngữ, lỗi hay gặp. Claude đọc file tương ứng ngay trước khi soạn tài liệu đó. Không có file → bỏ qua.

Ngoài `retro` (mục 6.1), skill có thể tự ghi perspective khi cần và luôn báo bạn nội dung đã ghi. Ví dụ: `develop` lưu bộ từ khóa EARS đã dịch (KHI, PHẢI...) vào `spec/requirements.md` để các tài liệu requirement không phải tiếng Anh dùng thống nhất.

| File trong `{perspective_dir}/` | Áp dụng cho |
|---------------------------------|-------------|
| `steering.md` | `overview.md`, `product.md`, `tech.md`, `structure.md` |
| `SRS.md`, `BD.md` | SRS, BD |
| `spec/requirements.md`, `spec/design.md`, `spec/task.md` | requirements, design, tasks |
| `spec/plan.md`, `spec/cr.md`, `spec/fixbug.md` | Quick Flow |
| `testcase.md` | Test case |
| `review.md` | Review report |

**Thứ tự ưu tiên khi mâu thuẫn:** yêu cầu của bạn trong phiên → quy tắc bắt buộc của skill (format, template, gate) → SRS/BD/requirements/steering → perspective → hướng dẫn mặc định của skill.

Perspective không phải nguồn yêu cầu nghiệp vụ: Claude không thêm/bớt requirement dựa trên perspective.

Ví dụ `docs/perspectives/review.md`:

```markdown
- Ưu tiên kiểm tra phân quyền ở mọi API thay đổi dữ liệu.
- Query trong vòng lặp luôn là ❌ Required.
- Checklist bổ sung:
  - [ ] Log không chứa số điện thoại, email người dùng.
```

### 6.1. Retro — tự cập nhật perspective

Khi bạn sửa, chê hoặc bắt làm lại output (tài liệu, code) của skill aidlc, Claude tự ghi một retro log vào `{retro_dir}/{ngày}-{session}.yml` mà không hỏi lại. Mỗi issue trong log có nguyên nhân, bài học, và đích cần đưa bài học tới:

| Nguyên nhân | Đích |
|-------------|------|
| Cách làm riêng của dự án | File perspective tương ứng |
| Skill thiếu chỉ dẫn, hoặc có chỉ dẫn nhưng Claude không làm theo | `{retro_dir}/feedback.md` cho plugin owner |
| Chỉ đúng cho feature đó, hoặc sai requirement | Chỉ lưu trong log |

Retro log **không** tự đổi perspective. Muốn áp dụng thì chạy:

```text
/aidlc:retro
```

Claude đọc các issue chưa xử lý (`status: new`), cập nhật perspective, ghi feedback (đã ẩn dữ liệu dự án), rồi đánh dấu `applied` / `skipped` để lần sau không quét lại. Plugin owner tự thu thập `feedback.md` từ các dự án.

### 6.2. Góc nhìn và người đọc mặc định của từng tài liệu

Mỗi tài liệu được viết từ một góc nhìn, cho một nhóm người đọc, để họ làm một việc cụ thể. Bảng này để tra cứu; chỉ dẫn thật nằm trong flow của từng skill. Dự án có người đọc khác → ghi vào file perspective tương ứng.

| Tài liệu | Viết ở góc nhìn | Người đọc chính | Người đọc phụ | Người đọc dùng để làm gì | Người đọc đã biết gì |
|----------|-----------------|-----------------|---------------|--------------------------|----------------------|
| Steering `overview.md`, `tech.md`, `structure.md` | Tech lead / architect mô tả hiện trạng | Dev | AI agent, tech lead project khác | Nắm hệ thống và quy ước để code đúng chuẩn dự án | Dev mới vào dự án: biết stack; chưa biết kiến trúc và quy ước của dự án |
| Steering `product.md` | BA / PO mô tả nghiệp vụ | Dev | AI agent, QA | Hiểu nghiệp vụ và actor trước khi đọc spec, viết code | Dev mới vào dự án: biết stack; chưa biết domain |
| SRS | BA đứng phía người dùng; hệ thống là hộp đen | BrSE, khách hàng, leader | QA, designer, dev | BrSE: chuyển tải, dịch cho khách hàng. Khách hàng: xác nhận đúng nhu cầu và duyệt. Leader: nắm phạm vi để ước lượng, chia việc, kiểm soát thay đổi | Biết nghiệp vụ; không rành kỹ thuật; chưa biết giải pháp |
| BD | Solution architect; hệ thống ở mức component, luồng xử lý, dữ liệu | BrSE, khách hàng, leader | Dev, QA | BrSE: giải thích giải pháp cho khách hàng. Khách hàng: duyệt giải pháp. Leader: ước lượng, chia việc cho các team | Đã đọc SRS; biết kỹ thuật ở mức tổng quan; chưa biết code hiện tại |
| `requirements.md` | BA của một project; mô tả hành vi quan sát được | Dev / AI thực hiện | QA | Biết chính xác phải làm gì và tiêu chí chấp nhận | Đã đọc steering; chưa biết yêu cầu của feature |
| `design.md` | Senior dev của project | Dev / AI implement | Tech lead review | Implement đúng thiết kế; tech lead duyệt hướng kỹ thuật | Đã đọc steering và `requirements.md`; biết codebase |
| `tasks.md` | Tech lead giao việc | AI agent / dev thực thi | — | Làm từng task theo thứ tự, biết khi nào xong | Không có context của phiên soạn; chỉ có steering, `requirements.md`, `design.md` |
| `plan.md` | Dev đề xuất cách làm | Người duyệt plan | AI thực thi | Duyệt cách làm, sau đó thực thi | Biết codebase và yêu cầu; chưa biết cách làm được chọn |
| `fixbug_*.md` | Dev điều tra: hiện tượng → nguyên nhân → cách sửa | Tech lead review | QA retest | Duyệt cách sửa; QA biết retest gì và vùng ảnh hưởng | Biết hệ thống; chưa biết bug này và nguyên nhân |
| `cr_*.md` | BA / dev mô tả thay đổi so với bản gốc | Người duyệt CR (PM, khách hàng) | Dev, QA | Quyết định duyệt; dev, QA biết cái gì đổi | Biết spec gốc; chưa biết nội dung thay đổi |
| Test case | QA designer; thao tác như người dùng cuối | Tester thực thi | Dev, khách hàng nghiệm thu | Làm từng bước và so kết quả pass/fail | Biết dùng ứng dụng; không biết code |
| Review report | Theo từng phần: reviewer (Code Review), checklist cho dev (Domain Review), gợi ý góc nhìn hệ thống (Architecture Review) | Dev (Code Review, Domain Review); tech lead, hoặc dev khi không dùng MR (Architecture Review) | — | Dev sửa finding và tự kiểm; người review biết cần soi gì, quyết định merge | Dev biết code change; người review biết hệ thống, có thể chưa đọc diff |

---

## 7. Hành vi tự động (hook)

Plugin cài 5 hook, chạy trong mọi phiên Claude Code có bật plugin:

| Khi | Plugin làm gì |
|-----|---------------|
| Mở phiên | Nạp quy tắc: ưu tiên quy trình AIDLC, coi file steering là project rule (CLAUDE.md và rule của dự án vẫn thắng khi mâu thuẫn) |
| Bạn gửi yêu cầu, repo có thư mục steering mà phiên chưa đọc | Nạp nội dung `overview.md` và danh sách file steering vào context, nhắc Claude đọc steering trước khi phân tích, lên giải pháp hay code — kể cả thay đổi nhỏ |
| Claude sắp sửa file code trong repo mà phiên chưa đọc steering | Chặn lần sửa đó (một lần mỗi phiên) và liệt kê file steering cần đọc |
| Claude vừa tạo `details/*/tasks.md` | Nhắc Claude hỏi bạn một lần: có muốn tạo test case không |
| Cuối lượt có sửa file code | Nếu thay đổi đáng kể, Claude đề xuất review và test case; thay đổi nhỏ thì bỏ qua |
| Cuối lượt có sửa file code mà cả phiên chưa đọc steering | Claude ghi retro log vi phạm (không hỏi), đọc steering rồi rà lại thay đổi và báo bạn nếu có điểm trái steering |
| Cuối lượt có sửa file, trong phiên có dùng skill aidlc | Nếu bạn vừa sửa output của skill, Claude ghi retro log (không hỏi) — xem [mục 6.1](#61-retro--tự-cập-nhật-perspective) |

Mỗi đề xuất chỉ hỏi một lần — từ chối thì Claude không nhắc lại. Hook cuối lượt tốn thêm một lượt xử lý ngắn của Claude mỗi khi có sửa code, hoặc sửa file trong phiên có dùng skill aidlc.

Muốn tắt toàn bộ hành vi tự động: tắt plugin bằng `/plugin`.

---

## 8. Câu hỏi thường gặp

**Claude không gọi đúng skill?** Gõ lệnh trực tiếp (`/aidlc:spec`, ...) hoặc nêu rõ "dùng skill aidlc:spec".

**Muốn dừng ở bản nháp, chưa muốn code?** Luồng spec và Quick Flow luôn dừng chờ bạn duyệt. Chỉ cần không xác nhận bước tiếp theo.

**Đã có tài liệu cũ ở cấu trúc khác?** Plugin chỉ đọc/ghi theo cấu trúc ở [mục 4](#4-cấu-trúc-thư-mục-spec). Di chuyển tài liệu cũ vào `{specs_dir}/{spec}/...` trước khi dùng.

**Steering mâu thuẫn với CLAUDE.md?** CLAUDE.md và rule của dự án thắng; phần steering không mâu thuẫn vẫn áp dụng.
