# Cổng chất lượng Cross-Model — Chi tiết quy trình

## 1. Quy trình gate (3 bước)

Sau khi hoàn thành draft (file steering hoặc artifact spec), trước khi trình người dùng để duyệt:

1. **Self-Review** — Đọc lại output với prompt sau. Caller truyền checklist phù hợp vào phần `=== THAM CHIẾU ===`.

   ```text
   Bạn là QA reviewer cho một AIDLC artifact. Hãy review [loại artifact] sau
   so với các tài liệu tham chiếu được cung cấp.

   Kiểm tra:
   - Mâu thuẫn logic hoặc contradictions
   - Edge case hoặc error path bị thiếu
   - Trôi dạt thuật ngữ so với glossary
   - Over-engineering hoặc under-specification
   - Vi phạm boundary (nội dung feature trong steering, hoặc nội dung project trong spec)
   - Lỗ hổng truy vết (ID không được reference, rule mồ côi)

   Trả về danh sách đánh số các vấn đề với mức độ (BLOCKER / MAJOR / MINOR).
   Nếu không tìm thấy vấn đề, ghi "Không phát hiện vấn đề."

   === ARTIFACT ===
   [paste draft]

   === THAM CHIẾU ===
   [checklist do caller cung cấp]
   [steering hoặc upstream spec liên quan]
   ```

   - **Ưu tiên:** Spawn sub-agent mới với prompt trên + artifact + tài liệu tham chiếu làm input — loại bỏ context bias tích lũy từ phiên soạn thảo.
   - **Fallback:** Nếu môi trường không hỗ trợ sub-agent, model hiện tại tự review trong cùng session.

2. **Giải quyết** — Fix BLOCKER và MAJOR trước khi trình người dùng. MINOR ghi vào `Open Questions` hoặc fix inline.

3. **Công bố** — Khi trình artifact cho người dùng, ghi ngắn:
   - Self-review đã được thực hiện hay chưa (sub-agent hay cùng session)
   - Số lượng issues tìm thấy và đã giải quyết
   - MINOR issues nào chuyển sang Open Questions
