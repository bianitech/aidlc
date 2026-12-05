# Requirements Criteria (nhúng vào khi soạn requirements.md)

> Áp dụng khi viết User Story và Acceptance Criteria trong `requirements.md`. Mục tiêu: tài liệu dễ đọc với người, đồng thời đủ chính xác để AI sinh test và code 1-1. Đây là tiêu chí nội dung, không phải pattern câu cứng: viết câu tự nhiên của ngôn ngữ tài liệu miễn đạt tiêu chí.

## 1. User Story

| # | Tiêu chí |
|---|---|
| U1 | Viết một câu tự nhiên theo ngôn ngữ tài liệu, gồm 3 phần: **actor + muốn gì + để đạt được gì**. Tài liệu không phải tiếng Anh thì không dùng khuôn "As a / I want to / so that" |
| U2 | Actor **luôn được ghi**, kể cả khi spec chỉ có một actor, dùng đúng tên persona trong `product.md` |
| U3 | Vế "muốn gì" viết ngắn. Nếu đã trùng ý với tiêu đề thì không diễn giải thêm |
| U4 | Vế "để…" (WHY) là bắt buộc. Nó nêu kết quả hoặc giá trị người dùng đạt được, không kể lại hành động |
| U5 | **Kiểm tra WHY:** gặp một case không có trong criteria, đọc vế WHY phải biết nên chọn hướng nào. Không biết thì viết lại |

## 2. Acceptance Criteria

### 2.1. Cấu trúc câu

| # | Tiêu chí |
|---|---|
| C1 | Mỗi criterion là một câu có 3 phần theo thứ tự: **điều kiện → chủ thể → kết quả**. Điều kiện đứng đầu câu. Criterion luôn đúng (không có điều kiện) thì bắt đầu bằng chủ thể |
| C2 | **Một điều kiện:** chỉ một sự kiện, hoặc một trạng thái, hoặc một lỗi, hoặc một cấu hình. Ngoại lệ duy nhất: sự kiện xảy ra trong một trạng thái được ghép thành "Khi [sự kiện] trong lúc [trạng thái]" |
| C3 | **Một chủ thể** |
| C4 | **Một kết quả**, tức một điều kiểm tra được trong một lần test. Các chi tiết của cùng một kết quả được gộp, ví dụ danh sách mục menu theo thứ tự. Cần thao tác khác hoặc lần test khác thì tách thành criterion riêng |

### 2.2. Điều kiện

| # | Tiêu chí |
|---|---|
| C5 | Mỗi loại điều kiện có **một từ đánh dấu riêng**, không dùng chung giữa các loại. Lỗi hoặc ngoại lệ luôn dùng từ của loại "Lỗi", kể cả khi lỗi xảy ra như một sự kiện |
| C6 | Từ đánh dấu đặt theo ngữ pháp tự nhiên của ngôn ngữ tài liệu: đầu, cuối hoặc bao hai đầu mệnh đề điều kiện |
| C7 | Điều kiện là **mệnh đề đầy đủ** (có chủ ngữ và vị ngữ), không chỉ là một tên gọi |
| C8 | Điều kiện mô tả ngắn được thì **ghi thẳng sự việc** (số đo, thao tác). Chỉ dùng thuật ngữ Glossary khi định nghĩa dài hoặc lặp lại nhiều lần |

Ví dụ từ đánh dấu cho tiếng Việt:

| Loại điều kiện | Từ đánh dấu |
|---|---|
| Sự kiện | Khi |
| Trạng thái | Trong lúc |
| Lỗi / ngoại lệ | Nếu |
| Cấu hình | Với |

### 2.3. Chủ thể và thuật ngữ

| # | Tiêu chí |
|---|---|
| C9 | Chủ thể dùng đúng tên trong Glossary của spec, hoặc thuật ngữ trong `product.md` (không phân biệt hoa/thường). Không dùng đại từ hay tên chung chung ("nó", "hệ thống", "màn hình") |
| C10 | Thuật ngữ mới đưa vào Glossary phải **tự giải nghĩa** bằng ngôn ngữ tài liệu: người đọc đoán gần đúng nghĩa mà không cần tra |

### 2.4. Kết quả

| # | Tiêu chí |
|---|---|
| C11 | Kết quả **quan sát được**: điều người dùng thấy, hoặc trạng thái kiểm tra được. Không dùng tính từ cảm tính ("đúng", "hợp lý", "nhanh") nếu không kèm con số hoặc tiêu chí đo |
| C12 | Không dùng "PHẢI/SHALL", viết bằng động từ thường |
| C13 | Dẫn chiếu (GBR, Requirement khác) đặt cuối câu, trong ngoặc. Dẫn chiếu thay cho việc chép lại nội dung |

### 2.5. Nhấn mạnh

| # | Tiêu chí |
|---|---|
| C14 | Nhấn mạnh bằng **VIẾT HOA và in đậm**; ngôn ngữ không có chữ hoa thì chỉ in đậm |
| C15 | Mỗi cụm nhấn mạnh mang trọn **một đơn vị nghĩa** (một trạng thái, một thành phần, một giá trị…), không phải cả mệnh đề. Hai đơn vị nghĩa đứng cạnh nhau thì tách thành hai cụm, không gộp thành một cụm dài |
| C16 | **Chỉ nhấn mạnh trong phần kết quả.** Điều kiện (kể cả từ đánh dấu), chủ thể, từ nối và dẫn chiếu viết bình thường |
| C17 | Nhấn mạnh cụm mang thông tin phải kiểm tra, phân biệt kết quả này với hiện trạng hoặc kết quả khác: hành động / trạng thái kết quả (**ĐÓNG**, **NỔI ĐÈ**, **CUỘN TỚI**); hình thức, vị trí, thành phần (**NGĂN KÉO**, **MÉP TRÁI**, **NÚT ĐÓNG**); thông số định lượng: giá trị đo, số lượng, thời gian (**16PX**, **TỐI ĐA 3**, **5 GIÂY**); phủ định, mặc định, phạm vi (**KHÔNG BỊ ĐẨY**, **MẶC ĐỊNH**, **CHỈ**, **DUY NHẤT**). Không nhấn mạnh từ mô tả phụ ("phía sau", "theo chiều ngang") hay động từ nối ("mở ra dạng") |
| C18 | **Mật độ:** mỗi criterion thường có 1–3 cụm nhấn mạnh. Có thể nhiều hơn khi mọi cụm đều là chi tiết phải kiểm tra của cùng một kết quả (C4) và đều qua phép thử C19; không bỏ nhấn mạnh thông tin cần kiểm tra chỉ để giữ số lượng. Dấu hiệu nhấn mạnh tràn lan, cần xem lại: phần nhấn mạnh dài hơn phần viết thường của kết quả; từ nối hoặc giới từ cũng được nhấn để nối các cụm thành mệnh đề; nhiều cụm nhấn mạnh thuộc các kết quả khác nhau (tách criterion theo C4) |
| C19 | **Phép thử:** chỉ đọc các cụm nhấn mạnh trong criterion phải nắm được điều cần kiểm tra; thiếu thì nhấn thêm. Bỏ nhấn mạnh một cụm mà vẫn nắm được thì cụm đó nhấn thừa |

### 2.6. Nhất quán

| # | Tiêu chí |
|---|---|
| C20 | Trước khi viết, đọc các `requirements.md` đã có cùng ngôn ngữ trong dự án và dùng lại từ đánh dấu của chúng. Chưa có tài liệu nào thì tự chọn theo C5–C6, rồi giữ cố định trong cả tài liệu |

### 2.7. Ví dụ áp dụng

> **User Story:** Người dùng muốn mở Outline khi cần, để màn hình hẹp vẫn dành chỗ cho nội dung.
>
> 1. Trong lúc viewport rộng ≤ 960px, Outline **MẶC ĐỊNH** **ĐÓNG**.
> 2. Khi người dùng mở Outline trong lúc viewport rộng ≤ 960px, Outline **NỔI ĐÈ** lên nội dung kèm **LỚP NỀN MỜ** phía sau, vùng Document **KHÔNG BỊ ĐẨY** sang bên.
> 3. Trong lúc viewport rộng ≤ 640px, Outline mở ra dạng **BẢNG NỔI**, **CĂN GIỮA** theo chiều ngang, mép trên cách Tab bar **16PX**, có **NÚT ĐÓNG** ở đầu bảng.
> 4. Khi người dùng chạm lớp nền mờ, Outline **ĐÓNG**.
> 5. Khi người dùng chạm nút đóng, Outline **ĐÓNG**.
> 6. Khi người dùng nhấn Esc, Outline **ĐÓNG**.

## 3. Gợi ý edge case

Với mỗi requirement, cân nhắc thêm criterion (thường là điều kiện loại Lỗi) cho các trường hợp sau nếu áp dụng — không bắt buộc thêm nếu component không có khả năng gặp case đó:

- Input rỗng, null, hoặc thiếu field bắt buộc
- Giá trị ở biên (min/max, độ dài tối đa, 0 item / N item)
- Thao tác thất bại giữa chừng (network lỗi, transaction rollback)
- Actor không có quyền truy cập thực hiện hành động
- Nhiều actor cùng tác động lên cùng dữ liệu (concurrent access)
- Collection/danh sách trống khi hiển thị
