## Tiêu chí cập nhật Business Rules (BR)

* BR phải mô tả **logic nghiệp vụ tổng quát**, có khả năng áp dụng cho nhiều event, flow hoặc Functional Requirement (FR).
* Không viết BR theo hướng gắn chặt với:

  * một event cụ thể;
  * một màn hình hoặc thao tác UI cụ thể;
  * một FR cụ thể;
  * một case hoặc một flow đơn lẻ.
* BR nên tập trung vào nguyên tắc, chính sách, điều kiện, giới hạn và quy tắc nghiệp vụ dùng chung.
* Nếu logic chỉ áp dụng cho một event, một flow hoặc một FR duy nhất, cân nhắc mô tả trực tiếp trong FR thay vì tạo BR riêng.
* Khi BR có liên quan đến FR, BR chỉ cần mô tả **nguyên tắc tổng quát**. Các case chi tiết, thời điểm áp dụng, trigger, flow xử lý và kết quả cụ thể phải được mô tả trong FR.
* FR có thể refer đến BR để thể hiện rằng chức năng đang tuân theo một business rule chung.
* Không đưa toàn bộ case chi tiết của các FR vào BR chỉ để tạo liên kết tham chiếu.

### Ví dụ

**Không nên viết BR quá gắn với một FR/event:**

```text
BR-017: Khi Fan liên kết Spotify lần đầu hoặc liên kết lại sau khi chủ động hủy liên kết thì thực hiện kiểm tra giới hạn. Không kiểm tra khi reconnect sau mất liên kết bị động.
```

**Nên viết BR ở mức tổng quát:**

```text
BR-017: Hệ thống chỉ thực hiện kiểm tra giới hạn đối với các trường hợp liên kết thuộc phạm vi kiểm soát giới hạn; các trường hợp được miễn kiểm tra phải được xác định trong từng flow chức năng.
```

**FR mô tả case chi tiết và refer đến BR:**

```text
FR-06: Kiểm tra giới hạn khi liên kết Spotify

- Khi Fan liên kết Spotify lần đầu, hệ thống thực hiện kiểm tra giới hạn.
- Khi Fan liên kết lại sau khi chủ động hủy liên kết, hệ thống thực hiện kiểm tra giới hạn.
- Khi Fan reconnect sau mất liên kết bị động, hệ thống không thực hiện kiểm tra giới hạn.
- Chức năng này tuân thủ nguyên tắc kiểm tra giới hạn tại BR-017.
```

### Quy tắc kiểm tra

Trước khi hoàn thành SRS, kiểm tra rằng:

* BR có thể áp dụng cho nhiều FR hoặc nhiều flow, trừ khi có lý do rõ ràng để giới hạn phạm vi.
* BR không chứa trigger hoặc event cụ thể của một FR.
* BR không liệt kê toàn bộ case chi tiết của từng FR.
* Các case chi tiết được mô tả tại FR và refer đến BR liên quan khi cần.
* Nếu BR chỉ mô tả một case duy nhất của một FR, cân nhắc loại bỏ BR và đưa nội dung đó trực tiếp vào FR.
* FR vẫn phải đủ rõ ràng để đọc độc lập; không chỉ viết “xử lý theo BR-xxx” mà không mô tả case và hành vi cụ thể.
* Không tạo BR chỉ nhằm mục đích có một mã reference; BR phải đại diện cho một nguyên tắc nghiệp vụ có tính tổng quát.
