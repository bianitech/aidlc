---
name: AIDLC Plugin Onboarding
version: 1.3.0
description: Hướng dẫn cài plugin aidlc và dùng skill cho từng phase (tạo tài liệu, tạo testcase, develop, review)
updated_by: TaiHa
updated_at: 2026-11-11
status: draft
---

# Onboarding plugin aidlc

Plugin `aidlc` giúp Claude Code làm theo quy trình AI-DLC của dự án (xem [aidlc.md](aidlc.md)): tạo tài liệu → tạo testcase → develop → review. Tài liệu chi tiết của plugin: [.claude/plugins/aidlc/README.md](../../../../../.claude/plugins/aidlc/README.md).

| Skill | Lệnh | Dùng ở phase |
| --- | --- | --- |
| `spec` | `/aidlc:spec` | Phase02: viết SRS, BD; xuất DOCX |
| `develop` | `/aidlc:develop` | Phase02–03: steering; requirements → design → tasks → code; fixbug, CR |
| `testcase` | `/aidlc:testcase` | Phase03 (Tester): sinh testcase; xuất Excel |
| `review` | `/aidlc:review` | Phase03–04: review code, tạo report cho dev và tech lead |
| `retro` | `/aidlc:retro` | Bất kỳ lúc nào: cập nhật perspective từ retro log |

Không bắt buộc gõ lệnh: nói tự nhiên ("viết SRS cho màn hình login", "review code vừa sửa") thì Claude tự chọn skill. Gõ lệnh khi Claude chọn sai skill.

## 1. Cài đặt

### 1.1. Yêu cầu

- Claude Code hoặc Claude VS Code extension
- Nodejs 2x (kích hoạt các hook)
- Python 3, chỉ cần khi xuất file:
  - DOCX (SRS / BD): `pip install python-docx`
  - Excel (testcase): `pip install openpyxl`
  - Đánh dấu wireframe HTML: `pip install beautifulsoup4`

### 1.2. Plugin nằm ở đâu

Plugin nằm ngay trong repo này, không cần clone repo khác:

```
project-root/
├── aidlc.config.yml              # cấu hình của dự án (mục 2)
├── .claude-plugin/
│   └── marketplace.json          # marketplace "aidlc-skills", trỏ tới ./.claude/plugins/aidlc
└── .claude/
    ├── settings.json             # đã bật sẵn plugin: "aidlc@aidlc-skills": true
    └── plugins/aidlc/            # plugin aidlc
```

`.claude/settings.json` đã bật plugin cho cả team. Mỗi người chỉ cần đăng ký marketplace `aidlc-skills` trên máy mình một lần.

### 1.3. Cài bằng command line

Chạy ở thư mục gốc của repo:

```bash
claude plugin marketplace add .
claude plugin install aidlc@aidlc-skills --scope project
```

- Không thêm `--scope project` cho lệnh `marketplace add`: lệnh này sẽ ghi đường dẫn tuyệt đối trên máy bạn vào `.claude/settings.json` dùng chung, máy khác không dùng được.
- Đang mở session Claude thì gõ `/reload-plugins` để nạp plugin, không cần khởi động lại.

### 1.4. Cài bằng UI (VS Code extension)

1. Mở repo trong VS Code, mở Claude, gõ `/plugins`.
2. Tab **Marketplaces**: thêm marketplace với đường dẫn là thư mục gốc của repo `./` (thư mục chứa `.claude-plugin/`).
3. Tab **Plugins**: chọn `aidlc`, bấm **Install**, chọn scope **project**.

### 1.5. Kiểm tra sau khi cài

- Gõ `/aidlc:` thấy 5 lệnh `develop`, `spec`, `testcase`, `review`, `retro`.
- Gõ `/hooks` thấy hook của plugin (SessionStart, PostToolUse, Stop).

### 1.6. Cập nhật plugin

Marketplace thêm từ đường dẫn local được đọc trực tiếp từ repo. Sau khi `git pull` có thay đổi trong `.claude/plugins/aidlc/`, gõ `/reload-plugins` hoặc mở session mới.

## 2. Cấu hình cho dự án

Cấu hình của dự án nằm ở [aidlc.config.yml](../../../../../aidlc.config.yml) (thư mục gốc repo), đường dẫn theo cấu trúc `docs/` ở [aidlc.md](aidlc.md) mục 3.2:

| Key | Giá trị | Nội dung |
| --- | --- | --- |
| `specs_dir` | `docs/specs` | Mỗi feature một spec: `HLR.md`, SRS, BD, testcase, detail |
| `steering_dir` | `docs/steerings` | `overview.md` (toàn hệ thống) và `{project}/` (`product.md`, `tech.md`, `structure.md` của từng project) |
| `template_dir` | `docs/templates` | `testcase.xlsx` (template xuất Excel), `testcase.md` |
| `perspective_dir` | `docs/perspectives` | Perspective cho từng loại tài liệu |
| `retro_dir` | `docs/audits/retro` | Retro log và feedback cho người phụ trách plugin. Đặt trong `audits/` vì là dữ liệu cải tiến chất lượng |
| `review_impact_analysis` | `false` | `true`: report review có thêm bảng phạm vi ảnh hưởng |

[aidlc.config.yml](../../../../../aidlc.config.yml) khai báo đủ mọi key ở trên, nên không dùng giá trị mặc định của plugin. Đổi cấu hình thì sửa file này.

## 3. Cấu trúc thư mục spec

Mỗi feature là một spec. SRS / BD dùng chung cho mọi team; requirements / design / tasks tách theo **detail** (`{project}` hoặc `{project}_{subspec}`, ví dụ `dashboard`, `ft-js`, `lambdas_report`). `{project}` trùng tên thư mục steering `steerings/{project}/`, để Claude đọc đúng steering; chỉ thêm `_{subspec}` khi một project chia thành nhiều bộ detail.

```
docs/specs/
└── {spec}/
    ├── HLR.md                         # member viết (Phase01)
    ├── SRS.md, BD.md                  # aidlc:spec
    ├── wireframes/
    ├── testcases/                     # aidlc:testcase
    └── details/
        └── {detail}/
            ├── requirements.md        # aidlc:develop (spec flow)
            ├── design.md              # tương đương TDD / DD
            ├── tasks.md
            ├── fixbug_{bug}.md        # aidlc:develop (quick flow)
            ├── cr_{cr}.md
            ├── plan.md
            └── reviews/
                └── report-{task}-YYMMDD-HHmm.md   # aidlc:review
```

- Không nêu tên spec: Claude tìm spec phù hợp, không có thì tạo spec mới và báo tên.
- Không nêu detail: spec có một detail thì dùng luôn, có nhiều thì Claude hỏi, chưa có thì Claude đề xuất tên để bạn xác nhận.

## 4. Hướng dẫn sử dụng skill

Mọi output của AI phải qua gate review của người (xem [aidlc.md](aidlc.md) mục 5, 7). Các skill luôn dừng ở mỗi bước để người chạy skill duyệt; chưa đồng ý thì đừng xác nhận bước tiếp theo.

Tổng hợp người thực hiện:

| Phase | Skill | Người chạy skill | Gate review |
| --- | --- | --- | --- |
| Chuẩn bị | `aidlc:develop` (steering) | Leader | Leader duyệt từng file |
| Phase02: Tạo tài liệu | `aidlc:spec` | Member | Self-review → Peer-review nội bộ → Leader approve |
| Phase03: Tạo testcase | `aidlc:testcase` | Tester | Self + Peer review → Leader xác nhận |
| Phase03: Develop | `aidlc:develop` | Dev | Review TDD → review code (mục 4.4) |
| Phase03–04: Review | `aidlc:review` | Dev | AI review → Dev self-review → Peer-review (Leader / Dev khác) |

### 4.0. Chuẩn bị: steering (một lần cho dự án)

Steering là kiến thức chung của dự án mà Claude đọc trước khi làm việc, đặt trong `docs/steerings/`:

- `overview.md`: toàn hệ thống, gồm danh sách project, project nằm ở đâu và quan hệ giữa các project.
- `{project}/`: một bộ cho từng project (`dashboard`, `lambdas`, `ft-php`, `ft-js`, ...) gồm `product.md` (domain), `tech.md` (tech stack), `structure.md` (cấu trúc code).

Khi làm việc trên một detail, Claude đọc `overview.md` và steering của `{project}` tương ứng.

| Người | Hành động |
| --- | --- |
| Leader | Chạy skill, duyệt từng file steering, cập nhật khi dự án thay đổi |

```text
/aidlc:develop tạo steering cho dự án này
```

Claude phân tích code / README, soạn `overview.md` trước và dừng để bạn duyệt danh sách project. Sau đó, với từng project, lần lượt soạn `product.md` → `tech.md` → `structure.md`, dừng ở mỗi file để bạn duyệt. Thêm project mới: `/aidlc:develop tạo steering cho project {project}`. Khi dự án thay đổi (thêm stack, đổi kiến trúc): `/aidlc:develop cập nhật tech.md của {project} ...`.

### 4.1. Tạo tài liệu (Phase02): `aidlc:spec`

| Người | Hành động |
| --- | --- |
| Member | Study, làm rõ HLR; chạy skill; tự review (Gate 1) |
| Thành viên khác trong team | Peer-review nội bộ (Gate 2) |
| Leader | Approve (Gate 3), trả lời Q&A |

Input: `docs/specs/{spec}/HLR.md`, Q&A trong `docs/QAs/`, wireframe / HTML trong `docs/UI/`.

```text
/aidlc:spec viết SRS cho {spec}, input: docs/specs/{spec}/HLR.md, wireframe: docs/UI/{feature}/
/aidlc:spec viết BD cho {spec}
/aidlc:spec sửa SRS của {spec}: thêm validate độ dài tiêu đề tối đa 100 ký tự
/aidlc:spec xuất word SRS của {spec}
```

- SRS: Claude làm rõ yêu cầu, lập outline và bảng truy vết yêu cầu → FR, sinh SRS theo template, tự kiểm tra checklist rồi trình người chạy skill duyệt.
- BD: viết sau khi SRS đã duyệt. Claude đọc SRS rồi sinh BD trong cùng thư mục spec.
- File đã tồn tại thì skill tự chuyển sang chế độ sửa.
- Xuất DOCX chỉ sau khi tài liệu đã duyệt.

### 4.2. Tạo testcase (Phase03, Tester): `aidlc:testcase`

| Người | Hành động |
| --- | --- |
| Tester | Chạy skill, tự review testcase, đưa Open Questions vào Q&A, xuất Excel |
| Tester khác / Leader | Peer-review testcase |
| Leader | Xác nhận testcase, expected result, acceptance criteria |

Input: SRS / BD đã duyệt. Claude đọc theo thứ tự `SRS.md` → `BD.md` → `details/*/requirements.md`.

```text
/aidlc:testcase viết testcase cho {spec}
/aidlc:testcase viết testcase cho {spec}, detail dashboard
/aidlc:testcase cập nhật testcase của {spec}: Q&A số 3 đã có câu trả lời
/aidlc:testcase xuất excel testcase của {spec}
```

- Output: `{spec}/testcases/{name}.md`. Claude chọn cách tách file (cả spec, theo detail, theo nhóm nghiệp vụ) và báo lại.
- Testcase chia 8 nhóm (Navigation, Permission, UI, State / Flow, Logic, Performance, Security, Impact), dùng 4 kỹ thuật EP / BVA / ST / EG, có truy vết requirement ↔ testcase.
- Điểm chưa rõ được đưa vào mục **Open Questions**, không sinh testcase cho các điểm đó. Đưa câu hỏi vào `docs/QAs/{feature}.md`, có câu trả lời thì chạy lại lệnh cập nhật.
- Excel: file `{name}-{version}.xlsx`. Có `docs/templates/testcase.xlsx` thì xuất theo template đó.
- Sau khi fix bug: "tạo testcase cho bug vừa fix" để bổ sung testcase.

### 4.3. Develop (Phase03, Dev): `aidlc:develop`

| Người | Hành động |
| --- | --- |
| Dev | Chạy skill, duyệt `requirements.md` → `design.md` → `tasks.md`, cho AI code, self-test |
| Leader / Dev khác | Review TDD (`design.md`, `tasks.md`) trước khi code |

**Feature mới (spec flow).** Input: SRS / BD đã duyệt.

```text
/aidlc:develop tạo spec cho {spec}, detail dashboard
```

Claude lần lượt soạn `requirements.md` → `design.md` → `tasks.md`, **dừng ở mỗi bước để bạn duyệt** (gate review TDD). `requirements.md` trích BR / FR từ SRS, giữ nguyên ID để truy vết; yêu cầu kỹ thuật riêng của platform được đánh dấu để báo team cập nhật SRS.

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

Claude soạn một file (`fixbug_{bug}.md`, `cr_{cr}.md` hoặc `plan.md`) trong detail tương ứng và chờ bạn duyệt trước khi code. Phạm vi lớn hơn dự kiến thì Claude đề xuất chuyển sang spec flow. Thay đổi rất nhỏ (sửa text, một điều kiện hiển nhiên) thì Claude sửa thẳng, không tạo file.

### 4.4. Review (Phase03–04): `aidlc:review`

| Người | Hành động |
| --- | --- |
| Dev | Chạy skill trong session mới (Gate 1: AI review), sửa theo report, làm checklist Domain Review (Gate 2) |
| Leader / Dev khác | Peer-review PR (Gate 3), dùng phần Architecture Review của report |

Nên review trong **session mới**: session vừa viết code khó thấy lỗi của chính nó.

```text
/aidlc:review review code vừa viết cho {spec}/dashboard
/aidlc:review review theo fixbug_{bug}.md
review lại          # sau khi đã sửa theo report
```

Report có 3 phần:

| Phần | Người dùng | Nội dung |
| --- | --- | --- |
| Code Review | Dev | Lỗi AI tìm thấy và đã xác minh, phân loại Critical / Required / Consider / Nit / FYI |
| Domain Review | Dev | Checklist các điểm AI hay bỏ sót, dev tự kiểm tra |
| Architecture Review | Leader / Dev khác | Gợi ý cho người peer-review khi review PR |

- Output: `{detail}/reviews/report-{scope}-YYMMDD-HHmm.md`. Tên theo phạm vi: `report-{function}`, `report-full`, `report-plan`, `report-cr-{cr}`, `report-fixbug-{bug}`.
- "Review lại" cập nhật chính report đó và giữ lịch sử từng vòng.
- Report là input cho 3 gate review code (xem [aidlc.md](aidlc.md) mục 7), không thay thế review của người.

## 5. Hành vi tự động (hook)

| Khi nào | Plugin làm gì |
| --- | --- |
| Bắt đầu session | Nạp quy tắc AIDLC, coi steering là rule của dự án (CLAUDE.md và `.claude/rules/` vẫn ưu tiên hơn khi mâu thuẫn) |
| Claude vừa tạo `details/*/tasks.md` | Hỏi một lần: có muốn tạo testcase không |
| Cuối lượt có sửa code | Thay đổi đáng kể thì đề xuất review và testcase |
| Cuối lượt, session có dùng skill aidlc | Bạn vừa sửa / chê output của skill thì Claude tự ghi retro log |

Mỗi đề xuất chỉ hỏi một lần; từ chối thì Claude không nhắc lại. Tắt toàn bộ: disable plugin bằng `/plugin`.

## 6. Perspective và retro

**Perspective** là ghi chú của team về cách làm từng loại tài liệu (điểm cần tập trung, mức chi tiết, thuật ngữ, lỗi hay gặp), đặt trong `docs/perspectives/` (`SRS.md`, `BD.md`, `testcase.md`, `review.md`, `spec/*.md`, ...). Claude đọc file tương ứng trước khi soạn. Perspective không phải nguồn yêu cầu nghiệp vụ.

**Retro:** khi bạn sửa, chê hoặc bắt Claude làm lại output của skill, Claude tự ghi retro log vào `docs/audits/retro/`. Định kỳ chạy:

```text
/aidlc:retro
```

Claude đưa bài học vào perspective và ghi feedback cho người phụ trách plugin.

## 7. FAQ

**Claude không gọi đúng skill?** Gõ lệnh trực tiếp (`/aidlc:spec`, ...) hoặc nói rõ "dùng skill aidlc:spec".

**Không thấy lệnh `/aidlc:`?** Kiểm tra đã chạy `claude plugin marketplace add .` (mục 1.3) và gõ `/reload-plugins`.

**Muốn dừng ở bản nháp, chưa code?** Spec flow và quick flow luôn dừng chờ duyệt. Không xác nhận bước tiếp theo là được.

**Steering mâu thuẫn với CLAUDE.md / rule của dự án?** CLAUDE.md và `.claude/rules/` thắng; phần không mâu thuẫn của steering vẫn áp dụng.
