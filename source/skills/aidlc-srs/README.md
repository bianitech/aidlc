# aidlc-srs

Skill tạo tài liệu SRS (Software Requirements Specification) cho từng màn hình hoặc chức năng cụ thể.

## Đặc điểm

- **Single-screen focus:** Mỗi lần chạy tạo SRS cho 1 màn hình/chức năng, không phải toàn hệ thống.
- **Domain-agnostic:** Áp dụng cho mọi lĩnh vực (finance, healthcare, retail, education, logistics...).
- **Gate-driven workflow:** 4 bước với quality gate ở mỗi bước.
- **Template-based:** Output tuân theo template chuẩn hóa.
- **Domain-aware:** Tự động inject NFR mặc định khi detect domain.

## Cấu trúc

```
aidlc-srs/
├── SKILL.md                    # Chỉ thị chính
├── README.md                   # Mô tả skill (file này)
├── templates/
│   └── srs.md                  # Template SRS output
└── references/
    └── domains/
        ├── INDEX.md            # Bảng mapping domain
        ├── general.md          # Defaults chung
        ├── finance.md          # Finance domain
        ├── healthcare.md       # Healthcare domain
        ├── retail.md           # Retail domain
        ├── education.md        # Education domain
        ├── logistics.md        # Logistics domain
        ├── agriculture.md      # Agriculture domain
        ├── automotive.md       # Automotive domain
        ├── government.md       # Government domain
        └── productivity.md     # Productivity domain
```

## Output

```
docs/srs/{spec-name}/
└── srs.md
```

## Workflow tóm tắt

1. **STEP 0:** Nhận input, xác nhận context (tên MH, domain, scope)
2. **STEP 1:** Brainstorm & clarify (phân tích gap, hỏi user, đánh dấu assumption)
3. **STEP 2:** Generate SRS theo template (6 mục: Overview → BR → UI → FR → NFR → Appendix)
4. **STEP 3:** Verify quality gates & trình user review

## Kích hoạt

Skill kích hoạt khi user yêu cầu:
- Viết SRS, đặc tả, spec
- Mô tả màn hình, chức năng
- Functional requirements, software specification
- Đặc tả UI + logic xử lý
