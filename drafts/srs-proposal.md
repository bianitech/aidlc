AI Skill Gen SRS — Requirement-Centric

## 1. Mục tiêu cập nhật

Cập nhật skill Gen SRS hiện tại để tạo ra tài liệu SRS có tính liên kết cao giữa các hạng mục, dễ đọc đối với khách hàng, người review nghiệp vụ và người không chuyên kỹ thuật.

SRS phải giúp người đọc trả lời được các câu hỏi theo trình tự tự nhiên:

1. Khách hàng muốn thay đổi hoặc đạt được điều gì?
2. Thay đổi đó ảnh hưởng đến phạm vi nào của sản phẩm?
3. Chức năng chính nào được cung cấp hoặc điều chỉnh?
4. Người dùng truy cập và sử dụng chức năng đó như thế nào?
5. Quy tắc nghiệp vụ nào chi phối chức năng?
6. UI thể hiện yêu cầu đó ra sao?
7. Hệ thống xử lý những trường hợp nào?
8. Có lưu ý, giới hạn hoặc điểm nào cần xác nhận?

**Nguyên tắc cốt lõi:** SRS không phải tập hợp các bảng độc lập. SRS là một đặc tả sản phẩm có luồng giải thích từ nhu cầu kinh doanh đến trải nghiệm người dùng và hành vi hệ thống.

---

## 2. Phạm vi thay đổi

Áp dụng các thay đổi này cho toàn bộ quy trình tạo mới và cập nhật SRS, bao gồm:

* Cấu trúc và thứ tự trình bày nội dung.
* Cách phân tích, nhóm và đánh ID Business Rules.
* Cách liên kết giữa Requirement, BR, UI và FR.
* Quy tắc phân bổ thông tin vào từng section.
* Quy tắc chống lặp nội dung.
* Quy trình review chất lượng và kiểm tra tính liên kết của tài liệu.

Không tự ý loại bỏ các nguyên tắc đang có của skill về:

* WHAT not HOW.
* Source traceability.
* User-facing cleanliness.
* Elicitation và phân tích context.
* Open Questions.
* Xử lý wireframe và UI Component ID.
* NFR khi có yêu cầu cụ thể.
* Versioning và Edit Mode.

Nếu có xung đột giữa quy tắc cũ và quy tắc mới trong prompt này, ưu tiên quy tắc mới về luồng đọc, nhóm requirement và phân vùng nội dung.

---

## 3. Thay đổi kiến trúc SRS: Tổ chức theo luồng đọc của người dùng

### 3.1. Nguyên tắc

SRS phải được tổ chức theo mạch từ tổng quan đến chi tiết. Mỗi section cần có vai trò riêng và giải thích được vì sao nó xuất hiện trong tài liệu.

Luồng đọc chuẩn:

```text
Customer Request
      ↓
Scope / Impact
      ↓
Main Product Functions
      ↓
Supporting Information
(Navigation, Authentication, Authorization...)
      ↓
Business Rules
      ↓
UI Specification
      ↓
Functional Requirements
      ↓
Additional Notes / NFR / Open Questions
```

Lưu ý: Đây là luồng tư duy và liên kết nội dung. Khi giữ template hiện tại hoặc thay đổi thứ tự section, phải bảo đảm người đọc vẫn có thể theo dõi được luồng này một cách tự nhiên.

### 3.2. Cấu trúc nội dung mong muốn

#### A. Customer Request / Requirement Summary

Mục đích: Giải thích ngắn gọn nhu cầu hoặc thay đổi mà khách hàng yêu cầu.

Nội dung:

* Mong muốn của khách hàng.
* Vấn đề hoặc mục tiêu nghiệp vụ cần giải quyết.
* Đối tượng hoặc chức năng bị ảnh hưởng.

Quy tắc:

* Dùng ngôn ngữ nghiệp vụ, dễ hiểu.
* Không biến từng chi tiết UI hoặc từng trường hợp xử lý thành một customer request riêng.
* Nếu template hiện tại không có section riêng, bổ sung một subsection phù hợp trong Overview hoặc mở rộng cấu trúc template.
* Không lặp lại nguyên văn nội dung này ở mọi section tiếp theo.

#### B. Scope / Impact

Mục đích: Xác định phạm vi thay đổi trước khi đi vào đặc tả.

Nội dung:

* Màn hình, chức năng hoặc module bị ảnh hưởng.
* Đối tượng dữ liệu hoặc nhóm người dùng liên quan.
* Chức năng hiện có cần điều chỉnh.
* Chức năng mới cần bổ sung.
* Những nội dung nằm ngoài phạm vi, nếu có.

Quy tắc:

* Chỉ mô tả phạm vi và tác động, không viết chi tiết xử lý.
* Không biến mỗi ảnh hưởng nhỏ thành một BR.
* Nếu một thay đổi ảnh hưởng đến nhiều hạng mục, mô tả mối liên hệ ở đây để người đọc hiểu bối cảnh.

#### C. Main Product Functions

Mục đích: Liệt kê các chức năng lớn mà sản phẩm cung cấp sau thay đổi.

Quy tắc:

* Chỉ liệt kê chức năng cấp cao.
* Một chức năng có thể bao gồm nhiều thao tác và trường hợp xử lý.
* Không liệt kê từng option, từng trạng thái, từng validation hoặc từng bước click.
* Không lặp lại toàn bộ nội dung BR, UI hoặc FR.
* Nếu chức năng đã được mô tả đầy đủ trong phần Scope, chỉ tóm tắt hoặc tham chiếu khi cần.

#### D. Supporting Information

Mục đích: Cung cấp thông tin nền để người đọc hiểu cách tiếp cận chức năng.

Bao gồm khi áp dụng:

* Navigation.
* URL.
* Menu path.
* Screen Flow giữa các màn hình.
* Authentication.
* Authorization.
* Definitions.
* References.

Quy tắc:

* Navigation chỉ mô tả việc di chuyển giữa các màn hình hoặc page.
* Không mô tả thao tác bên trong màn hình như click button, chọn dropdown hoặc nhập dữ liệu.
* Authentication và Authorization chỉ mô tả điều kiện truy cập, không lặp lại logic nghiệp vụ chi tiết.
* Definitions chỉ giải thích thuật ngữ; không chứa BR, FR hoặc validation.
* Không đưa requirement chi tiết vào Supporting Information nếu nội dung đó thuộc BR, UI hoặc FR.

#### E. Business Rules

Mục đích: Mô tả các yêu cầu nghiệp vụ chính mà sản phẩm phải đáp ứng.

Đây là lớp kết nối giữa nhu cầu khách hàng và các đặc tả UI/FR.

#### F. UI Specification

Mục đích: Mô tả cách yêu cầu nghiệp vụ được thể hiện trên giao diện người dùng.

Bao gồm:

* Wireframe.
* UI Components.
* Labels.
* Values.
* Control types.
* Data format.
* Behavior.
* Validations.
* Error Messages.

UI Specification phải trả lời: "Người dùng nhìn thấy gì, thao tác ở đâu và nhận được phản hồi gì?"

Không biến UI Specification thành bản sao của BR hoặc FR.

#### G. Functional Requirements

Mục đích: Mô tả chi tiết các luồng xử lý và hành vi hệ thống để thực hiện Business Rules.

FR phải trả lời:

* Điều gì kích hoạt xử lý?
* Hệ thống thực hiện những bước nào?
* Kết quả người dùng quan sát được là gì?
* Có trường hợp thay thế hoặc lỗi nào?
* Quy tắc nghiệp vụ nào được áp dụng?

FR được phép làm mịn từng case của một BR, nhưng không được tạo lại một requirement chính dưới nhiều BR khác nhau.

#### H. Additional Notes / NFR / Open Questions

Mục đích:

* Ghi nhận các lưu ý bổ sung thực sự cần thiết.
* Đặc tả NFR khi có cơ sở.
* Ghi nhận các điểm chưa rõ, assumption và nội dung cần khách hàng xác nhận.

Không dùng mục này để lặp lại các yêu cầu đã đầy đủ trong BR, UI hoặc FR.

---

## 4. Quy tắc bắt buộc về nhóm Business Rules

### 4.1. Đơn vị của một BR

**Một BR tương ứng với một yêu cầu nghiệp vụ chính, một mục tiêu thay đổi hoặc một business capability có ý nghĩa độc lập.**

Không tạo BR mới chỉ vì:

* Có nhiều option của cùng một setting.
* Có nhiều giá trị ON/OFF, Yes/No hoặc các lựa chọn của cùng một thuộc tính.
* Có nhiều trường hợp xử lý thuộc cùng một yêu cầu.
* Có nhiều trạng thái của cùng một chức năng.
* Có nhiều bước UI để hoàn thành một mục tiêu.
* Có nhiều FR triển khai cùng một yêu cầu.
* Có nhiều điều kiện hoặc nhánh xử lý của một business rule duy nhất.

### 4.2. Quy tắc Common hóa requirement

Trước khi tạo BR, phải thực hiện bước **Requirement Consolidation**:

1. Thu thập toàn bộ yêu cầu từ user request, URD, ticket, mockup và các nguồn liên quan.
2. Xác định mục tiêu nghiệp vụ hoặc thay đổi chính của từng yêu cầu.
3. Gom các chi tiết cùng phục vụ một mục tiêu vào cùng một requirement group.
4. Xác định các option, trạng thái, case và điều kiện thuộc requirement group đó.
5. Tạo một BR đại diện cho requirement group.
6. Đưa các case chi tiết xuống FR, UI Behavior hoặc Validation tùy theo bản chất.
7. Chỉ tạo BR riêng khi đó thực sự là một yêu cầu nghiệp vụ độc lập, có mục tiêu hoặc chính sách độc lập.

### 4.3. Ví dụ bắt buộc

Input:

> Thêm setting Public với 2 option On và Off.

Không được tạo:

| ID     | Rule                         |
| ------ | ---------------------------- |
| BR-001 | Thêm setting Public          |
| BR-002 | Public On cho phép...        |
| BR-003 | Public Off không cho phép... |

Cách nhóm đúng:

| ID     | Rule                                                                                                                                            | Source       | Note                                                  |
| ------ | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------ | ----------------------------------------------------- |
| BR-001 | Người dùng có thể cấu hình chế độ Public của chức năng với hai lựa chọn On và Off. Hệ thống áp dụng hành vi tương ứng với lựa chọn đã cấu hình. | User request | Các trường hợp On/Off được đặc tả trong FR liên quan. |

Các FR có thể làm mịn BR-001:

* FR-001: Hiển thị và thay đổi setting Public.
* FR-002: Xử lý khi người dùng chọn On.
* FR-003: Xử lý khi người dùng chọn Off.
* FR-004: Lưu hoặc áp dụng cấu hình Public.

Việc có nhiều FR không có nghĩa là phải có nhiều BR.

### 4.4. Phân biệt BR và FR

| Tiêu chí          | BR                                                    | FR                                            |
| ----------------- | ----------------------------------------------------- | --------------------------------------------- |
| Mục đích          | Nêu yêu cầu nghiệp vụ chính hoặc nguyên tắc nghiệp vụ | Đặc tả chi tiết cách hệ thống đáp ứng yêu cầu |
| Đơn vị            | Một business requirement độc lập                      | Một flow, case hoặc behavior cụ thể           |
| Mức độ            | Tổng quát nhưng có ý nghĩa và kiểm thử được           | Chi tiết, có trigger và các bước xử lý        |
| Option ON/OFF     | Thường nằm trong cùng BR nếu thuộc một setting        | Có thể tách thành các case trong FR           |
| Trigger UI        | Không phải trọng tâm                                  | Mô tả rõ                                      |
| Error/Alternative | Không liệt kê toàn bộ case                            | Mô tả các trường hợp tương ứng                |
| Số lượng          | Không tăng chỉ vì có nhiều case                       | Có thể có nhiều FR cho một BR                 |

### 4.5. Khi nào được tạo BR riêng?

Chỉ tạo BR riêng nếu đáp ứng ít nhất một trong các điều kiện:

* Có mục tiêu nghiệp vụ khác biệt.
* Có chính sách hoặc nguyên tắc nghiệp vụ độc lập.
* Có phạm vi áp dụng độc lập.
* Có thể thay đổi hoặc phê duyệt độc lập.
* Việc gộp vào BR khác làm mất ý nghĩa hoặc gây khó khăn cho việc truy vết.

Không tách BR chỉ dựa trên số lượng option, case hoặc màn hình UI.

---

## 5. Quy tắc phân vùng nội dung và chống lặp requirement

### 5.1. Nguyên tắc Single Source of Truth

Mỗi thông tin phải có một vị trí chính trong SRS. Các section khác chỉ được tham chiếu hoặc sử dụng thông tin đó khi cần thiết.

Trước khi viết một nội dung, phải xác định:

> "Đây là thông tin về mục đích, phạm vi, quy tắc nghiệp vụ, giao diện, xử lý, hay thông tin bổ sung?"

Sau đó đặt vào đúng section.

### 5.2. Ma trận phân vùng nội dung

| Nội dung                            | Vị trí chính                | Không nên đặt lặp lại ở                       |
| ----------------------------------- | --------------------------- | --------------------------------------------- |
| Mong muốn của khách hàng            | Customer Request / Overview | Mọi BR, UI, FR                                |
| Phạm vi ảnh hưởng                   | Scope / Impact              | Chi tiết từng FR                              |
| Chức năng lớn                       | Product Functions           | Liệt kê lại toàn bộ case                      |
| Navigation giữa màn hình            | Navigation / Screen Flow    | UI Behavior                                   |
| Điều kiện đăng nhập, quyền truy cập | Access Control              | Lặp trong mọi FR nếu không cần                |
| Thuật ngữ                           | Definitions                 | Lặp lại định nghĩa trong từng section         |
| Yêu cầu nghiệp vụ chính             | Business Rules              | Tạo bản sao ở UI và FR                        |
| Cách thể hiện trên UI               | UI Specification            | Lặp toàn bộ UI trong BR                       |
| Luồng xử lý chi tiết                | Functional Requirements     | Chép nguyên văn vào BR                        |
| Validation của control              | Validations                 | Lặp lại toàn bộ trong Main Flow nếu không cần |
| Error message                       | Error Messages              | Chép lại nhiều lần thay vì tham chiếu ID      |
| Technical mapping                   | Source / Technical Appendix | User-facing fields                            |
| Điểm chưa rõ                        | Open Questions              | Rải assumption không có hệ thống              |

### 5.3. Quy tắc viết nội dung không trùng lặp

* Không copy nguyên văn một requirement vào nhiều section.
* Không dùng Product Functions để liệt kê các FR.
* Không dùng BR để mô tả toàn bộ Main Flow.
* Không dùng UI Behavior để chép lại toàn bộ FR.
* Không dùng FR để lặp lại toàn bộ mô tả Scope hoặc Product Perspective.
* Không dùng Appendix để diễn giải lại BR/FR đã đầy đủ.
* Không lặp lại một validation ở nhiều nơi nếu có thể tham chiếu VAL-ID.
* Không lặp lại error message ở nhiều FR nếu có thể tham chiếu ERR-ID.
* Chỉ lặp lại một phần thông tin khi việc lặp đó thực sự cần thiết để người đọc hiểu section độc lập.

### 5.4. Quy tắc tham chiếu

Khi cần kết nối giữa các section, sử dụng ID rõ ràng:

* BR → FR.
* UI Behavior → FR.
* Validation → UI Component và Error Message.
* FR → BR khi áp dụng.
* OQ → BR, FR hoặc UI liên quan.
* Source → nguồn gốc của requirement.

Tham chiếu không thay thế nội dung bắt buộc của FR. FR vẫn phải mô tả case và hành vi đủ rõ để người đọc hiểu được luồng xử lý.

---

## 6. Requirement Traceability Map

Trước khi generate SRS hoàn chỉnh, skill phải tạo một bản đồ liên kết nội bộ giữa các lớp:

```text
Customer Request
    └── Scope / Impact
          └── Main Product Function
                └── BR-001
                      ├── UI-001
                      ├── UI-002
                      ├── VAL-001
                      ├── FR-001
                      ├── FR-002
                      └── FR-003
```

Đây là ví dụ minh họa, không phải cấu trúc cố định.

Yêu cầu:

* Mỗi requirement chính phải có BR tương ứng, trừ khi nội dung chỉ là thông tin hỗ trợ hoặc không phải business requirement.
* Một BR có thể liên kết với nhiều UI Component và nhiều FR.
* Một FR có thể tham chiếu một hoặc nhiều BR nếu thực sự cần.
* Mỗi UI Behavior phải liên kết tới FR phù hợp.
* Mỗi Validation phải liên kết tới UI Component và Error Message.
* Không tạo ID chỉ để làm cho bảng có vẻ đầy đủ.
* Không để các ID không có vai trò hoặc không được tham chiếu khi chúng được tạo ra để phục vụ traceability.

### Requirement Coverage Check

Trước khi hoàn tất SRS, kiểm tra:

1. Mỗi yêu cầu chính từ input đã được nhận diện.
2. Mỗi yêu cầu chính đã được gom nhóm đúng.
3. Mỗi nhóm requirement có BR đại diện.
4. Các case chi tiết đã được phân bổ vào FR/UI/Validation phù hợp.
5. Không có BR trùng ý nghĩa.
6. Không có requirement chính chỉ xuất hiện ở một bảng mà không có kết nối đến các phần liên quan.
7. Không có section nào lặp lại toàn bộ nội dung của section khác.

---

## 7. Quy trình generate SRS mới

Bổ sung các bước sau vào workflow hiện tại.

### STEP 0 — Context Extraction

Giữ nguyên quy trình đọc input, xác định scope, actors, entities, glossary, uncertainty và source traceability.

Bổ sung:

* Xác định Customer Request.
* Xác định các nhóm thay đổi chính.
* Phân biệt yêu cầu chính với chi tiết triển khai, option, case và điều kiện.
* Không tạo BR ở bước này; chỉ tạo danh sách requirement candidates.

### STEP 1 — Requirement Consolidation

Bắt buộc thực hiện trước khi viết BR.

Output nội bộ:

| Requirement Group | Main Goal | Included Details | Excluded Details |
| ----------------- | --------- | ---------------- | ---------------- |
| RG-001            |           |                  |                  |

Mục tiêu:

* Common hóa các yêu cầu có cùng mục đích.
* Ngăn chặn việc break một requirement thành nhiều BR.
* Xác định những chi tiết cần đặc tả ở FR, UI hoặc Validation.

Nếu một nhóm có nhiều option hoặc case, giữ chúng trong cùng requirement group và chỉ tách ở các lớp đặc tả chi tiết khi cần.

### STEP 2 — SRS Flow Design

Xây dựng outline SRS theo luồng:

1. Customer Request.
2. Scope / Impact.
3. Main Product Functions.
4. Supporting Information.
5. Business Rules.
6. UI Specification.
7. Functional Requirements.
8. Additional Notes / NFR / Open Questions.

Mỗi phần phải có mục đích rõ ràng và không lặp nội dung của phần trước.

### STEP 3 — Generate SRS

* Viết Overview dựa trên Customer Request, Scope và Product Functions.
* Viết BR dựa trên Requirement Groups đã common hóa.
* Viết UI dựa trên các yêu cầu cần thể hiện trên giao diện.
* Viết FR dựa trên các case và flow thực tế của BR.
* Gắn cross-reference giữa các ID.
* Phân bổ thông tin bổ sung vào đúng section.
* Không đưa implementation detail vào user-facing fields.

### STEP 4 — Verify & Review

Bổ sung các kiểm tra bắt buộc:

#### A. Requirement Grouping Audit

* Có BR nào chỉ mô tả một option của một setting không?
* Có BR nào chỉ mô tả trạng thái ON/OFF thuộc cùng một yêu cầu không?
* Có BR nào chỉ tồn tại vì có một FR riêng không?
* Có BR nào là một case hoặc một trigger cụ thể không?
* Có thể gộp các BR đó vào một requirement chính mà không làm mất ý nghĩa không?

Nếu có, phải common hóa trước khi hoàn tất.

#### B. Section Ownership Audit

Với mỗi nội dung, kiểm tra:

* Nó thuộc section nào?
* Section đó có phải nơi chính để mô tả nội dung này không?
* Có đang lặp lại requirement đã mô tả đầy đủ ở section khác không?
* Có thể thay bằng tham chiếu ID hoặc tóm tắt ngắn hơn không?

#### C. Flow Coherence Audit

Đọc SRS theo góc nhìn khách hàng:

* Người đọc có hiểu khách hàng muốn gì không?
* Có thấy phạm vi ảnh hưởng trước khi đọc chi tiết không?
* Có hiểu chức năng chính trước khi đi vào BR không?
* Có biết cách truy cập chức năng không?
* Có hiểu UI thể hiện yêu cầu nào không?
* Có theo dõi được từ BR đến UI và FR không?
* Có phải quay lại nhiều section để hiểu một yêu cầu đơn giản không?

Nếu câu trả lời là có, điều chỉnh cấu trúc, thứ tự hoặc cross-reference.

---

## 8. Quy tắc viết BR mới

Thay thế các quy tắc BR hiện tại bằng các nguyên tắc sau:

1. BR là đại diện của một yêu cầu nghiệp vụ chính.
2. Một BR có thể bao gồm nhiều option, trạng thái, case và flow.
3. BR không được break một yêu cầu chính thành nhiều BR chỉ vì có nhiều trường hợp.
4. Case chi tiết thuộc FR.
5. Trigger và event cụ thể thuộc FR.
6. UI representation thuộc UI Specification.
7. BR phải đủ tổng quát để kết nối nhiều FR nếu cần, nhưng không được mơ hồ.
8. BR phải có Source.
9. BR không chứa implementation detail.
10. Không tạo BR chỉ để có ID tham chiếu.
11. Nếu logic chỉ áp dụng cho một flow duy nhất và không mang tính quy tắc nghiệp vụ độc lập, mô tả trực tiếp trong FR.
12. Khi có nhiều BR có cùng mục tiêu nghiệp vụ, phải xem xét gộp trước khi hoàn tất.

### Ví dụ bổ sung

Yêu cầu:

> Người dùng có thể bật hoặc tắt tính năng nhận thông báo email.

Đúng:

* Một BR cho khả năng cấu hình nhận thông báo email.
* Các FR mô tả hiển thị setting, bật, tắt, lưu cấu hình và hành vi tương ứng.
* UI mô tả control và trạng thái.
* Validation hoặc Error Message chỉ thêm khi có yêu cầu cụ thể.

Không đúng:

* Một BR cho việc hiển thị setting.
* Một BR cho trạng thái bật.
* Một BR cho trạng thái tắt.
* Một BR cho việc lưu setting.

Các nội dung trên có thể là những phần của cùng một requirement, không mặc định là các BR độc lập.

---

## 9. Quy tắc cập nhật template

Cập nhật template SRS để phản ánh rõ ownership của từng section.

Nếu vẫn sử dụng cấu trúc 7 mục hiện tại, có thể tổ chức như sau:

```text
1. Overview
   1.1 Customer Request
   1.2 Scope / Impact
   1.3 Product Perspective
   1.4 Product Functions
   1.5 Definitions
   1.6 Navigation
   1.7 Access Control
   1.8 References

2. Business Rules

3. UI Specification

4. Functional Requirements

5. Non-functional Requirements

6. Appendix / Additional Notes

7. Open Questions
```

Nếu cần thay đổi thứ tự hoặc tên section để tạo luồng đọc tốt hơn, được phép điều chỉnh template, nhưng phải:

* Giữ đủ các nội dung bắt buộc.
* Không tạo thêm section chỉ để lặp lại thông tin.
* Giải thích rõ mục đích của section mới.
* Cập nhật các quy tắc generation và quality gate tương ứng.
* Bảo đảm các tài liệu SRS hiện tại vẫn có thể được Edit mà không mất traceability.

---

## 10. Quality Gates mới

Bổ sung vào Content Quality Gate:

| ID    | Tiêu chí                                                                                      |
| ----- | --------------------------------------------------------------------------------------------- |
| RG-01 | Mỗi yêu cầu chính được common hóa thành một requirement group trước khi tạo BR.               |
| RG-02 | Một BR không bị tách thành nhiều BR chỉ vì có nhiều option, trạng thái hoặc case.             |
| RG-03 | Mỗi BR có mục tiêu nghiệp vụ độc lập và không chỉ đại diện cho một UI event hoặc FR.          |
| RG-04 | Các case chi tiết của BR nằm ở FR, UI hoặc Validation phù hợp.                                |
| RG-05 | SRS có luồng từ Customer Request đến Scope, Functions, Supporting Information, BR, UI và FR.  |
| RG-06 | Mỗi section có ownership rõ ràng; không lặp lại requirement đã được đặc tả đầy đủ.            |
| RG-07 | Các section liên kết thông qua ID và tham chiếu có ý nghĩa.                                   |
| RG-08 | Người đọc không chuyên kỹ thuật có thể hiểu mục tiêu, phạm vi, chức năng và hành vi sản phẩm. |
| RG-09 | FR làm mịn BR nhưng không tạo ra một bản sao của BR.                                          |
| RG-10 | Không có BR trùng ý nghĩa hoặc BR được tạo chỉ để đáp ứng số lượng ID.                        |

### Definition of Done

Chỉ hoàn tất SRS khi:

* Requirement grouping đã được kiểm tra.
* Không còn hiện tượng break một yêu cầu chính thành nhiều BR không cần thiết.
* Các nội dung đã được đặt vào đúng section.
* Không có lặp requirement không cần thiết.
* Luồng đọc từ nhu cầu đến xử lý rõ ràng.
* Cross-reference hợp lệ.
* Người đọc low-tech có thể hiểu tài liệu mà không cần biết implementation detail.

---

## 11. Nguyên tắc ưu tiên khi có nhiều cách đặc tả

Khi có nhiều cách tổ chức nội dung, ưu tiên theo thứ tự:

1. Dễ hiểu đối với khách hàng và người review nghiệp vụ.
2. Giữ được một mạch đọc từ nhu cầu đến hành vi sản phẩm.
3. Một requirement chính có một BR đại diện.
4. Không lặp lại nội dung giữa các section.
5. Traceability rõ ràng.
6. Đặc tả đủ chi tiết để QA và developer triển khai, nhưng không đưa implementation detail vào user-facing fields.

**Kết quả mong muốn:** Một người đọc có thể chọn một yêu cầu chính, theo dõi nó từ Customer Request → Scope → Product Function → BR → UI → FR và hiểu đầy đủ sản phẩm phải cung cấp điều gì, mà không gặp các BR bị chia nhỏ vô lý hoặc phải đọc cùng một requirement ở nhiều nơi.
