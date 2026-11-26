# Tạo tài liệu với AI

Tài liệu này mô tả quy trình gen tài liệu với AI.

## Tổng quan quy trình

```mermaid
flowchart TD
    A[Bước 1: Xác định mục đích tài liệu] --> B[Bước 2: Viết dàn ý]
    B --> D[Bước 3: Viết yêu cầu cách viết cho AI]
    D --> C{Leader / BrSE review dàn ý + yêu cầu cách viết}
    C -- Cần sửa --> B
    C -- OK --> E[AI gen tài liệu]
    E --> F[Bước 4: Review / biên tập lại nội dung]
    F -- Chưa đạt --> E
    F -- Đạt --> G[Hoàn thành]
```

## 1. Xác định mục đích tài liệu

- Tài liệu dùng để làm gì, phục vụ việc gì.
- Ai sẽ đọc tài liệu.

## 2. Xác định dàn ý — do con người viết

Người tạo tự viết dàn ý. Dàn ý và yêu cầu cách viết (bước 3) phải gửi leader / BrSE review **trước** rồi mới cho AI gen.

Dàn ý tối thiểu phải có:

```
1. Mục lục — để người đọc nắm được kiến trúc tài liệu trước khi đọc
2. Tổng quát — tóm tắt tài liệu: nói về gì, giải quyết vấn đề gì, tại sao cần trao đổi, chi tiết về nó
...
N. Phụ lục — nếu cần
```

Mỗi mục phải ghi rõ giới hạn độ dài (ký tự | từ | câu | dòng). Yêu cầu AI không viết ngoài scope. Nếu AI viết dài đến mức chính người tạo cũng không đọc hết thì reviewer và khách hàng cũng không muốn đọc.

## 3. Yêu cầu về cách viết cho AI

Gửi leader / BrSE review cùng dàn ý trước khi cho AI gen. Tối thiểu gồm:

1. **Yêu cầu về diễn đạt.**
2. **Yêu cầu về nội dung.** Quan trọng: không bổ sung nội dung mở rộng, trừ khi người đọc không nắm được nội dung đó sẽ gây ảnh hưởng nghiêm trọng.
3. **Đối tượng viết, đối tượng đọc.** Quan trọng — giúp AI viết nội dung phù hợp hơn.
4. **Hiểu biết của người đọc** (biết gì, không biết gì) — giúp tài liệu dễ đọc hơn với người tiếp nhận.

## 4. Review / biên tập lại nội dung

Người tạo phải nắm được nội dung tài liệu như thể chính mình viết ra.

---

## Ví dụ dàn ý

Report đánh giá một dịch vụ bên thứ ba (`{Service X}`) sau POC.

```text
Mục lục

1. Tổng quan
VD: Đây là report đánh giá {Service X} sau khi team thực hiện POC. Đánh giá dựa trên xxx mẫu ...

2. Yêu cầu của khách hàng đối với {Service X}
VD:
- Yêu cầu 1: ...
- Yêu cầu 2: ...
- ...

3. Đánh giá {Service X}

a. Tính năng {Service X} hỗ trợ:
- Tính năng A: {đánh giá ngắn, refer đến example}
- Tính năng B: ...
- ...

b. Tính năng {Service X} không hỗ trợ:
- Tính năng C: {giải pháp — mô tả ngắn, chi tiết viết ở mục riêng}
- Tính năng D: ...
- ...

c. Các hạn chế

4. Flow xử lý
Dùng mermaid chart mô tả flow xử lý 1 request với {Service X}.
Mục đích: biết thứ tự các bước, biết hệ thống của mình chịu trách nhiệm gì, {Service X} chịu trách nhiệm gì.

5. Chi phí
- Mô tả sơ qua cách tính — tối đa 2 dòng.
- Chi phí cho 1 đơn vị sử dụng điển hình (VD: 1 request, 1 trang, 1,000 user).
- Không cần so sánh tăng giảm.

6. Bảng so sánh kết quả giữa giải pháp hiện tại và {Service X}
Refer đến file Excel.

Yêu cầu về nội dung
- Viết mạch lạc, xúc tích. Không bổ sung nội dung mở rộng, trừ khi người đọc không nắm được nội dung đó sẽ gây ảnh hưởng nghiêm trọng.
- Trình bày tiếng Việt: ngôn ngữ tự nhiên, dùng từ vựng phổ biến — không chế ra từ mới lạ.
- Tài liệu viết từ góc nhìn của developer; người đọc là BrSE, khách hàng.
- Người đọc biết: kiến thức kỹ thuật cơ bản.
- Người đọc không biết: coding chuyên sâu.
```
