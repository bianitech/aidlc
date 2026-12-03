---
name: overview-{tên hệ thống, kebab-case}
version: 1.0.0
description: {Tóm tắt 1 câu hệ thống là gì}
based-on: {Đường dẫn tài liệu / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# overview.md — Bức tranh tổng hệ thống

> **Agent Instructions:**
>
> - Đọc file này **trước** steering của project. Dùng bảng **Section 2** để xác định `{project}` rồi đọc `{project}/product.md` (điểm vào); file steering khác của project đọc theo Section 0 (Bản đồ steering) của `product.md`.
> - File chỉ chứa nội dung đúng cho nhiều project hoặc quan hệ giữa chúng. Chi tiết của một project nằm trong `{project}/`.
> - `{project}/` mâu thuẫn file này → `{project}/` thắng cho project đó; báo user để sửa.
> - **Giới hạn: dưới 100 dòng** (tính cả frontmatter). Vượt → đưa chi tiết xuống `{project}/`.

---

## 1. Hệ thống

<!-- 2–4 câu: hệ thống làm gì, cho ai, giải quyết vấn đề gì. Không ghi feature list. -->

## 2. Projects

<!--
Mỗi project một dòng. Cột Project = tên thư mục `{project}` (kebab-case, không chứa `_`), cũng là phần đầu tên detail trong spec.
Code: đường dẫn tính từ project root, hoặc tên repo nếu nằm ở repo khác. Stack: một dòng, chi tiết ở `{project}/tech.md`.
-->

| Project | Vai trò | Stack | Code |
|---------|---------|-------|------|
| <!-- web-admin --> | <!-- Trang quản trị cho nhân viên --> | <!-- React + Vite --> | <!-- apps/web-admin --> |

## 3. Quan hệ giữa các project

<!-- Ai gọi ai, qua kênh gì (REST, gRPC, queue, DB chung…), dữ liệu gì. Một dòng mỗi quan hệ. Bỏ section nếu chỉ có một project. -->

- <!-- web-admin → api: REST /api/v1, auth JWT -->

## 4. Thuật ngữ dùng chung `[OPTIONAL]`

<!-- Chỉ term dùng ở ≥ 2 project. Term của một project → `{project}/product.md`. -->

| Thuật ngữ | Nghĩa |
|-----------|-------|
| <!-- Đơn hàng (Order) --> | <!-- … --> |

## 5. Global rules dùng chung `[OPTIONAL]`

<!-- Rule áp dụng ≥ 2 project, ID `GBR-XXX` không trùng với `GBR` trong các `{project}/product.md`. -->

- **GBR-001:** <!-- … -->

## 6. Quy ước chung `[OPTIONAL]`

<!-- Quy ước mọi project phải theo: git flow, versioning API, i18n, logging, security… Mỗi mục một dòng; chi tiết ở `{project}/tech.md`. -->

## Open Questions

Không có.
