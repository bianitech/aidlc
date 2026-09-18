# Case error — Hành vi bất thường

Dùng cho: **Logic > Case error** (EG + ST exception flow).
Các tình huống blocking / flow-breaking thường gặp.

> Phân biệt:
> - Có **thứ tự bước cụ thể** (action → chờ → fail → xử lý) → ST exception flow
> - Chỉ là **trigger đơn lẻ** (click, concurrent) → EG

---

| Case | Loại | Risk | Expected |
|------|------|------|----------|
| Double-click nút Submit | EG | Submit 2 lần → tạo record trùng | Idempotent: chỉ tạo 1 record; nút disable sau click đầu |
| 2 tab / 2 user cùng edit 1 record (concurrent) | EG | Race condition, ghi đè lẫn nhau | Conflict detection: warning hoặc last-write-wins theo spec |
| Copy-paste dữ liệu rất lớn vào field | EG | Paste 100KB vào text field | Truncate hoặc reject với thông báo |
| Disable JavaScript | EG | App crash hoàn toàn | Degraded gracefully hoặc thông báo cần JS |
| Navigate away khi có unsaved changes | ST | Mất dữ liệu không cảnh báo | Hiện confirm dialog "Bạn có muốn rời đi?" |
| Refresh browser giữa form | ST | Mất draft, form reset | Tùy spec: giữ draft hoặc reset với thông báo |
| Back button sau khi submit thành công | ST | Resubmit form? Hiển thị data cũ? | Không resubmit; hiển thị trang đúng |
| Session timeout giữa thao tác | ST | Action fail không rõ lý do | Redirect login, giải thích lý do |
| Slow network / mất mạng giữa chừng | ST | Partial submit, UI bị treo | Timeout handling; không submit nửa chừng |
| Sai thứ tự thao tác (skip bước) | ST | Bypass validation bước giữa | Block, redirect về bước đúng |
| Resize browser / đổi breakpoint khi đang dùng | ST | Layout vỡ, element ẩn | Layout tự adapt, không mất data |
| Transition workflow không hợp lệ | ST | Approved → Draft trực tiếp | 400/403; state không thay đổi |
