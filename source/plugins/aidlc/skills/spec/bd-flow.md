# BD Flow — Workflow tạo và cập nhật Basic Design

> File này chứa toàn bộ quy trình BD. Được đọc bởi `SKILL.md` khi routing vào BD mode.
> **Paths:** `{specs_dir}` được đọc từ `aidlc.config.yml` (xem SKILL.md § Đọc config). Mặc định: `docs/specs`.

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
BD             = Dev hiểu yêu cầu → nhận diện vấn đề → đề xuất giải pháp → chứng minh bằng flow/design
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

- **Đầu vào:** File SRS đã có tại `{specs_dir}/{spec-name}/SRS.md` + yêu cầu BD từ user.
- **Đầu ra:** File `{specs_dir}/{spec-name}/BD.md`, cùng thư mục với SRS.
- **Đơn vị:** 1 BD map 1:1 với 1 SRS.

---

## Tự động xác định mode — KHÔNG HỎI user

Khi BD mode được kích hoạt:

1. Xác định `{spec-name}` từ yêu cầu user.
2. Kiểm tra `{specs_dir}/{spec-name}/SRS.md` — phải tồn tại. Nếu không → thông báo và dừng.
3. Kiểm tra `{specs_dir}/{spec-name}/BD.md`:
   - Nếu **chưa có** → Mode **Tạo mới** → bắt đầu workflow 3 bước
   - Nếu **đã có** → Mode **Edit** → chuyển sang Mode Edit BD (xem cuối file)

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

## Workflow — 3 bước

```
STEP 0 ──→ STEP 1 ──→ STEP 2 ──→ STEP 3
  │           │           │           │
GATE 0     GATE 1     GATE 2     GATE 3
(SRS       (BD plan)  (content   (output
 loaded)               quality)   quality)
```

---

### STEP 0: Đọc SRS & Xác định scope BD

> **BẮT BUỘC.** BD không thể tạo mà không có SRS.

1. **Đọc SRS** tại `{specs_dir}/{spec-name}/SRS.md`. Load toàn bộ nội dung. Sau đó đọc `{perspective_dir}/BD.md` (nếu có) và áp dụng cho STEP 1–3 theo `shared/config.md` § Perspective.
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
- `srs-ref`: đường dẫn file SRS tương ứng (VD: `{specs_dir}/{spec-name}/SRS.md`)
- `name`: `bd-{spec-name}` (kebab-case)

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

**GATE 2:** Content quality checklist passed.

---

### STEP 3: Verify & Review

> **BẮT BUỘC.**

Chạy BD Quality Gate:

**Structure:**
1. Có đủ các section cần thiết (I, II, III nếu có content, V nếu có risk)?
2. Section không có nội dung đã được bỏ qua (không có heading trống)?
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

Nếu có issues → fix → chạy lại. Nếu PASS → trình output cho user.

**GATE 3:** User approved.

---

## BD Quality Gates — Chi tiết

### Input Quality Gate (GATE 0 + GATE 1)

| # | Tiêu chí |
|---|----------|
| 1 | **SRS đã đọc** — load toàn bộ SRS trước khi bắt đầu |
| 2 | **Trigger đã xác định** — biết section nào cần viết, section nào skip |
| 3 | **Công việc cần làm đã xác định** — theo nghiệp vụ, không theo implementation |
| 4 | **Vấn đề/khó khăn đã nhận diện** — phân biệt CRUD đơn giản vs có challenge |
| 5 | **Giải pháp tổng quan đề xuất** — component list, cách phối hợp, data flow |
| 6 | **FR → Flow mapping** — biết FR nào cần flow diagram |
| 7 | **Open BD issues list** — phát hiện điểm chưa quyết định |

### Content Quality Gate (GATE 2)

| # | Tiêu chí |
|---|----------|
| 8  | **Phần I rõ ràng** — công việc và vấn đề dễ hiểu cho cả khách hàng và BrSE |
| 9  | **Solution Overview diagram có sẵn** — thể hiện được kiến trúc tổng thể |
| 10 | **Mỗi flow có diagram Happy Case** |
| 11 | **Data biến động được mô tả trong từng flow (4.x.3)** |
| 12 | **Transaction/Exception/Concurrency nằm trong flow (4.x.6)** — không tách thành chapter |
| 13 | **Error Case (4.x.7) tách biệt với Happy Case** trong từng flow |
| 14 | **Section có điều kiện trigger-based** — xuất hiện đúng khi có trigger, bỏ qua khi không có |
| 15 | **BD level không vượt** — không schema vật lý, không full JSON schema |
| 16 | **Không có giá trị placeholder** — giá trị thực tế hoặc đưa vào Open Issues |
| 17 | **SRS coverage** — mỗi FR chính có flow, mỗi SEC-NN có solution, mỗi NFR metric có giải pháp |

### Output Quality Gate (GATE 3)

| # | Tiêu chí |
|---|----------|
| 18 | **Thứ tự đọc tự nhiên** — I → II → III → V |
| 19 | **Không còn placeholder** — không `[TODO]`, `[TBD]` trong output cuối |
| 20 | **Cross-ref integrity** — mọi ID SRS tham chiếu đều tồn tại trong SRS |
| 21 | **BD-ID format nhất quán** — BD-RISK-NN, BD-OI-NN |
| 22 | **srs-ref đúng** — frontmatter trỏ đúng file SRS |
| 23 | **Diagram render được** — Mermaid syntax hợp lệ |
| 24 | **Không có heading section trống** |

---

## Mode Edit — Sửa BD đã có

Khi skill detect `{specs_dir}/{spec-name}/BD.md` đã tồn tại, hoặc user yêu cầu sửa/cập nhật BD:

### Quy trình Edit

1. **Đọc BD và SRS hiện tại** — load cả hai file.
2. **Xác định scope sửa** — từ yêu cầu user hoặc từ SRS đã update.
3. **Phân tích impact:**
   - SRS thêm/sửa FR → cần update/thêm flow trong II.4
   - Flow có thêm edge case → update 4.x.6/4.x.7 trong flow đó
   - Architecture thay đổi → update II.1 và có thể III
   - SRS thêm SEC-NN → thêm/update V.2
   - SRS thêm NFR metric → thêm/update V.3 hoặc V.4
4. **Thực hiện sửa** — chỉ sửa phần liên quan.
5. **Verify cross-ref** — SRS ID trong BD còn đúng không?
6. **Báo cáo changes** — liệt kê mục đã sửa và mục bị ảnh hưởng.

### Quy tắc Edit

- **Update trực tiếp** file hiện tại. Không tạo version mới trừ khi user yêu cầu.
- **KHÔNG sửa mục không liên quan.**
- **PHẢI check SRS sync** — nếu SRS đã thay đổi, kiểm tra BD có cần update theo không.
- **PHẢI giữ nguyên ID** — BD-RISK-NN, BD-OI-NN không đổi. Thêm mới → tiếp tục numbering.
