# AIDLC — Project Documentation

## Overview

Tài liệu này mô tả cách tổ chức repo, công cụ và workflow AIDLC (AI Development Lifecycle) áp dụng cho dự án nhiều repo, dùng chung một nguồn requirement.

---

## Cấu trúc dự án (Multi-repo)

Dự án gồm **1 repo tài liệu** và **một hoặc nhiều repo code**. Ví dụ:

| Repo | Mô tả | Tech (ví dụ) |
|------|--------|------|
| **docs** | Tài liệu chung: SRS, test case, workflow, steering — chia sẻ giữa các repo code | Markdown, AI skills |
| **backend** | Backend API | Node.js / Python / Java... |
| **web** / **mobile** | Ứng dụng client | React / Kotlin / Swift... |

### Quan hệ phụ thuộc

```mermaid
flowchart LR
    docs["📄 docs (SRS, BD, Test Case, Wireframe)"]
    backend["⚡ backend"]
    client["📱 web / mobile"]

    backend -->|phụ thuộc| docs
    client -->|phụ thuộc| docs
```

- **docs** là repo trung tâm chứa mọi tài liệu: requirement (SRS), basic design, test case, workflow guides.
- Các repo code phụ thuộc vào docs để lấy SRS, test case cho AI agent.

### Multi-folder Workspace

Để AI agent (Kiro, VS Code...) truy cập repo **docs** từ workspace của repo code, developer dùng tính năng **Multi-root Workspace** (multi-folder workspace):

```
# Ví dụ workspace file: {project}.code-workspace
{
  "folders": [
    { "path": "./docs" },
    { "path": "./backend" }
  ]
}
```

Khi mở workspace chứa cả `docs` và repo code, AI agent sẽ:
- Đọc được SRS, BD, test case từ `docs/` để hiểu requirement
- Tham chiếu chéo giữa tài liệu và code trong cùng phiên làm việc

> **Lưu ý:** Mỗi repo code có thể có steering riêng tại `context/steering/`, bổ sung cho steering chung ở docs.

---

## AI Skills bắt buộc

Để workflow hoạt động đầy đủ, các AI skill sau **phải được cài đặt** trong IDE (Kiro, Claude, Cursor...):

| Skill | Phase | Chức năng |
|-------|-------|-----------|
| `aidlc-spec` | Phase 1 — Tạo SRS | Phân tích requirement và sinh SRS chuẩn hóa (markdown). Hỗ trợ input đa dạng: text, xlsx, mockup, wireframe. |
| `aidlc-testcase` | Phase 2 — Tạo Test Case | Sinh test case từ SRS, áp dụng 4 phương pháp thiết kế (EP/BVA/ST/EG), truy vết requirement ↔ test case, hỗ trợ export Excel. |
| `aidlc-workflow` | Phase 3 — Coding | Quản lý luồng phát triển: tạo steering → spec → implement code. AI dừng chờ xác nhận mỗi bước. |
| `aidlc-review` | Phase 3 — Coding | Review code thay đổi: sinh tiêu chí self-review cho developer và tiêu chí peer-review cho leader/developer khác. |

> **Không có skill → phase tương ứng không thể thực hiện bằng AI.**

### Cài đặt skill

Skill được đặt tại thư mục `.(kiro|cursor|claude)/skills/` hoặc cấu hình tương ứng trong IDE:

```
.{agent}/skills/
├── aidlc-spec/         # Skill tạo SRS
├── aidlc-testcase/     # Skill tạo test case
├── aidlc-workflow/     # Skill coding workflow (steering → spec → code)
└── aidlc-review/       # Skill review code (self-review & peer-review)
```

---

## Danh sách tool được phép sử dụng

Chỉ được sử dụng các tool trong danh sách được duyệt. Nếu cần bổ sung tool khác, phải **request với quản lý** và tool đó phải **tuân thủ quy định của công ty**.

Ví dụ danh sách:

**AI agent for coding:**

- Kiro
- Copilot
- Cursor
- Claude

**AI chatbox:**

- OpenAI ChatGPT
- Google Gemini

**Skill store:**

- AgentSkills Hub

**MCP:**

- Figma
- Google Drive

---

## Yêu cầu hệ thống

| Yêu cầu | Mục đích |
|----------|----------|
| Python 3.8+ | Export Excel (`scripts/generate_excel.py`) |
| pip | Cài thư viện `openpyxl` |

```bash
pip install openpyxl
```


---

## Workflow dự án

```mermaid
flowchart LR
    P1["**Phase 1**\nTạo SRS\n\nBrSE · Leader · Designer · Tester"]
    P2["**Phase 2**\nTạo Test Case\n\nTester · Test Leader"]
    P3["**Phase 3**\nCoding\n\nBrSE · Leader · Developer"]
    P4["**Phase 4**\nManual Test\n\nTester"]

    P1 --> P2 --> P3 --> P4
```

---

## Chi tiết từng phase

| Phase | Ai thực hiện | AI Skill | Flow chi tiết |
|-------|-------------|----------|---------------|
| 1. Tạo SRS | BrSE, Leader, Designer, Tester | `aidlc-spec` | [srs flow.md](srs%20flow.md) |
| 2. Tạo Test Case | Tester, Test Leader | `aidlc-testcase` | [testing flow.md](testing%20flow.md) |
| 3. Coding | BrSE, Leader, Developer | `aidlc-workflow`, `aidlc-review` | [coding flow.md](coding%20flow.md) |
| 4. Manual Test | Tester | — | Thực hiện test theo test case đã tạo ở Phase 2 |

---

## Cấu trúc thư mục

### Repo: docs

```
docs/
├── docs/                      # Tài liệu phục vụ con người — scope toàn dự án, dùng chung giữa tất cả các repo
│   ├── CHANGELOG.md           # Lịch sử thay đổi tài liệu trong docs/
│   ├── drafts/                # Tài liệu thô (chưa xác nhận) — lưu vết và làm input cho SRS
│   │   └── {feature}/
│   ├── specs/                 # SRS và BD theo từng feature
│   │   ├── overview.md        # Tổng quan sản phẩm, Common Definitions, Core Feature
│   │   ├── perspective.md     # Quan điểm viết SRS dùng chung
│   │   ├── {common}.md        # Tài liệu dùng chung khác (VD: danh sách message code)
│   │   ├── {feature}/
│   │   │   ├── SRS.md         # Tài liệu yêu cầu nghiệp vụ
│   │   │   ├── BD.md          # Basic design (optional — chỉ tạo khi có yêu cầu)
│   │   │   └── wireframes/    # Wireframe của feature (nếu có)
│   │   └── archives/          # Spec đã lạc hậu, chỉ để tham khảo
│   ├── test/                  # Toàn bộ tài liệu liên quan đến kiểm thử
│   │   ├── template.xlsx      # Template Excel dùng để export test case
│   │   ├── test-strategy.md   # Chiến lược kiểm thử
│   │   ├── perspective.md     # Quan điểm test chung của team
│   │   ├── cases/             # Test case theo từng feature
│   │   │   └── {feature}/
│   │   │       ├── {feature}-{version}.md
│   │   │       └── {feature}-{version}.xlsx  # gitignored — export chỉ để upload lên Google Drive
│   │   ├── bugs/              # Bug list, feedback theo phase
│   │   └── review/            # gitignored — review test case nội bộ
│   ├── api/                   # Thiết kế API (REST, WebSocket...) và giải pháp kỹ thuật liên quan
│   ├── database/              # Thiết kế schema DB
│   ├── checklists/            # Checklist review: steering, spec, code, test
│   ├── RFCs/                  # Đề xuất / phân tích kỹ thuật
│   ├── translations/          # Bản dịch tài liệu (VD: {lang}/specs/{feature}/)
│   └── workflow/              # Workflow chi tiết cho từng phase
│       └── diagrams/          # Sơ đồ minh họa workflow
├── aidlc.config.yml           # Cấu hình đường dẫn cho các skill aidlc
└── README.md
```

### Repo code

Cấu trúc áp dụng chung cho tất cả repo code. Hai thư mục `context/` và `.{agent}/` là **bắt buộc**.

```
{repo}/
├── context/                   # (bắt buộc) Tài liệu phục vụ AI agent sinh code — scope trong repo này
│   ├── steering/              # Steering documents — AI đọc mỗi phiên làm việc
│   │   ├── product.md         # Mô tả sản phẩm, nghiệp vụ
│   │   ├── tech.md            # Tech stack, conventions
│   │   └── structure.md       # Cấu trúc codebase
│   ├── specs/                 # Spec từng feature (do AI workflow sinh ra)
│   │   └── {feature}/
│   │       ├── requirements.md
│   │       ├── design.md
│   │       ├── tasks.md
│   │       ├── cr-{name}.md     # spec change request xxx cho feature này. Sau khi implement nên merge các thay đổi vào requirements.md, design.md
│   │       ├── fixbug-{name}.md  # spec fixbug xxx cho feature này.
│   │       └── plan.md          # Dùng cho task mới, đơn giản - nếu triển khai đủ 3 file requirements.md, design.md, tasks.md thì quá tốn kém. VD: viết 1 page privacy-policy tĩnh
│   └── reviews/                 # Review report theo từng feature (do AI review sinh ra)
│       └── {feature}/
│           └── review-report-YYMMDD-HHmm.md   # Report review code, đặt tên theo thời điểm review
├── .{agent}/                  # (bắt buộc) Cấu hình AI agent (kiro / claude / cursor / codex)
│   ├── skills/                # AI skills được cài đặt
│   └── steering | rules/      # Rules bổ sung riêng cho repo này
├── {source-code}/             # Code của dự án (src/, app/, ...)
├── QUICKSTART.md              # Hướng dẫn setup và chạy dự án lần đầu
└── README.md
```
