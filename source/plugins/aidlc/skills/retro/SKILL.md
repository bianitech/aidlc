---
name: retro
version: 1.1.1
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Skill tự cải tiến của AIDLC: ghi retro log khi user sửa/chê output của skill aidlc, và tổng hợp bài học vào perspective khi gọi /aidlc:retro.
---

# aidlc:retro

## Khi nào dùng

Ghi retro log khi user sửa/chê/yêu cầu làm lại output (tài liệu hoặc code) do skill aidlc tạo (Stop hook tự gọi, không hỏi user); khi user gọi /aidlc:retro thì đưa bài học từ retro log vào file perspective của dự án và ghi feedback cho plugin owner. Từ khoá: "retro", "aidlc retro", "tổng hợp retro", "cập nhật perspective từ retro", "rút kinh nghiệm", "ghi retro", "feedback cho skill".

## Biến đường dẫn

Đọc `../../shared/conventions.md` (tính từ thư mục skill này) trước. Skill này dùng `{retro_dir}` và `{perspective_dir}`.

## Hai chế độ

| Chế độ | Ai kích hoạt | Làm gì |
|--------|--------------|--------|
| **Ghi log** | Stop hook tự gọi, hoặc user nói "ghi retro" | Theo `references/log.md` |
| **Phản ánh** | User gọi `/aidlc:retro` (mọi yêu cầu retro khác "ghi retro") | Theo quy trình bên dưới |

---

## Quy trình phản ánh

Mỗi bước có một việc. Các bước 1–3 chỉ đọc và quyết định; ghi file chỉ ở bước 4–6.

```
1. Thu thập     → danh sách issue status: new      (không có: báo và DỪNG)
2. Phân loại lại → root_cause/target đã kiểm
3. Đối chiếu    → mỗi nhóm lesson có một hành động
4. Ghi perspective
5. Ghi feedback
6. Cập nhật log
7. Báo cáo
```

### 1. Thu thập

Grep `status: new` trong `{retro_dir}/*.yml`, rồi chỉ đọc những file có kết quả.

→ Không có issue nào: báo "Không có retro mới" và DỪNG.

### 2. Phân loại lại

Phân loại do chế độ Ghi log đặt ra ngay lúc đang làm, nên có thể sai. Rà lại từng issue theo § Phân loại trong `references/log.md` và ghi nhớ issue nào đổi `root_cause`/`target`. Chưa sửa file ở bước này; bước 6 sẽ ghi.

### 3. Đối chiếu

Gộp các lesson cùng `target` và cùng ý (kể cả từ nhiều file log) thành một nhóm. Mỗi nhóm giữ số lần lặp và danh sách nguồn `{file}#{id}`. Đọc file đích (perspective, `{retro_dir}/feedback.md`) và gán cho mỗi nhóm một hành động:

| Hành động | Khi |
|-----------|-----|
| `add` | File đích chưa có ý tương đương |
| `exists` | Perspective đã có ý tương đương → không ghi |
| `bump` | `feedback.md` đã có entry cùng skill và cùng vấn đề → chỉ cập nhật **Nguồn** và số lần |
| `conflict` | Mâu thuẫn với một điểm đã có trong perspective → không ghi, hỏi user ở bước 7 |
| `skip` | `target: none` |

### 4. Ghi perspective

Áp dụng các nhóm `add` có `target: perspective:<file>` vào `{perspective_dir}/<file>`. File chưa có thì tạo với heading `# Perspective — {artifact}`. Thêm lesson vào mục phù hợp đã có; không có mục phù hợp thì thêm vào cuối. Lesson dạng kiểm tra được thì đưa vào mục checklist.

### 5. Ghi feedback

Áp dụng các nhóm `add` và `bump` có `target: feedback` vào `{retro_dir}/feedback.md` (chưa có thì tạo). Owner plugin tự thu thập file này. Mỗi entry mới theo format:

```markdown
## {skill} v{skill_version} — {tiêu đề ngắn}

- **Loại:** skill-gap | not-followed
- **Mức:** cao | trung bình | thấp
- **Vấn đề:** {output sai thế nào}
- **Bằng chứng:** {evidence, đã ẩn dữ liệu dự án}
- **Đề xuất sửa:** {file trong skill nếu xác định được} — {nội dung cần thêm/sửa}
- **Nguồn:** {file}#{id}, … ({n} lần)
```

- **Ẩn dữ liệu dự án:** file này rời khỏi dự án, nên thay tên khách hàng, tên hệ thống, logic nghiệp vụ và dữ liệu thật bằng mô tả chung.
- **Mức:** `cao` khi output sai gây lỗi chức năng/bảo mật, hoặc lặp từ 3 lần trở lên. `thấp` khi chỉ là cách trình bày. Còn lại là `trung bình`.
- **`not-followed`:** ghi chỗ skill đã quy định. Đề xuất sửa nên làm chỉ dẫn đó nổi bật hơn (đưa lên Red Flags/Gate, đặt gần bước dùng) chứ không chép lại chỉ dẫn.

### 6. Cập nhật log

Trong từng file log, ghi `root_cause`/`target` đã đổi ở bước 2 và đặt `status` theo hành động ở bước 3:

| Hành động | Ghi vào issue |
|-----------|---------------|
| `add`, `exists`, `bump` | `status: applied`, `applied_to: <file đích>` |
| `skip` | `status: skipped` |
| `conflict` | Giữ `status: new` để lần sau xử lý lại |

### 7. Báo cáo

Báo cáo ngắn: các file perspective đã sửa cùng lesson đã thêm, số entry feedback mới hoặc đã cập nhật, số issue bỏ qua, và câu hỏi cho từng nhóm `conflict`.
