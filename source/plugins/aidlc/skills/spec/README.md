# aidlc:spec

Skill tạo tài liệu đặc tả kỹ thuật (SRS và BD) cho từng màn hình hoặc chức năng cụ thể.

## Đặc điểm

- **Dual-document:** Tạo cả SRS (requirements) và BD (basic design) cho cùng một feature.
- **Single-feature focus:** Mỗi lần chạy tạo SRS hoặc BD cho 1 màn hình/chức năng, không phải toàn bộ hệ thống.
- **Domain-agnostic:** Áp dụng cho mọi lĩnh vực (finance, healthcare, retail, education, logistics...).
- **Gate-driven workflow:** Các bước với quality gate ở mỗi bước.
- **Template-based:** Output tuân theo template chuẩn hóa.

## Cấu trúc

```
spec/
├── SKILL.md                          # Orchestrator: routing SRS vs BD, shared conventions
├── srs-flow.md                        # SRS workflow (STEP 0–3), quality gates, rules
├── bd-flow.md                         # BD workflow (STEP 0–3), quality gates, rules
├── README.md                         # Mô tả skill (file này)
├── templates/
│   ├── SRS.md                        # Template SRS output
│   └── BD.md                         # Template BD output
└── references/
    ├── br-fr-guidelines.md           # Định nghĩa, quy tắc viết, checklist BR/FR
    ├── srs-examples.md               # Ví dụ Good/Bad cho BR, FR, UI, NFR
    ├── domains/                      # Domain knowledge files
    │   ├── INDEX.md
    │   ├── general.md
    │   ├── finance.md
    │   ├── healthcare.md
    │   ├── retail.md
    │   ├── education.md
    │   ├── logistics.md
    │   ├── agriculture.md
    │   ├── automotive.md
    │   ├── government.md
    │   └── productivity.md
    └── srs-extended-flows/           # Flow files chi tiết cho SRS
        ├── elicit-flow.md            # Kỹ thuật elicitation + context ledger
        ├── data-model-flow.md        # Mô hình hóa dữ liệu chi tiết
        ├── nfr-flow.md               # Viết NFR chi tiết với metric
        └── wireframe-marking-flow.md # Quy trình đánh dấu UI Component ID vào wireframe
```

## Output

```
{specs_dir}/{spec}/      (mặc định specs_dir = docs/specs)
├── SRS.md        ← SRS
├── SRS.docx      ← DOCX export
├── BD.md         ← BD (cùng thư mục với SRS)
├── BD.docx       ← DOCX export
└── wireframes/
```

## Workflow tóm tắt

```
0. Routing (SRS / BD / SRS → BD / chỉ xuất DOCX) → 1. Chạy flow tới GATE duyệt → 2. SRS → BD (nếu cần)
→ 3. Xuất DOCX (nếu yêu cầu, sau khi duyệt) → 4. Thông báo + gợi ý bước tiếp
```

Mỗi flow tự chọn Tạo mới hoặc Mode Edit theo file đã có.

### SRS mode (`srs-flow.md`)

1. **STEP 0:** Nhận input, xác định context (tên MH, domain, scope, context ledger) — theo `srs-extended-flows/elicit-flow.md` Phase 1
2. **STEP 1:** Brainstorm, clarify, gom requirement thành group — theo `srs-extended-flows/elicit-flow.md` Phase 2
3. **STEP 2:** Dựng outline SRS và traceability Customer Request → chức năng trong Scope → FR
4. **STEP 3:** Generate SRS theo template (đánh dấu wireframe ở Mục 3 nếu có file wireframe)
5. **STEP 4:** Verify theo checklist chất lượng & trình user duyệt

### BD mode (`bd-flow.md`)

1. **STEP 0:** Đọc SRS, xác định trigger cho từng section có điều kiện
2. **STEP 1:** Brainstorm & lập kế hoạch BD (kiến trúc, flow mapping, entity model)
3. **STEP 2:** Generate BD theo template
4. **STEP 3:** Verify theo checklist & trình user duyệt

## Wireframe support

Skill hỗ trợ đánh dấu UI Component ID tự động cho các định dạng sau (theo thứ tự ưu tiên):

| Ưu tiên | Định dạng | Phương thức |
|---------|-----------|-------------|
| 1 | HTML (`.html`) | Tự động — AI inject `data-component-id` + `mark_html.py` |
| 2 | Excalidraw (`.excalidraw`) | Tự động — AI inject `customData.componentId` + `mark_excalidraw.py` |
| 3 | Image (`.png`, `.jpg`, `.gif`, `.svg`, `.webp`) | Thủ công |
| 4 | PDF (`.pdf`) | Thủ công |
| 5 | Khác | Thủ công |

Chi tiết quy trình: `references/srs-extended-flows/wireframe-marking-flow.md`

## Kích hoạt

**SRS mode:** Khi user yêu cầu viết SRS, đặc tả chức năng, spec, mô tả màn hình, functional requirements, hoặc cung cấp wireframe/mockup.

**BD mode:** Khi user yêu cầu viết BD, basic design, thiết kế kỹ thuật tổng quan cho một feature đã có SRS. Chưa có SRS, hoặc yêu cầu cả SRS và BD → viết SRS trước, user duyệt xong mới làm BD.
