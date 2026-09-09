# 1. Nguyên tắc cốt lõi: SRS là đặc tả sản phẩm, không phải đặc tả code

SRS phải mô tả **sản phẩm mà người dùng trải nghiệm**, không mô tả cách developer hiện thực sản phẩm.

Ưu tiên mô tả:

* Người dùng nhìn thấy gì.
* Người dùng có thể làm gì.
* Hệ thống phản hồi thế nào từ góc nhìn người dùng.
* Nội dung, trạng thái, thông báo nào được hiển thị.
* Điều kiện nào khiến UI thay đổi.
* Hành vi khác nhau mà người dùng có thể quan sát được.
* Các giới hạn hoặc quy tắc có ảnh hưởng trực tiếp đến trải nghiệm.

Không đưa vào SRS các chi tiết implementation nếu chúng không làm thay đổi hành vi mà người dùng có thể quan sát.

Đây là nguyên tắc quan trọng nhất khi reverse-engineering từ source code: **không được biến source code thành ngôn ngữ SRS một cách máy móc**.

Mọi thông tin lấy từ code phải được chuyển đổi từ:

> implementation → behavior → user-facing requirement

thay vì:

> implementation → copy trực tiếp vào SRS.

---

# 2. Quy tắc kiểm tra "người dùng có hiểu không?"

Trước khi đưa một câu vào các phần nội dung chính của SRS, hãy tự kiểm tra:

> "Một người dùng bình thường có hiểu câu này không?"
>
> "Người dùng có nhìn thấy, biết đến hoặc có thể suy ra khái niệm này từ sản phẩm không?"

Nếu câu trả lời là không:

* Không đưa nguyên thuật ngữ đó vào SRS.
* Chuyển nó thành mô tả hành vi hoặc kết quả mà người dùng nhìn thấy.
* Nếu không thể chuyển thành user-facing behavior và cũng không cần thiết cho requirement, hãy loại bỏ.

SRS phải ưu tiên **dễ đọc, ngắn gọn và trực tiếp**.

Nếu một requirement có thể diễn đạt bằng một câu đơn giản mà vẫn đầy đủ ý, không viết thành đoạn mô tả phức tạp.

Không mở rộng giải thích kỹ thuật chỉ để thể hiện cách hệ thống được implement.

---

# 3. Ranh giới giữa User-facing Content và Internal Implementation

Các field mô tả requirement/hành vi như:

* Rule
* Main Flow
* Behavior
* Value
* Desc
* Note
* Expected Result
* Preconditions
* Postconditions
* Acceptance Criteria
* Definitions

phải được viết từ góc nhìn sản phẩm/người dùng.

Không sử dụng trong các field này:

* tên class
* tên method/function
* tên biến
* tên constant
* tên enum/value nội bộ
* tên state nội bộ
* tên config key
* tên resource key
* tên API/service nội bộ
* tên event analytics
* tên database field
* tên implementation mechanism
* tên component/framework nội bộ

Ví dụ tổng quát:

Sai:

> Value: `userStatus`

Đúng:

> Value: Trạng thái tài khoản

Sai:

> Khi `status = ACTIVE`, gọi `refreshData()`.

Đúng:

> Khi tài khoản đang hoạt động, màn hình hiển thị đầy đủ thông tin tương ứng.

Sai:

> Sử dụng `debounce` để tránh gửi quá nhiều request.

Đúng:

> Khi người dùng thao tác liên tục, hệ thống chỉ xử lý sau khi người dùng dừng thao tác.

---

# 4. Không bê nguyên tên trạng thái/enum từ code

Khi source code có state/enum/value nội bộ, phải chuyển sang **nhãn hoặc trạng thái mà người dùng thực sự thấy**.

Ví dụ:

Sai:

> Khi state là `ON_AIR`.

Đúng:

> Khi chương trình đang phát, hiển thị trạng thái "NOW ON AIR".

Nếu người dùng không nhìn thấy giá trị enum thì không được dùng giá trị enum đó như một business term trong SRS.

Nếu UI có nhãn thực tế, ưu tiên giữ nguyên nhãn UI đó.

---

# 5. Không dùng tên field dữ liệu làm Value / Desc

SRS mô tả **ý nghĩa dữ liệu**, không mô tả tên field.

Sai:

* `title`
* `nickname`
* `artistName`
* `userId`
* `roomName`

Đúng:

* Tên bài hát
* Tên người dùng
* Tên nghệ sĩ
* Mã người dùng
* Tên phòng

Quy tắc này áp dụng cho mọi field dữ liệu, kể cả khi tên field rất dễ hiểu với developer.

---

# 6. Chuyển cấu hình và giá trị kỹ thuật thành giá trị thực tế

Nếu source code có:

* timeout
* threshold
* buffer
* limit
* interval
* retry count
* duration
* maximum/minimum
* số lượng item
* khoảng thời gian

và giá trị đó có ảnh hưởng đến behavior của người dùng, SRS phải mô tả **giá trị thực tế**.

Ví dụ:

Sai:

> Giữ trạng thái trong `afterglowBuffer`.

Đúng:

> Giữ trạng thái trong 10 phút.

Nếu giá trị có thể được cấu hình bởi business/user/admin/artist, có thể ghi:

> Giữ trạng thái trong 10 phút (có thể điều chỉnh).

Không cần đưa tên biến cấu hình hoặc mô tả tầng code chịu trách nhiệm cấu hình.

Mục tiêu là để người đọc SRS biết **sản phẩm hoạt động như thế nào**, không phải biết **code lấy giá trị đó từ đâu**.

---

# 7. Thuật ngữ kỹ thuật phải được chuyển thành hành vi quan sát được

Không sử dụng thuật ngữ implementation khi thuật ngữ đó không cần thiết đối với người đọc SRS.

Ví dụ:

* `debounce` → "Chỉ xử lý sau khi người dùng dừng thao tác."
* `optimistic update` → "Thay đổi được hiển thị ngay sau khi người dùng thao tác."
* `FIFO` → "Khi vượt quá giới hạn, mục cũ nhất được loại bỏ trước."
* `force refresh` → "Dữ liệu được tải lại ngay."
* `parse` → "Hệ thống đọc và hiển thị dữ liệu."
* `cache` → "Thông tin đã tải trước đó được hiển thị lại nhanh hơn." nếu đây thực sự là behavior người dùng nhận thấy.
* `retry` → "Nếu thao tác chưa thành công, hệ thống tự thử lại." nếu user có thể quan sát/ảnh hưởng.
* `pagination` → "Người dùng có thể tải thêm dữ liệu."

Chỉ giữ thuật ngữ kỹ thuật nếu:

1. người dùng/business thực sự biết hoặc cần biết thuật ngữ đó; hoặc
2. đó là thuật ngữ kỹ thuật phổ biến và cần thiết để đặc tả requirement; hoặc
3. thuật ngữ đó đã được định nghĩa rõ trong Definitions.

Không dùng thuật ngữ kỹ thuật chỉ vì source code sử dụng nó.

---

# 8. Code reference phải được tách khỏi nội dung SRS

Reverse-engineering cần traceability, nhưng traceability không được làm bẩn requirement.

Áp dụng quy tắc bắt buộc:

> **Tham chiếu code chỉ được xuất hiện trong field Source và các phụ lục đối chiếu. Mọi field khác phải sạch khỏi implementation detail.**

Field `Source` được phép chứa:

* tên class
* tên method
* tên module
* tên resource
* tên component
* đường dẫn file
* reference code

Nhưng Source nên ngắn gọn, chỉ đủ để developer truy vết.

Không copy cả method signature hoặc source code dài vào SRS.

Ví dụ:

> Source: `OnAirViewModel`

thay vì:

> Source: `fun updateOnAirState(currentTime: Long, ...) { ... }`

---

# 9. Technical Appendix được phép chứa code reference

Các phần phục vụ developer/localization/traceability có thể giữ thông tin kỹ thuật.

Ví dụ:

* Source of Truth
* Code References
* Message Catalog
* Resource Key Mapping
* Resource Key ↔ UI Text
* API Reference
* Technical Mapping
* Traceability Matrix

Các phần này phải được xác định rõ là **tài liệu đối chiếu kỹ thuật**, không phải phần mô tả behavior dành cho người dùng.

Ví dụ:

> Message Catalog: `MSG_LOGIN_001` → "Vui lòng đăng nhập."

được phép trong phụ lục.

Nhưng trong Behavior không được viết:

> Hiển thị `MSG_LOGIN_001`.

Phải viết:

> Hiển thị thông báo "Vui lòng đăng nhập."

---

# 10. ID nội bộ và Error Code

Các ID phục vụ traceability được phép giữ nguyên:

* E-code
* MSG-xxx
* Requirement ID
* Screen ID
* Rule ID
* Internal reference ID

Tuy nhiên, **nội dung mô tả đi kèm ID phải là ngôn ngữ user-facing/business-facing**.

Sai:

> E0202 → `NOT_PREMIUM_USER`

Đúng:

> E0202 → Hiển thị khi tài khoản không đáp ứng yêu cầu Premium.

ID chỉ là mã tra cứu; không được dùng mã nội bộ thay cho mô tả behavior.

---

# 11. UI là source của ngôn ngữ hiển thị

Khi SRS mô tả text, label, trạng thái hoặc nội dung hiển thị trên UI:

* Ưu tiên text thực tế trên UI.
* Không tự ý dịch hoặc thay đổi wording nếu yêu cầu cần phản ánh UI hiện tại.
* Có thể giữ nguyên tiếng Anh/Nhật/Hàn/... nếu đó chính là text hiển thị.
* Không thay text UI bằng tên resource key.

Ví dụ:

Sai:

> Hiển thị `STATUS_ON_AIR`.

Đúng:

> Hiển thị "NOW ON AIR".

---

# 12. Ngôn ngữ nhất quán

SRS phải ưu tiên ngôn ngữ của SRS đang tạo, tự nhiên và dễ hiểu.

Nếu có thuật ngữ tiếng Anh nhưng có cách diễn đạt bằng ngôn ngữ của SRS rõ ràng, hãy sử dụng ngôn ngữ đích.

Ví dụ:

* player card → trình phát nhạc
* bottom sheet → bảng chọn / bảng tùy chọn
* audience → người xem / khán giả

Tuy nhiên:

* Giữ nguyên text thực tế hiển thị trên UI.
* Có thể giữ các thuật ngữ kỹ thuật phổ biến nếu cần thiết.
* Các thuật ngữ được giữ lại nên được định nghĩa trong Definitions nếu chúng có ý nghĩa nghiệp vụ hoặc có thể gây hiểu nhầm.

Không dịch máy móc khiến thuật ngữ trở nên khó hiểu hơn.

---

# 13. Không mô tả cơ chế khi mô tả Platform Difference

Khi có khác biệt giữa iOS, Android, Web hoặc các platform khác, chỉ mô tả **khác biệt mà người dùng có thể quan sát**.

Sai:

> Android dùng removeAt(0), iOS append vào array.

Đúng:

> Android hiển thị tối đa 1.000 bình luận; khi vượt quá giới hạn, bình luận cũ nhất được loại bỏ.

Platform-specific requirement phải trả lời:

> "Người dùng trên platform này thấy gì khác?"

không phải:

> "Code trên platform này được implement khác nhau như thế nào?"

---

# 14. Không đưa implementation detail vào NFR nếu người dùng không cảm nhận được

NFR không phải nơi để dump mọi metric lấy từ source code.

Chỉ giữ NFR nếu:

1. người dùng trực tiếp cảm nhận được; hoặc
2. nó ảnh hưởng đến chất lượng trải nghiệm; hoặc
3. nó là một yêu cầu nghiệp vụ/compliance/security thực sự cần đặc tả.

Ví dụ:

Sai:

> Timer chạy mỗi 200ms.

Đúng:

> Thanh tiến trình cập nhật mượt, không tạo cảm giác giật hoặc trễ.

Sai:

> Audience count được cập nhật mỗi 60 giây.

Nếu người dùng thực sự cần biết:

> Số lượng người xem được cập nhật định kỳ.

Nếu tần suất 60 giây không phải requirement và không tạo ra behavior cần kiểm thử, không cần đưa vào SRS.

---

# 15. Security, logging, analytics phải được mô tả theo mục đích

Không đưa implementation detail của security/logging/analytics vào SRS nếu người dùng không cần biết.

Sai:

> Request phải chứa header X-Signature và sử dụng thuật toán SHA-256.

Đúng:

> Chỉ ứng dụng hợp lệ mới có thể truy cập dữ liệu.

Sai:

> Gửi event `screen_view` lên analytics.

Nếu không phải requirement của sản phẩm, bỏ khỏi SRS.

Nếu analytics có mục đích nghiệp vụ cần đặc tả, mô tả mục đích thay vì implementation:

> Hệ thống ghi nhận lượt sử dụng tính năng để phục vụ báo cáo.

---

# 16. Phân biệt "không có", "chưa có" và "có"

Khi phân tích source code + wireframe + requirement, phải phân biệt rõ:

* Có trong thiết kế và có trong implementation.
* Có trong thiết kế nhưng chưa implementation.
* Có trong implementation nhưng không có trong thiết kế.
* Không tồn tại.

Nếu một phần tử có trong wireframe nhưng chưa được implement, nói thẳng:

> Có trong wireframe nhưng không hiển thị ở phase này.

Không giải thích bằng implementation detail như:

* code bị comment-out
* method chưa được gọi
* field không tồn tại
* component chưa được inject
* API chưa trả field

Những thông tin đó chỉ nên nằm trong Source/Technical Appendix nếu thực sự cần traceability.

Không biến implementation gap thành một behavior giả.

---

# 17. Không suy diễn behavior từ code nếu không có đủ bằng chứng

Reverse-engineering phải phân biệt:

* Behavior đã xác nhận.
* Behavior suy ra từ nhiều nguồn.
* Behavior chưa xác định.

Không được biến một implementation detail thành requirement nếu chưa có bằng chứng rằng đó là behavior sản phẩm.

Nếu source code, UI và tài liệu mâu thuẫn:

1. Ưu tiên nguồn được xác định là source of truth.
2. Nếu chưa xác định được, giữ requirement ở mức behavior có bằng chứng.
3. Đánh dấu điểm chưa rõ cần xác nhận.
4. Không tự bịa behavior để lấp khoảng trống.

---

# 18. Tách "what" khỏi "how"

Một requirement tốt nên trả lời:

> What does the product do?

không phải:

> How does the code do it?

Ví dụ:

Không tốt:

> Khi callback `onPlaybackStateChanged()` được gọi, ViewModel cập nhật state và notify observer.

Tốt:

> Khi trạng thái phát nhạc thay đổi, giao diện cập nhật theo trạng thái mới.

Không tốt:

> Dữ liệu được lấy qua API X rồi parse thành model Y.

Tốt:

> Khi mở màn hình, hệ thống tải thông tin và hiển thị cho người dùng.

Chỉ mô tả "how" khi cách thực hiện đó **bản thân là requirement** hoặc có ảnh hưởng trực tiếp đến behavior cần kiểm thử.

---

# 19. Mọi requirement phải có khả năng kiểm thử từ góc nhìn sản phẩm

Khi viết Rule/Behavior/Acceptance Criteria, ưu tiên các câu có thể kiểm tra bằng hành động và quan sát UI.

Tốt:

> Khi người dùng nhấn "Gửi", nội dung bình luận được hiển thị trong danh sách.

Tốt:

> Khi nhập quá 100 ký tự, người dùng không thể nhập thêm ký tự.

Không tốt:

> Method `sendComment()` trả về success rồi append item vào list.

Requirement nên giúp QA trả lời được:

> "Tôi cần làm gì và quan sát điều gì để biết requirement này đúng?"

---

# 20. Không lạm dụng giải thích

SRS phải đủ ý nhưng không dài dòng.

Khi một behavior có thể viết bằng:

> "Khi X, hệ thống hiển thị Y."

thì ưu tiên cách viết này.

Không viết thành nhiều câu giải thích về:

* nguyên nhân implementation
* kiến trúc
* lifecycle
* data flow
* object relationship
* framework behavior

trừ khi đó thực sự là requirement.

Mục tiêu:

> **Ngắn nhất có thể, nhưng không mất thông tin cần thiết để hiểu và kiểm thử behavior.**

---

# 21. Ưu tiên thuật ngữ nghiệp vụ nhất quán

Nếu cùng một khái niệm xuất hiện nhiều nơi, sử dụng cùng một cách gọi.

Không để cùng một concept lúc được gọi:

* người tổ chức
* host
* broadcaster
* streamer

trừ khi chúng thực sự là các concept khác nhau.

Khi đã xác định một thuật ngữ nghiệp vụ chuẩn, sử dụng nhất quán trong toàn bộ SRS.

Definitions phải là nơi xác định ý nghĩa của các thuật ngữ nghiệp vụ quan trọng.

---

# 22. Quy tắc xử lý Source khi reverse-engineering

Khi một requirement được suy ra từ source code, quy trình nội bộ nên là:

1. Đọc implementation.
2. Xác định behavior thực tế.
3. Xác định điều kiện kích hoạt behavior.
4. Xác định kết quả mà người dùng quan sát được.
5. Loại bỏ implementation detail.
6. Viết requirement bằng ngôn ngữ user-facing.
7. Đưa reference code vào field Source riêng.
8. Kiểm tra lại rằng các field ngoài Source không còn code terminology.

Không copy trực tiếp cấu trúc source code thành cấu trúc requirement.

---

# 23. Quy tắc cuối cùng: User-facing Cleanliness

Trước khi hoàn thành SRS, thực hiện một vòng audit toàn bộ nội dung.

Kiểm tra các field user-facing xem có còn:

* tên class
* tên method
* tên biến
* tên constant
* enum/value nội bộ
* config key
* resource key
* API name
* service name
* framework/component name
* implementation mechanism
* thuật ngữ kỹ thuật không cần thiết
* metric nội bộ không tạo ra trải nghiệm
* giải thích kiến trúc/code
* tên field dữ liệu thay cho ý nghĩa dữ liệu

Nếu có:

> Chuyển thành behavior/value mà người dùng có thể hiểu hoặc loại bỏ nếu không cần thiết.

Đồng thời kiểm tra:

* Câu có ngắn gọn nhất có thể chưa?
* Người dùng không biết code có hiểu không?
* QA có thể kiểm thử behavior từ UI không?
* Giá trị cấu hình có được thể hiện bằng giá trị thực tế không?
* Trạng thái có được mô tả bằng nhãn/trạng thái người dùng thấy không?
* Platform difference có được mô tả theo trải nghiệm không?
* NFR có thực sự tạo ra ảnh hưởng mà người dùng cảm nhận được không?
* Các nội dung kỹ thuật có được chuyển sang Source/Technical Appendix không?

---

# 24. Quy tắc bắt buộc về phân vùng nội dung

Áp dụng quy tắc sau cho toàn bộ skill:

**User-facing sections**

Rule / Main Flow / Behavior / Value / Desc / Note / Expected Result / Acceptance Criteria / Definitions

→ Chỉ mô tả product behavior, business meaning và thông tin người dùng cần hiểu.

**Traceability / Technical sections**

Source / Code Reference / Technical Appendix / Message Catalog / Resource Mapping / Traceability Matrix

→ Có thể chứa code reference, resource key, API reference hoặc thông tin kỹ thuật cần thiết cho developer.

Quy tắc bắt buộc:

> **Tham chiếu code chỉ được xuất hiện trong field Source và các phụ lục đối chiếu. Mọi field user-facing khác phải sạch khỏi implementation detail.**

---

# 25. Quy tắc cập nhật ID và Cross-reference

Nếu loại bỏ một requirement/item có ID:

1. Xóa item đó khỏi SRS.
2. Đánh số lại ID nếu quy ước của tài liệu yêu cầu ID liên tục.
3. Cập nhật toàn bộ cross-reference đang trỏ tới ID cũ.
4. Kiểm tra lại các bảng mapping, dependency và traceability.
5. Không để lại ID "mồ côi" hoặc reference tới item đã bị xóa.

Việc cập nhật ID phải được thực hiện nhất quán trên toàn bộ tài liệu.

---

# 26. Nguyên tắc ưu tiên khi các nguồn mâu thuẫn

Khi source code, wireframe, design, requirement hoặc tài liệu khác đưa ra thông tin khác nhau:

* Không tự động ưu tiên source code chỉ vì đang reverse-engineering.
* Xác định source of truth theo context của project.
* Phân biệt rõ "thiết kế mong muốn" và "behavior đang được implement".
* Nếu SRS đang mô tả behavior hiện tại, phản ánh behavior thực tế.
* Nếu SRS đang mô tả target requirement, phản ánh requirement mục tiêu.
* Nếu chưa đủ thông tin để xác định, không suy diễn và phải đánh dấu ambiguity cần xác nhận.

---

# 27. Tiêu chuẩn chất lượng đầu ra

Một SRS đạt yêu cầu khi:

* Người dùng/business có thể đọc và hiểu mà không cần biết code.
* QA có thể dựa vào SRS để xác định behavior cần kiểm thử.
* Developer vẫn có thể trace requirement về source thông qua Source/Technical Appendix.
* Không có implementation terminology trong user-facing sections.
* Giá trị và trạng thái được mô tả theo cách người dùng hiểu.
* Các giới hạn, timeout, threshold... được thể hiện bằng giá trị thực tế khi chúng ảnh hưởng đến behavior.
* Platform differences được mô tả theo trải nghiệm.
* NFR tập trung vào ảnh hưởng thực tế thay vì metric nội bộ.
* Nội dung ngắn gọn, trực tiếp, không giải thích quá mức.
* Thuật ngữ nghiệp vụ nhất quán.
* Không có requirement được suy diễn không có bằng chứng.

Hãy coi nguyên tắc sau là **invariant xuyên suốt toàn bộ skill**:

> **SRS mô tả WHAT sản phẩm cung cấp cho người dùng và HOW người dùng trải nghiệm nó; Source/Technical Appendix mới mô tả WHERE/WHY trong code để phục vụ traceability.**
