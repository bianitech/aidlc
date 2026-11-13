# BD Flow — Workflow tạo và cập nhật Basic Design

> File này chứa toàn bộ quy trình BD. Được đọc bởi `SKILL.md` khi routing vào BD mode.
> **Paths:** `{spec_dir}` = `{specs_dir}/{spec}` — xem `shared/conventions.md` § Cấu trúc thư mục spec.

## Mục đích BD

BD trả lời: **Dev đề xuất giải quyết yêu cầu như thế nào?** — trình bày theo hướng câu chuyện giải pháp: yêu cầu → vấn đề → giải pháp tổng quan → các luồng xử lý → thiết kế kỹ thuật → rủi ro.

**Kiểm tra nhanh BD đủ tốt:**
- Khách hàng đọc phần I và II và hiểu hệ thống giải quyết vấn đề thế nào.
- BrSE đọc flow và hiểu system vận hành, dữ liệu đi qua đâu, lỗi được xử lý thế nào.
- Dev mới đọc BD xong có thể bắt đầu Detailed Design mà không còn câu hỏi kiến trúc lớn.
- Nếu vẫn còn câu hỏi kiến trúc → BD thiếu. Nếu BD đã quy định class/method/variable → BD quá chi tiết.

## Tư duy tạo BD

```
SRS            = Khách hàng muốn gì
BD             = Solution architect hiểu yêu cầu → nhận diện vấn đề → đề xuất giải pháp → chứng minh bằng flow/design
Detailed Design = Dev sẽ code cụ thể như thế nào
```

BD là **câu chuyện giải pháp**, không phải tập hợp các technical block độc lập:

```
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

Trong mỗi luồng:

```
Happy Case
  ↓
Dữ liệu liên quan
  ↓
API / Batch / Service
  ↓
Transaction / Exception / Concurrency / Retry / Fallback
  ↓
Error Case
```

**Không trình bày technical detail trước khi người đọc hiểu được hệ thống đang giải quyết vấn đề gì.**

**Góc nhìn và người đọc:**
- Viết ở góc nhìn: solution architect; hệ thống ở mức component, luồng xử lý, dữ liệu.
- Người đọc chính: BrSE, khách hàng, leader. Phụ: dev, QA.
- Dùng để: BrSE giải thích giải pháp cho khách hàng; khách hàng duyệt giải pháp; leader ước lượng, chia việc cho các team.
- Đã biết: đã đọc SRS; biết kỹ thuật ở mức tổng quan; chưa biết code hiện tại.
- Viết để dễ dịch: câu ngắn, chủ ngữ rõ, một thuật ngữ cho một khái niệm, không dùng thành ngữ hay cách nói tắt nội bộ.

## Ranh giới BD vs Detailed Design

| Câu hỏi | Tài liệu |
|---------|----------|
| Khách hàng muốn gì? | SRS |
| Dev đề xuất giải pháp tổng quan gì? | **Basic Design (BD)** |
| Dev implement cụ thể như thế nào? | Detailed Design |
| Code đã đúng chưa? | Test / Review |

### BD được phép mô tả

| Nội dung | BD |
|----------|----|
| System architecture | ✓ |
| Component responsibility | ✓ |
| Business flow | ✓ |
| Sequence / flow diagram | ✓ |
| Logical entity | ✓ |
| Entity relationship | ✓ |
| API endpoint | ✓ |
| API field chính | ✓ |
| Transaction boundary | ✓ |
| Retry / fallback strategy | ✓ |
| Concurrency strategy | ✓ |
| Security solution | ✓ |
| Performance solution | ✓ |
| Exact class | ✗ |
| Exact method | ✗ |
| Variable name | ✗ |
| SQL | ✗ |
| Physical DB index | ✗ |
| Partition detail | ✗ |
| Full OpenAPI schema | ✗ |
| Full JSON schema | ✗ |
| Lock implementation code | ✗ |
| Detailed algorithm | ✗ |

## Phạm vi

- **Đầu vào:** File SRS đã có tại `{spec_dir}/SRS.md` + yêu cầu BD từ user.
- **Đầu ra:** File `{spec_dir}/BD.md`, cùng thư mục với SRS.
- **Đơn vị:** 1 BD map 1:1 với 1 SRS.

---

## Tự động xác định mode — KHÔNG HỎI user

Khi BD mode được kích hoạt:

1. Xác định `{spec}` từ yêu cầu user.
2. Kiểm tra `{spec_dir}/SRS.md` — phải tồn tại. Nếu không → dừng BD, quay về `SKILL.md` § 0. Routing (luồng SRS → BD).
3. Kiểm tra `{spec_dir}/BD.md`:
   - Nếu **chưa có** → Mode **Tạo mới** → § Workflow — 4 bước (STEP 0 → STEP 3)
   - Nếu **đã có** → Mode **Edit** → chuyển sang Mode Edit BD (xem cuối file)

---

## Workflow — 4 bước

```
STEP 0 ──→ STEP 1 ──→ STEP 2 ──→ STEP 3
  │           │           │           │
GATE 0     GATE 1     GATE 2     GATE 3
(SRS       (BD plan)  (BD đủ     (checklist
 loaded)               section)   pass +
                                  user duyệt)
```

---

### STEP 0: Đọc SRS & Xác định scope BD

> **BẮT BUỘC.** BD không thể tạo mà không có SRS.

1. **Đọc SRS** tại `{spec_dir}/SRS.md`. Load toàn bộ nội dung. Sau đó đọc `{perspective_dir}/BD.md` (nếu có) và áp dụng cho STEP 1–3 theo `shared/conventions.md` § Perspective.
2. **Trích xuất từ SRS:**
   - FR list → xác định các công việc cần thực hiện và flow cần thiết kế
   - BR list → xác định business constraint ảnh hưởng đến giải pháp
   - NFR/SEC/PERF → xác định non-functional requirement cần giải pháp
   - Data entities → xác định scope DB Design
3. **Xác định trigger cho section có điều kiện:**
   - Chức năng có technical/business challenge? → Viết I.2 (Các khó khăn / vấn đề)
   - Module phức tạp nhiều layer? → Viết III.1 (Layer Architecture)
   - Có thay đổi/sử dụng DB đáng kể? → Viết III.2 (DB Design)
   - Có API mới hoặc API thay đổi? → Viết III.3 (API Design)
   - Có batch/job? → Viết III.4 (Batch / Job Design)
   - Có external service dependency? → Viết III.5 (Other Services)
   - SEC-NN trong NFR? → Viết V.2 (Security Notes / Solutions)
   - NFR có metric performance? → Viết V.3 (Performance Notes / Solutions)
   - NFR có metric availability/scalability? → Viết V.4 (Scalability & Availability)
   - Hệ thống cũ cần migrate? → Viết Migration Strategy trong III.2
   - Flow có transaction/partial failure risk? → Viết 4.x.6 (Transaction Design) trong flow đó
   - Flow có concurrency risk? → Viết Concurrency Strategy trong 4.x.6 của flow đó

**GATE 0:** SRS đã đọc. Trigger cho section có điều kiện đã xác định.

---

### STEP 1: Brainstorm & Lập kế hoạch BD

> **BẮT BUỘC.** Không skip.

1. **Xác định các công việc cần thực hiện:**
   - Liệt kê theo nghiệp vụ, không theo implementation
   - Dùng thuật ngữ nghiệp vụ từ SRS
   - Không viết API call, DB insert vào đây

2. **Nhận diện vấn đề / khó khăn:**
   - Điều gì khó hoặc có rủi ro kỹ thuật?
   - Điều gì cần giải pháp đặc biệt (concurrency, distributed transaction, async...)?
   - Chức năng CRUD đơn giản, không có challenge → bỏ qua mục I.2

3. **Đề xuất giải pháp tổng quan:**
   - Hệ thống giải quyết tổng thể như thế nào?
   - Component/service nào tham gia?
   - Data đi qua đâu?
   - Mỗi vấn đề ở I.2 được giải quyết ra sao?

4. **Map FR → Flow:**
   - Mỗi FR chính → 1 flow trong II.4
   - Xác định Happy Case, các Error/Exception quan trọng
   - Xác định flow nào có transaction/concurrency risk

5. **Draft entity model:**
   - Entities từ SRS + entities kỹ thuật (session, log, job...)
   - Entity nào có state machine phức tạp?

6. **Identify Open Issues:**
   - Điểm kiến trúc chưa quyết định
   - Giá trị cụ thể chưa xác định (timeout, retry count...)
   - Điểm cần xác nhận từ khách hàng hoặc team khác

**GATE 1:** Công việc xác định. Vấn đề nhận diện. Giải pháp tổng quan draft. Flow list. Open issues.

---

### STEP 2: Generate BD

> **BẮT BUỘC.** Output PHẢI khớp cấu trúc template. Template = CONTRACT.

Đọc template `./templates/BD.md` → generate nội dung.

Frontmatter — theo quy ước tại `./references/output-conventions.md`:
- `srs-ref`: đường dẫn file SRS tương ứng (VD: `{spec_dir}/SRS.md`)
- `name`: `bd-{spec}` (kebab-case)

**Thứ tự generate phải đi từ tổng quát → chi tiết:**

```
I. Tổng quan
  ↓
II. Giải pháp
  ↓
III. Design
  ↓
V. Rủi ro
```

#### I. Tổng quan [BẮT BUỘC]

**I.1 Các công việc cần làm [BẮT BUỘC]:**
- Liệt kê theo nghiệp vụ, dùng thuật ngữ từ SRS
- Mỗi item là 1 công việc có ý nghĩa nghiệp vụ, dưới 200 ký tự
- Không đưa implementation detail vào đây (không viết API call, DB insert, service call)

**I.2 Các khó khăn / vấn đề [CÓ ĐIỀU KIỆN: có technical/business challenge]:**
- Chỉ tạo khi chức năng có vấn đề cần Dev đưa ra giải pháp kỹ thuật
- Bỏ qua nếu chức năng chỉ là CRUD đơn giản không có challenge đáng kể
- Mô tả VẤN ĐỀ — điều gì khó, tại sao cần giải pháp
- Không đưa giải pháp vào đây; giải pháp được trình bày ở phần II

#### II. Giải pháp [BẮT BUỘC]

**II.1 Giải pháp tổng quan [BẮT BUỘC]:**

Đây là phần quan trọng nhất đối với khách hàng và BrSE — trả lời "với các yêu cầu và vấn đề ở trên, Dev sẽ giải quyết tổng thể như thế nào?"

- **II.1.1 Solution Overview:** Mermaid diagram thể hiện kiến trúc và cách các thành phần phối hợp. Diagram phải thể hiện: ai khởi tạo xử lý, component chính tham gia, data đi qua đâu, hệ thống bên ngoài nào được gọi, DB/message/batch nào tham gia nếu có. Không đưa class/method/variable vào diagram.
- **II.1.2 Mô tả giải pháp:** Mô tả ngắn gọn cách hệ thống vận hành. Tập trung vào cách giải quyết, không lặp lại requirement từ SRS.
- **II.1.3 Tổng quan các luồng xử lý:** Bảng tổng hợp các flow sẽ mô tả chi tiết ở II.4. Mỗi flow có thể truy ngược về FR tương ứng khi cần.

**II.2 Nền tảng triển khai [BẮT BUỘC]:**

Mô tả những gì cần có để giải pháp có thể chạy. Không chỉ liệt kê technology — phải trả lời "để giải pháp này hoạt động, cần gì?"

- Application/server cần triển khai
- Database cần sử dụng
- Cache/message queue/storage nếu có
- External service cần kết nối
- Environment liên quan
- Cấu hình kỹ thuật quan trọng với giá trị thực tế (không dùng `${CONFIG}`)
- Nếu giá trị chưa quyết định → đưa vào Open Issues thay vì placeholder

**II.3 Danh sách đối tượng dữ liệu [BẮT BUỘC]:**

Bảng liệt kê các entity tham gia, vai trò và biến động trong chức năng. Mỗi entity có tham chiếu đến DB Design hoặc API Design nếu có. Không cần lặp lại toàn bộ cấu trúc — chỉ cần tham chiếu.

**II.4 Chi tiết các luồng xử lý [BẮT BUỘC]:**

Mỗi flow là một đơn vị độc lập. Tất cả thông tin liên quan đến flow (data, transaction, error) đều nằm trong flow đó, không tách ra thành chapter riêng.

**4.x.1 Mục đích:**
- Mô tả flow giải quyết nghiệp vụ gì
- Tham chiếu FR/BR nếu cần (VD: `SRS: FR-01, BR-02`)

**4.x.2 Happy Case [BẮT BUỘC]:**
- Mermaid `sequenceDiagram` (khi cần thể hiện interaction) hoặc `flowchart` (khi cần thể hiện decision)
- Sau diagram, giải thích ngắn gọn các bước quan trọng
- Không mô tả lại từng câu trong diagram

**4.x.3 Dữ liệu liên quan [BẮT BUỘC]:**
- Chỉ mô tả dữ liệu có biến động trong flow
- Bảng: Đối tượng / Trước xử lý / Sau xử lý
- Dùng giá trị nghiệp vụ thực tế (không `${STATUS}` — viết `CONFIRMED`)
- State Machine: chỉ khi entity thực sự có nhiều trạng thái hoặc logic chuyển trạng thái đáng chú ý

**4.x.4 API liên quan [CÓ ĐIỀU KIỆN: flow có API call]:**
- Chỉ API thực sự được sử dụng trong flow này
- Bảng: API / Method / Mục đích
- Field quan trọng nếu cần làm rõ (không full schema)

**4.x.5 Batch / Job liên quan [CÓ ĐIỀU KIỆN: flow có batch/job]:**
- Job làm gì, khi nào chạy, input, output, retry/error handling chính

**4.x.6 Transaction Design [CÓ ĐIỀU KIỆN: flow có transaction hoặc partial failure risk]:**

- **Transaction Boundary:** Phạm vi transaction bằng ngôn ngữ dễ hiểu — nêu rõ operation nào nằm trong cùng transaction, hậu quả khi thất bại.
- **Exception Flow:** Bước nào có thể thất bại, khi thất bại dữ liệu đang ở trạng thái nào, hệ thống xử lý thế nào.
- **Retry / Fallback [chỉ khi có]:** Với giá trị cụ thể nếu đã quyết định; nếu chưa → đưa vào Open Issues.
- **Concurrency Strategy [chỉ khi có race condition risk]:** Mô tả vấn đề (hai request cùng cập nhật gì) và cách đảm bảo nghiệp vụ. Không chỉ nêu tên kỹ thuật — phải giải thích tại sao kỹ thuật đó giải quyết được vấn đề.

**4.x.7 Error Case [BẮT BUỘC]:**
- Chỉ liệt kê lỗi quan trọng có ảnh hưởng đến flow
- Bảng: Trường hợp / Nguyên nhân / Xử lý
- Nếu xử lý lỗi phức tạp → mô tả thêm hoặc liên kết với flow riêng

**GATE 2:** BD đã sinh đủ section theo trigger ở STEP 0. Kiểm tra chất lượng thực hiện ở STEP 3.

---

### STEP 3: Verify & Review

> **BẮT BUỘC.**

Chạy checklist dưới đây — nguồn duy nhất về tiêu chí chất lượng BD, dùng cho cả Mode Edit:

**Structure:**
1. Có đủ các section cần thiết (I, II, III nếu có content, V nếu có risk)?
2. Section có điều kiện xuất hiện đúng khi có trigger ở STEP 0, bỏ qua khi không có (không có heading trống)?
3. Thứ tự từ tổng quát → chi tiết?
4. Happy Case xuất hiện trước Error Case trong mỗi flow?

**Understandability:**
5. Khách hàng có thể hiểu solution từ phần I và II mà không cần đọc phần III?
6. BrSE có thể hiểu system flow mà không cần biết implementation?
7. Technical term tập trung ở phần III, không lạm dụng ở phần I và II tổng quan?

**Solution:**
8. BD mô tả solution, không copy requirement từ SRS?
9. Mỗi vấn đề ở I.2 có solution tương ứng ở phần II?
10. Mỗi flow quan trọng có diagram?
11. Flow thể hiện được các system/component chính?

**Data:**
12. Các entity tham gia được liệt kê trong II.3?
13. Dữ liệu thay đổi trong mỗi flow được mô tả?
14. State Machine chỉ dùng khi thực sự cần?
15. Không đi xuống physical DB design?

**Error / Transaction:**
16. Transaction/Exception/Concurrency nằm trong flow (4.x.6), không tách thành chapter độc lập?
17. Happy Case và Error Case được phân biệt rõ trong từng flow?
18. Transaction boundary được xác định khi flow có write operation?
19. Partial failure được xử lý khi có khả năng xảy ra?
20. Retry / fallback có giá trị cụ thể nếu đã quyết định?

**Clarity:**
21. Không dùng `${CONFIG}` cho giá trị đã biết?
22. Không dùng `[TODO]`, `[TBD]` trong output cuối?
23. Vấn đề chưa quyết định được đưa vào Open Issues?
24. Thuật ngữ nghiệp vụ nhất quán với SRS?
25. Không lặp cùng một thông tin ở nhiều section?

**Diagram:**
26. Tất cả diagram sử dụng Mermaid?
27. Mermaid syntax hợp lệ?
28. Diagram chỉ thể hiện thông tin cần thiết?
29. Không đưa class/method/variable vào diagram BD?
30. Cross-ref SRS: tham chiếu FR-NN, BR-NNN, SEC-NN đúng ID không?

**Traceability:**
31. SRS coverage: mỗi FR chính có flow ở II.4, mỗi SEC-NN có giải pháp ở V.2, mỗi NFR có metric có giải pháp ở V.3/V.4?
32. BD-ID format nhất quán (BD-IF-NN, BD-RISK-NN, BD-OI-NN)?
33. `srs-ref` trong frontmatter trỏ đúng file SRS?

Nếu có issues → fix → chạy lại. Nếu PASS → trình output cho user.

**GATE 3:** User approved.

---

## Red Flags — DỪNG NGAY nếu vi phạm

**A — Quy trình:**
- Viết BD mà chưa đọc SRS tương ứng
- Hỏi user về kiến trúc tổng thể thay vì đề xuất giải pháp
- Bỏ qua STEP 1 (xác định công việc, vấn đề, giải pháp tổng quan)

**B — Cấu trúc:**
- Trình bày Technical Design (phần III) trước khi có Solution Overview (phần II)
- Transaction, Concurrency, Error Case của một flow bị tách thành chapter độc lập thay vì nằm trong flow đó (II.4.x)
- Tạo heading section khi không có nội dung thực chất (không để section với nội dung N/A)

**C — Nội dung:**
- BD mô tả lại requirement từ SRS thay vì đề xuất giải pháp
- Nhảy thẳng từ requirement sang technology mà không giải thích vấn đề ở phần I.2
- Đưa giải pháp vào phần I.2 (Các khó khăn / vấn đề) — giải pháp chỉ thuộc phần II
- Dùng `${CONFIG}`, `[TODO]`, `[TBD]` cho giá trị đã biết
- Dùng placeholder thay vì giá trị thực tế (VD: `TTL = ${CACHE_TTL}` thay vì `cache 5 phút`)
- Giá trị chưa quyết định không được đưa vào Open Issues
- Thuật ngữ nghiệp vụ không nhất quán với SRS
- Lặp lại cùng một thông tin ở nhiều section

**D — Level:**
- DB Design xuống level physical (schema vật lý, index, partition) — đó là Detailed Design
- API Design liệt kê full JSON schema / OpenAPI spec — đó là Detailed Design
- Đưa class, method, variable name vào diagram hoặc mô tả BD
- BD-RISK, BD-OI không có ID

---

## Mode Edit — Sửa BD đã có

Khi skill detect `{spec_dir}/BD.md` đã tồn tại, hoặc user yêu cầu sửa/cập nhật BD. Cách viết nội dung lấy từ STEP 2, tiêu chí kiểm tra lấy từ checklist STEP 3.

### Quy trình Edit

1. **Đọc context** — `{spec_dir}/BD.md`, `{spec_dir}/SRS.md`, `{perspective_dir}/BD.md` (nếu có — áp dụng theo `shared/conventions.md` § Perspective).
2. **Xác định thay đổi** — từ yêu cầu user, hoặc từ phần SRS đã thay đổi so với lúc viết BD (đối chiếu FR/BR/SEC/NFR mà BD tham chiếu với SRS hiện tại). Phân loại từng điểm: sửa phần có sẵn · thêm mới · xoá.
3. **Phân tích impact** — từ mỗi thay đổi, lập danh sách section bị ảnh hưởng:
   - SRS thêm/sửa FR → thêm/sửa flow trong II.4 và bảng II.1.3
   - Flow có thêm edge case → 4.x.6 / 4.x.7 trong flow đó
   - Architecture thay đổi → II.1 và có thể III
   - SRS thêm/sửa SEC-NN → V.2; NFR metric → V.3 hoặc V.4
   - Thay đổi tạo trigger mới (DB, API, batch, external service…) → chạy lại phần xác định trigger của STEP 0 cho phần thay đổi
4. **Sửa** — sửa trực tiếp trên `BD.md` (không tạo file mới trừ khi user yêu cầu), chỉ các section ở bước 2–3, viết theo hướng dẫn STEP 2 của section tương ứng.
   - ID: giữ nguyên BD-IF-NN, BD-RISK-NN, BD-OI-NN; mục mới đánh số tiếp; xoá mục → xoá mọi tham chiếu tới ID đó.
   - Giá trị chưa quyết định mới phát sinh → thêm Open Issue; Open Issue đã được quyết định → cập nhật nội dung liên quan.
5. **Kiểm tra** — chạy checklist STEP 3 cho section đã sửa và section bị ảnh hưởng; riêng #30–#33 (cross-ref và traceability với SRS) chạy cho toàn file. Có mục fail → quay lại bước 4.
6. **Tăng version** — cập nhật `version` trong frontmatter theo `./references/output-conventions.md`.
7. **Trình user** — liệt kê section đã sửa, section bị ảnh hưởng đã cập nhật theo, Open Issue mới / đã đóng.

**GATE Edit:** User approved.
