# Tổng quan sản phẩm

**ai-skills** là monorepo lưu trữ các skill, rule và steering tái sử dụng cho AI assistant. Các artifact này hướng dẫn AI coding assistant (Claude, Cursor, Codex, Kiro) tuân theo quy trình phát triển, tiêu chuẩn testing và convention dự án một cách nhất quán.

## Mục đích

- Định nghĩa hành vi AI assistant (skill) và quy tắc dự án (rule) tại một nguồn sự thật duy nhất (`source/`)
- Phân phối các artifact đến nhiều nền tảng AI agent qua thư mục riêng từng platform (`dict/`)
- Cung cấp phương pháp AIDLC (AI Development Lifecycle) có cấu trúc: steering, spec, checklist, sinh test case, và điều phối workflow

## Khái niệm cốt lõi

- **Skill**: Bộ chỉ thị độc lập dạy AI assistant một khả năng cụ thể (điều phối workflow, sinh test case, theo dõi checklist)
- **Rule / Steering**: Chỉ thị luôn bật, định hình hành vi AI trong mọi tương tác của dự án
- **AIDLC**: AI Development Lifecycle — pipeline có cấu trúc: steering → requirements → design → tasks → triển khai
- **Sync**: Quy trình đồng bộ nội dung từ source đến tất cả thư mục platform, giữ nguyên ngôn ngữ và định dạng file
