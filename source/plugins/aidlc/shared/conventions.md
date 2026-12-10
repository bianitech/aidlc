# AIDLC — Quy ước dùng chung (config, cấu trúc steering và spec, perspective)

Mọi skill trong plugin `aidlc` đọc file này trước khi làm việc.

## Quy tắc

1. Tìm `aidlc.config.yml` ở project root.
2. Không có file hoặc thiếu key → dùng giá trị mặc định ở bảng dưới. Không tự tạo file config.
3. Mọi đường dẫn tính từ project root.
4. Mỗi key là một biến cùng tên (vd. `specs_dir` → `{specs_dir}`), dùng chung cho mọi skill và flow file.

## Key và giá trị mặc định

| Key / biến | Mặc định | Ý nghĩa |
|------------|----------|---------|
| `specs_dir` | `docs/specs` | Gốc chứa toàn bộ spec (xem § Cấu trúc thư mục spec) |
| `steering_dir` | `docs/steerings` | Gốc chứa steering: `overview.md` + steering từng project (xem § Cấu trúc thư mục steering) |
| `template_dir` | `docs/templates` | Template của dự án: `testcase.xlsx` (export Excel), `testcase.md` (cấu trúc file test case) |
| `perspective_dir` | `docs/perspectives` | File quan điểm (perspective) của dự án |
| `retro_dir` | `docs/retro` | Retro log và `feedback.md` cho plugin owner (skill `retro`) |
| `review_impact_analysis` | `false` | `aidlc:review` có phân tích phạm vi ảnh hưởng của code change không. `true` → thêm bước phân tích, bảng "Phạm vi ảnh hưởng" và mục dev xác nhận trong report |

## Cấu trúc thư mục steering

Một bộ tài liệu có thể phục vụ nhiều project (web, mobile, API, admin…). Steering chia hai tầng:

```
{steering_dir}/
├── overview.md                  # toàn hệ thống — dưới 100 dòng
└── {project}/                   ← {project_steering_dir}
    ├── product.md               # điểm vào: domain & nghiệp vụ + bản đồ steering (Section 0)
    ├── tech.md                  # stack & coding standards
    ├── structure.md             # kiến trúc & cấu trúc thư mục
    └── details/                 # tùy chọn: steering cho case cụ thể, mỗi chủ đề một file
```

- **`overview.md`** — bức tranh tổng, **dưới 100 dòng**: hệ thống làm gì, danh sách project (tên thư mục `{project}`, vai trò, stack một dòng, đường dẫn code), project nào gọi project nào, thuật ngữ cốt lõi và `GBR-XXX` dùng chung nhiều project. Chi tiết đưa xuống `{project}/`.
- **`{project}/`** — steering riêng của một project. Nội dung chỉ đúng với một project không ghi vào `overview.md`.
- Dự án chỉ có một project vẫn dùng cấu trúc này (một thư mục `{project}`).
- ID `GBR-XXX` không trùng trong toàn bộ `{steering_dir}`.

### Xác định `{project}`

1. User nêu tên project → dùng.
2. Đang làm việc với một detail → phần trước dấu `_` đầu tiên của `{detail}`.
3. Không có detail (vibe code, review không gắn spec…) → khớp file code đang làm với đường dẫn code của các project trong `overview.md`.
4. Không xác định được → hỏi user.

### Đọc steering

Khi skill/flow ghi "đọc steering": đọc `{steering_dir}/overview.md` và `{project_steering_dir}/product.md` (điểm vào). File steering khác của project (`tech.md`, `structure.md`, `details/*.md`) chỉ đọc khi việc đang làm khớp cột "Khi nào đọc" ở `product.md` Section 0 (Bản đồ steering); có viết hoặc sửa code thì luôn đọc `tech.md` và `structure.md`. Chỉ đọc steering của project khác khi việc đang làm chạm tới project đó (vd. đổi API mà project khác gọi).

`{project}/` mâu thuẫn `overview.md` → `{project}/` thắng cho project đó; báo user để sửa một trong hai file.

## Cấu trúc thư mục spec

```
{specs_dir}/
└── {spec}/                              ← {spec_dir}
    ├── SRS.md                           # dùng chung cho mọi team (skill spec)
    ├── BD.md                            # dùng chung cho mọi team (skill spec)
    ├── wireframes/
    ├── testcases/                       # skill testcase
    └── details/
        └── {project}[_{subspec}]/       ← {detail_dir}
            ├── requirements.md          # skill develop — spec flow
            ├── design.md                # tương đương TDD / Detailed Design
            ├── tasks.md
            ├── plan_{plan}.md           # skill develop — quick flow plan
            ├── fixbug_{bug}.md          # skill develop — quick flow fixbug
            ├── cr_{cr}.md               # skill develop — quick flow cr
            ├── ref_{file}.md            # file trỏ tới tài liệu xuyên project ở detail khác
            └── reviews/
                └── {task}-YYMMDD-HHmm.md          # skill review
```

### Biến dẫn xuất

| Biến | Giá trị |
|------|---------|
| `{project}` | Tên project (kebab-case, không chứa `_`, vd. `web-admin`, `android-app`, `api`). Trùng tên thư mục trong `{steering_dir}/` |
| `{project_steering_dir}` | `{steering_dir}/{project}` |
| `{spec}` | Tên thư mục spec (kebab-case, vd. `article-management`) |
| `{spec_dir}` | `{specs_dir}/{spec}` |
| `{detail}` | Tên detail: `{project}` hoặc `{project}_{subspec}` (vd. `web-admin`, `android-app`, `api_comment`) |
| `{detail_dir}` | `{spec_dir}/details/{detail}` |
| `{plan}` / `{cr}` / `{bug}` | Tên file Quick Flow (kebab-case, vd. `export-csv`, `login-timeout`). **Duy nhất trong cả `{spec_dir}`** (mọi detail) để tham chiếu bằng tên file không mơ hồ trong cả spec (file trỏ, requirement ID của test case, tên review report) |

### Xác định `{spec}`

Mọi artifact (kể cả review, test case, fix bug, CR) luôn gắn với một spec:
1. User nêu tên spec → dùng.
2. Không nêu → tìm trong `{specs_dir}/` spec phù hợp với yêu cầu (theo tên thư mục, SRS/requirements, code liên quan). Tìm thấy → thông báo spec đã chọn.
3. Không có spec phù hợp → tạo thư mục spec mới, thông báo tên cho user.

### Xác định `{detail}`

Chỉ áp dụng cho artifact nằm trong `details/` (requirements, design, tasks, plan, fixbug, CR, review):
1. Việc đang làm thuộc tài liệu mà một file trỏ `ref_*.md` trỏ tới → dùng detail của tài liệu chính (theo field `ref`; nhiều tài liệu → chọn tài liệu khớp việc đang làm, không rõ → hỏi user), không dùng thư mục chứa file trỏ — kể cả khi user nêu tên thư mục đó (§ Tài liệu xuyên project).
2. User nêu tên detail → dùng.
3. Không nêu → liệt kê các thư mục trong `{spec_dir}/details/`, bỏ qua thư mục chỉ chứa file trỏ. Chỉ có một và phù hợp → dùng; nhiều → hỏi user chọn.
4. Chưa có detail phù hợp → đề xuất tên mới theo `{project}[_{subspec}]` (tên project lấy từ `overview.md`) và hỏi user xác nhận. Chỉ thêm `_{subspec}` khi project đó được chia thành nhiều bộ detail.

### Quan hệ SRS/BD ↔ detail

- SRS, BD là tài liệu chung cho mọi team. Một spec có thể có nhiều detail: chia theo project, hoặc một project chia thành nhiều bộ để triển khai dần.
- Có SRS/BD → `requirements.md` của detail trích BR/FR từ SRS (giữ trace ID) cho phạm vi detail đó. Được thêm yêu cầu kỹ thuật riêng của project; khi đó đánh dấu rõ là yêu cầu chưa có trong SRS và nhắc dev báo team cập nhật SRS.
- Không có SRS/BD (không phải dự án nào cũng làm) → tạo thẳng `requirements.md` trong detail.

### Tài liệu xuyên project

Một tài liệu (bộ `requirements.md` / `design.md` / `tasks.md`, plan, CR, fixbug) thay đổi code của nhiều project → vẫn viết **một** tài liệu, để review một lần và giữ thứ tự bước ở một chỗ:

1. **Tài liệu chính** đặt ở detail của project chính — project chứa phần lớn thay đổi hoặc sở hữu tính năng. Không rõ → hỏi user. Phần của project khác đủ lớn để giao/triển khai riêng (vd. người/team khác làm, hoặc merge/release tách khỏi project chính) → tạo detail riêng cho project đó như bình thường, không dùng file trỏ. Không chắc nên tách hay gộp → hỏi user.
2. **Nhãn project:** mỗi bước (plan, CR, fixbug) và mỗi subtask (`tasks.md`) mở đầu tên bằng `[{project}]`.
3. **File trỏ:** mỗi project khác bị ảnh hưởng có một file trỏ cùng spec, cùng subspec với tài liệu chính, tên là `ref_` + tên file tài liệu chính (template `skills/develop/templates/ref.md`):
   - `{spec_dir}/details/{main-project}[_{subspec}]/{file}` → `{spec_dir}/details/{project}[_{subspec}]/ref_{file}`.
   - Bộ 3 → một file `ref_spec.md`.
   - Vd. `pwa/plan_export-csv.md` → `desktop/ref_plan_export-csv.md`; `pwa_subfeat01/design.md` → `desktop_subfeat01/ref_spec.md`.
   - Chưa có thư mục → tạo thư mục chỉ chứa file trỏ.
   - Field `ref` luôn là list: một file trỏ dùng chung cho mọi tài liệu chính cùng tên file (vd. `desktop_subfeat01/ref_spec.md` trỏ tới cả `pwa_subfeat01/design.md` và `api_subfeat01/design.md`).
   - Chỉ chứa frontmatter và link tới tài liệu chính — không chép nội dung, kể cả danh sách bước.
4. **Danh sách file trỏ:** tài liệu chính khai báo `pointers` trong frontmatter — đường dẫn file trỏ tính từ `{spec_dir}/details/` (vd. `desktop/ref_plan_export-csv.md`). Bộ 3 chỉ khai báo ở `design.md`.
5. **Đồng bộ:** mỗi lần tạo/cập nhật tài liệu chính, so các project bị đụng (nhãn `[{project}]`, bảng file thay đổi) với `pointers`, rồi cập nhật `pointers` và báo user các file trỏ đã tạo/sửa/xoá:
   - Project mới bị đụng, chưa có file trỏ → tạo file trỏ, `ref` chỉ có tài liệu này.
   - File trỏ đã có nhưng `ref` chưa có tài liệu này → thêm đường dẫn vào `ref` và link vào nội dung.
   - Project không còn bị đụng → bỏ tài liệu này khỏi `ref` và link; `ref` rỗng → xoá file trỏ.
6. **Đọc steering:** đọc steering của project chính và của mọi project bị đụng (§ Đọc steering) — kể cả khi `pointers` chưa có (lúc soạn `requirements.md`); bước nào sửa code project nào thì đọc `tech.md`, `structure.md` của project đó.
7. **Skill khác** gặp `ref_*.md` → đi theo `ref` tới tài liệu chính, không coi file trỏ là artifact. `ref` có nhiều tài liệu → chọn tài liệu khớp việc đang làm; không rõ → hỏi user. Review report đặt ở detail của tài liệu chính, không cần file trỏ.

## Perspective (quan điểm dự án)

### Dùng để làm gì

Perspective là quan điểm riêng của dự án về **cách làm** một loại artifact, do team viết và tích luỹ dần: nên tập trung vào đâu, mức chi tiết, thuật ngữ, quy ước đặt tên, lỗi hay gặp cần tránh, những gì dự án này luôn/không bao giờ làm.

Perspective **không phải** nguồn requirement: không thêm, bớt hay sửa yêu cầu nghiệp vụ dựa trên perspective.

### File theo artifact

| Artifact | Skill / flow | File perspective |
|----------|--------------|------------------|
| Review report | `review` | `{perspective_dir}/review.md` |
| Test case | `testcase` | `{perspective_dir}/testcase.md` |
| Steering (`overview.md`, `product.md`, `tech.md`, `structure.md`) | `develop` — steering flow | `{perspective_dir}/steering.md` |
| SRS | `spec` — SRS mode | `{perspective_dir}/SRS.md` |
| BD | `spec` — BD mode | `{perspective_dir}/BD.md` |
| `requirements.md` | `develop` — spec flow | `{perspective_dir}/spec/requirements.md` |
| `design.md` | `develop` — spec flow | `{perspective_dir}/spec/design.md` |
| `tasks.md` | `develop` — spec flow | `{perspective_dir}/spec/task.md` |
| Plan | `develop` — quick flow `plan` | `{perspective_dir}/spec/plan.md` |
| Change request | `develop` — quick flow `cr` | `{perspective_dir}/spec/cr.md` |
| Fix bug | `develop` — quick flow `fixbug` | `{perspective_dir}/spec/fixbug.md` |

### Khi nào đọc

- Đọc **ngay trước khi soạn** artifact, sau khi đã đọc input (requirement, spec, steering, code cần review). Không đọc từ đầu phiên.
- Flow tạo nhiều artifact (vd. `requirements.md` → `design.md` → `tasks.md`): đọc file perspective của **từng** artifact ngay trước artifact đó.
- Cập nhật artifact đã có: vẫn đọc perspective, nhưng chỉ áp dụng cho phần đang sửa — không viết lại phần khác chỉ để khớp perspective.
- File không tồn tại → bỏ qua, không hỏi user, không tạo file rỗng.
- Skill được tạo/sửa perspective khi cần (vd. `retro` ghi lesson từ retro log). File mới mở đầu bằng heading `# Perspective — {artifact}`. Sau khi ghi, báo user file và nội dung đã ghi.

### Thứ tự ưu tiên khi mâu thuẫn

1. Yêu cầu trực tiếp của user trong phiên hiện tại.
2. Quy tắc bắt buộc của skill: Red Flags, Gate, format và cấu trúc output, template.
3. Nguồn sự thật của feature: requirement, SRS/BD, spec đã approved, steering.
4. **Perspective.**
5. Hướng dẫn mặc định và best practice trong `references/` của skill.

Perspective chỉ ghi đè mục 5. Khi bỏ qua một điểm trong perspective vì mâu thuẫn với mục 1–3, ghi ngắn lý do vào phần Open Questions / ghi chú của artifact.

### Cách áp dụng

- Điều chỉnh cho đúng feature đang làm, không chép nguyên văn perspective vào artifact.
- Điểm nào trong perspective không liên quan đến feature hiện tại → bỏ qua.
- Perspective có mục checklist → dùng như checklist bổ sung trong bước self-review / quality gate của skill.

## Ví dụ `aidlc.config.yml`

File mẫu đầy đủ: `aidlc.config.yml` (cùng thư mục với file này). Chỉ cần khai báo key muốn đổi:

```yaml
specs_dir: specs
steering_dir: docs/steerings
```
