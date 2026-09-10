I. Tổng quan
	1. Các công việc cần làm
	- Có thể liệt kê
	- Ngắn gọn < 200 ký tự

	2. Các khó khăn / vấn đề
	- Chỉ liệt kê nếu có công việc khó khăn. Nếu chỉ các công việc CRUD đơn giản thì bỏ qua mục này

II. Giải pháp
	1. Giải pháp tổng quan
	- Vẽ chart về thể hiện giải pháp tổng quan. Mô tả quan về giải pháp, giải thích cách hệ thống vận hành với giải pháp này
	- Chart về flow xử lý tổng quát. Liệt kê các luồng sử lý

	2. Nền tảng triển khai
	- Cần cài gì, cấu hình gì để chạy được giải pháp
	- Môi trường triển khai, mô tả/cấu hình

	3. Danh sách đối tượng dữ liệu
	- Các đối tượng dữ liệu tham gia vào chức năng này. Liên kế đến DB design, hoặc API design nếu có

	4. Chi tiết các luồng xử lý
	- Với mỗi luồn xử lý vẽ chart (flow chart hoặc sequence diagram)
	— Dữ liệu liên quan (nếu có). Mô tả sơ qua về biến động dữ liệu trong luồng này. State Machine (Có điều kiện: entity có trạng thái phức tạp)
	- Thông tin API liên quan.
	- Batch/Job liên quan.
	- Transaction Design (nếu có):
		+ Transaction Boundary nếu có
		+ Exception Flow, Error Handling, Retry, Xử lý	Fallback (nếu có)
		+ Concurrency Strategy

III. Design (Dành cho dev là chính, có thể chấp nhận các từ khoá kỹ thuật tốt hơn)
	1. Layer Architecture
	- Chart
	- Giải thích

	2. DB design (nếu có)
	- Migration Strategy nếu có

	3. API design (nếu có)

	4. Batch / Job design (nếu có)

	5. Other services (nếu có)

V. Rủi ro (nếu có)
- Technical Risks
- Security Notes / Solutions
- Performance Notes / Solutions
- Scalability & Availability Solutions
- Open Issues

---
Tiêu chí:
- Người viết BD là dev, nhưng người tiếp nhận, review là khách hàng, BrSE (biết về tech ở mức lý thuết cơ bản, phổ biến, không đi xâu vào code).
- Ưu tiên viết ngăn ngọn, dễ hiểu hơn là rường rà, phức tạp.
- Ưu tiên tường minh, nếu có thể nói rõ giá trị điều kiện là gì hãy nói thẳng, đừng biến / config hoá trong tài liệu (Chuyển cấu hình và giá trị kỹ thuật thành giá trị thực tế)
- Các hạng mục không có nội dung đều có thể bỏ qua
- Ưu tiên thuật ngữ nghiệp vụ nhất quán
- Sử dụng mermaid chart
- BD sẽ:
	+ Đi từ tổng quát -> chi tiết
	+ Từ từ yêu cầu -> vấn đề -> giải pháp
	+ Đi từ happy case -> error case

