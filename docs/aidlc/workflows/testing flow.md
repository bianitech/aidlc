# Testing Flow

Flow viết test case (manual test) sử dụng AI với skill `aidlc-testcase`.

---

## Chiến lược test

Mỗi dự án chọn một chiến lược: **manual test**, **auto test** hoặc **hybrid**, và ghi rõ lý do.

Flow này áp dụng cho trường hợp **manual test 100%** — thường gặp khi tính năng khó tự động hoá, VD:

- Đồng bộ real-time giữa nhiều user/thiết bị
- Audio/video call
- Chat nhiều người

Với các tính năng như trên, chi phí dựng và duy trì auto test thường không tương xứng hiệu quả.

---

## Quy trình

![[IT] Testing](diagrams/%5BIT%5D%20Testing.png)

> Nếu test leader là người tạo testcase thì bỏ qua bước peer-review<br>
> **Bế tắc:** Sau 3 lần review không đạt → chuyển PM quyết định

---

## Skill sử dụng: `aidlc-testcase`

### Khi nào dùng

| Trigger | Hành vi |
|---------|---------|
| User yêu cầu trực tiếp (`test case`, `create test`, `gen test`, `QA`) | Thực thi ngay |
| Sau khi hoàn thành spec (`tasks.md`) | Agent hỏi xác nhận |
| Sau khi hoàn thành code generation | Agent hỏi (nếu chưa có file test case) |
| Khi fix bug | Agent hỏi có muốn thêm test case cho bug |
| User yêu cầu export Excel (`excel`, `xlsx`) | Chạy script convert `.md` → `.xlsx` |

### Input

| Input | Bắt buộc | Mô tả |
|-------|----------|-------|
| Requirement source | ✅ | Đường dẫn file SRS hoặc mô tả high-level |
| [docs/test/perspective.md](test/perspective.md) | Khuyến khích | Quan điểm test chung cho dự án |
| Mockup / screenshot | Tùy chọn | UI reference để bổ sung test case |

### Output

```
docs/test/cases/
└── {feature}/
    ├── {feature}-{version}.md    # Test case markdown
    └── {feature}-{version}.xlsx  # gitignored — export chỉ để upload lên Google Drive
```

### Cách dùng

```text
# Tạo test case từ SRS
Tạo test case cho tính năng {feature}, requirement tại docs/specs/{feature}/SRS.md

# Tạo test case từ mô tả
Tạo test case cho tính năng {feature}:
- User ...
- Hệ thống ...

# Export Excel
Export excel cho {feature}
```

Hoặc **kích hoạt skill chủ động:** gõ `/aidlc-testcase` trong chat box để nạp skill một cách tường minh trước khi mô tả yêu cầu:

```text
/aidlc-testcase
Tạo test case cho tính năng {feature}, requirement tại docs/specs/{feature}/SRS.md
```

---

## Quality Gate

### Self-review

Sau khi AI sinh test case, người tạo phải tự review và update field sau vào frontmatter của file testcase trước khi chuyển sang bước peer-review:

```yaml
---
status: reviewed
---
```

Có thể tham khảo các tiêu chí tại [docs/checklists/test.md](checklists/test.md) để định hướng khi self-review. Các tiêu chí này chỉ mang tính tham khảo — việc áp dụng tiêu chí nào là do member tự quyết định. Chất lượng output sẽ được dự án kiểm soát thêm bằng action peer-review.

### Peer-review

Người review (Test Leader hoặc Tester khác) thực hiện review qua một trong hai kênh:

- **MR comment** — comment trực tiếp vào từng dòng trong Merge Request
- **Thread chat** — phản hồi trên thread chat của team

Khi approve, người review cần update các field sau vào frontmatter của file testcase:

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
├── specs/                      # Yêu cầu nghiệp vụ (input)
│   ├── overview.md
│   └── {feature}/SRS.md
├── test/
│   ├── perspective.md          # Quan điểm test chung
│   ├── template.xlsx           # Template Excel dùng để export test case
│   ├── cases/                  # Output test case
│   │   └── {feature}/
│   │       ├── {feature}-{version}.md
│   │       └── {feature}-{version}.xlsx
│   └── bugs/                   # Bug reference
```

---

## Quy tắc chung

| Điều | Lưu ý |
|------|--------|
| Ngôn ngữ | Tiếng Việt, header fields giữ nguyên tiếng Anh |
| Ref SRS | Nếu [docs/specs/{feature}/SRS.md](specs/) tồn tại → test case PHẢI reference |
