Navigation (nếu có)
Permision (Authentication và Authorization) (Nếu có)
UI (nêu có)
    Elemement
        - Type: label / input text / ...
        - text / Default value
        - Style (các tiêu chí design VS: color, border, ...) (nếu có)
        - State: enabled / disabled / readonly / loading / selected / focused (nếu có)
        - Animation (nếu có)
        - Điều kiện hiển thị (nếu có)
        - Hint / tooltip (nếu có)
        - Danh sách datalist (nếu có) (VD: select box)
        - Responsive / layout theo kích thước màn hình (nếu có)

Logic (thường cần thao tác VD: Nhập dữ liệu vào các input) (case test input API sẽ viết ở đây)
    Case invalid
        Với mỗi input có các case sau
            + Case invalid general (nếu có) (VD: không nhập field required, nhập sai kiểu dữ liệu, ...)
            + Case biên invalid (nếu có) (VD: max + 1, min - 1, ...)
            + Case exception  (nêu có) (VD: nhập 0 cho input mẫu số, các truòng hợp mà requiment nói là value đó sẽ gây lỗi, ...)

            Expect result thường là các message invalid hoặc các biểu hiện lỗi theo SRS.
            Nếu có nhiều bước thì 1 case sẽ mô toàn hoàn chỉnh flow, Step test, Expect result sẽ mô tả từng bước

    Case error
        Các case sẽ gây ra lỗi hoặc dẫn đến hiện tượng chặn / block luồng (khác lỗi invalid)
        VD:
        - Sai thứ tự thao tác
        - Timeout / mất kết nối giữa flow (nếu có)
        - Refresh / Back giữa chừng (nếu có)
        - Thao tác đồng thời / duplicate request (nếu có)
        ...

    State Flow (nếu có)
        - Kiểm tra trạng thái trước / sau mỗi thao tác
        - Kiểm tra các transition giữa các trạng thái
        - Kiểm tra việc giữ / reset dữ liệu khi chuyển trạng thái hoặc quay lại bước trước

    Happy case
        Nhập cho toàn bộ các input trong 1 case. Số lượng case bằng tích số lượng các trường hợp value case đúng của các input.
        VD: có 3 input, mỗi input chỉ có 1 đại diện value đúng => 1 * 1 * 1 = 1 casse
            Nếu Input01 có 2 đại diện case đúng: đại diện 1 từ 0->100; đại diện là là trường hợp case đúng đặc biệt 200; 2 case biên đúng 0, 100 => số happy case logic 4 * 1 * 1 = 4;

            Expect result sẽ check ở màn hình kết quả > DB (hoặc các resource liên quan) tuỳ scope test.
            Nếu có nhiều bước thì 1 happy case sẽ mô toàn hoàn chỉnh flow, Step test, Expect result sẽ mô tả từng bước
            Vơi những case chỉ thay đổi value 1 field các field còn lại không thay đổi thì chỉ nên nói điều chỉnh value field nào thôi

Performance (nếu có)
Security (nếu có)
Impact (nếu có)

---

Update lại drafts\testcase-reference-flow-proposal.md theo drafts\testcase.md
Hoàn thiện các file
- Danh sách các case biên thường gặp của tường loại
- Danh sách các case invalid general của từng loại input (text, number, ...) không bao gồm case biên
- Danh sách các case cần test đề xuất / thường gặp cho các mục Navigation, Permision, Performance, Security, Impact
Show less

Phase 1 tạo test case:

Test case sẽ được tạo theo các hạng mục theo thứ tự trên

Navigation, Permission, UI, Performance, Security, Impact sẽ được AI agent gen dựa vào requiremeny + Suggestion file

Phần Case invalid general | Case exception | Case error sẽ dựa vào
- Danh sách suggetion các case invalid của từng loại input (text, number, ...)
- method EG

Phần Case biên invalid sẽ dựa vào
- Danh sách các case biên thường gặp của tường loại
- method VBA

State Flow sẽ dựa vào method ST

Happy case sẽ dựa vào EP

Phase 2 Priority Assignment
dự vào test-priority.md gán priority cho tất cả cases đã sinh

PHASE 3 Deduplication
  dựa vào deduplication-rules.md pass qua toàn bộ cases — merge/loại trùng

Phase 4 quaility gate checklist
