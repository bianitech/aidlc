# SRS Flow

Flow viết SRS (Software Requirements Specification) sử dụng AI với skill `aidlc-spec`.

---

## Quy trình

![[RA] Create SRS](diagrams/%5BRA%5D%20Create%20SRS.png)

> Note 1: Nếu BrSE nghỉ nhiều ngày, team có đủ thông tin để tự đảm bảo nội dung SRS đúng theo các nguồn thảo luận. Team có thể triển khai implement trước để đảm bảo tiến độ dự án. BrSE sẽ thực hiện peer-review, feedback lại sau.<br>
> **Bế tắc:** Sau 3 lần review không đạt → chuyển PM quyết định

---

## Thu thập yêu cầu (trước khi tạo SRS)

Trước khi tạo SRS, user nên thu thập tài liệu thô từ khách hàng (chat, file xlsx/pdf, meeting notes, wireframe...) và lưu vào `docs/drafts/{feature}/`.

User nên convert các dịch dạng pdf, excel, doc, ... về định dạng ".md" hoặc ".txt" thân thiện hơn với AI agent.

**Mục đích:**
- Làm **đầu vào** cho skill `aidlc-spec` khi tạo SRS
- **Lưu vết** nguồn gốc yêu cầu để đối chiếu khi cần

> HLR là tài liệu nháp, chưa được xác nhận. Không dùng HLR để implement trực tiếp — phải chuyển thành SRS trước.

---

## Skill sử dụng: `aidlc-spec`

### Khi nào dùng

- Nhận requirement mới từ khách hàng, cần chuẩn hóa thành SRS
- Bổ sung/cập nhật SRS cho feature hiện có
- Chuyển đổi tài liệu draft (xlsx, pdf) sang format chuẩn markdown

### Input

| Input | Bắt buộc | Mô tả |
|-------|----------|-------|
| Mô tả nghiệp vụ | ✅ | High-level requirement hoặc đường dẫn file trong `docs/drafts/` |
| User roles | Khuyến khích | Ai dùng, phân quyền gì |
| UI/UX reference | Khuyến khích | Mockup, wireframe, hoặc mô tả màn hình |
| Technical context | Tùy chọn | API, integration, platform constraints |

### Output

- [docs/specs/{feature}/SRS.md](specs/)
- [docs/specs/{feature}/BD.md](specs/) (optional)

### Cách dùng

```text
# Tạo SRS từ mô tả nghiệp vụ
Tạo SRS cho tính năng {feature}:
- User ...
- Hệ thống ...

# Tạo SRS từ file draft
Tạo SRS cho {feature} dựa trên file docs/drafts/{feature}/{draft-file}.xlsx

# Cập nhật SRS hiện có
Cập nhật docs/specs/overview.md: thêm Epic {N} — {tên epic}
```

Hoặc **kích hoạt skill chủ động:** gõ `/aidlc-spec` trong chat box để nạp skill một cách tường minh trước khi mô tả yêu cầu:

```text
/aidlc-spec
Tạo SRS cho tính năng {feature}: ...
```

---

## Quality Gate

### Self-review

Sau khi AI sinh SRS, người tạo phải tự review và update field sau vào frontmatter của file SRS trước khi chuyển sang bước peer-review:

```yaml
---
status: reviewed
---
```

### Peer-review

Người review (Leader hoặc BrSE) thực hiện review qua một trong hai kênh:

- **MR comment** — comment trực tiếp vào từng dòng trong Merge Request
- **Thread chat** — phản hồi trên thread chat của team

Khi approve, người review cần update các field sau vào frontmatter của file SRS:

```yaml
---
reviewer: <tên người review>
reviewed-at: <ngày review, YYYY-MM-DD>
status: approved
---
```

---

## Cấu trúc thư mục

```
docs/
├── drafts/                  # Tài liệu thô từ khách hàng (chưa xác nhận) — lưu vết và làm input cho SRS
│   └── {feature}/           # Phân theo feature: chat, meeting notes, wireframe...
├── specs/
│   ├── overview.md          # Tổng quan dự án, epic, user roles
│   └── {feature}/           # Thư mục chứa SRS, BD theo từng feature
│       ├── SRS.md           # SRS chi tiết cho từng feature
│       └── BD.md            # BD chi tiết cho từng feature
```

---

## Quy tắc chung

- SRS viết bằng **tiếng Việt**, thuật ngữ kỹ thuật giữ nguyên tiếng Anh
