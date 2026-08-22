---
name: checklist-steering-{tên dự án hoặc phạm vi, kebab-case}
version: 1.0.0
description: {Tóm tắt 1 câu phạm vi review — steering file nào (product/tech/structure) đang được checklist này soát xét}
based-on: {Đường dẫn tài liệu / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# Checklist review Steering cho {tên chức năng}

Checklist này dùng để developer tự kiểm tra trước khi chấp nhận steering do AI sinh ra

## 1.0 Chung cho mọi steering file

- [ ] Đã đọc toàn bộ các steering file liên quan đến task hiện tại
- [ ] Thông tin giữa các steering file không mâu thuẫn với nhau

## 1.1 `product.md` — Domain & Business Knowledge

> Mục đích: cung cấp ngôn ngữ thống nhất và context nghiệp vụ cho AI — không chứa thông tin kỹ thuật hay feature-specific.

- [ ] Đã mô tả rõ **mục đích và phạm vi** của dự án (dự án làm gì, cho ai)
- [ ] **Bảng thuật ngữ (Glossary)** là chuẩn duy nhất — không mâu thuẫn nội bộ, không trùng với term đã định nghĩa
- [ ] **Entity map** chỉ có tên, lifecycle state và relationship — không có attribute chi tiết (schema/DTO thuộc design.md)
- [ ] **Global Business Rules (GBR-XXX)** áp dụng cho ≥2 feature — không có rule chỉ của một feature
- [ ] Không có endpoint cụ thể, DTO/schema/table columns, acceptance criteria EARS, hay task plan trong file này
- [ ] Tất cả **open questions** đã được trả lời (không còn `?`, `TODO`, `TBD`)

## 1.2 `tech.md` — Tech Stack & Coding Standards

> Mục đích: đảm bảo AI sinh code nhất quán với style, convention của team và không dùng pattern bị cấm.

- [ ] Đã định nghĩa **naming convention** (biến, hàm, class, file, thư mục)
- [ ] Đã định nghĩa **code structure convention** (thứ tự import, max line length…)
- [ ] Đã định nghĩa **comment / docstring style** (khi nào cần comment, format…)
- [ ] Đã định nghĩa **error handling convention** (throw exception vs return error code, retry strategy…)
- [ ] Đã định nghĩa **logging convention** (log level, format, thông tin bắt buộc trong log…)
- [ ] Đã định nghĩa **testing convention** (test framework, naming, coverage yêu cầu…)
- [ ] **Forbidden patterns** được ghi cụ thể (không phải nguyên tắc trừu tượng) và không mâu thuẫn với Coding Standards
- [ ] **Approved Libraries** không có nhiều lựa chọn cho cùng 1 mục đích — chọn một, ghi rõ
- [ ] Mọi ví dụ code là **pattern tổng quát**, không phải thiết kế của một feature cụ thể
- [ ] Tất cả **open questions** đã được trả lời (không còn `?`, `TODO`, `TBD`)

## 1.3 `structure.md` — Architecture & Directory Structure

> Mục đích: giữ cho AI không tự ý phá vỡ kiến trúc và đặt file/module sai vị trí.

- [ ] Đã mô tả **kiến trúc tổng thể** (monolith, microservice, serverless, layered…)
- [ ] Đã mô tả **design patterns** được sử dụng (repository pattern, service layer, DI…)
- [ ] **Directory structure** và vai trò từng thư mục / module chính đã được liệt kê
- [ ] Đã chỉ rõ **ranh giới giữa các layer / module** — module nào được phép gọi module nào *(project nhiều module)*
- [ ] Đã chỉ rõ **cách giao tiếp giữa các service** (REST, gRPC, event…) *(project nhiều service)*
- [ ] **Feature scaffolding** là placement pattern (đặt file/module ở đâu) — không phải implementation plan
- [ ] **Dependency direction** không có vòng tròn (circular dependency)
- [ ] **File Placement Rules** khớp với Directory Structure đã khai báo
- [ ] Tất cả **open questions** đã được trả lời (không còn `?`, `TODO`, `TBD`)
