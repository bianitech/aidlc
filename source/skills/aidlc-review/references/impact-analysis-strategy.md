# Chiến lược phân tích phạm vi ảnh hưởng (Impact Scope)

## 1. Mục tiêu

Phân tích một code change và liệt kê **phạm vi ảnh hưởng (Impact Scope)** của thay đổi đó.

### Định nghĩa

**Impact = các dependency bị ảnh hưởng bởi code change.**

Không đưa bản thân chức năng được requirement yêu cầu thay đổi vào Impact Scope.

Ví dụ:

* Requirement yêu cầu thay đổi chức năng `A`.
* Code change sửa logic `A`.
* `B` gọi hoặc phụ thuộc vào `A`.
* `C` sử dụng output/data do `A` tạo ra.

Kết quả:

* `A` = **không phải Impact Scope** nếu `A` chính là chức năng được requirement yêu cầu thay đổi.
* `B`, `C` = **Impact Scope** nếu có evidence cho thấy chúng bị ảnh hưởng bởi code change.

Nếu không có requirement:

> Không có predefined scope để loại trừ. Liệt kê tất cả vùng có bằng chứng bị ảnh hưởng bởi code change.

---

## 2. Input

Skill có thể nhận:

* Code diff / changed files
* Pull request
* Commit
* Requirement / ticket / specification, nếu có
* Repository source code
* Architecture / API / screen documentation nếu có

Requirement là **optional**.

---

## 3. Phân biệt 2 trường hợp

### Case A — Có requirement rõ ràng

Trước tiên xác định:

> Những chức năng nào requirement trực tiếp yêu cầu thay đổi?

Đây là **Requirement Scope**.

Requirement Scope **không được đưa vào Impact Scope**.

Sau đó phân tích các dependency của code change để tìm những chức năng khác bị ảnh hưởng.

Ví dụ:

```text
Requirement:
Thay đổi logic tính phí giao hàng.

Changed:
ShippingFeeCalculator

Dependency:
Checkout → ShippingFeeCalculator
Invoice → Order.shippingFee
Reporting → Order.shippingFee
```

Impact Scope:

```text
Checkout Screen > Display Shipping Fee
Invoice Screen > Calculate/Display Shipping Fee
Reporting > Shipping Fee Data
```

Không liệt kê:

```text
Shipping fee calculation
```

nếu đó chính là chức năng requirement yêu cầu thay đổi.

#### Important

Không được loại bỏ một dependency chỉ vì requirement nói chức năng đó "out of scope".

Nếu code change thực tế gây ảnh hưởng đến một chức năng được requirement đánh dấu out of scope thì vẫn phải liệt kê chức năng đó trong Impact Scope.

Ví dụ:

```text
Requirement:
- In scope: Product search
- Out of scope: Recommendation

Code change:
Shared SearchQuery model changed.

Recommendation → RecommendationService
                 → Shared SearchQuery
```

Kết quả:

```text
Recommendation > recommendation logic
```

vẫn là Impact Scope vì đây là dependency thực tế bị ảnh hưởng.

---

### Case B — Không có requirement

Không có predefined scope để loại trừ.

Phân tích toàn bộ repository để tìm các dependency bị ảnh hưởng bởi code change.

Chỉ đưa vào Impact Scope khi có evidence.

Không được suy đoán dựa trên tên module, tên file hoặc business assumption.

Nếu không đủ evidence thì không liệt kê là impacted.

---

## 4. Cách xác định dependency bị ảnh hưởng

Phân tích theo các hướng sau.

### 4.1. Direct dependency

Tìm các function, class, service, module hoặc component trực tiếp:

* gọi function/method bị sửa
* import module bị sửa
* implement/extend interface bị sửa
* consume API bị sửa
* sử dụng type/model/schema bị sửa
* đọc output của logic bị sửa
* ghi/read data mà behavior bị thay đổi

Ví dụ:

```text
SearchService.search()
        ↑
SearchController
```

Nếu `SearchService.search()` thay đổi và `SearchController` phụ thuộc vào behavior của nó:

```text
SearchController → search endpoint
```

là impacted.

---

### 4.2. Indirect dependency

Trace dependency nhiều tầng.

Ví dụ:

```text
A
↓
B
↓
C
↓
D
```

Nếu code change tại `A` làm thay đổi behavior mà `C` hoặc `D` phụ thuộc vào, phải xem xét `C`, `D` là impacted.

Không giới hạn impact analysis ở caller trực tiếp.

---

### 4.3. Data dependency

Phân tích cả dependency thông qua data.

Ví dụ:

```text
TaxCalculator
    ↓
Order.taxAmount
    ↓
InvoiceService
```

`InvoiceService` không gọi `TaxCalculator` trực tiếp nhưng sử dụng data bị thay đổi.

Nếu có evidence rằng behavior của `InvoiceService` phụ thuộc vào data đó, phải liệt kê:

```text
Invoice Screen > Tax Calculation/Display
```

---

### 4.4. API / contract dependency

Nếu code change làm thay đổi:

* API request
* API response
* HTTP status
* validation
* DTO
* schema
* event
* message
* serialization format

thì tìm tất cả consumer của contract đó.

Ví dụ:

```text
GET /orders/{id}
        ↓
OrderResponse
        ↓
Web UI
Mobile API consumer
External service
```

Các consumer bị ảnh hưởng phải được đưa vào Impact Scope nếu có evidence.

---

### 4.5. Configuration dependency

Phân tích dependency thông qua:

* configuration
* feature flag
* environment variable
* routing
* dependency injection
* build configuration

Nếu code change làm thay đổi behavior của configuration hoặc configuration consumer thì xem xét consumer đó.

---

### 4.6. Shared component dependency

Đặc biệt chú ý:

* shared utility
* common library
* base class
* shared component
* common model
* shared DTO
* shared validation
* shared middleware

Một thay đổi ở shared component có thể ảnh hưởng nhiều chức năng.

Phải trace các consumer thực tế trước khi kết luận.

---

## 5. Evidence rule

Mọi Impact Scope phải có **evidence từ codebase**.

Evidence ưu tiên theo thứ tự:

1. Direct code reference
2. Call/reference relationship
3. Data flow
4. API/contract usage
5. Configuration/dependency relationship
6. Documentation có mapping rõ ràng với code

Không coi những điều sau là evidence đủ mạnh:

* Tên file có vẻ liên quan
* Tên module có vẻ liên quan
* Suy đoán business behavior
* "Có thể" bị ảnh hưởng nhưng không tìm thấy reference
* Kiến thức chung về domain

Nếu không tìm được evidence thì **không đưa vào Impact Scope**.

---

## 6. Xác định "chức năng bị ảnh hưởng"

Output phải biểu diễn dependency dưới dạng:

```text
<Tên màn hình (Url)> hoặc <Tên API (HTTP Method /endpoint)> > <Tên logic bị ảnh hưởng>
```

Ví dụ:

```text
Order Detail (/orders/:id) > Calculate Order Total
GET /orders/{id} > Build Order Response
Checkout (/checkout) > Calculate Shipping Fee
POST /orders > Validate Order Price
```

### Mapping

Nếu dependency thuộc UI:

```text
<Tên màn hình (Url)> > <Tên logic>
```

Ví dụ:

```text
Checkout (/checkout) > Display Shipping Fee
Order Detail (/orders/:id) > Calculate Order Total
```

Nếu dependency thuộc API:

```text
<Tên API (HTTP Method /endpoint)> > <Tên logic>
```

Ví dụ:

```text
GET /orders/{id} > Build Order Detail Response
POST /orders > Validate Order Amount
```

Nếu không xác định được screen hoặc endpoint:

```text
<Module/Component> > <Tên logic>
```

Ví dụ:

```text
InvoiceService > Calculate Tax Amount
```

Không được tự tạo tên màn hình hoặc endpoint nếu repository không cung cấp evidence.

### Nguyên tắc đặt tên chung

Áp dụng cho tên màn hình, tên API và tên logic:

- **Ưu tiên tên đã thống nhất trong dự án**: Nếu đã đọc qua tài liệu dự án (steering, spec, requirements, design, API docs...) và tên màn hình / API / chức năng đã được định nghĩa ở đó, dùng đúng tên đó — không tự đặt lại.
- **Đặt tên dựa trên ý nghĩa, không phải tên kỹ thuật**: Đọc code hoặc tài liệu để hiểu *chức năng đó làm gì*, rồi đặt tên mô tả đúng hành động nghiệp vụ. Tránh dùng tên kỹ thuật chung chung (`handleRequest`, `processData`, `execute`) nếu không mô tả được nghiệp vụ thực tế.
- **Tên phải trả lời được**: *"Màn hình / API / chức năng này đang làm gì cho người dùng hoặc hệ thống?"*

### Cách xác định tên màn hình và URL

Áp dụng nguyên tắc đặt tên chung, sau đó tìm nguồn kỹ thuật theo thứ tự:

1. **Tên file/component**: Suy từ tên file nếu đã đủ rõ. Ví dụ: `CheckoutPage.tsx` → `Checkout (/checkout)`.
2. **Router file**: Nếu chưa có URL, grep tên component trong router file để lấy route path.
3. **Không xác định được**: Bỏ qua phần tên, không điền placeholder.

### Cách xác định tên API và endpoint

Áp dụng nguyên tắc đặt tên chung, sau đó tìm nguồn kỹ thuật theo thứ tự:

1. **Route definition trong diff hoặc controller**: Lấy `HTTP Method + /path` từ decorator hoặc route registration (`@Get`, `router.get`, `app.get`...).
2. **Không xác định được**: Bỏ qua phần tên, không điền placeholder.

### Cách xác định tên logic bị ảnh hưởng

Tên logic mô tả **chức năng cụ thể bị ảnh hưởng** trong màn hình hoặc API đó — không phải tên file hay tên class.

Áp dụng nguyên tắc đặt tên chung, sau đó tìm nguồn kỹ thuật theo thứ tự:

1. **Tên function/method**: Dùng như gợi ý nếu tên hàm đã mô tả đủ rõ nghiệp vụ. Ví dụ: `calculateShippingFee()` → `Calculate Shipping Fee`.
2. **Không xác định được**: Bỏ qua phần tên, không điền placeholder.

---

## 7. Cột Refer

Mỗi impact phải có reference đến code gây ra ảnh hưởng.

Cột `Refer` phải chứa:

```text
<file path>:<line> → <file evidence>:<line>
```

Trong đó:

* **Phần trước `→`**: file/line trong code change gây ra impact
* **Phần sau `→`**: file/line chứng minh dependency (có thể bỏ nếu cùng file với phần trước)

Ví dụ:

```text
src/services/TaxCalculator.ts:42 → src/services/InvoiceService.ts:87
```

Nếu môi trường cung cấp repository URL thì tạo link markdown trực tiếp đến file/line.

### Reference phải chỉ ra:

> File/line nào trong code change gây ra dependency này bị ảnh hưởng.

Không chỉ reference tới file của dependency.

---

## 8. Output format

Chỉ trả về bảng Impact Scope chính.

| # | Chức năng bị ảnh hưởng                              | Refer                                          |
|---|------------------------------------------------------|------------------------------------------------|
| 1 | Checkout (/checkout) > Calculate Order Total         | `TaxCalculator.ts:42` → `OrderService.ts:87`   |
| 2 | Get Order Detail (GET /orders/:id) > Build Response  | `OrderService.ts:87`                           |
| 3 | Invoice Detail (/invoices/:id) > Display Tax Amount  | `TaxCalculator.ts:42` → `InvoiceService.ts:31` |

Nếu không tìm thấy Impact:

```text
Không xác định được dependency nào bị ảnh hưởng từ code change dựa trên evidence hiện có.
```

---

## 9. Quy tắc loại trừ

Không đưa vào bảng:

### 9.1. Chính chức năng được requirement yêu cầu thay đổi

Nếu:

```text
Requirement Scope:
Checkout > Calculate Shipping Fee
```

và code change nằm trong logic này thì không đưa vào Impact Scope.

### 9.2. File/module chỉ bị sửa nhưng không phải dependency

Changed file không đồng nghĩa với impacted functionality.

### 9.3. Caller không thực sự phụ thuộc vào behavior bị thay đổi

Việc một module import hoặc gọi một function không tự động có nghĩa module đó bị ảnh hưởng.

Phải xác định behavior/data/contract mà caller đang sử dụng có bị thay đổi hay không.

### 9.4. Hypothetical impact

Không liệt kê:

```text
Có thể ảnh hưởng Mobile App
Có thể ảnh hưởng External System
Có thể ảnh hưởng Reporting
```

nếu không có evidence trong repository hoặc documentation.

---

## 10. Nguyên tắc phân tích

### Rule 1 — Impact không phải Change Scope

```text
Change Scope:
Những gì code change trực tiếp thay đổi.

Impact Scope:
Những dependency bị ảnh hưởng bởi change đó.
```

### Rule 2 — Requirement chỉ dùng để loại trừ intended scope

Có requirement:

```text
Impact = Dependencies affected by change
          - Functions explicitly/directly targeted by requirement
```

Không có requirement:

```text
Impact = All evidenced affected dependencies
```

### Rule 3 — Không suy đoán

Chỉ kết luận impacted khi có evidence.

### Rule 4 — Trace nhiều tầng

Không dừng ở direct caller.

### Rule 5 — Trace cả code dependency và data dependency

Không chỉ tìm function call.

### Rule 6 — Impact phải giải thích được

Với mỗi row, phải trả lời được:

> "Code change ở đâu khiến chức năng này bị ảnh hưởng?"

Nếu không trả lời được bằng code reference thì không đưa vào kết quả.

### Rule 7 — Ưu tiên precision hơn recall

Khi không chắc chắn giữa "Có evidence" và "Có khả năng", chỉ đưa trường hợp có evidence vào Impact Scope.

Không mở rộng phạm vi chỉ để tránh bỏ sót hypothetical impact.

---

## 11. Quy trình thực hiện

Thực hiện theo thứ tự:

1. Đọc code diff và xác định chính xác behavior/contract/data bị thay đổi.
2. Nếu có requirement:
   * xác định các chức năng requirement trực tiếp yêu cầu thay đổi;
   * đánh dấu chúng là `Change Scope` và loại khỏi Impact Scope.
3. Tìm direct dependencies.
4. Trace indirect dependencies.
5. Trace data dependencies.
6. Trace API/contract/event dependencies nếu có.
7. Map dependency về screen, endpoint hoặc component/logic.
8. Kiểm tra evidence cho từng dependency.
9. Loại bỏ các dependency chỉ dựa trên assumption.
10. Xuất bảng Impact Scope theo format yêu cầu.
11. Mỗi row phải có file và line của code change gây ra impact, kèm evidence nếu cần.
12. Nếu có thể, tạo link markdown trực tiếp đến file/line trong repository.

---

## 12. Output quality criteria

Một kết quả hợp lệ phải đảm bảo:

* Không đưa intended requirement scope vào Impact Scope.
* Không bỏ qua indirect dependency có evidence.
* Không đưa hypothetical dependency vào kết quả.
* Mỗi impact có code evidence.
* `Refer` trỏ được về code change gây ra impact; nếu cần thêm evidence thì dùng format `cause → evidence`.
* Tên chức năng theo format `Screen > Logic` hoặc `HTTP Method Endpoint > Logic`.
* Không tự đặt tên screen/endpoint khi không có evidence.
* Không claim "all impacted areas" nếu repository không đủ thông tin để kiểm chứng.
