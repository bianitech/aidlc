# Changelog

Ghi lại các thay đổi đáng chú ý của skill `aidlc-srs`, bắt đầu từ version hiện tại (`version` trong frontmatter `SKILL.md`). Định dạng dựa trên [Keep a Changelog](https://keepachangelog.com/), version theo [Semantic Versioning](https://semver.org/).

## [1.4.0]

### Fixed

- **Wireframe HTML — chỉ copy `_marked.html`:** Sửa quy trình inject để AI ghi đè lên file gốc tại vị trí gốc (`{original-wireframe-path}`), script chạy với file gốc làm input và output thẳng vào `docs/srs/{spec-name}/`. File HTML gốc không được copy vào output dir — chỉ `{wireframe}_marked.html` tồn tại ở đó.
- **UI Component ID tuần tự:** Thêm rule bắt buộc gán `UI-NN` theo document order (trên → dưới, trái → phải), 1 lượt duy nhất, trước khi inject vào HTML. Không bổ sung hay tái sử dụng số cũ sau khi đã gán xong.
- Bổ sung 2 Red Flags tương ứng: copy file gốc vào output dir, và ID không liên tục.

## [1.3.0]

### Changed

- **UI Component — Granularity rule:** Sub-element của card/list item (thumbnail, title, date...) phải là UI-NN riêng biệt nếu có Desc, Format, hoặc Behavior khác nhau. Không gộp nhiều element vào field Value của 1 UI-NN.
- **UI Component — Format field:** Làm rõ Format chỉ mô tả format **dữ liệu** (VD: `YYYY/MM/DD HH:MM ~`, `#,###.##`). CSS/visual style (màu sắc, padding, border-radius...) ghi vào Note, không vào Format.
- Cập nhật Good/Bad example trong SKILL.md: thêm ví dụ card decomposition, làm rõ phân biệt Format vs Note.
- Bổ sung 2 Red Flags: gộp sub-element vào 1 UI-NN, và Format chứa CSS style.
- Bổ sung 2 tiêu chí Content Quality Gate (5a, 5b): granularity check và Format correctness.
- Template `templates/srs.md`: cập nhật comment field Format.

## [1.2.0]

### Added

- Tính năng đánh dấu UI Component ID vào wireframe: section mới "Đánh dấu UI Component ID vào Wireframe" trong `SKILL.md`.
- Script `scripts/mark_component_ids.py`: xử lý HTML wireframe, tìm tất cả element có `data-component-id="UI-NN"`, thêm nhãn position absolute (chữ đỏ, nền trắng, box-shadow, border-radius tròn) phía trên mỗi element. Void elements (input, img…) được bọc trong wrapper span trước khi chèn nhãn.
- Wireframe (mọi định dạng) được copy tự động vào `docs/srs/{spec-name}/` cùng với `srs.md`; HTML → marking script chạy tự động không hỏi.
- `Reference / Image` trong Wireframe luôn là markdown link/image trỏ tới file đã copy trong output dir.
- Thông báo hướng dẫn đánh dấu thủ công cho wireframe dạng Figma, IMAGE, PDF.
- Template `templates/srs.md`: bổ sung field `Format` và cập nhật comment `Reference / Image` để làm rõ cú pháp markdown link/image.

## [1.0.0]

### Added

- Skill sinh tài liệu SRS (Software Requirements Specification) theo template chuẩn hoá, áp dụng cho mọi domain.
- Flow con hỗ trợ elicit yêu cầu, mô hình hoá dữ liệu và NFR: `elicit-flow.md`, `data-model-flow.md`, `nfr-flow.md`.
- Script `scripts/generate_doc.py` hỗ trợ sinh tài liệu SRS từ template.

### Fixed

- Sửa lỗi nhỏ trong `scripts/generate_doc.py` và cập nhật `templates/srs.md`.
