# Agenda — Hướng dẫn quy trình AIDLC

> Mục tiêu buổi share: mọi người hiểu **tại sao có quy trình**, **4 phase chạy thế nào**, và **cách kích hoạt AI skill đúng cách**. Thời lượng gợi ý: ~45–60 phút.

---

## Phần 1 — Overview

- **Vấn đề (ví dụ):** Dự án có nhiều team nhỏ dùng chung phần lớn requirement, nhưng mỗi team có đặc thù kỹ thuật riêng (VD: mobile, backend). Một số tính năng khó auto test.
- **Giải pháp:** Tách repo requirement dùng chung, dùng multi-root workspace để nạp thư mục requirement chung vào workspace source code.

Các nội dung chính:
- Cách dự án triển khai AIDLC
    + Multi-root workspace: mở kèm `docs` + repo code để AI đọc chéo tài liệu ↔ code.
    + Chiến lược test
    + Cấu trúc thư mục
- Phase 1 → 4 chạy **tuần tự**: SRS → Test Case → Coding → Manual Test.
- 4 skill bắt buộc: `aidlc-spec`, `aidlc-testcase`, `aidlc-workflow`, `aidlc-review`.
- Tool được phép dùng có danh sách cố định — cần thêm phải xin quản lý.

> 💡 **Nhớ nhanh:** *"docs là trung tâm — các repo code đều phụ thuộc vào docs"*. Requirement/test case sống ở `docs`, code sống ở repo con.
> 💡 **Nhớ nhanh 4 phase:** *"Viết yêu cầu → Viết test → Code → Test tay"*.
> 💡 **Nhớ vai trò:** SRS (BrSE/Leader/Designer/Tester) → Test (Tester) → Code (Dev) → Manual (Tester).
---

## Phần 2 — Phase 1: Tạo SRS (`aidlc-spec`) (8')

- Khi nào dùng: nhận requirement mới / cập nhật SRS / convert draft (xlsx, pdf) → markdown.
- Input: mô tả nghiệp vụ (bắt buộc) + user roles + UI reference.
- Output: `docs/specs/{feature}/SRS.md` (và `BD.md` optional).
- Quality gate: **self-review** (điền `reviewer` + `reviewed-at` vào frontmatter) → **peer-review** (Leader/BrSE).

> 💡 **Nhớ nhanh:** *"SRS = cái gì & tại sao"*. Kích hoạt bằng keyword `SRS` hoặc gõ `/aidlc-spec`.
> ⚠️ **Lưu ý:** SRS viết tiếng Việt, thuật ngữ kỹ thuật giữ tiếng Anh. Cập nhật phải ghi version/ngày.

---

## Phần 3 — Phase 2: Tạo Test Case (`aidlc-testcase`) (8')

---

## Phần 4 — Phase 3: Coding (`aidlc-workflow` + `aidlc-review`) (12')

Thứ tự chuẩn: **Steering → Spec → Code → Review**.

- **6.1 Steering** — "hợp đồng" giúp AI nhất quán: `product.md`, `tech.md`, `structure.md`. Làm 1 lần khi setup / đổi kiến trúc lớn.
- **6.2 Spec & Task** — mỗi feature sinh `requirements.md` (cái gì), `design.md` (thế nào), `tasks.md` (thứ tự). AI dừng chờ xác nhận từng bước.
- **6.3 Review code** — 3 lượt: **AI review** (~26 tiêu chí) → **Dev self-review** (tick ≤10 mục) → **Peer review** (Lead, 2–4 câu hỏi). Report lưu `context/reviews/{feature}/`.
- **6.4 Fix bug** — bug nhỏ (≤3 file, không đổi API, không ảnh hưởng module khác) → dev tự review; bug lớn → chạy full flow review.

> 💡 **Nhớ nhanh:** *"Steering trước, code sau"* — bỏ steering thì AI đoán mò.
> 💡 **Nhớ điều kiện bug nhỏ:** *"3 không, 1 nhỏ"* → không đổi API, không ảnh hưởng module khác, ≤3 file.
> ⚠️ **Lưu ý:** Bế tắc sau 3 lần review không đạt → chuyển Tech Lead quyết định.

---

## Phần 5 — Phase 4: Manual Test (3')

- Không có skill riêng — Tester test tay theo test case đã tạo ở Phase 2.
- Thao luận thêm về việc bổ xung testcase từ bug như nào ?

> 💡 **Nhớ nhanh:** *"Test case Phase 2 chính là kịch bản Phase 4."*

---

## Phần 6 — Xuyên suốt: Quality Gate & Quy tắc chung (5')

- Mọi flow đều đang theo flow phổ biến với các tiếu chí:
    + Khi làm tài liệu chỗ nào không biết thì Q&A
    + Mọi quy trình đều có tối thiểu 2 quality gate: self-review / peer-review
    + Khi khi update code thì phải self-test lại
- Khi self-review luôn phải update (frontmatter `reviewer` + `reviewed-at`).
- Checklist chỉ mang tính tham khảo — member tự quyết áp dụng tiêu chí nào.
- Ngôn ngữ: tài liệu tiếng Việt.

> 💡 **Nhớ nhanh quy tắc vàng:** *"AI sinh → mình review → người khác review → mới merge."*
> 💡 **Nhớ chốt bế tắc:** *"3 lần fail → Tech Lead."* (áp dụng cho cả review lẫn SRS/test).

---

## Phần 7 — Q&A / Demo nhanh (5')

- Demo 1 vòng nhỏ: tạo SRS → test case cho 1 feature mẫu.
- Giải đáp thắc mắc, thống nhất chỗ lưu tài liệu và cách đặt tên.
