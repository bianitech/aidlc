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

## 1.1 `product.md` — Project Overview / Context

> Mục đích: cung cấp context cho AI hiểu dự án đang làm gì, dùng công nghệ gì, phục vụ ai.

- [ ] Đã mô tả rõ **mục đích và phạm vi** của dự án (dự án làm gì, cho ai)
- [ ] Đã liệt kê **tech stack chính** (language, framework, runtime, infra…)
- [ ] Đã liệt kê **dependency / service bên ngoài** mà dự án phụ thuộc (DB, message queue, third-party API…)
- [ ] Đã mô tả **cấu trúc thư mục** tổng quan và vai trò của từng thư mục / module chính
- [ ] Đã ghi rõ **môi trường** (dev / staging / production) và cách phân biệt config giữa các môi trường
- [ ] Tất cả **open questions** trong file này đã được trả lời (không còn `?`, `TODO`, `TBD`, `open question`)

## 1.2 `tech.md` — Coding Standards / Conventions

> Mục đích: đảm bảo AI sinh code nhất quán với style và convention của team.

- [ ] Đã định nghĩa **naming convention** (biến, hàm, class, file, thư mục)
- [ ] Đã định nghĩa **code structure convention** (thứ tự import, thứ tự các thành phần trong file, max line length…)
- [ ] Đã định nghĩa **comment / docstring style** (khi nào cần comment, format…)
- [ ] Đã định nghĩa **error handling convention** (throw exception vs return error code, error response format, retry strategy…)
- [ ] Đã định nghĩa **logging convention** (log level nào dùng khi nào, format, thông tin bắt buộc trong log…)
- [ ] Đã định nghĩa **testing convention** (test framework, naming test file, coverage yêu cầu…)
- [ ] Tất cả **open questions** trong file này đã được trả lời (không còn `?`, `TODO`, `TBD`, `open question`)

## 1.3 `structure.md` — Architecture / Design Principles

> Mục đích: giữ cho AI không tự ý phá vỡ kiến trúc khi tạo code mới.

- [ ] Đã mô tả **kiến trúc tổng thể** (monolith, microservice, serverless, layered…)
- [ ] Đã mô tả **design patterns** được sử dụng trong dự án (repository pattern, service layer, DI…)
- [ ] Đã chỉ rõ **ranh giới giữa các layer / module** — module nào được phép gọi module nào (Chỉ áp dụng với project nhiều module)
- [ ] Đã chỉ rõ **cách giao tiếp giữa các service** (REST, gRPC, event, message queue…) (Chỉ áp dụng với project nhiều service)
- [ ] Tất cả **open questions** trong file này đã được trả lời (không còn `?`, `TODO`, `TBD`, `open question`)
