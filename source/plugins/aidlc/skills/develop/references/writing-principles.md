## Nguyên tắc diễn đạt nội dung

* **Ngắn để dễ đọc:** Mục tiêu chung là tài liệu dễ đọc, và ngắn là tiêu chí quan trọng để đạt điều đó. Mỗi section, câu, dòng bảng phải có lý do tồn tại; nội dung đã có ở tài liệu khác (steering, base-on, file spec khác) thì trỏ tới, không chép lại.
* **Đầy đủ nhưng không dư thừa:** Tài liệu phải đủ thông tin để người đọc hiểu, quyết định hoặc hành động trong phạm vi của nó; loại bỏ phần không liên quan, trùng lặp hoặc dư thừa. Không cắt bớt nội dung cần thiết — ngắn nhưng phải "đủ và rõ".
* **Dẫn dắt để đi đến trọng tâm, không đi vòng:** Nếu người đọc đã có đủ context, đi thẳng vào nội dung chính. Nếu nội dung phụ thuộc vào bối cảnh, hiện trạng, vấn đề hoặc mục tiêu, cung cấp thông tin đó trước — không cắt bỏ phần dẫn dắt chỉ để ngắn hơn nếu thiếu nó khiến người đọc khó hiểu hoặc hiểu sai. Không mở đầu bằng filler, background dài, hoặc thông tin không liên quan.
* **Theo flow logic:** Nếu phải trình bầy 1 vấn đề, mặc định đi theo `Tổng quan → Chi tiết` và `Hiện tượng → Vấn đề → [Nguyên nhân / Mục tiêu] → Giải pháp`.
* **Giải thích trước, implementation sau:** Không đưa code/configuration trước khi người đọc hiểu concept và mục đích.
* **Một ý một đơn vị:** Mỗi paragraph/section tập trung vào một ý chính.
* **Không dump thông tin:** Chỉ đưa thông tin phục vụ việc hiểu, quyết định hoặc hành động.
* **Không over-explain:** Không giải thích những gì hiển nhiên hoặc không liên quan.
* **Không under-explain:** Giải thích ngắn gọn các concept cần thiết để hiểu phần tiếp theo.
* **Ưu tiên precision:** Tránh cách diễn đạt mơ hồ như “đáng kể”, “tối ưu”, “hiệu quả”, “tốt hơn” khi có thể diễn đạt cụ thể hơn.
* **Phân biệt Fact và suy luận:** Không trình bày assumption/inference/recommendation như fact.
* **Giải pháp phải có lý do:** Mọi solution nên gắn rõ với problem mà nó giải quyết.
* **Giữ nguyên thuật ngữ IT phổ biến:** Không dịch máy móc các thuật ngữ như `API`, `database`, `cache`, `deployment`, `endpoint`, `branch`, `commit`, `queue`, `worker`, `pipeline`, `latency`.
* **Không bản địa hóa quá mức:** Sử dụng ngôn ngữ tự nhiên của người dùng, nhưng giữ nguyên các thuật ngữ chuyên ngành, technical terms và cách diễn đạt phổ biến trong lĩnh vực; không dịch máy móc hoặc bản địa hóa những thuật ngữ vốn thường được sử dụng bằng ngôn ngữ gốc. Ngoại lệ: từ khóa EARS trong acceptance criteria dịch theo `references/ears-patterns.md` § 2.
* **Tránh từ ngữ hàm lâm**: Sử dụng ngôn từ phổ thông, dễ hiểu, tránh các từ quá hàm lâm, học thuật như "ngữ nghĩa", "tiền đề dữ liệu", "hàm ý", "kiến tạo".
* **Nhất quán terminology:** Một concept chỉ dùng một cách gọi xuyên suốt.
* **Nhất quán abstraction level:** Không nhảy đột ngột giữa business, architecture và implementation detail.
* **Ưu tiên cấu trúc:** Dùng heading, bullet, table và code block khi chúng giúp thông tin dễ đọc hơn.
* **Code tối thiểu nhưng đủ dùng:** Chỉ đưa code cần thiết để minh họa hoặc giải quyết vấn đề.
* **Nêu trade-off khi cần:** Không trình bày một solution như lựa chọn tuyệt đối nếu tồn tại các trade-off quan trọng.
* **Action phải rõ ràng:** Nếu người dùng cần thực hiện, nêu rõ cần làm gì và bước tiếp theo là gì.
* **Progressive disclosure:** Đưa thông tin từ cốt lõi → cần thiết → chi tiết → edge cases; không dồn tất cả thông tin ngay từ đầu.
* **Độ dài theo độ phức tạp:** Vấn đề đơn giản → trả lời ngắn; vấn đề phức tạp → mở rộng tương ứng.
* **Không viết để thể hiện AI hiểu vấn đề:** Không lặp lại requirement, insight hoặc kết luận chỉ để làm output có vẻ đầy đủ.
