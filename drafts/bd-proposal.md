**định nghĩa lại BD không chỉ là đổi thứ tự section**, mà đổi luôn **cách tư duy khi generate BD**:

> **SRS = Khách hàng muốn gì**
> **BD = Dev hiểu yêu cầu → nhận diện vấn đề → đề xuất cách giải quyết → chứng minh bằng flow/design**
> **Detailed Design = Dev sẽ code cụ thể như thế nào**

Dưới đây là bản mô tả tôi đề xuất có thể dùng làm **spec/contract mới cho output `BD.md` của skill**.

# BD.md — Basic Design Output Specification

## 1. Mục đích

`BD.md` mô tả **giải pháp mà Dev đề xuất để đáp ứng SRS**.

BD không nhằm mô tả lại requirement và cũng không đi sâu vào cách implement từng dòng code.

BD phải giúp 2 nhóm người đọc hiểu được:

* **Khách hàng:** Hệ thống sẽ giải quyết yêu cầu như thế nào.
* **BrSE:** Hệ thống vận hành ra sao, các hệ thống/dữ liệu nào tham gia và các trường hợp lỗi được xử lý thế nào.
* **Dev:** Có đủ định hướng kỹ thuật để tiếp tục Detailed Design mà không còn câu hỏi lớn về kiến trúc hoặc cách xử lý.

### Nguyên tắc

BD phải đi theo hướng:

```text
Yêu cầu
  ↓
Công việc cần thực hiện
  ↓
Khó khăn / vấn đề cần giải quyết
  ↓
Giải pháp tổng quan
  ↓
Các luồng xử lý
  ↓
Chi tiết kỹ thuật của từng luồng
```

Và trong mỗi luồng:

```text
Happy Case
  ↓
Error / Exception Case
  ↓
Transaction / Concurrency / Retry / Fallback
```

Không trình bày technical detail trước khi người đọc hiểu được hệ thống đang giải quyết vấn đề gì.

---

# 2. Cấu trúc BD.md

BD gồm các phần sau:

```text
I. Tổng quan
  1. Các công việc cần làm
  2. Các khó khăn / vấn đề

II. Giải pháp
  1. Giải pháp tổng quan
  2. Nền tảng triển khai
  3. Danh sách đối tượng dữ liệu
  4. Chi tiết các luồng xử lý

III. Design
  1. Layer Architecture
  2. DB Design
  3. API Design
  4. Batch / Job Design
  5. Other Services

V. Rủi ro
  1. Technical Risks
  2. Security Notes / Solutions
  3. Performance Notes / Solutions
  4. Scalability & Availability Solutions
  5. Open Issues
```

> Các section không có nội dung thực tế phải được bỏ qua. Không tạo heading trống.

---

# I. Tổng quan

## 1. Các công việc cần làm

Liệt kê ngắn gọn các công việc mà chức năng cần thực hiện.

Mỗi item phải:

* Mô tả một công việc có ý nghĩa nghiệp vụ hoặc xử lý chính.
* Ngắn gọn, dưới 200 ký tự.
* Dùng thuật ngữ nghiệp vụ thống nhất với SRS.
* Không mô tả implementation detail.

Ví dụ:

```markdown
1. Người dùng đăng ký đơn hàng.
2. Hệ thống kiểm tra tồn kho trước khi xác nhận đơn.
3. Hệ thống tạo đơn hàng và cập nhật tồn kho.
4. Gửi thông báo xác nhận đơn hàng cho người dùng.
```

Không viết:

```markdown
1. Gọi POST /orders.
2. Insert Order vào database.
3. Call InventoryService.
```

Các nội dung trên thuộc phần giải pháp/design.

---

## 2. Các khó khăn / vấn đề

Chỉ tạo section này khi chức năng có vấn đề cần Dev đưa ra giải pháp.

Không tạo section này nếu chức năng chỉ gồm các thao tác CRUD đơn giản và không có technical/business challenge đáng kể.

Mỗi vấn đề phải mô tả:

* Điều gì khó hoặc có rủi ro.
* Tại sao cần giải pháp kỹ thuật.

Ví dụ:

```markdown
- Đơn hàng có thể được tạo đồng thời bởi nhiều request nên có nguy cơ trừ tồn kho nhiều lần.
- Việc tạo đơn hàng và gửi thông báo sử dụng hai hệ thống khác nhau nên có thể xảy ra trạng thái xử lý không đồng bộ.
- Hệ thống cần tiếp tục xử lý khi dịch vụ thanh toán tạm thời không phản hồi.
```

Không đưa giải pháp vào section này.

Ví dụ không nên viết:

```markdown
- Dùng Redis Lock để xử lý concurrency.
```

Giải pháp được trình bày ở phần II.

---

# II. Giải pháp

## 1. Giải pháp tổng quan

Đây là phần quan trọng nhất đối với khách hàng và BrSE.

Phần này phải trả lời:

> **"Với các yêu cầu và vấn đề ở trên, Dev sẽ giải quyết tổng thể như thế nào?"**

### 1.1 Solution Overview

Dùng Mermaid để mô tả kiến trúc và cách các thành phần phối hợp.

Ví dụ:

```mermaid
flowchart LR
    User[Người dùng]
    App[Web / Mobile]
    API[Application API]
    Order[Order Service]
    Inventory[Tồn kho]
    DB[(Order DB)]
    Notify[Notification Service]

    User --> App
    App --> API
    API --> Order
    Order --> Inventory
    Order --> DB
    Order --> Notify
```

Diagram phải thể hiện được:

* Ai / hệ thống nào khởi tạo xử lý.
* Thành phần chính nào tham gia.
* Dữ liệu đi qua đâu.
* Hệ thống bên ngoài nào được gọi.
* Database hoặc message/batch nào tham gia nếu có.

Không đưa class, method, variable hoặc implementation detail vào diagram.

### 1.2 Mô tả giải pháp

Sau diagram, mô tả ngắn gọn cách hệ thống vận hành.

Ưu tiên viết theo:

```text
1. Người dùng thực hiện ...
2. Hệ thống kiểm tra ...
3. Nếu hợp lệ, hệ thống ...
4. Sau khi ..., hệ thống ...
5. Nếu ..., hệ thống ...
```

Không lặp lại toàn bộ requirement từ SRS.

Tập trung vào **cách giải quyết**.

### 1.3 Tổng quan các luồng xử lý

Liệt kê các flow sẽ được mô tả chi tiết ở phần II.4.

Ví dụ:

| Flow               | Nội dung                                    |
| ------------------ | ------------------------------------------- |
| Tạo đơn hàng       | Người dùng tạo đơn và hệ thống xác nhận đơn |
| Hủy đơn hàng       | Người dùng hủy đơn và hoàn lại tồn kho      |
| Đồng bộ thanh toán | Nhận kết quả thanh toán từ hệ thống Payment |

Mỗi flow phải có thể truy ngược về requirement tương ứng trong SRS khi cần.

---

## 2. Nền tảng triển khai

Mô tả những gì cần có để giải pháp có thể chạy được.

Không chỉ liệt kê technology.

Phải trả lời:

> **"Để giải pháp này hoạt động, hệ thống cần chạy ở đâu và cần những thành phần/cấu hình gì?"**

### Nội dung có thể bao gồm

* Application/server cần triển khai.
* Database cần sử dụng.
* Cache/message queue/storage nếu có.
* External service cần kết nối.
* Runtime/platform chính.
* Environment liên quan.
* Cấu hình kỹ thuật quan trọng ảnh hưởng trực tiếp đến solution.

Ví dụ:

```markdown
### Application

- Order Service chạy trên application server hiện tại.
- Notification Service sử dụng service hiện có của hệ thống.

### Database

- Sử dụng Order DB hiện tại.
- Tạo thêm các entity phục vụ quản lý đơn hàng.

### External Service

- Kết nối Payment Service qua REST API.
- Authentication sử dụng OAuth 2.0.

### Environment

- Development: dùng môi trường development hiện tại.
- Staging: kết nối Payment sandbox.
- Production: kết nối Payment production.
```

### Nguyên tắc

**Không biến giá trị thực tế thành placeholder/config chung chung.**

Không viết:

```text
TTL = ${CACHE_TTL}
MAX_RETRY = ${MAX_RETRY}
TIMEOUT = ${TIMEOUT}
```

Nếu solution đã xác định:

```text
Cache kết quả trong 5 phút.
Retry tối đa 3 lần.
Timeout kết nối Payment sau 5 giây.
```

Nếu giá trị chưa quyết định, đưa vào `Open Issues` thay vì tự tạo configuration.

---

## 3. Danh sách đối tượng dữ liệu

Liệt kê các đối tượng dữ liệu tham gia vào chức năng.

Mục đích của section này là giúp người đọc hiểu:

> **"Chức năng này làm việc với những dữ liệu nào?"**

Ví dụ:

| Đối tượng  | Vai trò                     | Quan hệ / biến động          | Tham chiếu          |
| ---------- | --------------------------- | ---------------------------- | ------------------- |
| Order      | Thông tin đơn hàng          | Tạo mới, cập nhật trạng thái | DB Design           |
| Order Item | Chi tiết sản phẩm trong đơn | Tạo cùng Order               | DB Design           |
| Payment    | Thông tin thanh toán        | Cập nhật kết quả thanh toán  | API Design          |
| Inventory  | Tồn kho sản phẩm            | Giảm khi đơn được xác nhận   | DB Design / Service |

Nếu đã có DB Design hoặc API Design thì phải liên kết tới phần tương ứng.

Không cần lặp lại toàn bộ cấu trúc table hoặc API ở đây.

---

# 4. Chi tiết các luồng xử lý

Mỗi luồng xử lý là một đơn vị độc lập.

Ưu tiên trình bày:

```text
Happy Case
    ↓
Data
    ↓
API / Batch / Service
    ↓
Transaction / Exception / Concurrency
```

---

## 4.x Flow: {Tên nghiệp vụ}

### 4.x.1 Mục đích

Mô tả ngắn gọn flow này giải quyết nghiệp vụ gì.

Nếu cần, tham chiếu SRS:

```markdown
SRS: FR-01, BR-02
```

---

### 4.x.2 Happy Case

Dùng Mermaid.

Có thể sử dụng:

* `flowchart` cho flow nghiệp vụ.
* `sequenceDiagram` khi cần thể hiện interaction giữa các system/component.

Ví dụ:

```mermaid
sequenceDiagram
    actor User as Người dùng
    participant App as Application
    participant Order as Order Service
    participant Inventory as Inventory Service
    participant DB as Order DB

    User->>App: Tạo đơn hàng
    App->>Order: Gửi thông tin đơn hàng
    Order->>Inventory: Kiểm tra tồn kho
    Inventory-->>Order: Đủ hàng
    Order->>DB: Tạo đơn hàng
    DB-->>Order: Tạo thành công
    Order-->>App: Đơn hàng đã được tạo
    App-->>User: Hiển thị kết quả
```

Sau diagram, giải thích ngắn gọn các bước quan trọng.

Không mô tả lại từng câu trong diagram.

---

### 4.x.3 Dữ liệu liên quan

Chỉ mô tả dữ liệu có biến động trong flow.

Ví dụ:

| Đối tượng | Trước xử lý  | Sau xử lý                          |
| --------- | ------------ | ---------------------------------- |
| Order     | Chưa tồn tại | Tạo mới với trạng thái `CONFIRMED` |
| Inventory | Tồn kho = 10 | Tồn kho = 8                        |
| Payment   | Chưa có      | Tạo payment pending                |

Ưu tiên mô tả bằng **giá trị nghiệp vụ thực tế**.

Không viết:

```text
status = ${ORDER_STATUS_AFTER_CREATE}
```

Mà viết:

```text
status = CONFIRMED
```

Nếu entity có trạng thái phức tạp, thêm State Machine:

```mermaid
stateDiagram-v2
    [*] --> DRAFT
    DRAFT --> CONFIRMED: Xác nhận đơn
    CONFIRMED --> CANCELLED: Hủy đơn
    CONFIRMED --> COMPLETED: Hoàn tất
    CANCELLED --> [*]
    COMPLETED --> [*]
```

Chỉ tạo State Machine khi entity thực sự có nhiều trạng thái hoặc logic chuyển trạng thái đáng chú ý.

---

### 4.x.4 API liên quan

Chỉ mô tả API thực sự được sử dụng trong flow.

| API                | Method | Mục đích         |
| ------------------ | ------ | ---------------- |
| `/orders`          | POST   | Tạo đơn hàng     |
| `/inventory/check` | POST   | Kiểm tra tồn kho |

Nếu cần field quan trọng:

| Field     | Required | Ý nghĩa          |
| --------- | -------- | ---------------- |
| productId | Yes      | Sản phẩm cần mua |
| quantity  | Yes      | Số lượng         |

Không đưa full JSON schema hoặc OpenAPI vào BD.

---

### 4.x.5 Batch / Job liên quan

Chỉ xuất hiện khi flow có batch/job.

Mô tả:

* Job làm gì.
* Khi nào chạy.
* Input.
* Output.
* Retry hoặc xử lý lỗi chính.

Ví dụ:

```markdown
**Order Notification Retry Job**

- Mục đích: gửi lại notification chưa gửi thành công.
- Thời gian chạy: mỗi 5 phút.
- Input: notification có trạng thái `FAILED`.
- Xử lý: retry tối đa 3 lần.
- Sau 3 lần thất bại: chuyển sang `FAILED_PERMANENT` và ghi log.
```

---

### 4.x.6 Transaction Design

Chỉ viết khi flow có transaction hoặc có khả năng xảy ra partial failure.

#### Transaction Boundary

Nêu rõ phạm vi transaction bằng ngôn ngữ dễ hiểu.

Ví dụ:

```markdown
Việc tạo Order và Order Item được thực hiện trong cùng một transaction.

Nếu một trong hai bước thất bại, toàn bộ dữ liệu tạo mới được rollback.
```

Không chỉ viết:

```text
Transaction Scope: Single DB
```

#### Exception Flow

Mô tả:

* Bước nào có thể thất bại.
* Khi thất bại dữ liệu đang ở trạng thái nào.
* Hệ thống xử lý thế nào.

Ví dụ:

```markdown
Nếu tạo Order thành công nhưng cập nhật Inventory thất bại:
- Không xác nhận Order.
- Rollback dữ liệu Order nếu cùng transaction.
- Trường hợp Inventory thuộc hệ thống khác, đưa yêu cầu cập nhật vào retry queue.
```

#### Retry / Fallback

Chỉ ghi khi có.

Ví dụ:

```markdown
Payment Service timeout:
- Retry tối đa 3 lần.
- Khoảng cách retry tăng dần.
- Nếu vẫn thất bại, giữ Payment ở trạng thái `PENDING`.
- Không tạo thêm Payment mới.
```

#### Concurrency Strategy

Chỉ ghi khi có nguy cơ xử lý đồng thời.

Phải mô tả **vấn đề và cách đảm bảo nghiệp vụ**, không chỉ nêu tên kỹ thuật.

Ví dụ:

```markdown
Hai request có thể cùng cập nhật tồn kho của một sản phẩm.

Hệ thống sử dụng optimistic locking để đảm bảo chỉ một request cập nhật thành công.
Request còn lại nhận kết quả conflict và thực hiện kiểm tra tồn kho lại.
```

---

### 4.x.7 Error Case

Sau Happy Case mới mô tả Error Case.

Chỉ liệt kê các lỗi quan trọng có ảnh hưởng đến flow.

| Trường hợp             | Nguyên nhân                    | Xử lý                                    |
| ---------------------- | ------------------------------ | ---------------------------------------- |
| Sản phẩm không tồn tại | Product ID không hợp lệ        | Trả lỗi cho người dùng                   |
| Không đủ tồn kho       | Inventory không đủ             | Không tạo Order                          |
| Payment timeout        | Payment Service không phản hồi | Retry → Pending nếu vẫn thất bại         |
| DB unavailable         | Database không thể truy cập    | Retry theo chính sách hệ thống → trả lỗi |

Error Case phải được liên kết với flow nếu việc xử lý phức tạp.

---

# III. Design

Phần này dành cho Dev nhiều hơn. Có thể sử dụng thuật ngữ kỹ thuật nhưng vẫn phải giữ ở mức Basic Design.

Chỉ tạo subsection khi có nội dung.

---

## 1. Layer Architecture

Dùng Mermaid.

Ví dụ:

```mermaid
flowchart TD
    Controller[Controller]
    Application[Application Service]
    Domain[Domain Logic]
    Repository[Repository]
    External[External Service]

    Controller --> Application
    Application --> Domain
    Application --> Repository
    Application --> External
```

Giải thích trách nhiệm của từng layer/component.

Ví dụ:

```markdown
- Controller: nhận request và trả response.
- Application Service: điều phối use case.
- Domain: xử lý business rule của Order.
- Repository: đọc/ghi Order.
- External Service: giao tiếp với Payment.
```

Không đi xuống class, method hoặc implementation detail.

---

## 2. DB Design

Chỉ xuất hiện nếu chức năng có thay đổi hoặc sử dụng DB đáng kể.

Có thể bao gồm:

* Logical ER Diagram.
* Entity/table chính.
* Relationship.
* Dữ liệu chính.
* State nếu có.
* Migration Strategy nếu có DB hiện tại cần thay đổi.

Ví dụ:

```mermaid
erDiagram
    ORDER ||--|{ ORDER_ITEM : contains
    ORDER {
        OrderId id
        CustomerId customerId
        OrderStatus status
    }

    ORDER_ITEM {
        OrderItemId id
        OrderId orderId
        ProductId productId
        Quantity quantity
    }
```

Không đưa:

* Physical column definition.
* Index definition.
* Partition.
* SQL migration script.

Các nội dung này thuộc Detailed Design.

### Migration Strategy

Nếu có thay đổi DB hiện tại, mô tả:

* Cách migrate.
* Dữ liệu cũ được xử lý thế nào.
* Có cần downtime hay không.
* Điểm cần kiểm tra sau migration.

---

## 3. API Design

Nếu có API mới hoặc API thay đổi.

Mô tả:

* Endpoint.
* Method.
* Mục đích.
* Request/response field chính.
* Authentication/authorization nếu liên quan.
* Error code chính.

Ví dụ:

| Method | Endpoint       | Mục đích               |
| ------ | -------------- | ---------------------- |
| POST   | `/orders`      | Tạo đơn hàng           |
| GET    | `/orders/{id}` | Lấy thông tin đơn hàng |

Không đưa full OpenAPI hoặc JSON schema.

---

## 4. Batch / Job Design

Nếu có batch/job:

| Job                | Mục đích                 | Schedule   | Input               | Output            |
| ------------------ | ------------------------ | ---------- | ------------------- | ----------------- |
| Notification Retry | Gửi lại notification lỗi | Mỗi 5 phút | Failed notification | Notification sent |

Mô tả thêm retry/error handling nếu cần.

---

## 5. Other Services

Mô tả các service/hệ thống khác mà solution phụ thuộc vào.

Ví dụ:

| Service              | Vai trò                   | Giao tiếp     |
| -------------------- | ------------------------- | ------------- |
| Payment Service      | Xử lý thanh toán          | REST          |
| Notification Service | Gửi thông báo             | Message Queue |
| Inventory Service    | Kiểm tra/cập nhật tồn kho | REST          |

Nếu service đã được mô tả đầy đủ ở phần II thì tại đây chỉ cần reference, không lặp lại.

---

# V. Rủi ro

Chỉ tạo section nếu có nội dung.

## 1. Technical Risks

Liệt kê các rủi ro có khả năng ảnh hưởng đến implementation hoặc vận hành.

| ID         | Risk                          | Impact                     | Solution / Mitigation                    |
| ---------- | ----------------------------- | -------------------------- | ---------------------------------------- |
| BD-RISK-01 | Payment Service không ổn định | Đơn hàng có thể bị pending | Retry + giữ trạng thái Payment `PENDING` |

Không liệt kê các rủi ro quá chung chung.

---

## 2. Security Notes / Solutions

Chỉ ghi khi security có ảnh hưởng đến solution.

Tập trung vào **giải pháp**, không lặp lại security requirement từ SRS.

Ví dụ:

```markdown
- API yêu cầu access token hợp lệ.
- User chỉ được xem Order thuộc quyền của mình.
- Thông tin thanh toán nhạy cảm không được lưu trực tiếp trong Order DB.
```

Nếu cần diagram:

```mermaid
sequenceDiagram
    actor User
    participant Client
    participant Auth
    participant API

    User->>Client: Login
    Client->>Auth: Authenticate
    Auth-->>Client: Access Token
    Client->>API: Request + Access Token
    API->>Auth: Validate Token
    Auth-->>API: Valid
    API-->>Client: Response
```

---

## 3. Performance Notes / Solutions

Chỉ ghi khi performance là vấn đề hoặc SRS có performance requirement.

Ưu tiên giá trị thực tế.

Ví dụ:

```markdown
- Danh sách Order được phân trang, mỗi request tối đa 50 records.
- Kết quả Product được cache trong 5 phút.
- Không thực hiện query toàn bộ Order khi mở màn hình.
```

Không viết:

```text
Use cache with configurable TTL.
```

nếu đã biết giá trị thực tế là 5 phút.

---

## 4. Scalability & Availability Solutions

Chỉ ghi khi có yêu cầu hoặc rủi ro liên quan.

Ví dụ:

```markdown
- Application Service chạy tối thiểu 2 instance để tránh single point of failure.
- Request có thể được xử lý bởi bất kỳ instance nào.
- Job retry được lưu để không mất request khi service tạm thời unavailable.
```

---

## 5. Open Issues

Chỉ ghi những vấn đề **chưa thể quyết định ở thời điểm tạo BD** và có ảnh hưởng đến solution.

| ID       | Open Issue                                                          | Cần xác nhận từ |
| -------- | ------------------------------------------------------------------- | --------------- |
| BD-OI-01 | Khi Payment timeout, có cho phép Order chuyển sang `PENDING` không? | Khách hàng      |
| BD-OI-02 | Payment Service có hỗ trợ idempotency không?                        | Payment Team    |

Không dùng `TBD` hoặc `${CONFIG}` để che giấu quyết định chưa có.

---

# 3. Quy tắc trình bày

## 3.1 Tổng quát → chi tiết

Thứ tự đọc phải tự nhiên:

```text
Tổng quan
  ↓
Vấn đề
  ↓
Solution Overview
  ↓
Các Flow
  ↓
Data / API / Transaction
  ↓
Technical Design
  ↓
Risk
```

Người đọc không cần đọc phần Design mới hiểu được chức năng.

---

## 3.2 Yêu cầu → vấn đề → giải pháp

Không nhảy thẳng từ requirement sang technology.

Ví dụ không nên:

```markdown
Use Redis Distributed Lock.
```

Nên viết:

```markdown
Vấn đề:
Có thể có nhiều request cùng cập nhật tồn kho của một sản phẩm.

Giải pháp:
Hệ thống sử dụng cơ chế lock để đảm bảo chỉ một request cập nhật tồn kho tại một thời điểm.
```

Sau đó phần Design mới có thể chỉ rõ:

```markdown
Concurrency Strategy: Redis Distributed Lock
```

---

## 3.3 Happy Case → Error Case

Mỗi flow phải ưu tiên:

```text
Happy Case
    ↓
Dữ liệu sau xử lý
    ↓
API / Service liên quan
    ↓
Exception
    ↓
Retry / Fallback
```

Không trộn tất cả exception vào happy-case diagram nếu diagram trở nên khó đọc.

---

## 3.4 Nói giá trị thực tế

Nếu giá trị đã được quyết định, ghi trực tiếp.

Không:

```markdown
Retry tối đa ${MAX_RETRY} lần.
```

Mà:

```markdown
Retry tối đa 3 lần.
```

Không:

```markdown
Order chuyển sang ${NEXT_STATUS}.
```

Mà:

```markdown
Order chuyển sang `PENDING`.
```

Không:

```markdown
Cache trong thời gian phù hợp.
```

Mà:

```markdown
Cache trong 5 phút.
```

Nếu chưa quyết định được giá trị:

```markdown
→ Đưa vào Open Issues.
```

---

## 3.5 Thuật ngữ nghiệp vụ nhất quán

Sử dụng cùng một thuật ngữ xuyên suốt BD và SRS.

Ví dụ nếu SRS gọi là:

```text
Đơn hàng
```

không đổi sang:

```text
Order
Purchase
Transaction
```

một cách tùy tiện.

Có thể dùng technical term trong phần Design:

```text
Đơn hàng (Order)
```

sau khi đã xác định mapping.

---

## 3.6 Không lặp thông tin

Một thông tin nên có **một nơi là source of truth**.

Ví dụ:

* Tổng quan architecture → II.1.
* Flow → II.4.
* Entity → II.3 / III.2.
* API → III.3.
* Batch → III.4.
* Transaction của một flow → II.4.x.

Các section khác chỉ reference khi cần.

---

## 3.7 Không tạo section trống

Nếu chức năng không có:

* API → bỏ API Design.
* Batch → bỏ Batch / Job Design.
* State Machine → bỏ State Machine.
* Migration → bỏ Migration Strategy.
* Concurrency → bỏ Concurrency Strategy.
* Security concern → bỏ Security Notes.
* Performance concern → bỏ Performance Notes.
* Risk → bỏ Risk.

Không để:

```markdown
## API Design

N/A
```

trừ khi có yêu cầu đặc biệt về traceability.

---

# 4. Boundary giữa BD và Detailed Design

BD được phép mô tả:

| Nội dung                  | BD |
| ------------------------- | -- |
| System architecture       | ✓  |
| Component responsibility  | ✓  |
| Business flow             | ✓  |
| Sequence / flow diagram   | ✓  |
| Logical entity            | ✓  |
| Entity relationship       | ✓  |
| API endpoint              | ✓  |
| API field chính           | ✓  |
| Transaction boundary      | ✓  |
| Retry / fallback strategy | ✓  |
| Concurrency strategy      | ✓  |
| Security solution         | ✓  |
| Performance solution      | ✓  |
| Exact class               | ✗  |
| Exact method              | ✗  |
| Variable name             | ✗  |
| SQL                       | ✗  |
| Physical DB index         | ✗  |
| Partition detail          | ✗  |
| Full OpenAPI schema       | ✗  |
| Full JSON schema          | ✗  |
| Lock implementation code  | ✗  |
| Detailed algorithm        | ✗  |

---

# 5. Tiêu chuẩn chất lượng output

Trước khi hoàn thành `BD.md`, phải kiểm tra:

### Structure

* [ ] Có đủ các section cần thiết.
* [ ] Section không có nội dung đã được loại bỏ.
* [ ] Thứ tự từ tổng quát → chi tiết.
* [ ] Happy Case xuất hiện trước Error Case.

### Understandability

* [ ] Khách hàng có thể hiểu solution mà không cần đọc code.
* [ ] BrSE có thể hiểu system flow mà không cần biết implementation.
* [ ] Technical term chỉ tập trung nhiều ở phần III.
* [ ] Không lạm dụng technical term ở phần tổng quan.

### Solution

* [ ] BD mô tả solution, không copy requirement từ SRS.
* [ ] Mỗi vấn đề quan trọng có solution tương ứng.
* [ ] Solution tổng quan giải thích được system vận hành.
* [ ] Mỗi flow quan trọng có diagram.
* [ ] Flow thể hiện được các system/component chính.

### Data

* [ ] Các entity tham gia được liệt kê.
* [ ] Dữ liệu thay đổi trong flow được mô tả.
* [ ] State Machine chỉ dùng khi thực sự cần.
* [ ] Không đi xuống physical DB design.

### Error / Transaction

* [ ] Happy Case và Error Case được phân biệt rõ.
* [ ] Transaction boundary được xác định khi cần.
* [ ] Partial failure được xử lý khi có khả năng xảy ra.
* [ ] Retry / fallback có giá trị cụ thể nếu đã quyết định.
* [ ] Concurrency được mô tả khi có race condition.

### Clarity

* [ ] Không dùng `${CONFIG}` cho giá trị đã biết.
* [ ] Không dùng `[TODO]`, `[TBD]` trong output cuối.
* [ ] Vấn đề chưa quyết định được đưa vào Open Issues.
* [ ] Thuật ngữ nghiệp vụ nhất quán.
* [ ] Không lặp cùng một thông tin ở nhiều section.

### Diagram

* [ ] Tất cả diagram sử dụng Mermaid.
* [ ] Mermaid syntax hợp lệ.
* [ ] Diagram chỉ thể hiện thông tin cần thiết.
* [ ] Không đưa class/method/variable vào diagram Basic Design.

**Điểm tôi khuyến nghị thay đổi quan trọng nhất so với skill hiện tại** là: đừng coi `BD.md` là một **template gồm 10 technical sections bắt buộc**. File hiện tại đang enforce Architecture, Process Flow, Data Design, Transaction, Error Handling... như các khối độc lập; quality gate cũng kiểm tra theo cách đó.

Thay vào đó, nên coi BD là một **câu chuyện giải pháp**:

> **“Chức năng này cần làm gì → có gì khó → chúng ta giải quyết tổng thể ra sao → từng flow chạy thế nào → dữ liệu/API/transaction hỗ trợ flow đó ra sao → còn rủi ro gì.”**

Như vậy sẽ giải quyết đúng vấn đề “rời rạc, khó đọc” mà bạn đang gặp, trong khi **không làm mất các technical information cần thiết cho Dev**. Đặc biệt, `Transaction`, `Error Handling`, `Concurrency`, `Retry`, `Fallback` nên được đặt **gần flow mà nó phục vụ**, thay vì tách thành các chương độc lập như BD hiện tại. Template hiện tại đang tách chúng thành Section 6 và 7 riêng biệt.

