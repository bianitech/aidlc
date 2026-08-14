## Tổng quan pipeline AIDLC

```
aidlc-workflow          aidlc-testcase         aidlc-checklist
─────────────          ──────────────         ───────────────
Steering → Spec →      Sinh test case    →    Tạo checklist review
Triển khai code        từ requirements        (tự động, bước cuối)
```

**Luồng tự nhiên trong dự án:**

```
1. Tạo Steering (workflow)
2. Tạo Spec cho feature (workflow)
3. Sinh test case từ spec (testcase)
4. Triển khai code (workflow)
5. Checklist tự sinh sau mỗi bước 1, 2, 4 (checklist)
```

---

## Skill 1: aidlc-workflow

### Khi nào kích hoạt

- Khởi tạo dự án mới, cần hướng dẫn AI (steering)
- Thiết kế tính năng mới (spec)
- Triển khai code từ spec đã có

### Input

| Mục đích | Input cần cung cấp |
|----------|---------------------|
| Tạo steering | Mô tả dự án + tech stack, hoặc repo có sẵn code |
| Tạo spec | Mô tả tính năng (cái gì, cho ai, kết quả mong muốn) |
| Triển khai code | Tên feature-slug đã có spec |

### Output

```
context/
├── steering/
│   ├── product.md       # Domain, entity, business rules
│   ├── tech.md          # Stack, coding standards
│   └── structure.md     # Kiến trúc, thư mục
└── specs/<feature>/
    ├── requirements.md  # Cái gì & tại sao
    ├── design.md        # Làm thế nào
    └── tasks.md         # Thứ tự triển khai
```

### Cách dùng

**Cách 1 (chính):** Gõ `/aidlc-workflow` để kích hoạt skill trực tiếp, sau đó mô tả yêu cầu:

```text
/aidlc-workflow
Tạo steering cho dự án này. Stack: NestJS, PostgreSQL, React.

/aidlc-workflow
Tạo spec cho tính năng user-auth: đăng ký email, xác thực OTP, đăng nhập JWT.

/aidlc-workflow
Triển khai tasks của feature user-auth.
```

**Cách 2:** Prompt trực tiếp — nếu nội dung chứa từ khoá kích hoạt (như "tạo steering", "tạo spec", "triển khai"), rule `aidlc-workflow-trigger` sẽ tự động nhận diện và gọi skill:

```text
Tạo steering cho dự án này. Stack: NestJS, PostgreSQL, React.
Tạo spec cho tính năng user-auth: đăng ký email, xác thực OTP, đăng nhập JWT.
Triển khai tasks của feature user-auth.
```

Mỗi bước AI dừng chờ bạn xác nhận trước khi tiếp.

---

## Skill 2: aidlc-testcase

### Khi nào kích hoạt

- Sau khi spec hoàn thành, cần viết test case
- Bổ sung test case cho bug fix
- Có requirement/mockup muốn tạo test

### Input

| Loại | Bắt buộc? | Mô tả |
|------|-----------|--------|
| Tên spec/feature | ✅ | AI hỏi nếu thiếu |
| Nguồn requirement | ✅ | File requirements.md, BRD, user story, hoặc mô tả |
| Screenshot/wireframe | ❌ | Giúp phát hiện thêm case từ UI |
| URL prototype | ❌ | AI tự duyệt và so sánh |
| Test case cũ | ❌ | Khi bổ sung cho bug fix |

### Output

```
docs/test/cases/{tên_spec}.md    # File test case
docs/test/cases/{tên_spec}.xlsx  # Excel (khi yêu cầu)
```

Nội dung: Test cases phân nhóm (Navigation, UI, API, Data Flow, Performance, Security, Impact) + Traceability Matrix + Quality Gate.

### Cách dùng

**Cách 1 (chính):** Gõ `/aidlc-testcase` để kích hoạt skill trực tiếp, sau đó mô tả yêu cầu:

```text
/aidlc-testcase
Viết test case cho feature user-auth, requirement ở các files: {đường dẫn đến file}, ... 

/aidlc-testcase
Bổ sung test case cho bug: lỗi không validate email chức năng đăng ký

/aidlc-testcase
Xuất file Excel cho test case user-auth
```

**Cách 2:** Prompt trực tiếp — nếu nội dung chứa từ khoá kích hoạt (như "viết test case", "sinh test case", "bổ sung test case"), rule `aidlc-testcase-trigger` sẽ tự động nhận diện và gọi skill:

```text
Viết test case cho feature user-auth
Bổ sung test case cho bug: lỗi không validate email chức năng đăng ký
Xuất file Excel cho test case user-auth
```

---

## Skill 3: aidlc-checklist

### Khi nào kích hoạt

**Tự động** — sau khi AI hoàn thành steering, spec, hoặc code. Không cần gọi thủ công.

### Input

Không cần. Skill tự nhận diện công việc AI vừa làm.

### Output

```
checklists/
├── steering-{YYMMDD}.md         # Sau tạo steering
├── spec-{name}-{YYMMDD}.md      # Sau tạo spec
└── code-{name}-{YYMMDD}.md      # Sau triển khai code
```

Mỗi file chứa danh sách `- [ ]` để bạn tick khi review.

### Cách dùng

1. AI tạo xong output → checklist tự xuất hiện trong `checklists/`
2. Mở file → đọc từng mục → tick `[x]` nếu đạt
3. Mục nào chưa đạt → yêu cầu AI sửa

---

## Ví dụ luồng làm việc hoàn chỉnh

```
Bước 1: "Tạo steering cho dự án e-commerce"
         → output: context/steering/{product,tech,structure}.md
         → tự động: checklists/steering-260716.md

Bước 2: "Tạo spec cho feature checkout"
         → output: context/specs/checkout/{requirements,design,tasks}.md
         → tự động: checklists/spec-checkout-260716.md

Bước 3: "Viết test case cho feature checkout"
         → output: docs/test/cases/checkout.md

Bước 4: "Triển khai tasks của feature checkout"
         → output: code theo tasks.md
         → tự động: checklists/code-checkout-260716.md

Bước 5: Review tất cả checklist, tick [x], merge.
```

---

## Ghi nhớ nhanh

| Điều | Lưu ý |
|------|--------|
| Thứ tự | Steering → Spec → Test Case → Code |
| Steering trước | Là "hợp đồng" giúp AI nhất quán xuyên dự án |
| Mỗi bước có gate | AI dừng chờ xác nhận, không tự chạy hết |
| Thay đổi nhỏ | Không cần spec — AI sẽ hỏi xác nhận |
| Checklist | Tự động sinh, không cần nhớ |
| Test case | Gọi sau khi có requirements, trước hoặc sau code đều được |
