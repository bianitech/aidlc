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