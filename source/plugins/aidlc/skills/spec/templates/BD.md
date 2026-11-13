---
name: bd-{tên màn hình / chức năng, kebab-case}
version: 1.0.0
description: "{Tóm tắt 1 câu về phạm vi và mục đích BD này}"
srs-ref: {spec_dir}/SRS.md
author: "{username}"
created-at: "{YYYY-MM-DD}"
updated-at: "{YYYY-MM-DD}"
reviewer: ""
reviewed-at: ""
status: draft
---

# BD: {Tên màn hình / chức năng}

> **Đối tượng đọc:** BrSE, khách hàng, leader.

---

# I. Tổng quan

## 1. Các công việc cần làm

1. {Công việc nghiệp vụ 1}
2. {Công việc nghiệp vụ 2}
3. {Công việc nghiệp vụ 3}

> _Liệt kê theo nghiệp vụ — không phải implementation. Không viết API call, DB insert, service call._

## 2. Các khó khăn / vấn đề

> **[CÓ ĐIỀU KIỆN]** Chỉ tạo section này khi chức năng có technical/business challenge cần giải pháp kỹ thuật.
> Bỏ qua hoàn toàn nếu chức năng chỉ là CRUD đơn giản.
> Chỉ mô tả VẤN ĐỀ — không đưa giải pháp vào đây.

- {Vấn đề 1: điều gì khó hoặc có rủi ro, tại sao cần giải pháp kỹ thuật}
- {Vấn đề 2}

---

# II. Giải pháp

## 1. Giải pháp tổng quan

### 1.1 Solution Overview

```mermaid
flowchart LR
    User[Người dùng]
    App[Web / Mobile]
    API[Application API]
    Service[Service chính]
    DB[(Database)]

    User --> App
    App --> API
    API --> Service
    Service --> DB
```

> _Diagram phải thể hiện: ai khởi tạo xử lý, component chính tham gia, data đi qua đâu, hệ thống bên ngoài nào được gọi. Không đưa class/method/variable vào diagram._

### 1.2 Mô tả giải pháp

{Mô tả ngắn gọn cách hệ thống vận hành. Ưu tiên viết theo thứ tự: người dùng thực hiện → hệ thống kiểm tra → nếu hợp lệ hệ thống xử lý → hệ thống phản hồi. Tập trung vào cách giải quyết, không lặp lại requirement từ SRS.}

### 1.3 Tổng quan các luồng xử lý

| Flow | Nội dung | SRS Ref |
|------|---------|---------|
| {Tên flow 1} | {Mô tả ngắn nghiệp vụ flow} | FR-01 |
| {Tên flow 2} | {Mô tả ngắn nghiệp vụ flow} | FR-02 |

---

## 2. Nền tảng triển khai

### Application

- {Tên service/application chạy ở đây}

### Database

- {DB cần sử dụng, entity cần tạo thêm nếu có}

### External Service

> _Bỏ section này nếu không có external service._

- {External service, giao tiếp qua gì, authentication}

### Environment

| Môi trường | Mô tả |
|-----------|-------|
| Development | {Môi trường dev} |
| Staging | {Staging config} |
| Production | {Production config} |

> _Ghi giá trị thực tế. Nếu giá trị chưa quyết định → đưa vào Open Issues thay vì dùng `${CONFIG}`._

---

## 3. Danh sách đối tượng dữ liệu

| Đối tượng | Vai trò | Quan hệ / biến động | Tham chiếu |
|-----------|---------|---------------------|------------|
| {Entity 1} | {Vai trò trong chức năng} | {Tạo mới / cập nhật / đọc} | DB Design |
| {Entity 2} | {Vai trò trong chức năng} | {Tạo mới / cập nhật / đọc} | DB Design |

---

## 4. Chi tiết các luồng xử lý

### 4.1 Flow: {Tên nghiệp vụ}

#### 4.1.1 Mục đích

{Mô tả ngắn gọn flow này giải quyết nghiệp vụ gì.}

SRS: FR-01

#### 4.1.2 Happy Case

```mermaid
sequenceDiagram
    actor User as Người dùng
    participant App as Application
    participant Service as Service
    participant DB as Database

    User->>App: {Hành động}
    App->>Service: {Gửi request}
    Service->>DB: {Thao tác dữ liệu}
    DB-->>Service: {Kết quả}
    Service-->>App: {Phản hồi}
    App-->>User: {Hiển thị kết quả}
```

{Giải thích ngắn gọn các bước quan trọng. Không mô tả lại từng câu trong diagram.}

#### 4.1.3 Dữ liệu liên quan

| Đối tượng | Trước xử lý | Sau xử lý |
|-----------|------------|-----------|
| {Entity} | {Trạng thái trước} | {Trạng thái sau — dùng giá trị thực tế, VD: `CONFIRMED`} |

> _Chỉ mô tả dữ liệu có biến động trong flow. Dùng giá trị nghiệp vụ thực tế._

#### 4.1.4 API liên quan

> **[CÓ ĐIỀU KIỆN]** Chỉ xuất hiện khi flow này có API call.

| API | Method | Mục đích |
|----|--------|---------|
| `/resource` | POST | {Mục đích} |

#### 4.1.5 Batch / Job liên quan

> **[CÓ ĐIỀU KIỆN]** Chỉ xuất hiện khi flow này có batch/job.

**{Tên Job}**

- Mục đích: {Job làm gì}
- Thời gian chạy: {Schedule}
- Input: {Input}
- Xử lý: {Mô tả xử lý chính và retry nếu có}

#### 4.1.6 Transaction Design

> **[CÓ ĐIỀU KIỆN]** Chỉ viết khi flow có transaction hoặc có khả năng xảy ra partial failure.

##### Transaction Boundary

{Mô tả phạm vi transaction bằng ngôn ngữ dễ hiểu. VD: "Việc tạo Order và Order Item được thực hiện trong cùng một transaction. Nếu một trong hai bước thất bại, toàn bộ dữ liệu tạo mới được rollback."}

##### Exception Flow

{Mô tả: bước nào có thể thất bại, khi thất bại dữ liệu đang ở trạng thái nào, hệ thống xử lý thế nào.}

##### Retry / Fallback

> _Bỏ mục này nếu flow không có retry/fallback._

{Mô tả retry/fallback với giá trị cụ thể. VD: "Retry tối đa 3 lần. Khoảng cách retry tăng dần. Nếu vẫn thất bại, giữ trạng thái PENDING."}

##### Concurrency Strategy

> _Bỏ mục này nếu flow không có nguy cơ xử lý đồng thời._

{Mô tả vấn đề cụ thể trước, sau đó mô tả cách giải quyết. VD: "Hai request có thể cùng cập nhật tồn kho của một sản phẩm. Hệ thống sử dụng optimistic locking để đảm bảo chỉ một request cập nhật thành công. Request còn lại nhận kết quả conflict và thực hiện kiểm tra lại."}

#### 4.1.7 Error Case

| Trường hợp | Nguyên nhân | Xử lý |
|-----------|------------|-------|
| {Lỗi 1} | {Nguyên nhân} | {Cách hệ thống xử lý} |
| {Lỗi 2} | {Nguyên nhân} | {Cách hệ thống xử lý} |

---

### 4.2 Flow: {Tên nghiệp vụ 2}

> _Thêm các flow tương tự. Mỗi flow là một đơn vị độc lập._

---

# III. Design

> Phần này dành cho Dev. Chỉ tạo subsection khi có nội dung. Không tạo heading trống.

## 1. Layer Architecture

> **[CÓ ĐIỀU KIỆN]** Viết khi module có nhiều component nội tại hoặc nhiều layer phức tạp.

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

| Layer / Component | Trách nhiệm chính |
|------------------|------------------|
| Controller | {Trách nhiệm} |
| Application Service | {Trách nhiệm} |
| Domain | {Trách nhiệm} |
| Repository | {Trách nhiệm} |

---

## 2. DB Design

> **[CÓ ĐIỀU KIỆN]** Viết khi chức năng có thay đổi hoặc sử dụng DB đáng kể.
> Chỉ ở mức logical — không cần schema vật lý, index, partition. Đó là Detailed Design.

```mermaid
erDiagram
    ENTITY_A ||--|{ ENTITY_B : contains
    ENTITY_A {
        EntityAId id
        string name
        EntityAStatus status
    }
    ENTITY_B {
        EntityBId id
        EntityAId entityAId
        string data
    }
```

### Migration Strategy

> **[CÓ ĐIỀU KIỆN]** Viết khi có hệ thống cũ cần migrate dữ liệu.

| Hạng mục | Nội dung |
|----------|---------|
| Chiến lược | {Big bang / Phased / Parallel run} |
| Dữ liệu cũ | {Cách xử lý} |
| Cần downtime? | {Có / Không} |
| Điểm validate sau migrate | {Cần kiểm tra gì} |

---

## 3. API Design

> **[CÓ ĐIỀU KIỆN]** Viết khi có API mới hoặc API thay đổi.
> BD level: endpoint list + field chính. Full JSON schema / OpenAPI spec → Detailed Design.

| Method | Endpoint | Mục đích |
|--------|---------|---------|
| POST | `/resource` | {Mục đích} |
| GET | `/resource/{id}` | {Mục đích} |

---

## 4. Batch / Job Design

> **[CÓ ĐIỀU KIỆN]** Viết khi có batch/job cần tổng hợp ở mức design.

| Job | Mục đích | Schedule | Input | Output |
|----|---------|---------|-------|-------|
| {Job Name} | {Mục đích} | {Schedule} | {Input} | {Output} |

---

## 5. Other Services

> **[CÓ ĐIỀU KIỆN]** Viết khi solution phụ thuộc vào service/hệ thống khác đáng kể.
> Nếu service đã được mô tả đầy đủ ở phần II thì chỉ cần reference, không lặp lại.

| Service | Vai trò | Giao tiếp |
|--------|---------|---------|
| {Service Name} | {Vai trò trong solution} | {REST / Message Queue / ...} |

---

# V. Rủi ro

> Chỉ tạo section nếu có nội dung. Không tạo heading trống.

## 1. Technical Risks

| ID | Risk | Impact | Solution / Mitigation |
|----|-----|--------|----------------------|
| BD-RISK-01 | {Rủi ro cụ thể} | {Ảnh hưởng thực tế} | {Giải pháp / Mitigation} |

---

## 2. Security Notes / Solutions

> **[CÓ ĐIỀU KIỆN]** Chỉ ghi khi security có ảnh hưởng đến solution. Tập trung vào giải pháp, không lặp lại requirement từ SRS.

- {Giải pháp security cụ thể}

---

## 3. Performance Notes / Solutions

> **[CÓ ĐIỀU KIỆN]** Chỉ ghi khi performance là vấn đề hoặc SRS có performance requirement. Ghi giá trị thực tế.

- {Giải pháp performance cụ thể với giá trị thực tế}

---

## 4. Scalability & Availability Solutions

> **[CÓ ĐIỀU KIỆN]** Chỉ ghi khi có yêu cầu hoặc rủi ro liên quan.

- {Giải pháp scalability/availability cụ thể}

---

## 5. Open Issues

> Chỉ ghi những vấn đề chưa thể quyết định ở thời điểm tạo BD và có ảnh hưởng đến solution.
> Không dùng `TBD` hoặc `${CONFIG}` để che giấu quyết định chưa có.

| ID | Open Issue | Cần xác nhận từ |
|----|-----------|----------------|
| BD-OI-01 | {Vấn đề cụ thể chưa quyết định} | {Khách hàng / Dev Team / ...} |
