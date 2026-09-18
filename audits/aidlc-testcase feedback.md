1. Các case test UI nên hợp vào 1, phần kết quả mong muốn liệt kê từng case check UI, label, ...
2. Các case test 1 hành vi dẫn đến hàng loạt ảnh hưởng ràng buộc chắc chặt chẽ với nhau, là 1 phần của hành vi lớn thì đừng tác ra. VD. check radio A thì select, radio B bị unselect thì không tách ra thành 2 test case.

1.  選曲リスト, 開催前公開, 終了後公開 cần chú thích tiếng việt đi cùng để tester Viêt nam dễ hiểu. Tương tự với các nội dung tiếng nhật khác.
2. TC-PM-007 chỉ là 1 phần của TC-PM-021. Bỏ TC-PM-007.
2.1 Các case check kết quả quan trọng như TC-PM-007 không nên hợp vào 1.
3. [Popup LP tương lai] = 1 pop up để hiện thị thông tin lp playlist (title, desc, starttime~endtime, danh sách bài hát). FR-02 nói rằng pop LP tương lai vẫn được bật lên, hiển thị title, desc, starttime~endtime. Ẩn danh sách bài hát. Bạn viết "LP vẫn hiển thị trong danh sách (FR-02)" rất khó hiểu
4. ```- **LP Detail trên Android**: chỉ phục vụ fan (fan view). Không có quick edit button và các chức năng quản lý LP trên màn này.``` Nằm ngoài scope test. Đây là lưu ý cho bạn thôi. testcace này chỉ tập trung cho SRS public mode
5. Bỏ các từ khoá chuyên môn khó hiểu. VD "mutual exclusion" hẵy viết thẳng ý nghĩa của nó.
6. Thông tin account không chính xác. Tester mới biết thông tin account nghệ sĩ, fan là gì. Bạn không đưa vào data test như dữ liệu đúng.
7. TC-PM-024, TC-PM-025 là không có căn cứ. bỏ test case này đi
8. TC-PM-014 là sai. Màn hình edit vẫn mở. chỉ có input public mode bị disable thôi.
9. Đừng viết time tuyệt đối "2026-09-25 18:45:00 JST" hãy nói lấy thời điểm hiện tại + XX phút.
10. TC-PM-016 hợp nhất với testcase check time quá hạn
11. Bỏ TC-PM-017, TC-PM-019, TC-PM-020 vì nó là case test của backend, không phải của app.
12. TC-PM-018 ngoài scope
13. `TC-PM-023: Tab 選曲リスト ẩn realtime khi broadcast chuyển STARTING SOON → NOW ON AIR` đọc rất khó hiểu và không tự nhiên. hãy sủa thành `TC-PM-023: Tab 選曲リスト ẩn ngay khi broadcast chuyển STARTING SOON → NOW ON AIR`.
14. Hãy viết nội dung 1 cách tự nhiên, dễ đọc, dễ hiểu.
15. `Edit LP pre-selects` -> `Edit LP đã có`
16. Tự suy ra các case không có trong SRS. VD: yêu cầu design app android match với style material trong khi không có tài liệu nào nói đến việc này.
17. Sai scope test. yêu cầu test android, iOS nhưng lại có những case yêu cầu tester test API thô.
login for

--
AI agent Phân tích root cause cảu các feedback trên
Dựa trên 17 điểm feedback, tôi xác định 6 nhóm root cause chính:

Root Cause 1 — Scope của test không được xác định rõ
Các issue liên quan: #11, #12, #17 (case backend/API trong app mobile), #16 (suy ra Android Material Design không có trong spec)

Vấn đề trong skill:

Phần "Mandatory Test Coverage Areas" liệt kê Response (API), Performance, Security như các nhóm luôn phải cover — nhưng không hỏi: "test layer này là gì?" Khi spec là mobile app (Android/iOS), AI không tự biết giới hạn phạm vi là "test từ UI ứng dụng," nên tự sinh ra case "POST /api/lp với body X" và "Kiểm tra DB lưu đúng." Cả hai đều nằm ngoài scope của app tester.

Skill không có hướng dẫn nào về việc xác định test layer (app UI / API / backend) từ context trước khi sinh case.

Root Cause 2 — Không có quy tắc gộp hành vi có side-effect
Các issue liên quan: #2 (radio A chọn → radio B bỏ chọn nên là 1 case), #1 (check UI nhiều element nên gộp 1 case), #10 (TC-PM-016 gộp với case check timeout)

Vấn đề trong skill:

references/deduplication-rules.md xử lý tốt các trường hợp "cùng behavior, khác giá trị" (ví dụ: nhiều format email invalid → gộp 1 case). Nhưng hoàn toàn thiếu quy tắc cho 2 tình huống:

Tightly coupled side effects: Khi 1 action tạo ra nhiều kết quả ràng buộc nhau (radio A select ↔ radio B deselect), đây là 1 hành vi duy nhất có 2 expected results — không phải 2 test case.

UI state inventory cases: Khi cần verify nhiều element hiển thị trên 1 màn hình (labels, icons, values, hints), AI sinh ra N case riêng lẻ thay vì 1 case với N expected results.

Root Cause 3 — Quality gate "không bịa" quá yếu
Các issue liên quan: #7 (TC-PM-024/025 không có căn cứ), #8 (TC-PM-014 sai — edit screen vẫn mở), #16 (suy ra material design)

Vấn đề trong skill:

Quality gate ghi: □ Không có test case "bịa" ngoài requirement — nhưng chỉ là checkbox đơn thuần, không có cơ chế enforcement. AI không được hướng dẫn phải truy xuất ngược từng case về requirement ID cụ thể trước khi xuất. Kết quả: AI tự suy diễn từ "kiến thức chung" (ví dụ: Android app → Material Design là best practice) thay vì chỉ test cái spec nói.

Đây cũng là lý do case TC-PM-014 bị sai: AI suy ra "edit screen đóng khi disable mode" thay vì đọc kỹ spec nói "chỉ input public mode bị disable, màn hình vẫn mở."

Root Cause 4 — Test data thời gian thiếu hướng dẫn
Các issue liên quan: #9 (viết "2026-09-25 18:45:00 JST" thay vì "thời điểm hiện tại + 30 phút")

Vấn đề trong skill:

Phần Test Data của Test Case Contract chỉ nói: "dữ liệu cụ thể, không placeholder." Điều này đúng cho input thông thường (email, username...) nhưng sai hướng dẫn cho time-based test data. Với timestamp, "cụ thể" thực ra nghĩa là relative relative ("T + 30 phút"), vì:

Absolute timestamp gây outdated test steps ngay sau khi viết xong
Tester không thể reproduce case nếu phải dùng đúng timestamp cũ
Root Cause 5 — Không có quy tắc về ngôn ngữ/từ ngữ trong nội dung test
Các issue liên quan: #3 (từ Nhật cần chú thích tiếng Việt), #5 (tránh từ chuyên môn như "mutual exclusion"), #13/#14 (dùng ngôn ngữ tự nhiên), #15 ("pre-selects" → "đã có")

Vấn đề trong skill:

Phần "Quy tắc viết" chỉ focus vào format (steps = expected count, no placeholder, title không mơ hồ). Hoàn toàn thiếu các quy tắc:

Dễ đọc: Người test không phải developer; mọi thuật ngữ kỹ thuật phải được diễn đạt bằng ngôn ngữ tự nhiên
Thuật ngữ ngoại ngữ: Khi spec có từ tiếng Nhật/Anh trong tên UI, phải kèm chú thích tiếng Việt
Ưu tiên tiếng Việt: Khi có thể diễn đạt bằng tiếng Việt tự nhiên, không dùng tiếng Anh
Root Cause 6 — Xử lý test data thực (tài khoản, credentials) chưa rõ
Các issue liên quan: #6 (thông tin tài khoản không chính xác — AI điền data test không hợp lệ thực tế)

Vấn đề trong skill:

Quality gate có □ Không có placeholder — nhưng khi AI không biết thông tin tài khoản test thực tế (username/password nghệ sĩ, fan), nó buộc phải điền gì đó. Skill không hướng dẫn: "Khi không có dữ liệu thực → ghi rõ loại tài khoản cần dùng (ví dụ: Tài khoản artist đã đăng ký) thay vì tự đặt giá trị."

--
Review Phân tích root cause
- Root Cause 5. Feedback này là của tester Viêt, tester có thể là Nhật, hàn ANh. Hãy lấy theo ngôn nghữ viêt testcase là ngôn ngữ ưu tiên
- Root Cause 6 mức độ nguyên trọng cao. không phải thấp. Nó dẫn đến dữ liệu test sai.