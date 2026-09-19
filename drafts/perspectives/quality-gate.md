# Quality Gate Checklist

Kiểm tra nội bộ sau khi sinh xong toàn bộ test case (Phase 4).
Nếu phát hiện vấn đề → sửa trước khi output, không ghi kết quả vào file output.

---

## Coverage

- [ ] Coverage ≥ 95% — mỗi requirement có ≥ 1 test case
- [ ] 8 nhóm đã được xem xét — có case hoặc ghi rõ lý do bỏ qua:
  Navigation / Permission / UI / State-Flow / Logic / Performance / Security / Impact

## Method completeness

- [ ] Mỗi input field đã qua EP (invalid classes) + BVA (biên)
- [ ] Mỗi flow đã qua ST (basic + alternate + exception)

## Priority distribution

- [ ] P0 trong khoảng 10–15%
- [ ] P1 trong khoảng 30–40%
- [ ] P2 trong khoảng 30–40%
- [ ] P3 trong khoảng 10–15%

## Case quality

- [ ] Không có placeholder trong Test Data (cấm `{username}`, `{value}`, ...)
- [ ] Số Test Steps = Số Expected Results cho mỗi case
- [ ] Không có case trùng lặp semantic
- [ ] Mỗi case có đúng 1 mục đích rõ ràng
