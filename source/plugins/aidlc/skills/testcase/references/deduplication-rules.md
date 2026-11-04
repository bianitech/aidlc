# Deduplication Rules

Áp dụng trước khi xuất test case cuối cùng.

---

## Phát hiện trùng lặp

Hai case được coi là **trùng** khi **tất cả** yếu tố sau giống nhau:

- Module/feature
- Role/permission context
- Preconditions
- Action under test
- Input category (loại input, không phải giá trị cụ thể)
- Expected result

**Khác lời diễn đạt ≠ khác test case.**

---

## Merge Similar Cases

Khi nhiều case test cùng behavior, chỉ khác giá trị cụ thể → gộp thành 1 case, liệt kê nhiều giá trị trong Test Data.

### Ví dụ

❌ **Trùng — 3 case riêng:**
```
TC-01: Verify invalid email "abc" is rejected
TC-02: Verify invalid email "abc@" is rejected
TC-03: Verify invalid email "abc.com" is rejected
```

✅ **Đúng — 1 case gộp:**
```
TC-01: Verify invalid email format is rejected
Test Data: "abc", "abc@", "abc.com"
```

---

## Giữ riêng (KHÔNG merge)

Giữ case riêng khi **bất kỳ** yếu tố sau khác biệt có ý nghĩa:

| Yếu tố khác | Lý do | Ví dụ |
|--------------|-------|-------|
| Role/permission | Behavior khác theo quyền | Admin xoá vs User xoá |
| Workflow stage | Logic xử lý khác | Xoá Draft vs xoá Approved |
| Validation rule | Error message khác | Email trống → "Required" vs sai format → "Invalid" |
| Error message | Cần verify từng message | |
| Business risk/severity | Impact khác | Sai tiền (Critical) vs sai label (Minor) |
| UI vs Backend validation | 2 lớp kiểm tra | Frontend block vs Backend 400 |
| Outcome | Hậu quả khác | Submit OK vs Submit bị reject |

---

## State Variant Dedup

### Nguyên tắc

Nếu 1 business rule đã được verify bởi 1 test case cụ thể, **không** tạo thêm variant chỉ khác trạng thái dữ liệu ban đầu mà verify cùng mục tiêu.

### Tiêu chí phán đoán

**Hỏi: "Test case mới verify CÁI GÌ khác so với case đã có?"**
- Nếu trả lời được (verify behavior/rule khác) → GIỮ
- Nếu không trả lời được (cùng verify 1 rule, chỉ khác data setup) → LOẠI

### Ví dụ

✅ Đã có:
```
TC-01: Verify system report shows [System] tag
TC-02: Verify custom report does NOT show [System] tag
```

❌ Không cần thêm:
```
TC-03: Verify when only custom reports exist, no [System] tag shown
TC-04: Verify after adding new system report, [System] tag auto-appears
TC-05: Verify after deleting system report, custom report still has no tag
```
→ TC-03/04/05 verify cùng rule như TC-01/02, chỉ khác initial data state.

---

## Scene Modifier Dedup

### Nguyên tắc

Không tạo case mới bằng cách thêm "khi đồng thời", "khi hỗn hợp", "khi cùng tồn tại" vào case đã có, nếu verify cùng mục tiêu.

### Ví dụ

✅ Đã có:
```
TC-01: Verify system reports sort above custom reports
```

❌ Không cần thêm:
```
TC-02: Verify sort order correct when system and custom reports coexist
```
→ "coexist" chính là precondition ngầm của TC-01. Cùng assertion.

### Tiêu chí

Bỏ modifier ("đồng thời", "hỗn hợp", "cùng tồn tại") → nếu 2 case có core assertion giống nhau → merge, giữ case diễn đạt rõ hơn.

---

## Quality Check cho mỗi case còn lại

Sau dedup, mỗi case phải pass 5 câu hỏi:

1. **Cover cái gì?** — Requirement/business rule/risk nào?
2. **Execute được không?** — Steps rõ ràng, không cần đoán?
3. **Verify được không?** — Expected result cụ thể, observable?
4. **Unique không?** — Không case nào khác đã chứng minh cùng behavior?
5. **Fail có giá trị không?** — Nếu case fail, thông tin có giúp isolate bug?
