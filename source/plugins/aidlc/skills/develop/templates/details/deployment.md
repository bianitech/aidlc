---
name: deployment-{tên project, kebab-case}
version: 1.0.0
description: Build, đóng gói và triển khai — đọc khi sửa build, Docker, CI/CD hoặc cấu hình môi trường triển khai
based-on: {Đường dẫn tài liệu / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# Deployment

## Build & Artifact

<!--
Chọn dòng đúng loại project, xóa phần còn lại.
-->

```
Backend:  npm run build → dist/ → Docker image
Frontend: npm run build → dist/ → CDN / static hosting
Mobile:   flutter build apk/ipa → App store
Desktop:  npm run make → out/ → Installer
```

## Deployment Files

```
project-root/
├── Dockerfile
├── Dockerfile.dev
├── docker-compose.yml       # Local dev
└── docker-compose.test.yml  # Test env
```
