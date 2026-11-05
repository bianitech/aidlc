# Hướng dẫn Dev tự review

> Đây là những điểm **chỉ con người mới xác nhận được** — hoặc vì cần chạy app thật, hoặc vì cần hiểu bối cảnh nghiệp vụ mà AI không có. Đó cũng là những chỗ AI hay làm sai, nên dev phải tự kiểm.

**Cách dùng:**
- Không phải nhóm nào cũng áp dụng. Nhóm A và C luôn kiểm; B chỉ khi có thay đổi DB (AI đã lọc sẵn — xem bảng lọc ở SKILL.md § 5. Dev Self-Review).
- Khi `{review_impact_analysis}` = `true`: trước tất cả các nhóm, phần Dev Self-Review mở đầu bằng việc **xác nhận phạm vi ảnh hưởng** AI đã phân tích: đối chiếu và đính chính nếu sai hoặc thiếu.
- AI có thể thêm 1–3 mục động tùy rủi ro của code đang review.

## Nhóm A — Đúng nghiệp vụ & tích hợp

Phần lớn tính đúng của nghiệp vụ và tích hợp được đảm bảo bằng bộ test case của tính năng. Nhưng test case thường cũng sinh ra từ chính spec, nên nó thừa hưởng đúng những lỗ hổng của spec — hai mục cuối là thứ "test pass" không bắt được, cần dev tự phán đoán.

- **[DEV-A01]** Đã test tích hợp với service/ môi trường test / stg - không chỉ mock. Đã self-test pass — các cases: happy cases, edge case.
- **[DEV-A02]** Chỗ spec mơ hồ hoặc bỏ ngỏ: kết quả code đúng với **ý định nghiệp vụ thật**, không chỉ đúng nghĩa đen — và đã thông báo xác nhận với các bên liên quan (tester, BrSE, leader...) trước khi làm.
  - VD: _Spec ghi "hiển thị đơn hàng gần đây" → AI làm "10 đơn mới nhất", nhưng thật ra là "đơn trong 30 ngày". Cả hai đều khớp câu chữ, chỉ một cái đúng ý._
- **[DEV-A03]** Quy tắc nghiệp vụ ngầm — cả team đều biết nhưng không ghi trong spec — vẫn được xử lý đúng.
  - VD: _"Đơn của khách VIP luôn xử lý trước" là điều hiển nhiên với team nhưng AI không thể biết nếu không ai viết ra._
- **[DEV-A04]** Các thay đổi ảnh hưởng đến bên khác đã được thông báo và nhận được phản hồi xác nhận từ các bên liên quan.

## Nhóm B — Dữ liệu & Database

AI viết migration đúng theo spec, nhưng không lường được điều gì xảy ra trên DB production có dữ liệu thật.

- **[DEV-B01]** Script migration không có rủi ro rõ ràng: không lock table toàn bộ, có thể rollback, không xóa/đổi kiểu cột có data mà không có bước chuyển đổi an toàn. Việc ai chạy và ở môi trường nào tùy quy trình dự án — tiêu chí này chỉ yêu cầu dev đã đọc và xác nhận script an toàn trước khi submit.
- **[DEV-B02]** Index, constraint, kiểu dữ liệu phù hợp với khối lượng và cách truy vấn thực tế.
- **[DEV-B03]** Sau khi chạy hết luồng, không còn dữ liệu mồ côi hay sai lệch (inconsistency).

## Nhóm C — Đặt tên & dễ đọc

AI đặt tên đúng về mặt kỹ thuật nhưng thường không phản ánh được ngôn ngữ nghiệp vụ của team.

- **[DEV-C01]** Tên biến / hàm / class dùng đúng keyword đã có trên toàn dự án — AI hay đặt tên đúng trong phạm vi task nhưng lệch với thuật ngữ dự án đang dùng nhất quán ở nơi khác.
  - VD: _Dự án dùng `order` xuyên suốt, AI đặt `booking` vì spec dùng từ đó._
- **[DEV-C02]** Chỗ nào logic khác thường, phức tạp (workaround, constraint ẩn, lý do chọn giải pháp này thay vì giải pháp khác) đã có comment giải thích **tại sao**, không chỉ **làm gì**.
