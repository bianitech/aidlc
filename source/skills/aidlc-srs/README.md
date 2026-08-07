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
├── elicit-flow.md              # Flow: elicitation & context ledger (enriches STEP 0-1)
├── data-model-flow.md          # Flow: mô hình hóa dữ liệu (optional, khi complex)
├── nfr-flow.md                 # Flow: viết NFR chi tiết (optional, khi critical)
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

1. **STEP 0:** Nhận input, xác nhận context (tên MH, domain, scope, context ledger) — theo `elicit-flow.md` Phase 1
2. **STEP 1:** Structured analysis (actors, entities, uncertainty, glossary) — theo `elicit-flow.md` Phase 2-3
   - *Optional:* Kích hoạt `data-model-flow.md` nếu entities phức tạp
3. **STEP 2:** Generate SRS theo template (7 mục: Overview → BR → UI → FR → NFR → Appendix → Open Questions)
   - *Optional:* Kích hoạt `nfr-flow.md` nếu cần NFR chi tiết
4. **STEP 3:** Verify quality gates & trình user review

## Kích hoạt

Skill kích hoạt khi user yêu cầu:
- Viết SRS, đặc tả, spec
- Mô tả màn hình, chức năng
- Functional requirements, software specification
- Đặc tả UI + logic xử lý
