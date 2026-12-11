# aidlc — AI Development Lifecycle cho Claude Code

[English](README.md) | Tiếng Việt

## Mục lục

- [Giới thiệu](#giới-thiệu)
  - [Bài toán](#bài-toán)
  - [Các skill](#các-skill)
- [1. Quy trình AI-DLC](#1-quy-trình-ai-dlc)
  - [1.1. Quan điểm sử dụng AI](#11-quan-điểm-sử-dụng-ai)
  - [1.2. Vai trò](#12-vai-trò)
  - [1.3. Bốn phase](#13-bốn-phase)
  - [1.4. Kiểm soát chất lượng code: 3 gate](#14-kiểm-soát-chất-lượng-code-3-gate)
  - [1.5. Q&A](#15-qa)
  - [1.6. Truy vết và quản lý thay đổi](#16-truy-vết-và-quản-lý-thay-đổi)
- [2. Cài đặt](#2-cài-đặt)
  - [2.1. Yêu cầu](#21-yêu-cầu)
  - [2.2. Cài plugin](#22-cài-plugin)
  - [2.3. Kiểm tra và cập nhật](#23-kiểm-tra-và-cập-nhật)
  - [2.4. Cài rule khuyến nghị](#24-cài-rule-khuyến-nghị)
- [3. Cấu hình cho dự án](#3-cấu-hình-cho-dự-án)
- [4. Cấu trúc thư mục khuyến nghị](#4-cấu-trúc-thư-mục-khuyến-nghị)
- [5. Hướng dẫn sử dụng skill](#5-hướng-dẫn-sử-dụng-skill)
  - [5.1. Steering (Phase01, một lần cho dự án)](#51-steering-phase01-một-lần-cho-dự-án)
  - [5.2. Tạo tài liệu (Phase02): aidlc:spec](#52-tạo-tài-liệu-phase02-aidlcspec)
  - [5.3. Tạo testcase (Phase02, Tester): aidlc:testcase](#53-tạo-testcase-phase02-tester-aidlctestcase)
  - [5.4. Develop (Phase03): aidlc:develop](#54-develop-phase03-aidlcdevelop)
  - [5.5. Review (Phase03–04): aidlc:review](#55-review-phase0304-aidlcreview)
- [6. Hành vi tự động (hook)](#6-hành-vi-tự-động-hook)
- [7. Perspective và retro](#7-perspective-và-retro)
- [8. FAQ](#8-faq)

## Giới thiệu

Plugin `aidlc` giúp Claude Code làm theo quy trình AI-DLC: tạo tài liệu → tạo testcase → develop → review.

### Bài toán

Plugin `aidlc` hướng đến xử lý bài toán tổng quát: một hệ thống thường gồm nhiều project nhỏ do nhiều team phụ trách. VD: từ yêu cầu xây dựng hệ thống bán hàng, team phải triển khai API, dashboard quản trị, trang bán hàng và app mobile. Một feature (VD: đặt hàng) chạm tới nhiều project cùng lúc, nên dễ xảy ra việc mỗi team hiểu yêu cầu một kiểu, tài liệu rời rạc, khó truy vết khi yêu cầu thay đổi. Plugin xử lý bằng cách:

- Mỗi feature có **một** thư mục spec: SRS, BD, testcase dùng chung cho mọi team, nên BrSE / BA, Tech Lead, Dev, Tester đọc chung một nguồn.
- Phần triển khai tách theo từng project (detail), VD: `api`, `dashboard`, `shop`, `mobile`. Mỗi team có requirements / design / tasks riêng nhưng vẫn truy vết về cùng SRS.
- Mỗi project có steering riêng (tech stack, cấu trúc code), cùng một `overview.md` mô tả quan hệ giữa các project, để Claude code đúng convention của từng project.

> Lưu ý: plugin vẫn hoạt động bình thường với dự án đơn lẻ (chỉ một project). Khi đó `overview.md` chỉ liệt kê một project và mỗi spec chỉ có một detail.

### Các skill

Plugin gồm 5 skill, mỗi skill phụ trách một nhóm công việc trong quy trình (chi tiết phase ở mục 1.3, cách dùng ở mục 5):

| Skill | Lệnh | Dùng ở phase |
| --- | --- | --- |
| `spec` | `/aidlc:spec` | Phase02: viết SRS, BD; xuất DOCX |
| `develop` | `/aidlc:develop` | Phase01 (steering / TDD), Phase03–04: requirements → design → tasks → code; fixbug, CR |
| `testcase` | `/aidlc:testcase` | Phase02 (Tester): sinh testcase; xuất Excel |
| `review` | `/aidlc:review` | Phase03–04: review code, tạo report cho dev và tech lead |
| `retro` | `/aidlc:retro` | Bất kỳ lúc nào: cập nhật perspective từ retro log |

Không bắt buộc gõ lệnh: nói tự nhiên ("viết SRS cho màn hình login", "review code vừa sửa") thì Claude tự chọn skill. Gõ lệnh khi Claude chọn sai skill.

Tài liệu chi tiết của plugin (tiếng Anh): [plugins/aidlc/README.md](plugins/aidlc/README.md).

---

## 1. Quy trình AI-DLC

### 1.1. Quan điểm sử dụng AI

- Việc gì AI làm được thì uỷ nhiệm cho AI: phân tích, gen tài liệu, gen code, gen test script, review sơ bộ.
- Con người đóng vai trò điều phối, theo mô hình HITL (Human-in-the-loop):
  - **Trước khi AI làm:** định hướng bằng skill, prompt, khung nội dung. VD: trước khi code phải có DD / fixbug / CR cho AI gen.
  - **Sau khi AI làm:** con người là quality gate bắt buộc cho mọi output của AI.

```mermaid
flowchart LR
  N0["Người định hướng"]
  N1["AI thực thi"]
  N2["Người review (gate)"]
  N3["Output được duyệt"]
  N0 --> N1 --> N2 --> N3
```

Không đạt → feedback cho AI cập nhật lại.

### 1.2. Vai trò

Quy trình giả định dự án có team với các vai trò riêng như bảng dưới. Dự án nhỏ, một người kiêm nhiều vai trò (thậm chí tất cả) thì bạn thực hiện mọi hoạt động mô tả trong tài liệu này ứng với các vai trò mình đảm nhận.

| Vai trò | Trách nhiệm |
| --- | --- |
| **Khách hàng** | Cung cấp BRD; xác nhận HLR, Design UI; trả lời Q&A nghiệp vụ; nghiệm thu (UAT) |
| **PM** | Phạm vi, kế hoạch, phân công; chốt phạm vi khi requirement thay đổi / CR; report; quyết định release |
| **BrSE / BA** | Cầu nối với khách hàng: tiếp nhận BRD, viết HLR / NFR, viết SRS; làm rõ Q&A với khách hàng |
| **Tech Lead** | Quyết định Solution Direction, Infrastructure → viết SAD, TDD (steering); approve SRS, Design DB / API, BD, DD; peer-review PR (Gate 3) |
| **Dev** | Viết Design DB / API, BD, DD; code, self-review, self-test, fixbug; viết script autotest khi team không có Tester có kỹ năng automation |
| **Designer** | Design UI, wireframe / HTML trong `docs/UI/` |
| **QA Lead** | Lập test plan; xác nhận testcase, expected result, acceptance criteria, test evidence; test report |
| **Tester** | Sinh testcase; viết script autotest (nếu có kỹ năng automation); chạy test, check evidence, exploratory test, báo bug |

Peer-review không phải vai trò riêng: người review là thành viên **cùng chuyên môn, không phải tác giả** (VD: Dev khác review code của Dev, Tester khác review testcase). Trong tài liệu ghi là "Dev (peer)", "Tester (peer)", "BrSE / BA (peer)".

> - SAD (Software Architecture Document), phạm vi toàn hệ thống: kiến trúc tổng thể, tương tác giữa các module, giao thức giao tiếp, hạ tầng (network, message broker, database / cache), luồng dữ liệu và xử lý lỗi liên service, bảo mật, observability.
> - TDD (Technical Design Document), phạm vi từng module / service: tech stack, thư viện bắt buộc, cấu trúc mã nguồn, naming, cross-cutting, coding convention, NFR, unit test. Trong plugin, nội dung này nằm ở steering `tech.md`, `structure.md` của `{project}` (mục 5.1).
> - DD (Detail Design), phạm vi class / function: chi tiết hóa giải pháp từ BD xuống class diagram, sequence mức hàm, pseudocode / thuật toán, tối ưu query / cache, danh sách unit test. Trong plugin tương ứng `design.md` của detail.

### 1.3. Bốn phase

Một feature đi qua 4 phase, mỗi phase kết thúc bằng output đã được người duyệt:

| Phase | Nội dung | Output | Thực hiện |
| --- | --- | --- | --- |
| **Phase01:** Định hướng | BRD, SAD, TDD | Tài liệu đã duyệt | Khách hàng cung cấp BRD; Tech Lead viết SAD, TDD (steering); PM lập kế hoạch |
| **Phase02:** Phân tích & Thiết kế | Design DB / API, HLR + NFR -> SRS, BD, Design UI, Testcase | Tài liệu đã approve | BrSE / BA: HLR, SRS; Dev: Design DB / API, BD; Designer: Design UI; Tester: testcase. Tech Lead, QA Lead approve |
| **Phase03:** Develop | DD → code, script autotest | PR merged | Dev + AI; script autotest: Tester hoặc Dev (mục 1.2). Tech Lead review |
| **Phase04:** Kiểm thử & Bàn giao | Autotest, evidence, fixbug, report, PR sprint | Release | Tester test, Dev fixbug, QA Lead xác nhận; Tech Lead review PR; PM release; khách hàng nghiệm thu |

**Phase02** (`aidlc:spec`):

```mermaid
flowchart LR
  N0["BRD, SAD, TDD đã duyệt"]
  N1["BrSE / BA: Viết HLR, NFR, study, làm rõ"]
  N2["AI skill: Gen tài liệu (SRS: BrSE / BA, BD: Dev)"]
  N3["Q&A (nếu cần)"]
  N4["Gate 1: Self-review"]
  N5["Gate 2: Peer-review nội bộ"]
  N6["Gate 3 (Tech Lead): Approve"]
  N0 --> N1 --> N2 --> N3 --> N4 --> N5 --> N6
```

**Phase02 — Tester** (`aidlc:testcase`):

```mermaid
flowchart LR
  N0["Approved SRS / BD"]
  N1["AI: Gen testcase"]
  N2["Q&A (nếu cần)"]
  N3["Gate: Self-review + Tester (peer)"]
  N4["Gate (QA Lead): Xác nhận testcase, expected result, acceptance criteria"]
  N0 --> N1 --> N2 --> N3 --> N4
```

**Phase03** (`aidlc:develop`, `aidlc:review`):

```mermaid
flowchart LR
  N0["Approved docs"]
  N1["AI: Gen DD + tasks"]
  N2["Q&A (nếu cần)"]
  N3["Gate (Tech Lead): Review DD"]
  N4["AI: Gen code + script autotest"]
  N5["Review code (3 gate)"]
  N6["Dev: Self-test"]
  N7["PR merged"]
  N0 --> N1 --> N2 --> N3 --> N4 --> N5 --> N6 --> N7
```

**Phase04:** chạy autotest → Tester check evidence → QA Lead xác nhận → Dev fixbug (`aidlc:develop` quick flow) → QA Lead test report → PR sprint → Tech Lead review → PM release → khách hàng nghiệm thu. Không hoàn toàn tin kết quả autotest: Tester vẫn test thêm (exploratory, manual cho case quan trọng).

### 1.4. Kiểm soát chất lượng code: 3 gate

Code do AI sinh phải qua 3 gate review trước khi merge, mỗi gate bắt một loại lỗi khác nhau:

```mermaid
flowchart LR
  N0["AI: Gen code"]
  N1["Gate 1: AI review"]
  N2["Gate 2: Dev self-review"]
  N3["Gate 3: Peer-review"]
  N4["Merge"]
  N0 --> N1 --> N2 --> N3 --> N4
```

| Gate | Người thực hiện | Tập trung vào |
| --- | --- | --- |
| AI review | AI agent độc lập (`aidlc:review`) | Convention, style, lỗi phổ biến → báo cáo và tự fix |
| Dev self-review | Developer | Checklist các điểm AI không tự xác nhận được: tích hợp thực tế, nghiệp vụ ngầm, cross-team |
| Peer-review | Tech Lead / Dev (peer) | Dev làm đúng quy trình chưa, DD và code đã xử lý rủi ro ở mức hệ thống chưa |

### 1.5. Q&A

Giải quyết ở mức thấp nhất: tự tra cứu (docs, AI) → hỏi thành viên khác → hỏi Lead của chuyên môn (Tech Lead / QA Lead) → câu hỏi nghiệp vụ hỏi BrSE / BA, BrSE / BA hỏi khách hàng khi cần. Mọi câu hỏi và câu trả lời lưu ở `docs/QAs/{feature}.md` để truy vết và làm input cho AI.

### 1.6. Truy vết và quản lý thay đổi

- Mọi tài liệu có `version` và `status` (draft → reviewed → approved → implemented).
- Tài liệu dựa trên tài liệu khác ghi `based-on` kèm version của file đó.
- Mọi thay đổi tài liệu ghi vào `CHANGELOG.md`.

Frontmatter do plugin sinh:

```yaml
---
name: bd-some-spec
version: 1.1.0
description:
based-on: docs/specs/some-spec/SRS.md version 1.0.0
author:
created-at:
reviewer:
reviewed-at:
status: draft # reviewed | approved | implemented
---
```

Chuỗi truy vết:

```mermaid
flowchart LR
  N0["BRD (khách hàng cung cấp)"]
  N1["HLR v1.2.0"]
  N2["SRS / BD (based-on HLR)"]
  N3["requirements, design, tasks (based-on SRS)"]
  N4["Code, Testcase (ref tasks / SRS)"]
  N0 --> N1 --> N2 --> N3 --> N4
```

- **Requirement thay đổi:** BrSE / BA cập nhật `HLR.md` → thông báo team (file thay đổi, tóm tắt) → AI phân tích ảnh hưởng dựa vào chuỗi `based-on` + version → Tech Lead đánh giá ảnh hưởng → PM chốt phạm vi. Chức năng chưa xong thì cập nhật tài liệu rồi làm tiếp; đã xong thì tạo CR (`aidlc:develop`).
- **Phát hiện vấn đề muộn** (code / testcase lệch tài liệu): báo Tech Lead (code) / QA Lead (testcase) → AI + người review cập nhật tài liệu và `CHANGELOG.md`. Tài liệu luôn phải phản ánh đúng hệ thống.

---

## 2. Cài đặt

Thực hiện lần lượt: kiểm tra yêu cầu (2.1) → cài plugin (2.2) → kiểm tra (2.3). Mục 2.4 là bước tùy chọn nhưng nên làm.

### 2.1. Yêu cầu

- Claude Code hoặc Claude VS Code extension
- Node.js (chạy hook của plugin)
- Python 3, chỉ cần khi xuất file:
  - DOCX (SRS / BD): `pip install python-docx`
  - Excel (testcase): `pip install openpyxl`
  - Đánh dấu wireframe HTML: `pip install beautifulsoup4`

### 2.2. Cài plugin

Repo này đã được setup như một Claude marketplace. Hướng dẫn dưới đây cài plugin ở scope user, dùng được ở mọi dự án trên máy. Bạn có thể chọn scope khác khi cài. Mỗi thành viên tự cài trên máy mình. Chọn **một** trong ba cách sau:

#### Cách 1: Command line

Chạy hai lệnh sau ở thư mục bất kỳ:

```bash
claude plugin marketplace add https://github.com/bianitech/aidlc.git
claude plugin install aidlc@biani-aidlc
```

Đang mở session Claude thì gõ `/reload-plugins` để nạp plugin, không cần khởi động lại.

#### Cách 2: UI của VS Code extension

1. Mở dự án trong VS Code, mở Claude, gõ `/plugins`.
2. Tab **Marketplaces**: thêm marketplace `https://github.com/bianitech/aidlc.git`.
3. Tab **Plugins**: chọn `aidlc`, bấm **Install**, rồi chọn scope.

#### Cách 3: Nhờ Claude cài bằng prompt

Gửi prompt sau cho Claude, Claude sẽ tự chạy các lệnh ở cách 1:

```text
Cài plugin aidlc: thêm marketplace https://github.com/bianitech/aidlc.git và cài plugin aidlc@biani-aidlc, đều với scope user.
```

Cài xong, gõ `/reload-plugins` để nạp plugin.

### 2.3. Kiểm tra và cập nhật

Cài thành công khi:

- Gõ `/aidlc:` thấy 5 lệnh `develop`, `spec`, `testcase`, `review`, `retro`.
- Gõ `/hooks` thấy các hook của plugin.

Khi plugin có bản mới:

- Chạy `claude plugin marketplace update biani-aidlc`, rồi `/reload-plugins` hoặc mở session mới.
- Hoặc gửi prompt `update aidlc plugin` để AI agent tự chạy lệnh cập nhật, rồi gõ `/reload-plugins`.

### 2.4. Cài rule khuyến nghị

Rule là chỉ dẫn Claude luôn tuân theo trong mọi hội thoại. Plugin không kèm rule, nhưng nên cài thêm các rule dưới đây: chúng giúp Claude trả lời đúng ngôn ngữ, ngắn gọn, viết code gọn theo cấu trúc dự án và tiết kiệm context khi dùng skill.

| Rule | Nội dung |
| --- | --- |
| [communication.md](rules/communication.md) | Trả lời và viết tài liệu cùng ngôn ngữ với người dùng; tên file, identifier dùng tiếng Anh; trả lời ngắn gọn |
| [coding-principles.md](rules/coding-principles.md) | Nguyên tắc code: theo cấu trúc dự án, KISS, DRY, SRP, YAGNI, convention |
| [context-optimization.md](rules/context-optimization.md) | Không gọi lại skill đã nạp trong hội thoại |

Để cài, chạy ở thư mục bất kỳ:

```bash
git clone --depth 1 https://github.com/bianitech/aidlc.git /tmp/aidlc
mkdir -p ~/.claude/rules && cp /tmp/aidlc/rules/*.md ~/.claude/rules/
```

- Rule cài ở scope user, áp dụng cho mọi dự án trên máy.
- Không cần rule nào thì xoá file đó khỏi `~/.claude/rules/`.

---

## 3. Cấu hình cho dự án

`aidlc.config.yml` là file cấu hình tùy chọn của plugin, dùng để khai báo nơi plugin đọc / ghi tài liệu (steering, spec, template, perspective, retro) và bật / tắt một số tính năng. Chỉ cần cấu hình khi dự án đã có cấu trúc thư mục riêng, khác cấu trúc khuyến nghị ở mục 4.

Không có file này thì plugin dùng giá trị mặc định trong bảng dưới. Dự án mới nên giữ mặc định, không cần tạo file.

Để cấu hình, copy [plugins/aidlc/shared/aidlc.config.yml](plugins/aidlc/shared/aidlc.config.yml) vào thư mục gốc dự án và chỉ giữ các key cần đổi:

| Key | Mặc định | Nội dung |
| --- | --- | --- |
| `specs_dir` | `docs/specs` | Mỗi feature một spec: `HLR.md`, SRS, BD, testcase, detail |
| `steering_dir` | `docs/steerings` | `overview.md` (toàn hệ thống) và `{project}/` (`product.md`, `tech.md`, `structure.md`) |
| `template_dir` | `docs/templates` | `testcase.xlsx` (template xuất Excel), `testcase.md` |
| `perspective_dir` | `docs/perspectives` | Perspective cho từng loại tài liệu |
| `retro_dir` | `docs/retro` | Retro log và feedback cho người phụ trách plugin |
| `review_impact_analysis` | `false` | `true`: report review có thêm bảng phạm vi ảnh hưởng |

---

## 4. Cấu trúc thư mục khuyến nghị

Toàn bộ cây dưới đây là cấu trúc khuyến nghị, theo giá trị mặc định của `aidlc.config.yml` (đổi đường dẫn thì sửa config, mục 3).

- Mục không ghi chú: plugin aidlc đọc / ghi.
- `[ngoài aidlc]`: quy ước của quy trình AI-DLC (mục 1), plugin **không** đọc / ghi. Team tự tạo và duy trì; muốn Claude dùng thì nêu đường dẫn trong lệnh (VD: `input: docs/specs/{spec}/HLR.md`).
- `(tùy chọn)`: không có thì plugin bỏ qua hoặc dùng mặc định.

```text
project-root/
├── aidlc.config.yml                       # (tùy chọn) cấu hình plugin, mục 3
└── docs/
    ├── CHANGELOG.md                       # [ngoài aidlc] log mọi thay đổi tài liệu
    │
    ├── steerings/                         # steering_dir — aidlc:develop (steering flow)
    │   ├── overview.md                    # toàn hệ thống + thuật ngữ thống nhất, dưới 100 dòng
    │   └── {project}/                     # mỗi project một thư mục
    │       ├── product.md                 # điểm vào: domain, nghiệp vụ + Steering Map (Section 0)
    │       ├── tech.md                    # tech stack, coding standard
    │       ├── structure.md               # kiến trúc, cấu trúc thư mục code
    │       └── details/                   # (tùy chọn) case cụ thể, mỗi file một chủ đề
    │           ├── entity-map.md
    │           ├── core-flows.md
    │           ├── code-examples.md
    │           └── deployment.md
    │
    ├── specs/                             # specs_dir
    │   └── {spec}/                        # mỗi feature một spec
    │       ├── HLR.md                     # [ngoài aidlc] BrSE / BA viết (Phase02)
    │       ├── SRS.md                     # aidlc:spec
    │       ├── BD.md                      # aidlc:spec
    │       ├── wireframes/                # aidlc:spec
    │       ├── testcases/                 # aidlc:testcase
    │       │   └── {name}.md              # xuất Excel: {name}-{version}.xlsx
    │       └── details/
    │           └── {project}[_{subspec}]/ # detail
    │               ├── requirements.md    # aidlc:develop (spec flow)
    │               ├── design.md          # tương đương DD
    │               ├── tasks.md
    │               ├── plan.md            # aidlc:develop (quick flow)
    │               ├── fixbug_{bug}.md
    │               ├── cr_{cr}.md
    │               └── reviews/
    │                   └── report-{scope}-YYMMDD-HHmm.md   # aidlc:review
    │
    ├── perspectives/                      # perspective_dir (tùy chọn từng file), mục 7
    │   ├── steering.md                    # overview, product, tech, structure
    │   ├── SRS.md
    │   ├── BD.md
    │   ├── testcase.md
    │   ├── review.md
    │   └── spec/
    │       ├── requirements.md
    │       ├── design.md
    │       ├── task.md
    │       ├── plan.md
    │       ├── cr.md
    │       └── fixbug.md
    │
    ├── templates/                         # template_dir
    │   ├── testcase.xlsx                  # (tùy chọn) template xuất Excel
    │   └── testcase.md                    # (tùy chọn) cấu trúc file testcase
    │
    ├── retro/                             # retro_dir — hook ghi log, aidlc:retro xử lý
    │   ├── {date}-{session}.yml           # retro log
    │   └── feedback.md                    # feedback cho người phụ trách plugin
    │
    ├── QAs/                               # [ngoài aidlc] Q&A
    │   ├── {feature}.md
    │   └── common.md
    ├── UI/                                # [ngoài aidlc] design UI dạng HTML, input cho AI gen code
    └── audits/                            # [ngoài aidlc] log vấn đề, dữ liệu cải tiến chất lượng
        ├── bugs/{feature}.md
        └── issues/{feature}.md
```

**Steering:**

- `overview.md`: hệ thống làm gì, danh sách project (tên thư mục `{project}`, vai trò, stack, đường dẫn code), project nào gọi project nào, thuật ngữ thống nhất của dự án và `GBR-XXX` dùng chung. Hệ thống chỉ có một project vẫn dùng cấu trúc này.
- Claude luôn đọc `overview.md` + `{project}/product.md`; khi viết / sửa code đọc thêm `tech.md`, `structure.md`; file trong `details/` chỉ đọc khi việc đang làm khớp cột "When to read" của Steering Map.
- `{project}/` mâu thuẫn với `overview.md` → `{project}/` thắng.

**Spec:**

- Mỗi feature là một spec. SRS / BD dùng chung cho mọi team; requirements / design / tasks tách theo **detail** (`{project}` hoặc `{project}_{subspec}`, VD: `dashboard`, `ft-js`, `lambdas_report`). `{project}` trùng tên thư mục `steerings/{project}/` để Claude đọc đúng steering; chỉ thêm `_{subspec}` khi một project chia thành nhiều bộ detail.
- Không nêu tên spec: Claude tìm spec phù hợp, không có thì tạo spec mới và báo tên.
- Không nêu detail: spec có một detail thì dùng luôn, có nhiều thì Claude hỏi, chưa có thì Claude đề xuất tên để bạn xác nhận.

---

## 5. Hướng dẫn sử dụng skill

Mọi output của AI phải qua gate review của người. Các skill luôn dừng ở mỗi bước chờ người chạy skill duyệt; chưa đồng ý thì đừng xác nhận bước tiếp theo.

| Phase | Skill | Người chạy skill | Gate review |
| --- | --- | --- | --- |
| Phase01: Steering (TDD) | `aidlc:develop` (steering) | Tech Lead | Tech Lead duyệt từng file |
| Phase02: Tạo tài liệu | `aidlc:spec` | SRS: BrSE / BA; BD: Dev | Self-review → Peer-review nội bộ → Tech Lead approve |
| Phase02: Tạo testcase | `aidlc:testcase` | Tester | Self-review → Tester (peer) → QA Lead xác nhận |
| Phase03: Develop | `aidlc:develop` | Dev | Tech Lead review DD → review code (mục 5.5) |
| Phase03–04: Review | `aidlc:review` | Dev | AI review → Dev self-review → Peer-review |

### 5.1. Steering (Phase01, một lần cho dự án)

Steering là kiến thức chung của dự án mà Claude đọc trước khi làm việc, đặt trong `docs/steerings/`:

- `overview.md`: toàn hệ thống — danh sách project, vị trí và quan hệ giữa các project.
- `{project}/`: mỗi project một bộ gồm `product.md` (domain), `tech.md` (tech stack), `structure.md` (cấu trúc code).

Khi làm việc trên một detail, Claude đọc `overview.md` và steering của `{project}` tương ứng.

```text
/aidlc:develop tạo steering cho dự án này
```

Claude phân tích code / README, soạn `overview.md` trước và dừng để Tech Lead duyệt danh sách project. Sau đó với từng project lần lượt soạn `product.md` → `tech.md` → `structure.md`, dừng ở mỗi file để duyệt.

- Thêm project mới: `/aidlc:develop tạo steering cho project {project}`
- Dự án thay đổi (thêm stack, đổi kiến trúc): `/aidlc:develop cập nhật tech.md của {project} ...`

### 5.2. Tạo tài liệu (Phase02): `aidlc:spec`

Phân công:

| Người | Hành động |
| --- | --- |
| BrSE / BA | SRS: study, làm rõ HLR; chạy skill; tự review (Gate 1); trả lời Q&A nghiệp vụ |
| Dev | BD: chạy skill sau khi SRS đã duyệt; tự review (Gate 1) |
| BrSE / BA (peer), Dev (peer) | Peer-review nội bộ SRS / BD (Gate 2) |
| Tech Lead | Approve (Gate 3), trả lời Q&A kỹ thuật |

Input: `docs/specs/{spec}/HLR.md`, Q&A trong `docs/QAs/`, wireframe / HTML trong `docs/UI/`.

```text
/aidlc:spec viết SRS cho {spec}, input: docs/specs/{spec}/HLR.md, wireframe: docs/UI/{feature}/
/aidlc:spec viết BD cho {spec}
/aidlc:spec sửa SRS của {spec}: thêm validate độ dài tiêu đề tối đa 100 ký tự
/aidlc:spec xuất word SRS của {spec}
```

- SRS: Claude làm rõ yêu cầu, lập outline và bảng truy vết yêu cầu → FR, sinh SRS theo template, tự kiểm tra checklist rồi trình duyệt.
- BD: viết sau khi SRS đã duyệt, sinh trong cùng thư mục spec.
- File đã tồn tại thì skill tự chuyển sang chế độ sửa.
- Chỉ xuất DOCX sau khi tài liệu đã duyệt.

### 5.3. Tạo testcase (Phase02, Tester): `aidlc:testcase`

Phân công:

| Người | Hành động |
| --- | --- |
| Tester | Chạy skill, tự review, đưa Open Questions vào Q&A, xuất Excel |
| Tester (peer) | Peer-review testcase |
| QA Lead | Xác nhận testcase, expected result, acceptance criteria |

Input: SRS / BD đã duyệt. Claude đọc theo thứ tự `SRS.md` → `BD.md` → `details/*/requirements.md`.

```text
/aidlc:testcase viết testcase cho {spec}
/aidlc:testcase viết testcase cho {spec}, detail dashboard
/aidlc:testcase cập nhật testcase của {spec}: Q&A số 3 đã có câu trả lời
/aidlc:testcase xuất excel testcase của {spec}
```

- Output: `{spec}/testcases/{name}.md`. Claude chọn cách tách file (cả spec, theo detail, theo nhóm nghiệp vụ) và báo lại.
- Testcase chia 8 nhóm (Navigation, Permission, UI, State / Flow, Logic, Performance, Security, Impact), dùng 4 kỹ thuật EP / BVA / ST / EG, có truy vết requirement ↔ testcase.
- Điểm chưa rõ đưa vào mục **Open Questions**, không sinh testcase cho các điểm đó. Chuyển câu hỏi vào `docs/QAs/{feature}.md`, có câu trả lời thì chạy lệnh cập nhật.
- Excel: file `{name}-{version}.xlsx`. Có `docs/templates/testcase.xlsx` thì xuất theo template đó.
- Sau khi fix bug: "tạo testcase cho bug vừa fix" để bổ sung testcase.

### 5.4. Develop (Phase03): `aidlc:develop`

Phân công:

| Người | Hành động |
| --- | --- |
| Dev | Chạy skill, duyệt `requirements.md` → `design.md` → `tasks.md`, cho AI code, self-test |
| Tech Lead / Dev (peer) | Review `requirements.md`, DD (`design.md`), code trước khi merge |

**Feature mới (spec flow).** Input: SRS / BD đã duyệt.

```text
/aidlc:develop tạo spec cho {spec}, detail dashboard
```

Claude lần lượt soạn `requirements.md` → `design.md` → `tasks.md`, **dừng ở mỗi bước để bạn duyệt** (gate review DD). `requirements.md` trích BR / FR từ SRS, giữ nguyên ID để truy vết; yêu cầu kỹ thuật riêng của platform được đánh dấu để báo team cập nhật SRS.

Sau khi `tasks.md` được duyệt:

```text
/aidlc:develop triển khai tasks của {spec}/dashboard
```

Claude code theo thứ tự trong `tasks.md`, tick `[x]` từng task, rồi tự chạy quality gate và sửa code đến khi đạt.

**Fixbug, CR, feature nhỏ (quick flow).**

```text
fix bug: không lưu được bài viết khi tiêu đề có emoji
CR nhỏ: thêm nút sao chép link bài viết
```

Claude soạn một file (`fixbug_{bug}.md`, `cr_{cr}.md` hoặc `plan.md`) trong detail tương ứng và chờ duyệt trước khi code. Phạm vi lớn hơn dự kiến thì Claude đề xuất chuyển sang spec flow. Thay đổi rất nhỏ (sửa text, một điều kiện hiển nhiên) thì Claude sửa thẳng, không tạo file.

### 5.5. Review (Phase03–04): `aidlc:review`

Phân công:

| Người | Hành động |
| --- | --- |
| Dev | Chạy skill trong session mới (Gate 1: AI review), sửa theo report, làm checklist Domain Review (Gate 2) |
| Tech Lead / Dev (peer) | Peer-review PR (Gate 3), dùng phần Architecture Review của report |

Nên review trong **session mới**: session vừa viết code khó thấy lỗi của chính nó.

```text
/aidlc:review review code vừa viết cho {spec}/dashboard
/aidlc:review review theo fixbug_{bug}.md
review lại          # sau khi đã sửa theo report
```

Report có 3 phần, mỗi phần dành cho một người đọc:

| Phần | Người dùng | Nội dung |
| --- | --- | --- |
| Code Review | Dev | Lỗi AI tìm thấy và đã xác minh, phân loại Critical / Required / Consider / Nit / FYI |
| Domain Review | Dev | Checklist các điểm AI hay bỏ sót, dev tự kiểm tra |
| Architecture Review | Tech Lead / Dev (peer) | Checklist câu hỏi ở góc nhìn hệ thống cho người peer-review, tick `[x]` khi đã xem xét |

- Output: `{detail}/reviews/report-{scope}-YYMMDD-HHmm.md`. Tên theo phạm vi: `report-{function}`, `report-full`, `report-plan`, `report-cr-{cr}`, `report-fixbug-{bug}`.
- "Review lại" cập nhật chính report đó và giữ lịch sử từng vòng.
- Report là input cho 3 gate review code (mục 1.4), không thay thế review của người.

---

## 6. Hành vi tự động (hook)

Ngoài các skill gọi bằng lệnh, plugin tự chạy một số hành vi tại các thời điểm sau:

| Khi nào | Plugin làm gì |
| --- | --- |
| Bắt đầu session | Nạp quy tắc AIDLC, coi steering là rule của dự án |
| Claude vừa tạo `details/*/tasks.md` | Hỏi một lần: có muốn tạo testcase không |
| Cuối lượt có sửa code | Thay đổi đáng kể thì đề xuất review và testcase |
| Cuối lượt, session có dùng skill aidlc | Bạn vừa sửa / chê output của skill thì Claude tự ghi retro log |

Mỗi đề xuất chỉ hỏi một lần; từ chối thì Claude không nhắc lại. Tắt toàn bộ: disable plugin bằng `/plugin`.

---

## 7. Perspective và retro

**Perspective** là ghi chú của team về cách làm từng loại tài liệu (điểm cần tập trung, mức chi tiết, thuật ngữ, lỗi hay gặp), đặt trong `docs/perspectives/` (`SRS.md`, `BD.md`, `testcase.md`, `review.md`, `spec/*.md`, ...). Claude đọc file tương ứng trước khi soạn. Perspective không phải nguồn yêu cầu nghiệp vụ.

**Retro:** khi bạn sửa, chê hoặc bắt Claude làm lại output của skill, Claude tự ghi retro log vào `retro_dir`. Định kỳ chạy:

```text
/aidlc:retro
```

Claude đưa bài học vào perspective và ghi feedback cho người phụ trách plugin.

---

## 8. FAQ

**Claude không gọi đúng skill?** Gõ lệnh trực tiếp (`/aidlc:spec`, ...) hoặc nói rõ "dùng skill aidlc:spec".

**Không thấy lệnh `/aidlc:`?** Kiểm tra đã cài plugin (mục 2.2) và gõ `/reload-plugins`.

**Muốn dừng ở bản nháp, chưa code?** Spec flow và quick flow luôn dừng chờ duyệt. Không xác nhận bước tiếp theo là được.

**Steering mâu thuẫn với CLAUDE.md / rule của dự án?** CLAUDE.md và `.claude/rules/` thắng; phần không mâu thuẫn của steering vẫn áp dụng.
