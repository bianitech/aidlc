# Framework tài liệu tiêu chuẩn

## 1. Ma trận tổng quan: Phase $\times$ Phạm vi (Scope)

Hệ thống tài liệu kỹ thuật được chia thành 4 lớp từ vĩ mô đến vi mô, đi kèm nhóm tài liệu vận hành và nhóm quản trị quyết định:

| Giai đoạn (Phase) | Tài liệu | Cấp độ áp dụng (Scope) | Trục giá trị cốt lõi |
| --- | --- | --- | --- |
| **1. Kiến trúc & Nền tảng** | **BRD** | Toàn hệ thống | **Why & What:** Mục tiêu kinh doanh & ranh giới phạm vi |
|  | **SAD** | Toàn hệ thống | **How (Macro):** Cấu trúc phân tầng, giao tiếp & hạ tầng |
|  | **TDD** | Đơn vị triển khai (Service/Module) | **Standard:** Khung kỹ thuật & quy chuẩn lập trình |
| **2. Đặc tả & Thiết kế chức năng** | **SRS** | Tính năng / Màn hình | **Behavior:** Nghiệp vụ & hành vi tương tác người dùng |
|  | **BD** *(Basic Design)* | Tính năng / Màn hình | **Functional Flow:** Ánh xạ nghiệp vụ sang luồng xử lý |
|  | **UI/UX Design** | Giao diện (Screen/Component) | **Visual:** Trải nghiệm, bố cục & trạng thái hiển thị |
|  | **API / Contract Spec** | Điểm giao tiếp (Interface) | **Boundary:** Hợp đồng dữ liệu giữa các thành phần |
|  | **DB Design** | Đơn vị lưu trữ (Database) | **Persistence:** Cấu trúc dữ liệu vật lý & toàn vẹn |
|  | **Test Case** | Tính năng / Toàn hệ thống | **Verification:** Kịch bản kiểm chứng chất lượng |
| **3. Thiết kế chi tiết & Code** | **DD** *(Detail Design)* | Thành phần mã nguồn (Class/Function) | **How (Micro):** Thuật toán, cấu trúc dữ liệu & logic nội bộ |
| **4. Triển khai & Vận hành** | **Deployment & Runbook** | Toàn hệ thống / Đơn vị triển khai | **Operations:** Đóng gói, phát hành & xử lý sự cố |
| **Xuyên suốt (Ad-hoc)** | **SDD $\rightarrow$ RFC $\rightarrow$ ADR** | Toàn hệ thống / Đa thành phần | **Governance:** Phân tích $\rightarrow$ Phản biện $\rightarrow$ Lưu vết quyết định |

---

## 2. Đặc tả khái quát từng tài liệu

### Nhóm 1: Kiến trúc & Nền tảng (Phase 1)

1. **BRD (Business Requirements Document)**
* **Phase:** Khởi tạo (Đầu Phase 1) | **Scope:** Toàn hệ thống.
* **Mục đích:** Xác lập bài toán kinh doanh, giá trị mang lại và phạm vi dự án.
* **Nội dung:** Bối cảnh, mục tiêu kinh doanh, stakeholder, phạm vi (in/out), quy trình nghiệp vụ AS-IS/TO-BE, ràng buộc, tiêu chí thành công.


2. **SAD (Software Architecture Document)**
* **Phase:** Thiết kế tổng thể (Phase 1) | **Scope:** Toàn hệ thống.
* **Mục đích:** Định hình bức tranh kiến trúc vĩ mô, sự phân tách trách nhiệm và cơ chế tương tác giữa các thành phần hệ thống.
* **Nội dung:**
* Tổng quan kiến trúc hệ thống và sơ đồ tương tác giữa các module
* Giao thức giao tiếp; Infrasstructure (Hạ tầng, network, message broker, database/cache); Khả năng mở rộng, chịu lỗi và giám sát (Observability)
* Luồng dữ liệu chính xuyên suốt các module và cơ chế xử lý lỗi liên service
* Chuẩn bảo mật (auth/authz, token/mTLS), observability (log, trace, metric)


3. **TDD (Technical Design Document)**
* **Phase:** Thiết kế nền tảng (Cuối Phase 1) | **Scope:** Từng đơn vị triển khai độc lập (Module/Service).
* **Mục đích:** Thiết lập khung xương kỹ thuật và quy chuẩn lập trình thống nhất bên trong từng mã nguồn.
* **Nội dung:**
* Tech Stack
* Required libraries
* Cấu trúc mã nguồn
* Naming
* Cross-cutting
* Coding convention
* NFR
* Unit test



---

### Nhóm 2: Đặc tả & Thiết kế chức năng (Phase 2)

4. **SRS (Software Requirements Specification)**
* **Phase:** Phân tích yêu cầu (Đầu Phase 2) | **Scope:** Tính năng (Feature) / Màn hình (Screen).
* **Mục đích:** Chuyển hóa nhu cầu nghiệp vụ thành đặc tả hành vi hệ thống chi tiết, làm chuẩn nghiệm thu giữa các bên. Tài liệu này được viết ở góc nhìn của enduser.
* **Nội dung:** Phân quyền tác nhân, sơ đồ Use Case, luồng xử lý (chính, rẽ nhánh, ngoại lệ), quy tắc nghiệp vụ (Business Rules), điều kiện ràng buộc dữ liệu và NFR cấp tính năng.


5. **BD (Basic Design)**
* **Phase:** Thiết kế sơ bộ (Phase 2) | **Scope:** Tính năng / Màn hình (Quan hệ 1-1 với SRS).
* **Mục đích:** Tài liệu này xác định các bài toán ở SRS, đưa ra giải pháp tổng sơ lược cho từng vấn đề, kết nối các luồng xử lý. Chi tiết triển khai sẽ detail ở tài liệu DD.
* **Nội dung:** Các bài toán, giải pháp tông quan, flow sử lý, refer đến API, DB design nếu cần.


6. **UI/UX Design**
* **Phase:** Thiết kế giao diện (Phase 2) | **Scope:** Toàn hệ thống (Design System) & Từng màn hình.
* **Mục đích:** Chuẩn hóa trải nghiệm người dùng và cung cấp thông số trực quan chính xác cho việc xây dựng giao diện.
* **Nội dung:** Wireframe luồng tương tác, bản thiết kế chi tiết (Mockup), hệ thống thiết kế (màu sắc, chữ, component), thiết kế đa thiết bị (Responsive) và các trạng thái giao diện (Loading, Empty, Error).


7. **API / Contract Specification (ICD)**
* **Phase:** Thiết kế giao tiếp (Phase 2) | **Scope:** Ranh giới giao tiếp giữa các thành phần (Client-Server, Service-Service).
* **Mục đích:** Thiết lập "hợp đồng" dữ liệu cứng để các thành phần có thể phát triển, kiểm thử giả lập (Mock) song song mà không phụ thuộc lẫn nhau.
* **Nội dung:** Định nghĩa điểm kết nối (Endpoint/Topic/Service), cấu trúc dữ liệu vào/ra (Schema), cơ chế xác thực, bảng mã lỗi chuẩn hóa và chiến lược quản lý phiên bản (Versioning).


8. **DB Design (Database Schema)**
* **Phase:** Thiết kế dữ liệu (Phase 2) | **Scope:** Từng đơn vị lưu trữ độc lập.
* **Mục đích:** Thiết kế cấu trúc lưu trữ vật lý tối ưu hiệu năng, đảm bảo tính toàn vẹn dữ liệu và phục vụ việc khởi tạo/nâng cấp cơ sở dữ liệu.
* **Nội dung:** Sơ đồ thực thể kết hợp (ERD), định nghĩa bảng/cột (kiểu dữ liệu, ràng buộc, giá trị mặc định), khóa (PK/FK), chỉ mục (Index), phân vùng (Partition), dữ liệu gốc và kịch bản Migration.


9. **Test Case**
* **Phase:** Chuẩn bị kiểm thử (Cuối Phase 2) | **Scope:** Tính năng, Màn hình & Luồng tích hợp.
* **Mục đích:** Xác minh hệ thống vận hành đúng đặc tả nghiệp vụ và đảm bảo tính tương thích tại các điểm giao tiếp.
* **Nội dung:** Phạm vi và dữ liệu kiểm thử, kịch bản kiểm thử chức năng (Functional), kiểm thử hợp đồng/tích hợp (Contract/Integration), kiểm thử đầu-cuối (E2E) và tiêu chí nghiệm thu.



---

### Nhóm 3: Thiết kế chi tiết & Phát triển (Phase 3)

10. **DD (Detail Design - Low-Level Design)**
* **Phase:** Trước khi lập trình (Đầu Phase 3) | **Scope:** Function, Class, Component.
* **Mục đích:** Chi tiết hóa giải pháp từ BD xuống mức cấu trúc mã nguồn và thuật toán để lập trình viên triển khai trực tiếp.
* **Nội dung:** Sơ đồ lớp (Class Diagram), sơ đồ tuần tự mức hàm, mã giả (Pseudocode) hoặc lưu đồ thuật toán phức tạp, tối ưu truy vấn/bộ nhớ đệm (Cache) và danh sách kiểm thử đơn vị (Unit Test).



---

### Nhóm 4: Triển khai & Vận hành (Release & Ops)

11. **Deployment & Runbook / Ops Document**
* **Phase:** Trước khi phát hành (Cuối Phase 3) | **Scope:** Toàn hệ thống & Từng đơn vị triển khai.
* **Mục đích:** Chuẩn hóa quy trình đóng gói, phát hành và cung cấp hướng dẫn xử lý sự cố trong môi trường vận hành thực tế.
* **Nội dung:** Cấu hình môi trường và bảo mật (Secrets), quy trình CI/CD, thứ tự triển khai/khôi phục (Rollback), cơ chế kiểm tra sức khỏe (Healthcheck), hướng dẫn đọc log/truy vết và quy trình xử lý sự cố.



---

### Nhóm 5: Quản trị kỹ thuật xuyên suốt (Ad-hoc ở mọi Phase)

12. **SDD (Solution Design Document)**
* **Phase:** Bất kỳ phase nào (khi phát sinh bài toán phức tạp) | **Scope:** Toàn hệ thống hoặc nhóm thành phần liên quan.
* **Mục đích:** Phân tích đa chiều các phương án kỹ thuật và sự đánh đổi (trade-offs) để lựa chọn giải pháp tối ưu trước khi triển khai.
* **Nội dung:** Phát biểu bài toán và ràng buộc, các phương án đề xuất, ma trận đánh giá (chi phí, hiệu năng, độ phức tạp, rủi ro) và phương án khuyến nghị.


13. **RFC (Request for Comments)**
* **Phase:** Bất kỳ phase nào (trước khi áp dụng thay đổi có ảnh hưởng rộng) | **Scope:** Toàn hệ thống hoặc Đơn vị triển khai.
* **Mục đích:** Tạo không gian phản biện kỹ thuật minh bạch giữa các nhóm phát triển để đạt sự đồng thuận trước khi thực thi thay đổi.
* **Nội dung:** Bối cảnh và động lực thay đổi, nội dung đề xuất chi tiết, phạm vi tác động, các câu hỏi mở/rủi ro và điều kiện phê duyệt.


14. **ADR (Architecture Decision Record)**
* **Phase:** Bất kỳ phase nào (ngay tại thời điểm chốt quyết định) | **Scope:** Toàn hệ thống hoặc Đơn vị triển khai.
* **Mục đích:** Lưu trữ lịch sử và lý do đằng sau các quyết định kiến trúc quan trọng, tránh việc lặp lại tranh luận hoặc mất ngữ cảnh khi nhân sự thay đổi.
* **Nội dung:** Trạng thái quyết định (`Proposed`, `Accepted`, `Deprecated`, `Superseded`), bối cảnh bắt buộc quyết định, nội dung quyết định và các hệ quả/nợ kỹ thuật đi kèm.



---

## 3. Quy luật dòng chảy (Trục xương sống của bộ tài liệu)

* **Từ trên xuống dưới (Top-Down):** Mọi tài liệu ở tầng dưới đều phải truy vết (traceability) ngược lên tầng trên: `BRD` $\rightarrow$ `SAD/SRS` $\rightarrow$ `BD/API/DB` $\rightarrow$ `DD` $\rightarrow$ `Code`.
* **Tách biệt "Cái gì" và "Như thế nào":** `BRD` và `SRS` chỉ mô tả **hệ thống cần làm gì** (góc nhìn nghiệp vụ); `SAD`, `TDD`, `BD`, `DD` mô tả **hệ thống làm việc đó bằng cách nào** (góc nhìn kỹ thuật).
* **Khóa giao diện trước khi đi sâu:** `API / Contract Spec` và `DB Design` là điểm chốt chặn ở Phase 2; một khi đã khóa, các nhóm phát triển có thể triển khai `DD` và `Code` độc lập mà không chặn tiến độ của nhau.