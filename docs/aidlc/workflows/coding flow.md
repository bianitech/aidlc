# Coding Flow

Flow phát triển code sử dụng AI với skill `aidlc-workflow` + `aidlc-review`.

---

## Các quy trình

| # | Quy trình | Skill | Thư mục output |
|---|-----------|-------|----------------|
| 1 | [Quy trình tạo Steering](#quy-trình-tạo-steering) | `aidlc-workflow` | `context/steering/` |
| 2 | [Quy trình tạo Spec & Triển khai Task](#quy-trình-tạo-spec--triển-khai-task) | `aidlc-workflow` | `context/specs/<feature>/` |
| 3 | [Quy trình review code](#quy-trình-review-code) | `aidlc-review` | `context/reviews/{feature}/` |

### Flow tổng quan

```mermaid
flowchart LR
    Steering[1. Tạo Steering] --> Task[2. Phát triển tính năng<br> Change request, Fixbug]
    Task --> Review[3. Review code]
```

> Thứ tự chuẩn: **Steering → Spec → Code → Review**. Steering là "hợp đồng" giúp AI nhất quán xuyên dự án.

---

## Quy trình tạo Steering

**Mục đích:** Tạo tài liệu steering để AI hiểu ngữ cảnh dự án — tech stack, cấu trúc code, business rules — trước khi bắt đầu viết code.
**Thực hiện khi:** Lần đầu setup dự án, hoặc khi có thay đổi lớn về tech stack / kiến trúc.

![[Coding] Steering](diagrams/%5BCoding%5D%20Steering.png)

### Quality Gate

**Self-review:** Sau khi AI sinh steering, người tạo phải tự review và update field sau vào frontmatter của các file spec trước khi chuyển sang bước peer-review:

```yaml
---
status: reviewed
---
```

Có thể tham khảo [docs/checklists/steering.md](checklists/steering.md) để định hướng. Các tiêu chí chỉ mang tính tham khảo — việc áp dụng tiêu chí nào là do member tự quyết định. Chất lượng output sẽ được dự án kiểm soát thêm bằng action peer-review.

**Peer-review:** Leader / BrSE review qua MR comment hoặc thread chat.

Khi approve, người review cần update các field sau vào frontmatter của các file spec:

```yaml
---
reviewer: <tên người review>
reviewed-at: <ngày review, YYYY-MM-DD>
status: approved
---
```

### Skill sử dụng

`aidlc-workflow` — chế độ tạo steering.

### Cách kích hoạt dùng

Hai cách chủ động, đều dùng prompt chứa keyword `steering`:

```text
# Cách 1 — mô tả trực tiếp (keyword: steering)
Tạo steering cho dự án này. Stack: NestJS, PostgreSQL, React.

# Cách 2 — nạp skill tường minh rồi mô tả (keyword: steering)
/aidlc-workflow
Tạo steering cho dự án này. Stack: NestJS, PostgreSQL, React.
```

### Thư mục output

```
context/
└── steering/
    ├── product.md   # Domain, entity, business rules
    ├── tech.md      # Stack, coding standards
    └── structure.md # Kiến trúc, thư mục
```

## Quy trình tạo Spec & Triển khai Task

**Mục đích:** Thiết kế giải pháp kỹ thuật cho một feature, sau đó triển khai code theo từng task đã được AI lên kế hoạch.
**Thực hiện khi:** Mỗi khi thực hiện 1 task coding: New feature, CR, fixbug.

![[Coding] Task](diagrams/%5BCoding%5D%20Task.png)

> Note 1: Xem chi tiết tại mục [Quy trình review code](#quy-trình-review-code) bên dưới.<br>
> Note 2: Tiêu chí review sẽ được AI đề xuất trong [Review Report] mục 3 [Peer review].

### Quality Gate — Spec

**Self-review:** Sau khi AI sinh spec, người tạo phải tự review và update field sau vào frontmatter của các file spec trước khi chuyển sang bước peer-review:

```yaml
---
status: reviewed
---
```

Có thể tham khảo [docs/checklists/spec.md](checklists/spec.md) để định hướng. Các tiêu chí chỉ mang tính tham khảo — việc áp dụng tiêu chí nào là do member tự quyết định.

**Peer-review:** Leader / BrSE review qua MR comment hoặc thread chat.

Khi approve, người review cần update các field sau vào frontmatter của các file spec:

```yaml
---
reviewer: <tên người review>
reviewed-at: <ngày review, YYYY-MM-DD>
status: approved
---
```

### Quality Gate — Code

Xem mục [Quy trình review code](#quy-trình-review-code) bên dưới.

### Skill sử dụng

`aidlc-workflow` — chế độ tạo spec và triển khai task. Sau khi code xong, chuyển tiếp sang `aidlc-review` cho bước review (xem [Quy trình review code](#quy-trình-review-code)).

### Cách kích hoạt dùng

Hai cách chủ động, đều dùng prompt chứa keyword `spec` / `triển khai`:

```text
# Cách 1 — mô tả trực tiếp (keyword: spec, requirement)
Tạo spec cho tính năng user-auth: đăng ký email, xác thực OTP, đăng nhập JWT.

# Cách 2 — nạp skill tường minh rồi mô tả (keyword: triển khai)
/aidlc-workflow
Triển khai tasks của feature user-auth.
```

Mỗi bước AI dừng chờ xác nhận trước khi tiếp.

### Thư mục output

```
context/
└── specs/<feature>/
    ├── requirements.md  # Cái gì & tại sao
    ├── design.md        # Làm thế nào
    ├── tasks.md         # Thứ tự triển khai
    ├── cr-{name}.md     # spec change request xxx cho feature này. Sau khi implement nên merge các thay đổi vào requirements.md, design.md
    ├── fixbug-{name}.md  # spec fixbug xxx cho feature này.
    └── plan.md.         # Dùng cho task mới, đơn giản - nếu triển khai đủ 3 file requirements.md, design.md, tasks.md thì quá tốn kém. VD: viết 1 page privacy-policy tĩnh
```

## Quy trình review code

**Mục đích:** Kiểm soát chất lượng code với 3 lượt review — AI review, developer self-review, và peer-review của Tech Lead / Dev khác — nhằm phát hiện lỗi sớm và đảm bảo code đạt chuẩn dự án.
**Thực hiện khi:** Sau khi hoàn thành code của flow triển khai task, trước khi push MR.

### Sequence

```mermaid
sequenceDiagram
    participant Dev
    participant AI
    participant Lead as Tech Lead / Dev khác

    AI-->>Dev: aidlc-workflow hoàn thành code\n→ hỏi "Bạn có muốn review không?"
    alt Dev đồng ý hoặc chủ động gõ /aidlc-review
        Dev->>AI: Xác nhận review
    end

    rect rgb(230, 245, 255)
    Note over Dev, AI: Step 1 — AI Review
    AI->>AI: Review code theo checklist kỹ thuật
    AI-->>Dev: Ghi kết quả vào report
    alt Có lỗi ❌
        AI->>AI: Fix lỗi
        AI->>AI: Re-review, cập nhật trạng thái issue
        AI-->>Dev: Cập nhật report
    end
    end

    rect rgb(255, 245, 230)
    Note over Dev, AI: Step 2 — Dev Self-Review
    Dev->>Dev: Đọc report, review code theo tiêu chí trong file
    Dev->>Dev: Tick [x], nhập action từng mục sau khi xác nhận OK
    end

    rect rgb(230, 255, 230)
    Note over Dev, Lead: Step 3 — Peer review
    Dev->>Lead: Push MR (chứa code, file  review-report, spec)
    Lead->>Lead: Đọc mục Peer review trong report\nđể xác định focus point
    Lead->>Lead: Review MR
    Lead-->>Dev: Comment trực tiếp trên MR
    Lead-->>Dev: Approve → Merge
    end
```

### Các step chính trong quy rình review code

| Step | Người thực hiện | Tiêu chí review |
|------|----------------|-----------------|
| **1 — AI Review** | AI | Các hạng mục AI có thể chủ động kiểm tra được từ source code: coding convention, code style & format...<br>**~26 tiêu chí cố định** + tiêu chí động tùy ngữ cảnh. |
| **2 — Dev Self-Review** | Developer | Các tiêu chí AI hay gặp lỗi hoặc chỉ con người mới xác nhận được: tích hợp thực tế, nghiệp vụ ngầm ...<br>**Tối đa 10 tiêu chí nổi bật nhất**, AI lọc theo scope. |
| **3 — Peer review** | Leader / Dev khác | Góc nhìn tổng quát, nguyên tắc ở mức hệ thống: architecture boundary, API contract stability...<br>**2–4 câu hỏi cụ thể** tập trung review đúng điểm rủi ro. |

### Skill sử dụng

`aidlc-review` — sinh tiêu chí self-review cho developer và tiêu chí peer-review cho leader/dev khác, ghi kết quả vào file report.

### Cách kích hoạt dùng

Hai cách chủ động, đều dùng prompt chứa keyword `review`:

```text
# Cách 1 — mô tả trực tiếp (keyword: review)
Review code của feature user-auth.

# Cách 2 — nạp skill tường minh rồi mô tả (keyword: review)
/aidlc-review
Review các thay đổi trong MR của feature user-auth.
```

Ngoài ra, sau khi `aidlc-workflow` hoàn thành code, AI sẽ chủ động hỏi "Bạn có muốn review không?" — trả lời đồng ý cũng kích hoạt flow này.

### Thư mục output — file report

Lưu tại `context/reviews/{feature}/review-report-YYMMDD-HHmm.md` trong repo code. File report có cấu trúc như dưới đây.

- **Mục AI Review** — AI tự điền và tự cập nhật sau mỗi lần re-review.
- **Mục Dev Self-Review** — Dev duyệt từng tiêu chí trong file report, tick `[x]`, nhập **hành động** — **lý do** (Ví dụ: "Thêm null check ở line 42 — tránh panic khi value rỗng"_) vào cột action sau khi xác nhận OK. Điều kiện bắt buộc trước khi push MR.
- **Mục Peer review** — Leader / Dev khác tham khảo để biết nên tập trung review điểm nào trên MR. Feedback comment trực tiếp trên MR, không tick vào file.

```markdown
# Review Report — {feature}
Scope: ... | Ngày: ... | Files: ...

## AI Review
### Phạm vi ảnh hưởng
| STT | Phạm vi ảnh hưởng |  |
...

### Kết quả review
Tóm tắt: ✅ X | ❌ Y | ⚠️ Z | N/A W

#### ❌ #1 Tên tiêu chí
    - Hiện trạng: ...
    - Vấn đề / Rủi ro: ...
    - Vị trí: file:line
    - Đề xuất: {AI Agent sẽ đề xuất giải pháp}
    - Action: {AI agent / Dev cần nhập hành động fix thực tế trước khi tick [x]}
    ...
...

## Dev Self-Review
- [] #1 Tiêu chí 1
    - Hiện trạng: ...
    - Vấn đề / Rủi ro: ...
    - Vị trí: file:line
    - Đề xuất: {AI Agent sẽ đề xuất giải pháp}
    - Action: {Dev cần nhập hành động fix thực tế trước khi tick [x]}
    ...
...

## Peer review (Tech Lead trên MR)
- Tiêu chí 1
...
```

---

## Quy tắc chung

| Điều | Lưu ý |
|------|--------|
| Thứ tự | Steering → Spec → Code |
| Steering trước | Là "hợp đồng" giúp AI nhất quán xuyên dự án |
| Điều kiện task / bug nhỏ | Không đổi API contract, không ảnh hưởng module khác, ≤ 3 file |
| Bế tắc | Sau 3 lần review không đạt → chuyển Tech Lead quyết định |

---

## Phụ lục

### Tiêu chí AI agent xác định 1 task sẽ áp dụng vibe code

>Khả năng xác định mode này đã tích hợp sẵn trong skill aidlc-workflow.

AI đánh giá theo bản chất thay đổi và rủi ro thực chất để quyết định task có thực thi theo vibe mode không.
AI sẽ chỉ áp dụng Vibe code khi thỏa **cả hai** nhóm dưới đây.

1. **Bản chất thay đổi** (thay đổi thuộc loại thấp rủi ro):
    - Chỉnh sửa text/copy, label, message, string literal không ảnh hưởng logic
    - Config đơn lẻ, env var, constant không liên quan đến flow
    - Rename thuần túy không thay đổi behavior
    - Format/style, import order, linting auto-fix
    - Thêm log hoặc comment giải thích, không đổi logic
    - Hàm helper nhỏ isolated (< ~20 dòng), không có side effect

2. **Phạm vi ảnh hưởng** (không có rủi ro lan rộng):
    - Không có thay đổi DB (schema, migration, query mới)
    - Không có thay đổi API/interface public (endpoint, contract, event)
    - Không ảnh hưởng luồng nghiệp vụ hiện có
    - Không ảnh hưởng cross-module hoặc cross-service
    - Phạm vi thay đổi ≤ 2 file và diff có nghĩa ≤ ~20 dòng (không tính blank line, import, format)

### Tiêu chí AI agent xác định 1 task sẽ áp dụng spec mode hay plan mode

>Khả năng xác định mode này đã tích hợp sẵn trong skill aidlc-workflow.

Task chạm **bất kỳ** đặc điểm nào sau đây thì thuộc Spec mode (không dùng Plan mode):

1. Tạo màn hình quản lý mới có thao tác dữ liệu (CRUD)
2. Tạo một workflow hoặc business flow mới
3. Thay đổi architecture hoặc system design
4. Thay đổi DB schema/data với migration không trivial
5. Thay đổi API/public contract cần compatibility hoặc coordination
6. Cần integration mới hoặc integration flow phức tạp
7. Thay đổi security/authorization hoặc data integrity
8. Có business rule/workflow (> 3 bước) hoặc nhiều trạng thái (> 5 trạng thái)
9. Có technical/business uncertainty cần investigation hoặc design
