# Chiến lược phân tích phạm vi ảnh hưởng (tối ưu token)

> Mục tiêu: xác định phạm vi ảnh hưởng **chính xác đủ dùng** mà không quét toàn bộ source code. Nguyên tắc cốt lõi: **Search, don't read** — dùng `git diff` và `grep` (chỉ trả về path + dòng khớp) thay vì đọc nguyên file. Chỉ đọc đầy đủ một file khi thật sự cần phán đoán ở ranh giới rủi ro cao.

---

## Nguyên tắc

1. **Diff là nguồn sự thật, không đọc lại cả file.** Cái đã thay đổi nằm trong diff — đó là điểm bắt đầu duy nhất. Không đọc toàn bộ file chỉ để biết dòng nào đổi.
2. **Chỉ "public surface" mới lan ra ngoài.** Thay đổi biến local, logic bên trong một hàm private → không ảnh hưởng downstream. Chỉ symbol public (hàm/class exported, API route, DB table, event, config key) mới có thể ảnh hưởng nơi khác.
3. **Trace 1 hop, không đệ quy toàn bộ.** Tìm nơi gọi trực tiếp symbol đã đổi là đủ. Chỉ đi tiếp hop 2 khi hop 1 chạm vào shared service / boundary rủi ro cao.
4. **Có ngân sách.** Đặt trần số file đọc đầy đủ (mặc định ≤ 5). Nếu một symbol bị tham chiếu quá nhiều nơi (ví dụ > 20), báo "blast radius rộng" thay vì liệt kê hết.

---

## Quy trình 4 bước

### Bước 0 — Lấy diff (không đọc file)

Chọn nguồn diff theo trạng thái code đang review (ưu tiên `--stat` trước để nắm quy mô, rồi mới xem diff chi tiết):

- **Thay đổi chưa commit ở working directory** (trường hợp review local phổ biến nhất): `git diff` (unstaged) và `git diff --staged` (đã stage). Gộp cả hai để không bỏ sót.
- **So với một base rõ ràng** (feature branch, chưa cần mở MR/PR): `git diff <base>...<head>` — ví dụ `git diff main...HEAD`. Nếu vừa code xong và có cả commit lẫn thay đổi chưa commit, gộp thêm `git diff`/`git diff --staged` để không bỏ sót.
- **Không xác định được base**: hỏi người dùng base cần so, hoặc mặc định so với nhánh chính (`main`/`master`) nếu suy ra được.
- **Không có git** (review code lẻ): dùng danh sách file trong scope người dùng cung cấp.

### Bước 1 — Trích "public surface" đã thay đổi

Chỉ nhìn trong diff, liệt kê những thứ có thể lan ra ngoài:

| Loại | Dấu hiệu trong diff |
|------|--------------------|
| Hàm/method public đổi signature | dòng `+`/`-` ở khai báo hàm exported/public |
| Class/type/interface exported đổi | thêm/bớt field, đổi kiểu |
| API endpoint | route definition mới/sửa (path, method, request/response) |
| DB schema | file migration mới, đổi cột/bảng/index/constraint |
| Event / message / queue | tên event, topic, payload đổi |
| Config / env / constant public | key mới/đổi/xóa |

Nếu **không có** thay đổi public surface nào (chỉ sửa nội bộ hàm) → phạm vi ảnh hưởng chỉ gói trong các file trực tiếp. **Dừng ở đây**, ghi rõ "không có thay đổi public surface" và bỏ qua Bước 2–3.

### Bước 2 — Trace downstream bằng grep (không đọc file)

Với mỗi symbol public đã đổi ở Bước 1, grep tên symbol trên codebase:

- Dùng `output_mode: "files_with_matches"` (hoặc `count`) trước để đếm/liệt kê file tham chiếu — rẻ nhất.
- Loại trừ chính file đã đổi và file test khi cần bức tranh production.

Heuristic:
- Symbol có tên đặc trưng (ví dụ `calculateInvoiceTax`) → grep thẳng, kết quả sạch.
- Symbol tên chung chung (ví dụ `handle`, `data`, `get`) → thu hẹp bằng cách grep kèm namespace/prefix, hoặc grep import path của module thay vì tên hàm.

### Bước 3 — Đọc đầy đủ chỉ khi cần phán đoán

Chỉ đọc nguyên một file khi cả hai điều kiện đúng:
- Grep cho kết quả **mơ hồ** (không rõ đây có phải usage thật hay trùng tên), **và**
- File đó ở **ranh giới rủi ro cao** (shared service, module cross-team, code liên quan tiền/quyền/bảo mật).

Trong ngân sách ≤ 5 file. Vượt trần → báo "cần dev xác nhận thủ công" cho phần còn lại.

---

## Điền report: từ kết quả grep → tên màn hình / endpoint

Phạm vi ảnh hưởng phải ở mức **tên chức năng / màn hình / endpoint** — không liệt kê file, class, hay module.

### Xác định tên màn hình / chức năng (App/Web)

Từ danh sách file tham chiếu (Bước 2), suy ra tên màn hình theo thứ tự ưu tiên:

1. **Tên file/component**: `ProductListPage.tsx` → "Màn hình danh sách sản phẩm", `AddProductForm.tsx` → "Màn hình thêm sản phẩm". Dùng tên file để suy, không cần đọc nội dung.
2. **File router** (nếu cần xác nhận): grep tên component trong router file để tìm route path, từ đó suy tên màn hình. Chỉ làm khi tên file không đủ rõ.
3. **Không xác định được**: ghi "(chưa rõ — dev cần xác nhận)".

### Xác định endpoint & logic (API)

Lấy trực tiếp từ Bước 1 (route definition trong diff). Ghi dạng "`METHOD /path` — mô tả logic bị ảnh hưởng". Ghi rõ breaking hay non-breaking:
- Breaking: xóa/đổi kiểu tham số, đổi response shape, xóa field
- Non-breaking: chỉ thêm field optional

### Ghi cột "Nguyên nhân"

Cột Nguyên nhân ghi lại **chuỗi suy luận** dẫn đến kết luận ảnh hưởng — để dev và tech lead có thể verify hoặc bác bỏ. Format:

> "Do `{symbol thay đổi}` đang được `{màn hình / endpoint / service}` sử dụng"

Ví dụ:
- "Do update hàm `validateProductId` đang được màn hình Thêm sản phẩm và Sửa sản phẩm cùng gọi"
- "Do thay đổi response shape của `ProductService.create` — `POST /api/products` phụ thuộc trực tiếp"
- "Do migration xóa cột `legacy_sku` — bảng `products` đang có data ở cột này"

Nếu không chắc chuỗi suy luận → ghi "(chưa rõ — dev cần xác nhận)" thay vì bịa.

### DB và Cross-team / Cross-service

- **Thay đổi DB**: lấy từ file migration / schema trong diff (Bước 1). Không cần quét DB.
- **Cross-team / cross-service**: nếu downstream (Bước 2) chạm vào thư mục/module của team khác, shared library, hoặc API client gọi service ngoài → đánh dấu. Nếu không chắc ranh giới team → ghi "(chưa rõ — dev cần xác nhận)".

---

## Khi nào ghi "(chưa rõ — dev cần xác nhận)"

Thà báo không chắc còn hơn quét thêm hàng chục file để chắc chắn. Ghi nhãn này khi:
- Symbol tên quá chung, grep nhiễu, không đáng bỏ token lọc thủ công.
- Vượt ngân sách file đọc.
- Tên file/component không đủ rõ để suy tên màn hình.
- Ranh giới team/service không xác định được từ cấu trúc thư mục.

Đây không phải thất bại — dev sẽ xác nhận lại toàn bộ phạm vi ở Step 2.
