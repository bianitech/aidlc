# Hướng dẫn viết Business Rule (BR) và Functional Requirement (FR)

> Nguồn duy nhất trong skill cho định nghĩa, quy tắc viết và checklist BR/FR. `srs-flow.md` chỉ tham chiếu file này, không lặp lại nội dung.
> Đọc trước STEP 1B (Requirement Consolidation) và trước khi viết mục 2, mục 4 ở STEP 3.

**Mục tiêu:** SRS ngắn gọn, dễ đọc với con người. Mỗi logic nghiệp vụ chỉ được định nghĩa ở một nơi. Khi rule thay đổi, người sửa chỉ cần tìm BR-ID là thấy toàn bộ chỗ bị ảnh hưởng, không phải đọc lại cả SRS.

---

## 1. Nguyên tắc cốt lõi

| | BR — Business Rule | FR — Functional Requirement |
|---|---|---|
| Trả lời | Nghiệp vụ yêu cầu điều gì phải đúng? | Hệ thống phải làm gì? |
| Nội dung | Chính sách, ràng buộc, điều kiện, ngưỡng, công thức nghiệp vụ | Hành vi quan sát được: trigger → các bước xử lý → kết quả |
| Phụ thuộc hệ thống | Không. Rule vẫn đúng nếu làm thủ công, không có phần mềm | Có. Mô tả hệ thống thực thi hoặc hỗ trợ rule thế nào |
| Người review | Business stakeholder đọc hiểu được mà không cần biết UI | QA viết được test case pass/fail |

**Quan hệ:** BR định nghĩa ràng buộc → FR mô tả cách hệ thống thực thi ràng buộc đó → Test kiểm chứng hành vi.

**Overlap hợp lệ ≠ duplication.** BR và FR được phép nói về cùng một khái niệm nghiệp vụ. Điều cần tránh là **hai nơi cùng định nghĩa một giá trị, điều kiện hoặc công thức**: khi rule đổi, một nơi được sửa còn nơi kia bị bỏ sót.

**Pattern chuẩn:**

| ID | Nội dung |
|----|----------|
| BR-001 | Đơn hàng có tổng giá trị **≥ 10.000.000 VND** phải được quản lý phê duyệt trước khi giao hàng. |
| FR-01 | Khi khách hàng đặt đơn, hệ thống xác định đơn có cần phê duyệt hay không (theo BR-001). |
| FR-02 | Khi đơn cần phê duyệt, hệ thống tạo yêu cầu phê duyệt và thông báo cho quản lý. |
| FR-03 | Khi nhân viên kho xác nhận giao một đơn chưa được phê duyệt, hệ thống từ chối và hiển thị ERR-005. |

Ngưỡng 10.000.000 VND chỉ nằm ở BR-001. Khi ngưỡng đổi thành 20.000.000 VND → sửa BR-001, tìm "BR-001" để rà FR-01 và các FR liên quan; không FR nào phải sửa con số.

---

## 2. Business Rule

### 2.1 Cái gì là BR, cái gì không

| Là BR | Không phải BR → đặt ở đâu |
|-------|---------------------------|
| Chính sách: "Chỉ khách hàng đang hoạt động được đặt hàng." | Chức năng / capability: "Người dùng có thể xuất báo cáo" → 1.2 Scope / Impact + FR |
| Ngưỡng, giới hạn nghiệp vụ: "Mỗi tài khoản tối đa 3 thiết bị." | Hành vi hệ thống: "Hệ thống hiển thị popup khi…" → FR |
| Công thức: "Phí = 1% giá trị, tối thiểu 10.000 VND." | Hiển thị UI: label, badge, màu, vị trí → Screen Specification > UI Components |
| Điều kiện quyền / trạng thái nghiệp vụ: "Đơn đã giao không được hủy." | Ràng buộc nhập liệu thuần túy (độ dài, format, bắt buộc nhập) → cột Validation của UI Components |
| Ngoại lệ của chính sách: "…trừ khách hàng VIP." | Điều kiện đăng nhập, phân quyền màn hình → 1.5 Access Control |

Một tính năng **không có ràng buộc nghiệp vụ** thì không cần BR. Không tạo BR chỉ để FR có mã tham chiếu. Nếu cả SRS không có BR nào → mục 2 ghi "Không có".

### 2.2 Đơn vị của một BR

Một BR = **một chính sách hoặc ràng buộc nghiệp vụ có thể thay đổi hoặc phê duyệt độc lập**.

Không tạo BR mới chỉ vì:
- Có nhiều option, giá trị ON/OFF, Yes/No của cùng một thuộc tính.
- Có nhiều trạng thái, case, nhánh xử lý của cùng một rule.
- Có nhiều bước UI hoặc nhiều FR thực thi cùng một rule.

Tách BR riêng khi đáp ứng ít nhất một điều kiện:
- Mục tiêu hoặc chính sách nghiệp vụ khác biệt.
- Phạm vi áp dụng độc lập.
- Có thể thay đổi hoặc phê duyệt độc lập (kể cả ngoại lệ của rule khác).
- Gộp vào BR khác làm mất ý nghĩa hoặc khó trace.

**Rule chỉ có 1 FR dùng:**
- Là hành vi xử lý → viết trong FR, không tạo BR.
- Là ràng buộc nghiệp vụ có thể thay đổi (ngưỡng, giới hạn, công thức, policy) → vẫn đặt ở BR, để giá trị có một nơi định nghĩa rõ ràng.

### 2.3 Câu Rule phải đủ rõ

Không thêm cột vào bảng BR. Câu Rule (1–2 câu) phải tự trả lời được:

| Yếu tố | Yêu cầu | Ví dụ |
|--------|---------|-------|
| Scope | Áp dụng cho đối tượng / phạm vi nào | "Đơn hàng bán lẻ…" |
| Condition | Điều kiện áp dụng; nhiều điều kiện thì ghi rõ "và" / "hoặc" | "…có giá trị ≥ 10 triệu **và** thanh toán trả sau…" |
| Boundary | Dùng ký hiệu hoặc từ xác định: `>`, `≥`, `<`, `≤`, "từ … đến …" (ghi rõ có bao gồm hay không) | "≥ 10.000.000 VND", không viết "đơn hàng lớn" |
| Constraint / công thức | Phát biểu rõ điều phải đúng; công thức viết tường minh | "Phí = 1% giá trị, tối thiểu 10.000 VND" |
| Exception | Ngoại lệ chính, nếu có | "…trừ khách hàng VIP." |

Không dùng từ mơ hồ ("lớn", "nhỏ", "thường", "hợp lệ", "gần đây") nếu chưa được định nghĩa ở 1.3 Definitions hoặc trong chính BR.

### 2.4 BR không chứa hành vi hệ thống

Trong cột Rule, flag ngay các pattern sau và chuyển sang FR / UI:
- "Hệ thống / ứng dụng / API … phải …"
- "Hiển thị / màn hình / popup / nút / click / nhấn …"
- "Lưu vào / database / gửi request …"
- Trigger hoặc UI event cụ thể ("Khi người dùng nhấn Lưu…")
- Danh sách toàn bộ case xử lý

Người dùng là chủ ngữ được phép khi mô tả quyền hoặc nghĩa vụ nghiệp vụ: "Chỉ chủ sở hữu được thay đổi chế độ hiển thị của bài viết."

### 2.5 Ví dụ

**Input:** "Thêm setting Public với 2 option On và Off."

❌ Tách theo option:

| ID | Rule |
|----|------|
| BR-001 | Thêm setting Public |
| BR-002 | Public On cho phép… |
| BR-003 | Public Off không cho phép… |

❌ Viết capability / hành vi hệ thống thay cho rule:

| ID | Rule |
|----|------|
| BR-001 | Người dùng có thể cấu hình Public On/Off. Hệ thống áp dụng hành vi tương ứng. |

✅ Một rule nghiệp vụ, case chi tiết xuống FR:

| ID | Rule | Source | Note |
|----|------|--------|------|
| BR-001 | Bài viết ở chế độ Public được mọi người xem; ở chế độ Private chỉ chủ sở hữu xem được. Chỉ chủ sở hữu được đổi chế độ. Bài viết mới mặc định là Private. | User request | |

FR thực thi BR-001:
- FR-01: Chủ sở hữu đổi chế độ Public / Private.
- FR-02: Người xem mở bài viết → hệ thống hiển thị hoặc chặn theo chế độ (theo BR-001).

---

## 3. Functional Requirement

### 3.1 Đơn vị của một FR

**1 FR = 1 trigger hoặc 1 mục tiêu của người dùng.** Các bước để đạt mục tiêu đó nằm trong Main Flow của cùng FR.

- Tách FR khi: khác trigger, hoặc phần hành vi đó có thể thay đổi / kiểm thử độc lập.
- Không tách mỗi bước thành một FR — mất ngữ cảnh nghiệp vụ và làm SRS dài.
- Không nhồi các hành vi khác trigger vào một FR (VD: đặt hàng + báo cáo cuối ngày).

### 3.2 Cấu trúc FR (theo bảng template, không thêm cột)

| Cột | Yêu cầu |
|-----|---------|
| Trigger | Sự kiện hoặc điều kiện kích hoạt: thao tác người dùng, sự kiện hệ thống, thay đổi trạng thái, mốc thời gian. Điều kiện tiên quyết (nếu có) ghi chung ở đây. |
| Main Flow | Các bước đánh số. **Bước cuối là kết quả người dùng / hệ thống ngoài quan sát được** (hiển thị gì, trạng thái gì thay đổi, ai nhận thông báo gì). |
| Alternative / Error | Hệ thống làm gì khi điều kiện không thỏa hoặc BR bị vi phạm (từ chối, hiển thị ERR-xxx, cho phép thử lại…). Không có → ghi "Không có ngoại lệ". |
| Source | Nguồn gốc requirement (URD, ticket, user request, `[ASSUMPTION]`, code reference). |

### 3.3 Tham chiếu BR thay vì chép lại

- Tại bước áp dụng rule, ghi "(theo BR-xxx)". **Không chép lại ngưỡng, điều kiện, công thức** của BR vào FR.
- FR vẫn phải đọc được độc lập về **hành vi**: người đọc biết hệ thống làm gì trong từng case. Giá trị cụ thể của rule thì tra BR.
- ❌ "Nếu đơn ≥ 10.000.000 VND thì tạo yêu cầu phê duyệt." — chép ngưỡng.
- ❌ "Xử lý theo BR-001." — không mô tả hành vi.
- ✅ "Nếu đơn cần phê duyệt (theo BR-001), hệ thống tạo yêu cầu phê duyệt và gửi thông báo cho quản lý."

### 3.4 Kiểm thử được, không implementation detail

- QA phải trả lời được: "Tôi làm gì và quan sát gì để biết FR này đúng hay sai?"
- FR mô tả WHAT, không HOW: không tên bảng, framework, API, class, cơ chế kỹ thuật (chi tiết tại `srs-flow.md` § Quy tắc chuyển đổi khi reverse-engineering). Code reference chỉ nằm ở Source.

---

## 4. Một nơi định nghĩa cho mỗi giá trị nghiệp vụ

| Loại giá trị | Nơi định nghĩa | Nơi khác ghi |
|--------------|----------------|--------------|
| Ngưỡng, giới hạn, công thức, chính sách nghiệp vụ | BR | FR, Validation: "theo BR-xxx" |
| Ràng buộc nhập liệu (độ dài, format, bắt buộc nhập) | Cột Validation của UI Components | FR: "theo validation của UI-xx" |
| Nội dung thông báo | Error Messages (ERR) | FR, Validation: chỉ ghi ERR-ID |
| Thuật ngữ | 1.3 Definitions | Dùng đúng thuật ngữ, không định nghĩa lại |

- **Ngoại lệ:** Text của ERR là câu hiển thị thật, có thể chứa giá trị (VD: "Tối đa 100 ký tự"). Được phép, nhưng khi đổi giá trị phải cập nhật cả ERR (xem Mode Edit trong `srs-flow.md`).
- **Tham chiếu một chiều:** FR / Validation trỏ tới BR. Không ghi danh sách FR trong BR, không sinh traceability matrix BR → FR — đó là bản sao thứ hai, sẽ lệch khi một bên được sửa. Cần biết BR ảnh hưởng đến đâu → tìm BR-ID trong file.

---

## 5. Ngôn ngữ requirement

- Câu trong BR / FR / NFR mặc định là **bắt buộc**. Viết khẳng định ngắn gọn ("Hệ thống hiển thị ERR-001"); không cần lặp "phải" ở mỗi bước Main Flow.
- Không dùng "nên", "có thể", "dự kiến", "thường" với chủ ngữ là hệ thống. Chưa chắc chắn → `[ASSUMPTION]` + Open Question.
- "Người dùng có thể / được …" hợp lệ khi mô tả quyền của người dùng.

---

## 6. Checklist BR / FR

Dùng trong STEP 4 và Mode Edit của `srs-flow.md`. Thực hiện nội bộ — không đưa checklist vào SRS.

**BR**

| # | Tiêu chí |
|---|----------|
| BR-C1 | Mỗi BR là chính sách / ràng buộc nghiệp vụ; không mô tả hệ thống, UI, API làm gì (§2.1, §2.4). |
| BR-C2 | Không tách BR theo option / case / trạng thái; không có BR trùng ý nghĩa; không có BR tạo ra chỉ để có mã tham chiếu (§2.2). |
| BR-C3 | Scope, condition, boundary, AND/OR, công thức, exception rõ ràng; không có từ mơ hồ chưa định nghĩa (§2.3). |
| BR-C4 | Mỗi BR được ít nhất một FR hoặc VAL tham chiếu. BR không ai tham chiếu → thiếu FR hoặc BR thừa. |
| BR-C5 | Mỗi BR có Source. |

**FR**

| # | Tiêu chí |
|---|----------|
| FR-C1 | Mỗi FR ứng với một trigger / một mục tiêu người dùng (§3.1). |
| FR-C2 | Có Trigger và Main Flow đánh số; bước cuối là kết quả quan sát được (§3.2). |
| FR-C3 | Alternative / Error mô tả hành vi khi điều kiện hoặc BR không thỏa, hoặc ghi "Không có ngoại lệ". |
| FR-C4 | Tham chiếu BR-ID, không chép giá trị / điều kiện / công thức của BR; vẫn mô tả đủ hành vi (§3.3). |
| FR-C5 | Kiểm thử được pass/fail; không implementation detail; có Source (§3.4). |

**Consistency**

| # | Tiêu chí |
|---|----------|
| CS-1 | Không có hai BR mâu thuẫn nhau. |
| CS-2 | Không có hai FR mâu thuẫn nhau (cùng trigger và điều kiện nhưng kết quả khác). |
| CS-3 | Không FR / VAL nào trái với BR nó tham chiếu (điều kiện, boundary, ngoại lệ). |
| CS-4 | Mỗi giá trị nghiệp vụ chỉ được định nghĩa ở một nơi theo §4 — rà từng con số, ngưỡng trong SRS. |
| CS-5 | Một khái niệm nghiệp vụ dùng một tên duy nhất xuyên suốt BR, UI, FR. |
