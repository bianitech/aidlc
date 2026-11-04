# Performance Cases — Suggestion File

Dùng để sinh **nhóm Performance** (Phase 4.8).

Chỉ áp dụng khi feature có yêu cầu performance rõ ràng, high traffic, hoặc xử lý dữ liệu lớn. Bỏ qua nếu spec không đề cập đến performance.

---

## Page Load Time

| Case | Mô tả | Benchmark thông thường | Priority |
|------|-------|----------------------|----------|
| Load trang chính lần đầu (cold load) | Load trang với cache trống | < 3s | P1 |
| Load trang sau khi đã cache | Load lần 2 trở đi | < 1s | P2 |
| Load trang trên kết nối chậm | Simulate 3G (1-2 Mbps) | < 8s | P2 |
| Time to Interactive (TTI) | Thời gian đến khi user có thể interact | < 5s | P1 |

> Nếu spec có SLA cụ thể (VD: "trang load trong 2s") → dùng ngưỡng đó thay benchmark trên.

---

## API Response Time

| Case | Mô tả | Benchmark thông thường | Priority |
|------|-------|----------------------|----------|
| API search/filter với dataset vừa | Response time với dataset bình thường | < 500ms | P1 |
| API search/filter với dataset lớn | Dataset 100K+ records | < 2s | P1 |
| API submit form đơn giản | POST request không có xử lý nặng | < 1s | P1 |
| API tạo report/export | Xử lý và generate file | < 10s hoặc async | P2 |

---

## Large Dataset Handling

| Case | Mô tả | Priority |
|------|-------|----------|
| Danh sách với 1000+ records | Phân trang đúng, không crash, load time chấp nhận được | P1 |
| Search trong dataset lớn | Search với keyword → kết quả trong thời gian SLA | P1 |
| Export tất cả records | Export 10K+ records → không timeout, file đúng | P2 |
| Hiển thị file attachment lớn | Preview hoặc download file 100MB+ | P2 |
| Import file lớn | Import CSV 10K+ rows → xử lý đúng, không crash | P2 |

---

## Concurrent Users

| Case | Mô tả | Priority |
|------|-------|----------|
| N user cùng xem danh sách | Tải đồng thời, không ảnh hưởng nhau | P2 |
| N user cùng submit form | Race condition, không tạo duplicate | P2 |
| N user cùng tìm kiếm | Search không bị slow khi concurrent | P2 |
| Spike traffic | Đột biến traffic trong thời gian ngắn → hệ thống không crash | P2 |

> N = theo requirement; nếu không có → dùng giá trị hợp lý từ context (VD: 50 concurrent users)

---

## Pagination & Infinite Scroll

| Case | Mô tả | Priority |
|------|-------|----------|
| Chuyển từ trang 1 → trang N | Load time trang N không chậm hơn trang 1 đáng kể | P2 |
| Scroll đến cuối danh sách dài | Không memory leak, không chậm dần theo thời gian | P2 |
| Jump đến trang giữa (VD: trang 50/100) | Không phải load tất cả trang trước | P2 |

---

## File Upload & Download

| Case | Mô tả | Priority |
|------|-------|----------|
| Upload file lớn (gần max size) | Progress indicator đúng, hoàn thành trong thời gian hợp lý | P1 |
| Download file lớn | Download không timeout, tốc độ ổn định | P1 |
| Upload nhiều file cùng lúc | Concurrent upload, không conflict | P2 |

---

## Real-time Features (nếu có)

| Case | Mô tả | Priority |
|------|-------|----------|
| WebSocket connection ổn định | Connection không bị drop sau thời gian dài | P1 |
| Nhận notification realtime | Latency từ trigger → hiển thị notification | P2 |
| Dashboard auto-refresh | Data refresh đúng interval, không tạo memory leak | P2 |

---

## Resource Usage (Client-side)

| Case | Mô tả | Priority |
|------|-------|----------|
| Memory usage khi dùng lâu | Sau 1 giờ sử dụng liên tục → không có memory leak đáng kể | P3 |
| CPU spike khi xử lý | Xử lý task nặng không làm UI bị freeze | P2 |
| Battery drain (mobile) | Tính năng không gây drain battery bất thường | P3 |

---

## Ghi chú

- Performance case thường **không có pass/fail tuyệt đối** — cần ngưỡng từ spec hoặc SLA
- Nếu spec không có SLA → ghi benchmark thông thường vào Notes, không để trống Expected Results
- Design Method: `ST` cho test có nhiều bước; `EG` cho test trigger đơn lẻ
- Thường gán P2 hoặc P3 trừ khi spec có SLA cụ thể hoặc feature high-traffic → P1
