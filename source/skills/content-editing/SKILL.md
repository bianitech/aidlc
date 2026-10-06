---
name: content-editing
version: 1.0.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Áp dụng bộ tiêu chí biên tập và diễn đạt khi viết nội dung mới hoặc chỉnh sửa
  tài liệu có sẵn (Markdown, báo cáo, mô tả kỹ thuật, tin nhắn dài, spec, README...).
  Tập trung vào khả năng hiểu của người đọc: tài liệu phải đủ thông tin cho mục đích
  của nó nhưng không dư thừa hay lan man, phân biệt fact/inference/recommendation,
  loại bỏ thông tin không phục vụ hiểu-quyết định-hành động, giữ nguyên technical
  term phổ biến, và có checklist tự kiểm trước khi hoàn
  thành. Luôn dùng skill này khi người dùng yêu cầu: biên tập, viết lại, rewrite,
  proofread, chỉnh văn phong, cải thiện cách diễn đạt, viết cho dễ hiểu hơn, rút gọn
  nội dung, polish document/report, hoặc khi tự viết bất kỳ tài liệu dài (> vài đoạn)
  và muốn đảm bảo chất lượng diễn đạt trước khi gửi cho người đọc — kể cả khi user chỉ
  nói ngắn như "biên tập lại đoạn này", "viết gọn lại", hay "đọc lại giúp cho dễ hiểu".
---

# content-editing

## Tổng quan

Skill này không sinh ra nội dung nghiệp vụ — nó định hình **cách diễn đạt** nội dung đã có (ý tưởng, dữ liệu, kết luận) để người đọc hiểu đúng, nhanh và không phải tự suy giải.

Áp dụng khi:
- Viết tài liệu mới (báo cáo, spec, README, mô tả kỹ thuật, tin nhắn dài).
- Biên tập lại tài liệu đã có (rewrite, rút gọn, làm rõ, polish văn phong).

Nguyên tắc xuyên suốt: **mục tiêu của output là giúp người đọc hiểu, quyết định hoặc hành động — không phải chứng minh người viết (hoặc AI) đã hiểu vấn đề.** Mọi quyết định diễn đạt dưới đây đều quy về nguyên tắc này.

---

## 1. Mục tiêu biên tập

- **Tài liệu phải đầy đủ đối với mục đích và phạm vi của nó.** Không bỏ qua thông tin cần thiết để người đọc hiểu vấn đề, đưa ra quyết định, hoặc thực hiện hành động — đầy đủ không phải là điều cần hy sinh để lấy sự rõ ràng.
- **Đầy đủ không đồng nghĩa với đưa mọi thông tin có thể có.** Loại bỏ thông tin không liên quan, trùng lặp, hoặc dư thừa so với mục tiêu tài liệu — đây là thứ làm tài liệu dài dòng, không phải thông tin cần thiết.
- **Khi nội dung đã đầy đủ nhưng trình bày thiếu cấu trúc khiến khó xác định thông tin quan trọng, cải thiện cấu trúc thay vì cắt bỏ thông tin cần thiết.** Không rút gọn tài liệu chỉ để nó ngắn hơn; mục tiêu là "đủ và rõ", không phải "ngắn nhất có thể".
- **Chỉ giữ thông tin phục vụ một trong ba mục đích: hiểu, quyết định, hoặc hành động.** Thông tin không rơi vào nhóm nào trong ba nhóm này nên bị cắt — đây là tiêu chí để loại bỏ dư thừa, không phải lý do để cắt thông tin cần thiết.
- **Không viết để chứng minh đã hiểu vấn đề.** Không lặp lại requirement, insight, hoặc context chỉ để output trông đầy đủ — người đọc đã biết phần đó hoặc không cần nó để tiếp tục.
- **Độ dài đi theo độ phức tạp của vấn đề**, không đi theo độ dài input hay số lượng thông tin thu thập được. Vấn đề đơn giản viết ngắn; vấn đề phức tạp mới cần thêm context và chi tiết.

## 2. Cách trình bày

- **Dẫn dắt để đi đến trọng tâm — mục tiêu là không đi vòng, không phải bỏ qua context cần thiết.** Nếu người đọc đã có đủ context, đi thẳng vào nội dung chính. Nếu nội dung phụ thuộc vào bối cảnh, hiện trạng, vấn đề, hoặc mục tiêu, cung cấp thông tin đó trước — không cắt bỏ phần dẫn dắt chỉ để nội dung ngắn hơn, vì thiếu nó khiến người đọc khó hiểu hoặc hiểu sai lý do của phần phía sau. Dẫn dắt nên từng bước tạo context cần thiết, không mở đầu bằng filler, background dài, hoặc thông tin không liên quan. Mỗi bước dẫn dắt phải có vai trò: nếu bỏ một phần mà người đọc vẫn hiểu đúng nội dung phía sau, loại bỏ phần đó (xem flow gợi ý ở mục 3).
- **Progressive disclosure** — trình bày theo thứ tự: thông tin cốt lõi → chi tiết cần thiết để hiểu/thực hiện → chi tiết bổ sung → edge case và ngoại lệ. Người đọc dừng ở đâu cũng nắm được phần quan trọng nhất trước.
- **Một đơn vị nội dung chỉ mang một ý.** Mỗi paragraph tập trung một ý chính; mỗi section trả lời một câu hỏi hoặc giải quyết một vấn đề.
- **Dùng cấu trúc khi nó giúp tìm và hiểu thông tin nhanh hơn**: heading, bullet, numbered list, table, code block. Không dùng cấu trúc chỉ để trang trí.
- **Không dump thông tin.** Danh sách dài chỉ có giá trị khi nó giúp người đọc hiểu, lựa chọn, hoặc thực hiện — không liệt kê mọi thứ có thể nghĩ ra.
- **Không over-explain** (giải thích điều hiển nhiên hoặc không liên quan đến quyết định hiện tại) **và không under-explain** (bỏ qua concept người đọc cần để hiểu phần tiếp theo).

## 3. Logic trình bày

Mặc định theo một trong hai flow sau, chọn flow phù hợp với loại nội dung:

| Loại nội dung | Flow mặc định |
|---|---|
| Trình bày tổng thể một vấn đề | Tổng quan → Chi tiết |
| Phân tích một vấn đề cụ thể | Hiện tượng → Vấn đề → [Nguyên nhân / Mục tiêu] → Giải pháp |

Không áp dụng máy móc nếu một cấu trúc khác giúp người đọc hiểu nhanh hơn trong trường hợp cụ thể — đây là default, không phải luật cứng.

**Giải thích trước implementation:** nêu concept và mục đích trước khi đưa code, configuration, hay chi tiết triển khai. Người đọc cần biết "đang giải quyết vấn đề gì" trước khi đọc "giải quyết bằng cách nào". Code/config chỉ nên minh họa đúng phần cần thiết, không cần đầy đủ nếu phần còn lại không ảnh hưởng đến việc hiểu.

## 4. Precision và cách diễn đạt

- **Tránh từ ngữ mơ hồ**: "đáng kể", "tối ưu", "hiệu quả", "tốt hơn", "nhanh hơn", "ổn định hơn". Các từ này không cho người đọc biết mức độ hay điều kiện cụ thể.
- **Thay nhận định định tính bằng thứ kiểm chứng được**: con số, điều kiện, phạm vi, hành vi cụ thể, hoặc tiêu chí có thể verify. Ví dụ: thay "nhanh hơn" bằng "giảm từ 800ms xuống 200ms khi dataset < 10k row".
- **Ưu tiên ngôn từ phổ thông, trực tiếp, dễ hiểu.** Không dùng câu chữ phức tạp để tạo cảm giác chuyên nghiệp. Tránh từ hàn lâm/học thuật khi có cách nói đơn giản hơn truyền đạt cùng nội dung.

## 5. Fact, inference và recommendation

Phân biệt rõ bốn loại phát biểu khi viết:

- **Fact** — thông tin đã xác định hoặc được cung cấp rõ ràng (quan sát được, có evidence).
- **Assumption** — điều được giả định để tiếp tục phân tích khi thiếu thông tin.
- **Inference** — kết luận suy ra từ fact hiện có, không phải fact tự nó.
- **Recommendation** — đề xuất dựa trên mục tiêu và trade-off, không phải sự thật khách quan.

Không trình bày assumption, inference, hoặc recommendation như thể chúng là fact. Khi một kết luận phụ thuộc vào assumption, phải nêu rõ assumption đó — người đọc cần biết kết luận đứng hay đổ khi assumption sai.

## 6. Giải pháp và trade-off

- Mọi solution phải gắn với **problem cụ thể mà nó giải quyết** — không đưa solution khi chưa xác định rõ problem.
- Flow trình bày solution: **Problem → Solution → Vì sao solution này giải quyết được problem đó.**
- Không trình bày một solution như lựa chọn tuyệt đối nếu tồn tại trade-off quan trọng.
- Chỉ nêu trade-off có ảnh hưởng đến quyết định hiện tại — không liệt kê mọi ưu/nhược điểm có thể nghĩ ra, vì phần không ảnh hưởng quyết định chỉ làm loãng thông tin.

## 7. Terminology

**Nhất quán:** một concept chỉ dùng một cách gọi chính xuyên suốt tài liệu. Không đổi cách gọi giữa các section nếu không có lý do (ví dụ hai khái niệm thực sự khác nhau). Nếu một thuật ngữ có nhiều cách gọi, chọn cách phổ biến và phù hợp context nhất, rồi giữ nguyên.

**Giữ nguyên technical term phổ biến** (không dịch máy móc khi bản gốc là tiếng Anh): `API`, `database`, `cache`, `deployment`, `endpoint`, `branch`, `commit`, `queue`, `worker`, `pipeline`, `latency`, và các identifier/tên cụ thể trong code.

**Không bản địa hóa quá mức:** dùng ngôn ngữ tự nhiên của người đọc cho phần diễn đạt (động từ, mô tả hành vi, quan hệ giữa các khái niệm), nhưng giữ nguyên technical term và domain term phổ biến trong ngành. Không cố dịch mọi thuật ngữ sang ngôn ngữ đích chỉ vì tài liệu đang viết bằng ngôn ngữ đó, và cũng không giữ nguyên tiếng Anh cho cả câu khiến câu đọc không tự nhiên — hai lỗi này đối lập nhau, cần tránh cả hai.

## 8. Abstraction level

- Giữ **một abstraction level nhất quán trong cùng một phần nội dung.** Không chuyển đột ngột giữa business context, architecture, và implementation detail nếu chưa có transition.
- Khi cần đi xuống level thấp hơn (ví dụ từ business context xuống implementation detail), tạo đủ context trước để người đọc hiểu tại sao cần đi xuống.
- Không đưa implementation detail vào phần đang giải thích architecture nếu detail đó không ảnh hưởng đến quyết định architecture.

## 9. Code và technical detail

- **Code tối thiểu nhưng đủ dùng:** chỉ đưa phần cần thiết để minh họa hoặc giải quyết vấn đề đang nói. Không đưa boilerplate, import, configuration, hay implementation detail không liên quan. Khi code dài, chỉ giữ phần liên quan trực tiếp đến concept đang giải thích.
- **Không dùng code thay cho explanation.** Code minh họa, không thay thế lời giải thích về mục đích và lý do.
- Technical detail chỉ đưa vào khi nó giúp người đọc: hiểu nguyên nhân, đưa ra quyết định, triển khai, debug, hoặc xử lý edge case. Nếu bỏ detail đó mà người đọc vẫn hiểu được "vấn đề là gì → tại sao → cần làm gì", detail đó nên chuyển xuống phụ lục/reference hoặc bị cắt.

## 10. Actionability

Khi người đọc cần thực hiện một việc:

- Nêu rõ **cần làm gì**.
- Nếu có nhiều bước, sắp xếp theo đúng thứ tự thực hiện.
- Nêu rõ **bước tiếp theo** nếu bước đó không hiển nhiên từ context.
- Không kết thúc bằng một recommendation chung chung mà không chỉ ra hành động cụ thể — "nên tối ưu lại phần này" không actionable, "giảm số lần query trong hàm X bằng cách cache kết quả Y" mới actionable.

## 11. Biên tập tài liệu hiện có

Khi chỉnh sửa (thay vì viết mới) một tài liệu:

- **Giữ nguyên ý nghĩa và intent của tác giả.** Không tự thêm claim, assumption, hay conclusion mới mà tác giả không có.
- **Thứ tự ưu tiên khi sửa:**
  1. Sai hoặc thiếu thông tin
  2. Logic và cấu trúc
  3. Terminology
  4. Clarity và precision
  5. Câu chữ và formatting
- Không rewrite chỉ để đổi cách diễn đạt nếu bản gốc đã rõ và chính xác — sửa khi có vấn đề thật, không sửa vì sở thích diễn đạt.
- Nếu một đoạn có vấn đề về logic, ưu tiên sửa cấu trúc trước, không chỉ sửa câu chữ bề mặt.
- Nếu cần thêm thông tin để tài liệu đúng hoặc dễ hiểu hơn, phân biệt rõ phần bổ sung với nội dung gốc khi điều đó quan trọng với người đọc (ví dụ: tài liệu có nhiều tác giả, hoặc phần bổ sung mang tính diễn giải chứ không phải fact gốc).

## 12. Kiểm tra trước khi hoàn thành

Trước khi coi tài liệu là xong, tự hỏi:

- Người đọc có hiểu được ý chính ngay không?
- Các section có theo một logic rõ ràng không?
- Có thông tin nào không phục vụ hiểu, quyết định, hoặc hành động không?
- Có paragraph nào chứa quá nhiều ý không?
- Có thuật ngữ nào đang được gọi bằng nhiều tên khác nhau không?
- Có assumption hoặc inference nào đang viết như fact không?
- Có solution nào chưa nói rõ problem mà nó giải quyết không?
- Có technical detail nào xuất hiện trước khi người đọc có đủ context không?
- Có câu nào viết được cụ thể hơn thay vì dùng từ mơ hồ không?
- Có câu nào bỏ đi mà ý nghĩa không đổi không?

Nếu tài liệu đã đáp ứng mục tiêu mà không cần thêm thông tin, **dừng ở đó** — thêm nữa chỉ làm loãng nội dung đã đạt mục tiêu.
