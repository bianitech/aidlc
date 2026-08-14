# Cổng chất lượng Cross-Model — Chi tiết quy trình

## 1. Quy trình gate (4 bước)

Sau khi hoàn thành draft (file steering hoặc artifact spec), trước khi trình người dùng để duyệt:

1. **Self-Review** — Model soạn thảo đọc lại output theo checklist tại `references/spec-quality-checklist.md` (artifact spec) hoặc `references/steering-quality-checklist.md` (artifact steering).

2. **Cross-Model Review** — Paste draft vào model AI khác (hoặc session mới) với prompt template sau:

   ```text
   Bạn là QA reviewer cho một AIDLC artifact. Hãy review [loại artifact] sau
   so với [steering/requirements/design] được cung cấp.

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
   [paste steering hoặc upstream spec]
   ```

3. **Giải quyết** — Fix BLOCKER và MAJOR trước khi trình người dùng. MINOR ghi vào `Open Questions` hoặc fix inline.

4. **Công bố** — Khi trình artifact cho người dùng, ghi ngắn:
   - Cross-model review đã được thực hiện hay chưa
   - Số lượng issues tìm thấy và đã giải quyết
   - MINOR issues nào chuyển sang Open Questions

## 2. Gợi ý ghép cặp model

| Model soạn thảo | Model review gợi ý | Ưu điểm |
| --- | --- | --- |
| Claude | GPT-4o / Gemini | Reasoning pattern khác, bắt assumption khác |
| GPT-4o | Claude / Gemini | Mạnh về kiểm tra tính nhất quán logic |
| Gemini | Claude / GPT-4o | Tốt trong phát hiện over-engineering |
| Bất kỳ model | Cùng model, session mới | Loại bỏ context bias từ phiên soạn thảo |

## 3. Phương án nhẹ (single-model)

Nếu cross-model review không khả thi, dùng **session mới** của cùng model với review prompt ở trên. Vẫn loại bỏ được context bias tích lũy trong quá trình soạn thảo.
