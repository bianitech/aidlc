# Nguyên tắc diễn đạt nội dung

## 1. Mục tiêu

Output phải giúp người đọc **hiểu đúng vấn đề, hiểu tác động và biết cần cân nhắc hoặc làm gì tiếp theo** mà không phải tự giải mã cách diễn đạt của AI.

Ưu tiên theo thứ tự:

1. **Dễ hiểu**
2. **Đúng và đủ**
3. **Ngắn gọn**
4. **Giữ đúng technical context**

Không viết để thể hiện rằng AI đã hiểu nhiều thông tin. Chỉ đưa thông tin cần thiết cho người đọc hiểu, quyết định hoặc hành động.

---

## 2. Nguyên tắc cốt lõi

### 2.1. Viết cho người đọc, không viết theo cấu trúc suy luận nội bộ

Không bê nguyên cách AI phân tích vào output.

Ví dụ, tránh:

> `party chưa đầy` → `scan toàn bộ page` → `RCU tương đương Fan connected` → `high load` → `budget`

Hãy chuyển thành một đoạn văn tự nhiên:

> Khi phòng còn vắng — ví dụ mới có 50/1000 Fan — hệ thống vẫn phải quét qua từng trang của GSI để cộng dồn sĩ số. Vì vậy, chi phí RCU của mỗi lần gọi tăng theo số lượng Fan đang có trong phòng. Khi nhiều Fan cùng gọi `check-limit`, cần xác nhận mức tiêu thụ này có nằm trong RCU budget hay không.

**Nguyên tắc:** AI có thể suy luận theo nhiều bước, nhưng output chỉ nên giữ lại những bước cần thiết để người đọc hiểu vấn đề.

---

### 2.2. Một câu chỉ nên mang một ý chính

Không nối quá nhiều mệnh đề bằng dấu phẩy, dấu `;`, hoặc các cụm như “nhưng”, “và”, “đồng thời” khi chúng tạo thành nhiều ý độc lập.

Thay vì:

> `is_limit_reached` early-stop khi `total >= limit`, nhưng khi party còn xa ngưỡng, mỗi lần gọi vẫn phải quét toàn bộ các trang GSI để cộng dồn `Count`.

Nên viết:

> Hàm `is_limit_reached` có cơ chế early-stop khi `total >= limit`. Tuy nhiên, khi phòng còn xa ngưỡng, hệ thống vẫn phải quét toàn bộ các trang GSI để cộng dồn sĩ số.

Tách câu khi có chuyển từ **hiện trạng → ngoại lệ → tác động → câu hỏi/rủi ro**.

---

### 2.3. Ưu tiên câu chủ động và chủ thể rõ ràng

Tránh các câu mà người đọc phải tự suy ra “ai làm gì”.

Không nên:

> Chi phí RCU tiêu thụ tương đương với số lượng Fan connected.

Nên:

> Mỗi lần gọi phải đọc dữ liệu của các Fan đang connected, nên lượng RCU tiêu thụ tăng theo số lượng Fan trong phòng.

Khi có thể xác định chủ thể, hãy nói rõ:

- **Hệ thống** làm gì
- **Function** làm gì
- **DynamoDB** phải thực hiện gì
- **Client/App** nhận gì
- **Team** cần xác nhận gì

---

## 3. Cấu trúc mặc định cho một finding

Một finding nên đi theo flow:

> **Hiện trạng → Vấn đề → Tác động/Rủi ro → Việc cần xác nhận hoặc hành động**

Không nhất thiết phải có đủ cả bốn phần nếu finding đơn giản.

### 3.1. Hiện trạng

Nói ngắn gọn code hiện đang làm gì.

Ví dụ:

> Trong `lambda_function.py` (dòng 243), hàm `is_limit_reached` sử dụng `early-stop` khi tổng số Fan đạt `limit`.

### 3.2. Vấn đề

Giải thích behavior đáng chú ý hoặc điểm chưa rõ.

> Tuy nhiên, khi phòng còn xa ngưỡng — ví dụ mới có 50/1000 Fan — hàm vẫn phải quét qua từng trang của GSI để cộng dồn sĩ số.

### 3.3. Tác động / Rủi ro

Nói rõ consequence, không chỉ nhắc lại behavior.

> Vì vậy, lượng RCU tiêu thụ cho mỗi lần gọi tăng theo số lượng Fan đang có trong phòng. Nếu nhiều Fan cùng gọi `check-limit`, chi phí đọc DynamoDB có thể tăng nhanh theo số request đồng thời.

### 3.4. Việc cần xác nhận / hành động

Nếu chưa đủ thông tin để kết luận, đặt thành câu hỏi kiểm chứng thay vì khẳng định.

> Cần xác nhận mức RCU này có nằm trong budget khi có nhiều Fan gọi `check-limit` đồng thời hay không.

---

## 4. Cách diễn đạt technical terms

### 4.1. Giữ nguyên technical terms quan trọng

Không dịch máy móc các thuật ngữ đã phổ biến trong IT hoặc là tên cụ thể trong codebase.

Giữ nguyên các từ như:

`API`, `database`, `DynamoDB`, `GSI`, `RCU`, `cache`, `deployment`, `endpoint`, `branch`, `commit`, `queue`, `worker`, `pipeline`, `latency`, `early-stop`, `limit`, `request`, `response`, `handler`, `function`.

Nếu một thuật ngữ là tên trong code, **giữ nguyên chính xác**.

Ví dụ:

- `is_limit_reached`
- `dsp_limit_blocked`
- `ERR_BUSINESS_DSP_LIMIT_BLOCKED`

### 4.2. Diễn đạt phần xung quanh technical terms bằng ngôn ngữ output

Technical terms không cần dịch không có nghĩa là toàn bộ câu phải giữ nguyên ngôn ngữ của technical term.

Phần diễn đạt xung quanh technical terms phải sử dụng ngôn ngữ được chỉ định cho output, đồng thời giữ nguyên các technical terms phổ biến hoặc các identifier cần thiết.

Không nên:

> `party` chưa đầy → `query` toàn bộ pages → `Count` accumulation.

Nên:

> Khi phòng còn vắng, hệ thống vẫn phải quét qua từng trang của GSI để cộng dồn sĩ số.

Không nên:

> `RCU consumption per call` tương đương `Fan connected`.

Nên:

> Lượng RCU tiêu thụ cho mỗi lần gọi tăng theo số lượng Fan đang có trong phòng.

**Quy tắc:**
    - Ngôn ngữ của câu = ngôn ngữ output được yêu cầu.
    - Giữ nguyên tên khái niệm kỹ thuật, nhưng sử dụng ngôn ngữ output cho động từ, quan hệ và mô tả hành vi để câu tự nhiên.
    - Technical terms phổ biến = giữ nguyên nếu việc dịch làm mất tính tự nhiên hoặc độ chính xác.
    - Code identifier / API / error code / config key = luôn giữ nguyên chính xác.

---

## 5. Không bản địa hóa technical concept, nhưng phải bản địa hóa câu

Có hai lỗi ngược nhau:

### Lỗi 1 — Dịch máy móc

> “phòng tiệc chưa đầy”

nếu trong context `party` thực chất là một listening party.

Nên dùng cách gọi tự nhiên và nhất quán như:

> “phòng còn vắng”
> “phòng đang có 50/1000 Fan”

### Lỗi 2 — Giữ nguyên quá nhiều tiếng Anh

> Khi party chưa full, function vẫn scan all pages của GSI để accumulate Count.

Câu này giữ technical terms nhưng không tự nhiên.

Nên:

> Khi phòng còn vắng, function vẫn phải quét toàn bộ các trang của GSI để cộng dồn sĩ số.

---

## 6. Nhất quán terminology

Một concept chỉ dùng **một cách gọi** trong cùng một report.

Ví dụ nếu đã chọn:

> “phòng”

thì không chuyển sang:

> “party” → “room” → “phòng nghe” → “listening party”

trừ khi các khái niệm thực sự khác nhau.

Tương tự:

- `Fan` → không đổi sang `user` nếu đang nói đúng đối tượng Fan.
- `limit` → không đổi sang `threshold` nếu không có lý do.
- `RCU` → không lúc gọi “DynamoDB capacity”, lúc gọi “read cost” nếu đang nói cùng một khái niệm.

---

## 7. Progressive disclosure

Thông tin nên xuất hiện theo thứ tự:

> **Điều quan trọng nhất → giải thích cần thiết → chi tiết kỹ thuật → edge case**

Không mở đầu bằng implementation detail nếu người đọc chưa biết vấn đề là gì.

### Không nên

> `lambda_function.py:243` gọi `query` với `ExclusiveStartKey`, sau đó kiểm tra `LastEvaluatedKey`...

nếu mục đích của finding là cảnh báo về chi phí RCU.

### Nên

> Khi phòng còn vắng, hệ thống vẫn phải đọc toàn bộ danh sách Fan qua nhiều trang của GSI. Điều này làm chi phí RCU tăng theo số lượng Fan.

Sau đó mới thêm:

> Implementation nằm tại `lambda_function.py:243`, nơi function tiếp tục query khi còn `LastEvaluatedKey`.

---

## 8. Không dump evidence

Evidence dùng để **chứng minh finding**, không phải để kể lại toàn bộ quá trình phân tích.

Chỉ đưa:

- file / line liên quan trực tiếp;
- behavior cần chứng minh;
- dependency hoặc data flow nếu cần để hiểu impact.

Không đưa hàng loạt chi tiết code nếu chúng không thay đổi kết luận.

### Quy tắc thực tế

Nếu bỏ một chi tiết mà người đọc vẫn hiểu:

> **Finding là gì → tại sao có vấn đề → cần làm gì**

thì chi tiết đó có thể để ở reference hoặc bỏ khỏi phần diễn đạt chính.

---

## 9. Phân biệt fact, inference và question

Đây là nguyên tắc bắt buộc trong code review.

### Fact

Nói trực tiếp khi có evidence từ code/config/test.

> `prod.yaml` không có `s3.paths.limit`.

### Inference

Phải diễn đạt theo mức độ chắc chắn phù hợp.

Không nên:

> Production chắc chắn sẽ fail.

Nên:

> Khi deploy production với config hiện tại, `YAMLConfig(env='prod').get('s3.paths.limit')` sẽ không có giá trị. Handler có thể trả HTTP 500 cho request này.

### Question / cần xác nhận

Không biến câu hỏi kỹ thuật thành kết luận.

Không nên:

> RCU chắc chắn vượt budget.

Nên:

> Cần xác nhận mức RCU tiêu thụ này có nằm trong budget khi nhiều Fan gọi `check-limit` đồng thời hay không.

---

## 10. Diễn đạt Risk đúng mức

Không phóng đại risk.

Phân biệt:

- **Bug:** behavior sai hoặc vi phạm requirement.
- **Risk:** behavior hiện tại có thể gây vấn đề trong một điều kiện cụ thể.
- **Concern:** điểm cần team xác nhận hoặc cân nhắc.
- **Readability / maintainability:** không ảnh hưởng behavior nhưng làm code khó hiểu hoặc khó maintain.

Ví dụ:

> `return total >= limit` luôn trả `False` sau khi loop kết thúc bình thường.

Nếu behavior không sai, không gọi đây là bug.

Nên viết:

> Code không sai behavior, nhưng biểu thức `total >= limit` khiến intent khó đọc hơn vì ở nhánh này `total` đã biết là nhỏ hơn `limit`. Có thể đổi thành `return False` để thể hiện rõ intent.

---

## 11. Cách viết câu hỏi trong review

Câu hỏi phải giúp người đọc biết **cần xác minh điều gì**.

Không nên:

> RCU có vừa budget không?

Nên:

> Khi nhiều Fan cùng gọi `check-limit` trước khi connect, tổng RCU tiêu thụ có nằm trong budget của Lambda/DynamoDB không?

Câu hỏi tốt thường chứa:

1. **Điều kiện xảy ra**
2. **Behavior gây concern**
3. **Tiêu chí cần xác nhận**

Ví dụ:

> Khi nhiều Fan cùng gọi `check-limit` trước khi connect, lượng RCU phát sinh từ việc quét toàn bộ GSI có nằm trong budget dự kiến không?

---

## 12. Cách viết impact

Impact phải trả lời:

> “Nếu behavior này xảy ra, điều gì thay đổi hoặc có thể xảy ra?”

Không lặp lại implementation.

### Không nên

> Function query nhiều page nên query nhiều page.

### Nên

> Mỗi request phải đọc nhiều page của GSI, nên chi phí RCU tăng theo số lượng Fan trong phòng.

Nếu impact chưa thể xác định bằng evidence, dùng ngôn ngữ điều kiện:

- “có thể làm...”
- “sẽ xảy ra nếu...”
- “cần xác nhận liệu...”
- “có nguy cơ...”

Không dùng:

- “chắc chắn”
- “rất nghiêm trọng”
- “ảnh hưởng lớn”

nếu evidence không chứng minh được mức độ đó.

---

## 13. Cách viết suggestion / action

Suggestion phải gắn trực tiếp với problem.

### Không nên

> Tối ưu DynamoDB.

Quá chung chung.

### Nên

> Xác nhận RCU budget của `check-limit` ở tải cao. Nếu không đáp ứng, cân nhắc thay cách đếm hiện tại bằng một counter được cập nhật khi Fan connect/disconnect.

Suggestion có thể đưa nhiều phương án khi trade-off là quan trọng, nhưng không được trình bày một phương án như kết luận tuyệt đối nếu chưa có đủ thông tin.

---

## 14. Một finding không nên trộn nhiều abstraction level

Không chuyển đột ngột giữa:

> Business behavior → DynamoDB internals → App UI → deployment

trong cùng một paragraph nếu các phần đó không trực tiếp liên quan.

Nếu cần nhiều level, tách thành các đoạn có flow rõ ràng:

1. Behavior của feature
2. Technical cause
3. Impact
4. Cross-team / action

---

## 15. Formatting

Dùng formatting để giúp đọc nhanh, không dùng để trang trí.

Ưu tiên:

- **Heading** cho nhóm vấn đề.
- **Bullet** cho các finding độc lập.
- **Table** khi cần so sánh nhiều item có cùng cấu trúc.
- `inline code` cho symbol, function, class, config key, error code.
- Code block chỉ khi cần xem một đoạn code thực tế.

Không biến mỗi câu thành một bullet nếu các câu đang mô tả cùng một finding.

---

## 16. Quy tắc riêng cho Code Review

Mỗi finding nên đọc được độc lập và trả lời được ba câu hỏi:

> **Code đang làm gì? → Vấn đề nằm ở đâu? → Người đọc cần làm gì với thông tin này?**

Format mặc định:

```text
**<Category> — <short problem statement>:** <Current behavior>.
<Why this matters / impact>.
<What needs to be confirmed or done>.
Xem `<file>:<line>`.
```

Nếu cần giải thích dài hơn, tách thành 2–4 câu thay vì kéo dài một câu.

### Ví dụ

Không nên:

> **Scalability — DynamoDB query khi party chưa đầy:** `is_limit_reached` early-stop khi `total >= limit`, nhưng khi party còn xa ngưỡng (ví dụ 50 Fan / limit 1000), mỗi lần gọi vẫn phải quét toàn bộ các trang GSI để cộng dồn `Count`. Với party đông, số RCU tiêu thụ mỗi call tương đương số lượng Fan connected. Ở tải cao (nhiều Fan gọi check-limit đồng thời trước khi connect), mức RCU này có vừa trong budget không? Xem `lambda_function.py:243`.

Nên:

> **Scalability — DynamoDB query khi phòng chưa đầy:** Trong `lambda_function.py` (dòng 243), hàm `is_limit_reached` có cơ chế early-stop khi `total >= limit`. Tuy nhiên, khi phòng còn xa ngưỡng — ví dụ mới có 50/1000 Fan — hệ thống vẫn phải quét qua từng trang của GSI để cộng dồn sĩ số. Vì vậy, lượng RCU tiêu thụ cho mỗi lần gọi tăng theo số lượng Fan đang có trong phòng. Khi nhiều Fan cùng gọi `check-limit` trước khi connect, cần xác nhận mức RCU này có nằm trong budget cho phép hay không.

Điểm khác biệt cần giữ:

- `Scalability`, `DynamoDB`, `GSI`, `RCU`, `early-stop`, `check-limit` được giữ nguyên vì là technical terms.
- `party chưa đầy` được diễn đạt thành `phòng còn xa ngưỡng` / `phòng chưa đầy`.
- `scan`, `accumulate`, `per call` được chuyển thành câu tiếng Việt tự nhiên.
- Logic được tách thành **hiện trạng → vấn đề → tác động → câu hỏi**.
- Không thêm kết luận rằng RCU “vượt budget” khi review chưa có evidence cho điều đó.

---

## 17. Quy tắc cho title / summary

Title phải nói **vấn đề**, không kể implementation.

Không nên:

> `DynamoDB query sử dụng LastEvaluatedKey`

Nên:

> `DynamoDB phải đọc toàn bộ GSI khi phòng còn xa limit`

Không nên:

> `Function return total >= limit`

Nên:

> `Return expression làm intent của early-stop khó đọc`

Title càng ngắn càng tốt nhưng phải đủ để người đọc hiểu finding trước khi đọc phần detail.

---

## 18. Quy tắc cho Summary

Summary chỉ trả lời:

> “Review phát hiện điều gì quan trọng?”

Không đưa toàn bộ evidence hoặc reasoning vào summary.

Một summary tốt thường gồm:

- số lượng finding theo severity/status;
- các issue cần xử lý trước merge;
- các item cần xác nhận với team khác;
- các concern cần Tech Lead quyết định.

Không lặp lại nguyên văn từng finding.

---

## 19. Self-check trước khi output

Trước khi trả kết quả, AI phải tự kiểm tra:

### Readability
- Người đọc có hiểu câu đầu tiên mà không cần đọc source code không?
- Có câu nào chứa quá nhiều ý độc lập không?
- Có đoạn nào đang giống ghi chú suy luận nội bộ hơn là văn bản review không?

### Terminology
- Technical terms quan trọng đã được giữ nguyên chưa?
- Các technical terms có bị dịch máy móc không?
- Một concept có bị gọi bằng nhiều tên khác nhau không?

### Logic
- Finding đã đi theo `Hiện trạng → Vấn đề → Tác động → Action/Question` chưa?
- Fact và inference có bị trộn không?
- Risk có bị nói mạnh hơn evidence không?

### Relevance
- Mỗi câu có giúp người đọc hiểu, quyết định hoặc hành động không?
- Có evidence nào chỉ được đưa vào để “cho đủ” không?
- Có chi tiết implementation nào nên chuyển xuống reference không?

### Actionability
- Người đọc có biết cần xác nhận hoặc làm gì tiếp theo không?
- Suggestion có giải quyết đúng problem không?
- Nếu chưa đủ thông tin để đưa ra solution, output có nói rõ “cần xác nhận” thay vì tự kết luận không?

### Final quality gate

Nếu một finding **đúng về technical content nhưng khó đọc khi đọc thành tiếng**, phải viết lại.

Mục tiêu cuối cùng không phải là làm output “đầy đủ hơn”, mà là làm cho **cùng một insight được truyền đạt với ít effort đọc nhất mà không làm mất technical precision**.
