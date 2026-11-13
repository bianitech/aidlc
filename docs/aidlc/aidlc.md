---
name: AI-DLC Process
version: 1.3.0
description: Nguyên tắc chung và quy trình tổng thể AI-DLC của dự án
updated_by: TaiHa
updated_at: 2026-11-11
status: implemented
---

# AI-DLC

## 1. Quan điểm sử dụng AI

- Áp dụng AI tối đa. Những công việc nào AI có thể làm được sẽ uỷ nhiệm cho AI thực hiện: phân tích, gen tài liệu, gen code, gen test script, review sơ bộ.
- Con người đóng vai trò điều phối trong quy trình.
- Áp dụng mô hình HITL (Human-in-the-loop) để kiểm soát và đảm bảo chất lượng:
  - **Trước khi cho AI làm:** Định hướng AI agent bằng skill, prompt, khung nội dung, ... VD: Trước khi code cần có tài liệu TDD | fixbug | CR cho AI gen.
  - **Sau khi AI làm:** Con người là quality gate bắt buộc cho mọi output của AI.
- Flow:

```mermaid
flowchart LR
  N0["Người định hướng"]
  N1["AI thực thi"]
  N2["Người review (gate)"]
  N3["Output được duyệt"]
  N0 --> N1 --> N2 --> N3
```

Không đạt → feedback cho AI cập nhật lại.

### AI white list tool

Chỉ được sử dụng các tool trong danh sách dưới đây. Nếu cần bổ sung tool khác, phải **report với Leader** và tool đó phải **phù hợp với quy định của công ty NTQ**.

| Nhóm | Tool |
| --- | --- |
| AI agent for coding | Kiro, Cursor, Claude |
| AI chatbox | OpenAI ChatGFT, Google Gemini |
| Skill store | AgentSkills Hub, Các skill nội bộ của NTQ |
| MCP | Figma, Google Drive, Google Chat |

## 2. Vai trò và trách nhiệm

**Leader:** Định hướng và là approver cuối cùng

- Phân công member viết HLR; review / approve HLR
- Tạo Solution Direction, Design Infrastructure
- Review / Approve design UI (HTML do AI design)
- Review / Approve các tài liệu: SAD, Design DB, Design API, SRS, BD, Guideline, Report
- Xác nhận testcase, expected result, test evidence, acceptance criteria
- Review PR sprint (`release/* → main`)
- Trả lời Q&A

**Member:** Người thực thi

- Viết HLR, NFR vào `docs/specs/{spec name}/HLR.md`
- Study / Phân tích yêu cầu
- Design UI bằng AI agent (Designer)
- Tạo tài liệu SAD, Design DB, Design API, SRS, BD, DD, Guideline, Testcase
- POC
- Coding (tạo TDD / task, gen code, review)
- Test (Tạo test script, run autotest, check evidence)
- Report

> *SAD (Software Architecture Document): là tài liệu chứa tech stack, coding convention, code structure, ...*

## 3. Cấu trúc workspace

### 3.1. Monorepo

Dự án sử dụng **1 monorepo, gồm cả tài liệu và code** (thay cho 6 repo đề xuất ban đầu).

- Tài liệu và code thống nhất trong cùng 1 commit → đáp ứng yêu cầu truy vết của AI-DLC.
- Contract dùng chung giữa các module (tách câu, DB migration, ...) được kiểm tra trong cùng 1 CI.
- AI agent đọc được tài liệu và mọi module trong 1 workspace.

Điểm yếu của monorepo và cách xử lý:

| Điểm yếu | Cách xử lý |
| --- | --- |
| Sửa tài liệu chung khi đang ở feature branch | Sửa tài liệu ở branch `doc/*` riêng; feature branch merge `develop` để nhận tài liệu đã duyệt (xem [gitflow](../gitflow/gitflow.md) mục 2) |
| Phân quyền theo vai trò | `CODEOWNERS` theo thư mục + branch protection |
| Phiên bản và phát hành SDK | Trước go-live dùng một version chung cho cả repo, tag `v0.y.z`. Version theo từng sản phẩm quyết định lại trước go-live (xem [gitflow](../gitflow/gitflow.md) mục 3) |
| CI chạy thừa khi chỉ sửa một phần | Turborepo chỉ chạy task của package bị thay đổi và các package phụ thuộc vào nó, có cache |

Quản lý monorepo bằng Turborepo trên pnpm workspaces (`src/*`). Chi tiết từng thư mục xem [README.vi.md](../../../../../README.vi.md).

```text
project-root/
├── src/
│   └── {project}/                    # Mỗi project một thư mục (service, SDK, thư viện dùng chung)
├── docker/                           # Môi trường dev local
├── infra/
│   └── cdk/                          # IaC (AWS CDK)
├── test/
│   └── e2e/                          # Script autotest E2E, test report, test evidences
└── docs/                             # Tài liệu dự án (spec, steering, Q&A, UI...)
```

Code chỉ triển khai các yêu cầu đã được làm rõ trong `docs/`.

### 3.2. Cấu trúc thư mục docs

```text
docs
├── README.md
├── CHANGELOG.md
├── GLOSSARY.md                     # Thuật ngữ thống nhất của dự án
├── specs/
│   └── {spec name}/
│       ├── HLR.md                  # Yêu cầu mức cao (HLR, NFR) do member viết. Input của SRS / BD
│       ├── SRS.md
│       ├── BD.md
│       ├── wireframes/
│       ├── testcases/
│       └── details/
│           └── {project}_{subspec}/   # _{subspec} không bắt buộc. {project} trùng tên với steerings/{project}/
│               ├── requirements.md  # Mô tả logic chi tiết hơn từ SRS
│               ├── design.md        # Tương đương TDD (Technical Design Document) hoặc DD (Detailed Design)
│               ├── tasks.md
│               ├── fixbug_{bug name}.md
│               ├── cr_{cr name}.md
│               ├── plan.md
│               └── reviews/
│                   └── report-{task}-YYMMDD-HHmm.md
├── steerings/                      # Steering cho AI (aidlc)
│   ├── overview.md                 # Toàn hệ thống
│   └── {project}/                  # Theo từng project: product.md, tech.md, structure.md
├── perspectives/                   # Perspective của team cho từng loại tài liệu (aidlc)
├── templates/                      # Template của dự án (aidlc): testcase.xlsx, testcase.md
├── misc/                           # Các tài liệu không thuộc các thư mục khác
│   ├── RFCs/                       # Đề xuất, trao đổi cần lấy ý kiến (Request for Comments)
│   ├── meetings/                   # Biên bản họp
│   └── reports/                    # Báo cáo
├── workflows/                       # Quy trình làm việc: tạo tài liệu (SRS, BD), test, code, chạy auto test, git flow
├── audits/                         # Log các vấn đề của dự án, làm dữ liệu cải tiến chất lượng
│   ├── bugs/
│   │   └── {feature}.md
│   ├── issues/
│   │   └── {feature}.md
│   └── retro/                      # Retro log và feedback.md (aidlc:retro)
├── QAs/                            # Các Q&A cần trả lời
│   ├── {feature}.md
│   └── common.md
└── UI/                             # Design UI định dạng HTML
```

### 3.3. Tiêu chuẩn tài liệu

- Tài liệu HLR, Q&A là input của các tài liệu SAD, Design DB, Design API, SRS, BD, TDD, Guideline, Testcase
- Cấu trúc từng tài liệu sẽ được trao đổi sau
- Tất cả các tài liệu phải có thông tin version, status (draft → reviewed → approved)
- Bất cứ thay đổi nào của tài liệu đều phải được log vào `CHANGELOG.md`
- Các tài liệu sử dụng định dạng markdown
- Thuật ngữ cần thống nhất trong team khai báo ở `GLOSSARY.md`. AI dùng file này khi gen tài liệu.

### 3.4. Design UI

Dùng AI agent design trực tiếp ra HTML, không qua Figma. HTML trong `docs/UI/` là bản gốc và là input cho AI gen code.

| Bước | Nội dung | Thực hiện |
| --- | --- | --- |
| 1 | Cho AI agent design UI từ HLR / SRS, xuất HTML vào `docs/UI/` | Designer + AI |
| 2 | Review và duyệt design | Leader |
| 3 | Dùng HTML đã duyệt làm input cho AI gen code | Dev |

Khi design thay đổi:

```mermaid
flowchart LR
  N0["AI sửa HTML trong docs/UI/"]
  N1["Leader duyệt"]
  N0 --> N1
```

## 4. Quy trình tổng thể

Dự án có 4 phase. Mỗi phase kết thúc bằng output đã được duyệt.

| Phase | Nội dung | Output | Thực hiện |
| --- | --- | --- | --- |
| **Phase01:** Định hướng | HLR, NFR, Solution Direction, Infrastructure | `HLR.md` đã duyệt | Member viết, Leader duyệt |
| **Phase02:** Phân tích & Thiết kế | SAD, Design DB / API, SRS, BD, Design UI | Approved docs | Member + AI, Leader approve |
| **Phase03:** Xây dựng | Tester: testcase. Dev: TDD → code, script autotest | Testcase, PR merged | Member + AI |
| **Phase04:** Kiểm thử & Bàn giao | Autotest, evidence, fixbug, report, PR sprint | Release | Member, Leader review PR |

## 5. Chi tiết từng phase

### Phase01: Định hướng

```mermaid
flowchart LR
  N0["Member: Viết HLR, NFR"]
  N1["Member: Push lên docs/specs/{spec name}/HLR.md"]
  N2["Leader: Review / Approve"]
  N3["Output: HLR, input cho Phase02"]
  N0 --> N1 --> N2 --> N3
```

- Mỗi spec có một `HLR.md` đặt cùng thư mục với SRS / BD.
- Solution Direction, Infrastructure do Leader quyết định.

### Phase02: Phân tích & thiết kế (SAD, Design DB, Design API, SRS, BD)

```mermaid
flowchart LR
  N0["HLR đã duyệt"]
  N1["Member: Study, làm rõ"]
  N2["AI skill: Gen tài liệu"]
  N3["Q&A (nếu cần)"]
  N4["Gate 1: Self-review"]
  N5["Gate 2: Peer-review nội bộ"]
  N6["Gate 3 (Leader): Approve"]
  N7["Output: Approved docs"]
  N0 --> N1 --> N2 --> N3 --> N4 --> N5 --> N6 --> N7
```

- Có feedback / Q&A → Member cho AI cập nhật tài liệu → review lại.
- Design UI chạy song song theo flow ở mục 3.4.

### Phase03: Xây dựng (Tester & Dev chạy song song)

**Tester:**

```mermaid
flowchart LR
  N0["Approved SRS / BD"]
  N1["AI: Gen testcase"]
  N2["Q&A (nếu cần)"]
  N3["Gate: Self + Peer review"]
  N4["Gate (Leader): Xác nhận testcase, expected result, acceptance criteria"]
  N5["Testcase"]
  N0 --> N1 --> N2 --> N3 --> N4 --> N5
```

**Dev:**

```mermaid
flowchart LR
  N0["Approved docs"]
  N1["AI: Gen TDD + tasks"]
  N2["Q&A (nếu cần)"]
  N3["Gate: Review TDD"]
  N4["AI: Gen code + script autotest"]
  N5["Review code (3 gate, xem mục 7)"]
  N6["Dev: Self-test"]
  N7["PR merged"]
  N0 --> N1 --> N2 --> N3 --> N4 --> N5 --> N6 --> N7
```

### Phase04: Kiểm thử & bàn giao

```mermaid
flowchart LR
  N0["AI / Tool: Run autotest"]
  N1["Tester: Check evidence"]
  N2["Leader: Xác nhận test evidence"]
  N3["Dev + AI: Fixbug"]
  N4["Member: Report"]
  N5["Member: Tạo PR sprint"]
  N6["Gate (Leader): Review PR"]
  N7["Output: Release"]
  N0 --> N1 --> N2 --> N3 --> N4 --> N5 --> N6 --> N7
```

- Feedback review PR / Bug: Leader quyết định mỗi vấn đề thuộc loại nào (xem [gitflow](../gitflow/gitflow.md) mục 2):
  - Không thể chấp nhận: sửa ngay trên `release/0.y`, test lại rồi Leader mới approve.
  - Còn lại: tạo tài liệu fixbug / CR → quay lại Phase03 ở sprint sau.
- Không hoàn toàn tin kết quả autotest. Tester vẫn áp dụng thêm chiến lược test khác (exploratory, manual cho các case quan trọng).

## 6. Quy trình Q&A

Giải quyết ở mức thấp nhất, chỉ hỏi Leader khi thật sự cần. Thứ tự ưu tiên:

```mermaid
flowchart LR
  N0["Câu hỏi"]
  N1["Tự tra cứu (docs, AI)"]
  N2["Member khác"]
  N3["Leader"]
  N4["docs/QAs/{feature}.md"]
  N0 --> N1 --> N2 --> N3 --> N4
```

Mọi câu hỏi và câu trả lời được lưu tại `docs/QAs/{feature}.md` để truy vết, cập nhật tài liệu liên quan và làm input cho AI.

## 7. Kiểm soát chất lượng

Mọi output AI có tối thiểu 2 gate. Riêng code có 3 gate:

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
| AI review | AI agent độc lập | Vấn đề AI tự phát hiện được: convention, style, lỗi phổ biến → báo cáo và tự fix |
| Dev self-review | Developer | Review theo checklist những điểm AI không tự xác nhận được: tích hợp thực tế, nghiệp vụ ngầm, vật lý, cross-team |
| Peer-review | Leader / Dev khác | Dev đã làm đúng quy trình chưa, TDD & code đã xử lý rủi ro ở mức hệ thống chưa |

## 8. Quản lý thay đổi và truy vết

### 8.1. Nguyên tắc

- Mọi file tài liệu đều phải có thông tin version
- Mọi file tài liệu base-on trên 1 file tài liệu khác phải có thông tin based-on cùng với version của file đó
- Mọi thay đổi của tài liệu phải được đưa vào `CHANGELOG.md`

Ví dụ frontmatter (plugin aidlc sinh theo mẫu này):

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

### 8.2. Khi requirement thay đổi

```mermaid
flowchart LR
  N0["Member: Cập nhật HLR.md"]
  N1["Member: Thông báo team"]
  N2["Member + AI: Phân tích ảnh hưởng"]
  N3["Leader: Xác nhận phạm vi"]
  N0 --> N1 --> N2 --> N3
```

- Thông báo gồm: Các file bị thay đổi, Summary nội dung thay đổi, Commit (optional)
- Chức năng chưa làm xong → cập nhật lại các tài liệu liên quan → tiếp tục flow
- Chức năng đã làm xong → tạo tài liệu Change Request → thực hiện CR (Phase03 → Phase04)
- Việc hợp nhất tài liệu CR vào tài liệu chính sẽ được thực hiện riêng sau (chưa quyết định)

### 8.3. Khi phát hiện vấn đề muộn ở phase sau

```mermaid
flowchart LR
  N0["Dev / Tester: Phát hiện vấn đề (sai / thiếu so với tài liệu)"]
  N1["Báo Leader và các bên liên quan"]
  N2["AI + người review: Cập nhật tài liệu + CHANGELOG.md"]
  N3["Output: Tài liệu thống nhất & đúng"]
  N0 --> N1 --> N2 --> N3
```

Mục tiêu: tài liệu luôn phản ánh đúng hệ thống, không để code, testcase và tài liệu lệch nhau.

### 8.4. Khi HLR thay đổi, làm sao biết cái gì bị ảnh hưởng và cả team có dùng cùng một phiên bản?

Chuỗi truy vết:

```mermaid
flowchart LR
  N0["HLR v1.2.0"]
  N1["SAD / SRS / BD (based-on HLR v1.2.0)"]
  N2["TDD, tasks (based-on SRS)"]
  N3["Code, Testcase (ref tasks / SRS)"]
  N0 --> N1 --> N2 --> N3
```

- **Xác định ảnh hưởng:** Dựa vào chuỗi based-on + version, AI quét tài liệu đang tham chiếu bản cũ → liệt kê tài liệu, task, testcase, code cần cập nhật.
- **Cùng một phiên bản:** `docs/` trong monorepo là nguồn duy nhất. Chỉ tài liệu approved (đã merge vào `develop` qua PR `doc/*`) mới làm input. Mỗi lần release gắn tag `v0.y.z` (xem [gitflow](../gitflow/gitflow.md) mục 3), checkout tag là có tài liệu và code đúng phiên bản.
