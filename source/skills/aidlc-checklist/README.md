# aidlc-checklist

Skill giúp AI tự động tạo file checklist review mỗi khi AI sinh ra steering, spec, code, hoặc test case. Checklist giúp bạn kiểm tra chất lượng output trước khi chấp nhận.

---

## Input (Đầu vào)

Skill này **không cần bạn cung cấp input**. Nó tự kích hoạt khi AI hoàn thành một trong các công việc sau:

| Công việc AI vừa làm | Checklist được tạo |
|---|---|
| Tạo/cập nhật steering files | `checklists/steering-{YYMMDD}.md` |
| Tạo/cập nhật spec files | `checklists/{tên_feature}/spec-{YYMMDD}.md` |
| Implement code từ tasks | `checklists/{tên_feature}/code-{YYMMDD}.md` |
| Tạo/cập nhật test case | `checklists/{tên_feature}/test-{YYMMDD}.md` |

---

## Output (Đầu ra)

File checklist nằm trong thư mục `checklists/` ở gốc dự án.

Mỗi file chứa danh sách checkbox `- [ ]` để bạn tự tick khi review. Ví dụ:

```
checklists/
├── steering-260710.md
├── user-auth/
│  ├── spec-260710.md
│  ├── code-260710.md
└──├── test-260710.md
```

Bạn mở file → đọc từng mục → tick `[x]` nếu đạt.

---

## Cách kích hoạt & sử dụng

### Tự động (không cần làm gì)

Skill này chạy tự động sau khi AI hoàn thành steering, spec, code hoặc test case. Bạn sẽ thấy file checklist xuất hiện trong thư mục `checklists/`.

### Sử dụng checklist

1. Mở file checklist tương ứng
2. Đọc từng mục kiểm tra
3. Tick `[x]` nếu mục đó đạt yêu cầu
4. Nếu mục nào chưa đạt → yêu cầu AI sửa lại

---

## Mẹo sử dụng

- Checklist được tạo mới mỗi ngày. Cùng feature chạy lại trong ngày → file cũ bị ghi đè
- Không cần nhớ tên file — AI tự đặt tên đúng format
- Dùng checklist như bước cuối trước khi merge/chấp nhận thay đổi
