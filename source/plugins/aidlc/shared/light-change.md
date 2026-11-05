# AIDLC — Tiêu chí Light change

Thay đổi là **light change** khi thỏa **cả hai** nhóm dưới đây. Có bất kỳ điểm nào không thỏa → không phải light change.

**Bản chất thay đổi** (thay đổi thuộc loại thấp rủi ro):
- Chỉnh sửa text/copy, label, message, string literal không ảnh hưởng logic
- Config đơn lẻ, env var, constant không liên quan đến flow
- Rename thuần túy không thay đổi behavior
- Format/style, import order, linting auto-fix
- Thêm log hoặc comment giải thích, không đổi logic
- Hàm helper nhỏ isolated (< ~20 dòng), không có side effect

**Phạm vi ảnh hưởng** (không có rủi ro lan rộng):
- Không có thay đổi DB (schema, migration, query mới)
- Không có thay đổi API/interface public (endpoint, contract, event)
- Không ảnh hưởng luồng nghiệp vụ hiện có
- Không ảnh hưởng cross-module hoặc cross-service
- Phạm vi thay đổi ≤ 2 file và diff có nghĩa ≤ ~20 dòng (không tính blank line, import, format)

**Nguyên tắc phán đoán:** thay đổi **không thể gây bug cho người dùng** và **không ảnh hưởng luồng nghiệp vụ**. Không chắc → coi là không phải light change.
