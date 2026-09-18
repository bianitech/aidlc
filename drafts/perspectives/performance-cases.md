# Performance Cases

Danh sách case đề xuất cho nhóm Performance.
Dùng cho: **Nhóm Performance** trong testcase.md.

> Chỉ áp dụng khi feature có yêu cầu performance hoặc high traffic. Bỏ qua nếu không áp dụng.

---

## Load Time

| Case | Mô tả | Ngưỡng tham khảo |
|------|-------|-----------------|
| First load (cold cache) | Mở trang lần đầu, chưa có cache | < 3s (web), < 2s (API) |
| Subsequent load (warm cache) | Reload trang sau lần đầu | Nhanh hơn first load |
| API response time | Gọi API bình thường | < 500ms |
| API response dưới tải | Gọi API khi có nhiều user đồng thời | Không vượt 2x normal |

## Data Volume

| Case | Mô tả | Expected |
|------|-------|----------|
| List với 1.000 records | Load danh sách lớn | Không lag, pagination hoạt động |
| List với 10.000+ records | Stress test | Không crash, response time chấp nhận được |
| Search/filter trên dataset lớn | Tìm kiếm khi có nhiều data | Kết quả trong < 2s |
| Export/download file lớn | Export 10.000 records ra Excel/CSV | Không timeout, file đúng |
| File upload lớn | Upload file gần max size | Không timeout, progress bar hoạt động |
| Lazy loading / infinite scroll | Scroll xuống khi có nhiều items | Load thêm data đúng, không load lại từ đầu |

## Concurrency

| Case | Mô tả | Expected |
|------|-------|----------|
| Concurrent users | N users cùng thao tác đồng thời (nếu có spec) | Không race condition, data consistent |
| Concurrent edit cùng record | 2 user edit cùng 1 record | Conflict handling: warning hoặc lock |
| Duplicate request | Submit nhanh 2 lần | Không tạo 2 record; idempotent |

## Memory

| Case | Mô tả | Expected |
|------|-------|----------|
| Thao tác lặp nhiều lần | Mở/đóng modal, navigate nhiều lần | Không memory leak, performance ổn định |
| Session dài | Dùng app > 1 giờ không reload | Không chậm dần |
