# Tiêu chí viết User Story & Acceptance Criteria (draft để review)

## A. User Story

| # | Tiêu chí |
|---|---|
| U1 | Giữ nhãn `**User Story:**`, đặt ngay dưới tiêu đề requirement |
| U2 | Viết một câu tự nhiên theo ngôn ngữ tài liệu, gồm 3 phần: **actor + muốn gì + để đạt được gì**. Tài liệu không phải tiếng Anh thì không dùng khuôn "As a / I want to / so that" |
| U3 | Actor **luôn được ghi**, kể cả khi spec chỉ có một actor, dùng đúng tên persona trong `product.md` |
| U4 | Vế "muốn gì" viết ngắn. Nếu đã trùng ý với tiêu đề thì không diễn giải thêm |
| U5 | Vế "để…" (WHY) là bắt buộc. Nó nêu kết quả hoặc giá trị người dùng đạt được, không kể lại hành động |
| U6 | **Kiểm tra WHY:** gặp một case không có trong criteria, đọc vế WHY phải biết nên chọn hướng nào. Không biết thì viết lại |

## B. Acceptance Criteria

### Cấu trúc câu

| # | Tiêu chí |
|---|---|
| C1 | Mỗi criterion là một câu có 3 phần theo thứ tự: **điều kiện → chủ thể → kết quả**. Điều kiện đứng đầu câu. Criterion luôn đúng (không có điều kiện) thì bắt đầu bằng chủ thể |
| C2 | **Một điều kiện:** chỉ một sự kiện, hoặc một trạng thái, hoặc một lỗi, hoặc một cấu hình. Ngoại lệ duy nhất: sự kiện xảy ra trong một trạng thái được ghép thành "**KHI** [sự kiện] **TRONG LÚC** [trạng thái]" |
| C3 | **Một chủ thể** |
| C4 | **Một kết quả**, tức một điều kiểm tra được trong một lần test. Các chi tiết của cùng một kết quả được gộp, ví dụ danh sách mục menu theo thứ tự. Cần thao tác khác hoặc lần test khác thì tách thành criterion riêng |

### Điều kiện

| # | Tiêu chí |
|---|---|
| C5 | Mỗi loại điều kiện có **một từ đánh dấu riêng**, không dùng chung giữa các loại. Lỗi hoặc ngoại lệ luôn dùng từ của loại "Lỗi", kể cả khi lỗi xảy ra như một sự kiện |
| C6 | Từ đánh dấu đặt theo ngữ pháp tự nhiên của ngôn ngữ tài liệu: đầu, cuối hoặc bao hai đầu mệnh đề điều kiện |
| C7 | Điều kiện là **mệnh đề đầy đủ** (có chủ ngữ và vị ngữ), không chỉ là một tên gọi |
| C8 | Điều kiện mô tả ngắn được thì **ghi thẳng sự việc** (số đo, thao tác). Chỉ dùng thuật ngữ Glossary khi định nghĩa dài hoặc lặp lại nhiều lần |

Ví dụ từ đánh dấu cho tiếng Việt:

| Loại điều kiện | Từ đánh dấu |
|---|---|
| Sự kiện | **KHI** |
| Trạng thái | **TRONG LÚC** |
| Lỗi / ngoại lệ | **NẾU** |
| Cấu hình | **VỚI** |

### Chủ thể và thuật ngữ

| # | Tiêu chí |
|---|---|
| C9 | Chủ thể dùng đúng tên trong Glossary của spec, hoặc thuật ngữ trong `product.md`. Không dùng đại từ hay tên chung chung ("nó", "hệ thống", "màn hình") |
| C10 | Thuật ngữ mới đưa vào Glossary phải **tự giải nghĩa** bằng ngôn ngữ tài liệu: người đọc đoán gần đúng nghĩa mà không cần tra |

### Kết quả

| # | Tiêu chí |
|---|---|
| C11 | Kết quả **quan sát được**: điều người dùng thấy, hoặc trạng thái kiểm tra được. Không dùng tính từ cảm tính ("đúng", "hợp lý", "nhanh") nếu không kèm con số hoặc tiêu chí đo |
| C12 | Không dùng "PHẢI/SHALL", viết bằng động từ thường |
| C13 | Dẫn chiếu (GBR, Requirement khác) đặt cuối câu, trong ngoặc. Dẫn chiếu thay cho việc chép lại nội dung |

### Nhấn mạnh

| # | Tiêu chí |
|---|---|
| C14 | Từ đánh dấu điều kiện luôn **VIẾT HOA và in đậm** |
| C15 | Mỗi criterion nhấn mạnh thêm **tối đa 2 từ**, chỉ những từ quyết định kết quả kiểm tra: phủ định hoặc giới hạn (**KHÔNG**, **CHỈ**), trạng thái đối lập (**ẨN**/**HIỆN**, **BẬT**/**TẮT**). Ngôn ngữ không có chữ hoa thì chỉ in đậm |

### Nhất quán

| # | Tiêu chí |
|---|---|
| C16 | Trước khi viết, đọc các `requirements.md` đã có cùng ngôn ngữ trong dự án và dùng lại từ đánh dấu của chúng. Chưa có tài liệu nào thì tự chọn theo C5–C6, rồi giữ cố định trong cả tài liệu |

### Ví dụ áp dụng

> **User Story:** Người dùng muốn mở Outline khi cần, để màn hình hẹp vẫn dành chỗ cho nội dung.
>
> 1. **TRONG LÚC** màn hình rộng ≤ 960px, Outline mặc định **ĐÓNG**.
> 2. **KHI** người dùng mở Outline **TRONG LÚC** màn hình rộng ≤ 960px, Outline nổi đè lên nội dung kèm lớp nền mờ, vùng Document **KHÔNG** dịch chuyển.
> 3. **KHI** người dùng chạm lớp nền mờ hoặc nhấn Esc, Outline đóng.

## C. Self-review với các yêu cầu cơ bản

| Yêu cầu cơ bản | Tiêu chí đáp ứng | Ghi chú |
|---|---|---|
| 1 điều kiện, 1 chủ thể, 1 kết quả quan sát được | C2, C3, C4, C11 | Đạt. C2 và C4 nới lỏng yêu cầu gốc, đã chốt ở D1–D2 |
| Phân biệt loại điều kiện | C5, C6, C7 | Đạt. Criterion luôn đúng được nhận ra nhờ không có từ đánh dấu (C1) |
| Chủ thể đúng tên trong Glossary | C9, C10 | Đạt. Mở rộng sang thuật ngữ `product.md`, đã chốt ở D3 |
| Có WHY | U5, U6 | Đạt. U6 cho cách tự kiểm, tránh WHY viết cho có |
| Nhất quán: khuôn ở mức nội dung, điều kiện đứng đầu, từ đánh dấu theo ngữ pháp | C1, C5, C6, C16 | Đạt |

## D. Quyết định đã chốt

| # | Quyết định | Lý do |
|---|---|---|
| D1 | C2: cho phép ghép sự kiện với trạng thái | Tách "mở Outline" khỏi "màn hình hẹp" thì criterion sai nghĩa; về test vẫn là một lần thiết lập trạng thái + một thao tác |
| D2 | C4: "1 kết quả" = một lần kiểm tra | Tách nghĩa đen (8 mục menu → 8 criterion) làm tài liệu dài, khó đọc |
| D3 | C9: chủ thể lấy từ Glossary của spec và thuật ngữ `product.md` | Thuật ngữ chung (Outline, Workspace) nằm ở `product.md` |
| D4 | U3: actor luôn được ghi | Câu tiếng Việt tự nhiên cần chủ ngữ; bỏ actor thì câu bị cụt |
