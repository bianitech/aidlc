# aidlc-testcase

Skill giúp AI tự động sinh test case chuyên nghiệp từ tài liệu yêu cầu (requirements/specs).

---

## Input (Đầu vào)

### Bắt buộc

| Loại | Mô tả |
|------|--------|
| Tên spec/feature | Tên tính năng cần viết test case. Nếu không có → AI sẽ hỏi lại |
| Nguồn yêu cầu | Ít nhất 1 trong: file requirements.md, BRD, user story, file Excel/CSV, file markdown/docx/pdf |

### Tuỳ chọn (không bắt buộc)

- Ảnh chụp màn hình, wireframe, mockup
- URL prototype (mockup sống)
- File test case cũ (khi bổ sung case cho bug fix)
- File `docs/test/perspective.md` (góc nhìn test chung của dự án)

---

## Output (Đầu ra)

File markdown tại: `docs/test/cases/{tên_spec}.md`

Nội dung bao gồm:

| Phần | Mô tả |
|------|--------|
| Tóm tắt yêu cầu | Liệt kê ngắn gọn các yêu cầu |
| Gap Analysis | So sánh yêu cầu vs mockup (nếu có) |
| Test Cases | Danh sách test case đầy đủ, phân nhóm theo: Navigation, UI, API, Data Flow, Performance, Security, Impact |
| Traceability Matrix | Bảng liên kết yêu cầu ↔ test case |
| Quality Gate | Kết quả kiểm tra chất lượng |

Ngoài ra, có thể xuất file **Excel (.xlsx)** khi bạn yêu cầu.

---

## Cách kích hoạt & sử dụng

### Kích hoạt

**Cách 1 (chính):** Gõ `/aidlc-testcase` để kích hoạt skill trực tiếp, sau đó mô tả yêu cầu:

```text
/aidlc-testcase
Viết test case cho feature đăng nhập, detail requirement ở các files: {đường dẫn đến file}, ... 
```

**Cách 2:** Prompt trực tiếp — nếu nội dung chứa từ khoá kích hoạt (như "viết test case", "sinh test case", "bổ sung test case"), rule `aidlc-testcase-trigger` sẽ tự động nhận diện và gọi skill:

```
Viết test case cho feature đăng nhập
Tạo test case cho spec user-management
Bổ sung test case cho bug fix: lỗi không validate email
```

### Bước 1: Chuẩn bị

Đặt tài liệu yêu cầu vào đúng nơi:
- File requirements: `context/specs/{tên_spec}/requirements.md`
- Hoặc chuẩn bị sẵn file BRD, user story, ảnh mockup để gửi kèm

### Bước 2: Gọi AI

Dùng một trong hai cách kích hoạt ở trên.

### Bước 3: Trả lời câu hỏi (nếu có)

AI có thể hỏi lại khi:
- Thiếu thông tin quan trọng
- Yêu cầu mâu thuẫn nhau

→ Trả lời bình thường, AI sẽ tiếp tục.

### Bước 4: Nhận kết quả

- File test case được tạo tại `docs/test/cases/{tên_spec}.md`
- Muốn xuất Excel: gõ `Xuất file Excel cho test case {tên_spec}`

---

## Mẹo sử dụng

- Gửi kèm **ảnh màn hình** để AI phát hiện thêm case từ UI thực tế
- Gửi kèm **URL prototype** để AI tự duyệt và so sánh với yêu cầu
- Khi fix bug, nói rõ bug gì → AI sẽ chỉ **bổ sung** case mới, không sửa case cũ
- Không cần biết kỹ thuật, chỉ cần mô tả tính năng là đủ
