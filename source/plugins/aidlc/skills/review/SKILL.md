---
name: review
version: 2.0.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Skill review code theo 3-bước quality gate: (1) AI tự review code theo checklist kỹ thuật có thể kiểm chứng tự động; (2) sinh checklist cho dev tự verify những điểm AI thường bỏ sót hoặc làm sai; (3) gợi ý tiêu chí để tech lead review trên merge request. Dùng được với bất kỳ codebase nào — không yêu cầu quy trình AIDLC. Output là file report-{task}-YYMMDD-HHmm.md trong {detail_dir}/review/ (mặc định: docs/specs/{spec}/details/{detail}/review/). Luôn kích hoạt khi người dùng đề cập: "review code", "quality gate", "kiểm tra code", "báo cáo review", "aidlc review", "code review", "verify output", "gen review report", "review PR", "review feature" — kể cả khi nói ngắn như "review đi", "check code", "kiểm tra đi", hay "cho tôi xem kết quả review"; hoặc ngụ ý cần review: "code này có ổn không?", "có lỗi gì không?", "nhìn qua code này giúp tôi", "chuẩn bị merge/ship/push".
---

# aidlc:review

## Biến đường dẫn

Đọc `../../shared/config.md` (tính từ thư mục skill này) trước. Skill này dùng `{steering_dir}`, `{spec_dir}`, `{detail_dir}`, `{perspective_dir}`. Report luôn nằm trong `{detail_dir}/review/`.

---

## Tổng quan

Skill thực hiện 3 lượt review liên tiếp và gộp tất cả vào một file report:

```
[Code bất kỳ] → [Step 1: AI Review] → [Step 2: Dev Self-Review] → [Step 3: Peer Review on MR]
```

Review được code bất kỳ, nhưng report luôn gắn với một spec và một detail (tìm spec phù hợp, không có thì tạo mới — xem `shared/config.md`). Tận dụng `tasks.md`, `requirements.md`, `design.md`, SRS/BD nếu có để review có ngữ cảnh hơn.

**Ai làm gì:**

| Bước | Người thực hiện | Hành động |
|------|----------------|-----------|
| Step 1 | AI | Tự review code, ghi kết quả vào report |
| Step 2 | Developer | Tick checklist trong file report |
| Step 3 | Tech Lead | Review MR, comment trực tiếp trên MR (không tick file) |

---

## Trước khi bắt đầu

**0. Đọc config:** Theo mục "Biến đường dẫn" ở trên.

Xác định những thông tin sau — hỏi người dùng nếu không có đủ:

1. **Scope review**: File/module/PR/feature cần review. Nếu người dùng không chỉ định cụ thể, hỏi một câu ngắn. Nếu detail có `tasks.md` / `plan.md` / `cr_*.md` / `fixbug_*.md` tương ứng, đọc để lấy danh sách file.

2. **Spec và detail** (quyết định nơi lưu report): xác định `{spec}` và `{detail}` theo `shared/config.md` § Xác định `{spec}` / § Xác định `{detail}`.

3. **`{task}`** (dùng trong tên file report) — xem section "Tạo file report".

4. **Steering** (nếu có): Đọc `{steering_dir}/` để nắm coding convention và kiến trúc. Nếu không có, áp dụng best practice phổ biến cho tech stack đang dùng.

5. **Tài liệu spec** (nếu có): Đọc `{detail_dir}/requirements.md`, `{detail_dir}/design.md` và `{spec_dir}/SRS.md`, `{spec_dir}/BD.md` để review với đầy đủ ngữ cảnh nghiệp vụ và quyết định kỹ thuật.

6. **Perspective** (nếu có): Đọc `{perspective_dir}/review.md` sau các bước trên, trước AI Review — để biết dự án ưu tiên kiểm tra gì, mức nghiêm trọng, lỗi hay gặp. Áp dụng theo `shared/config.md` § Perspective; checklist trong perspective bổ sung vào checklist AI Review.

---

## Phân loại luồng review

Trước khi bắt đầu Step 1, đánh giá quy mô thay đổi để chọn luồng phù hợp:

| Luồng | Khi nào áp dụng | Các bước thực hiện |
|-------|-----------------|-------------------|
| **Full review** | Thay đổi đáng kể: nhiều file, có logic nghiệp vụ, DB, API, hoặc cross-module | Step 1 → Step 2 → Step 3 |
| **Light review** | Thay đổi nhỏ, rủi ro thấp (xem tiêu chí bên dưới) | Chỉ Step 1; bỏ qua Step 2 và Step 3 |

**Tiêu chí áp dụng Light review** — đánh giá theo bản chất thay đổi và rủi ro thực chất:

**Bản chất thay đổi** (thay đổi thuộc loại thấp rủi ro):
- Chỉnh sửa text/copy, label, message, string literal không ảnh hưởng logic
- Config đơn lẻ, env var, constant không liên quan đến flow
- Rename thuần túy không thay đổi behavior
- Format/style, import order, linting auto-fix
- Thêm log hoặc comment giải thích, không đổi logic
- Hàm helper nhỏ isolated (< ~20 dòng), không có side effect

**Phạm vi ảnh hưởng** (không có rủi ro lan rộng):
- Không có thay đổi DB (schema, migration, query mới)
- Không có thay đổi API/interface public (endpoint, contract, event)
- Không ảnh hưởng luồng nghiệp vụ hiện có
- Không ảnh hưởng cross-module hoặc cross-service
- Phạm vi thay đổi ≤ 2 file và diff có nghĩa ≤ ~20 dòng (không tính blank line, import, format)

**Nguyên tắc phán đoán:** Nếu thay đổi **không thể gây bug cho người dùng** và **không ảnh hưởng luồng nghiệp vụ** thì Light review là đủ. Khi không chắc → dùng Full review.

Khi chạy Light review:
- Ghi rõ trong header report: `Luồng: Light review — Step 2 và Step 3 bỏ qua (thay đổi nhỏ, rủi ro thấp).`
- Mục **Dev Self-Review** trong report: thay toàn bộ nội dung bằng `_(Bỏ qua — Light review: thay đổi nhỏ, rủi ro thấp. Chỉ cần AI Review là đủ để merge.)_`
- Mục **Peer Review** trong report: thay toàn bộ nội dung bằng `_(Bỏ qua — Light review: thay đổi nhỏ, rủi ro thấp. Chỉ cần AI Review là đủ để merge.)_`

---

## AI Review

> **Mục tiêu:** AI tự kiểm tra code đã triển khai theo các tiêu chí kỹ thuật có thể xác minh được từ source code. Đây là lượt review tự động, bắt lỗi trước khi dev tốn thời gian đọc.

Đọc `references/ai-review-criteria.md` để biết danh sách tiêu chí đầy đủ và giải thích từng nhóm.

**Quy trình:**

1. Xác định danh sách file trong scope (từ `tasks.md` nếu có, hoặc do người dùng chỉ định, hoặc từ PR diff).
2. Đọc từng file trong scope.
3. Phân tích và báo cáo **phạm vi ảnh hưởng** — xem hướng dẫn bên dưới.
4. Đánh giá từng tiêu chí trong `ai-review-criteria.md`.
5. Ghi kết quả vào report theo bảng chuẩn.

**Phân tích phạm vi ảnh hưởng (bước 3):**

Đọc `references/impact-analysis-strategy.md` và làm theo toàn bộ quy trình đó. Kết quả điền vào bảng "Phạm vi ảnh hưởng" của report theo format 2 cột: `Chức năng bị ảnh hưởng` (dạng `Screen > Logic` hoặc `HTTP Method /endpoint > Logic`) và `Refer` (dạng `cause:line → evidence:line`).

Impact Scope chỉ gồm các dependency bị ảnh hưởng bởi code change — không đưa bản thân chức năng được requirement yêu cầu thay đổi vào. Mọi entry phải có evidence từ codebase; không suy đoán.

**Tiêu chí động:** Ngoài danh sách tĩnh trong `ai-review-criteria.md`, bổ sung thêm tiêu chí nếu ngữ cảnh review có yêu cầu đặc thù (ví dụ: idempotency cho payment flow, rate limiting cho public API, RBAC cho tính năng phân quyền).

**Quy ước kết quả:**

| Ký hiệu | Ý nghĩa |
|---------|---------|
| ✅ Pass | Đạt, không cần action |
| ❌ Fail | Không đạt — phải fix trước khi merge |
| ⚠️ Warning | Đáng chú ý nhưng không block merge |
| N/A | Không áp dụng cho feature/tech stack này |

Khi đánh N/A, ghi lý do ngắn trong cột Ghi chú (ví dụ: "N/A — không có DB trong feature này").

**Quy tắc ghi kết quả review:**

Vẫn **đánh giá tất cả tiêu chí** để lấy số đếm cho dòng Tóm tắt (`✅ X / ❌ Y / ⚠️ Z / N/A W`), nhưng phần chi tiết tuân theo các quy tắc sau:

- **KHÔNG in ra bất kỳ nhóm hay tiêu chí nào có kết quả ✅ Pass** — dù ở dạng bảng, heading, danh sách, hay ghi chú.
- Chỉ ghi entry chi tiết cho tiêu chí ❌ Fail và ⚠️ Warning.
- Nếu **toàn bộ tiêu chí đều pass** → ghi đúng một dòng: `"✅ Không phát hiện vấn đề — toàn bộ tiêu chí pass."` và dừng, không ghi thêm gì.

Mỗi vấn đề là một entry độc lập, đánh số thứ tự liên tiếp `#1`, `#2`, … từ đầu report. Một tiêu chí có nhiều vấn đề riêng biệt → tạo nhiều entry, mỗi entry mang số riêng. Format mỗi entry:

```
- [ ] #{n} {❌/⚠️}: {Tên tiêu chí}
  - **Hiện trạng:** {mô tả sự thật quan sát được từ code — chỉ fact, không inference}
  - **Vấn đề / Rủi ro:** {hệ quả hoặc rủi ro — chỉ inference, không fact}
  - **Vị trí:** [`path/to/file.go:42`]({relative-prefix}/path/to/file.go#L42), [`path/to/file.go:18`]({relative-prefix}/path/to/file.go#L18)
  - **Đề xuất:** {đề xuất fix cụ thể | "Dev tự xác nhận" | để trống nếu không có}
  - **Action:** _(Ghi: **hành động** — **lý do**. Ví dụ: "Thêm null check ở line 42 — tránh panic khi value rỗng")_
```

Field **History** không xuất hiện ở lần review đầu — chỉ thêm vào khi có re-review.

> **Quy tắc quan trọng:** Dev hoặc agent thực hiện fix phải ghi rõ **Action**; reviewer chỉ chuyển `[ ]` → `[x]` sau khi verify.

**Hiện trạng** chỉ ghi fact thuần túy: điều quan sát được trong code. **Vấn đề / Rủi ro** chỉ ghi inference: hệ quả có thể xảy ra. Không trộn fact và inference vào cùng một trường. **Vị trí** phải là đường dẫn đầy đủ từ project root, dạng markdown link có số dòng, dùng prefix tương đối (xem mục "Đường dẫn tương đối trong markdown link" trong Quy tắc viết output). Không dùng parenthetical lồng nhau. Nếu không chắc cách fix, ghi `(cần dev xem xét — {lý do})` vào Đề xuất.

---

## Sau AI Review — Tạo report và hỏi dev

**Bước bắt buộc — luôn thực hiện trước tiên:** Tạo file report với đầy đủ kết quả Step 1 (phạm vi ảnh hưởng, toàn bộ trạng thái tiêu chí, danh sách ❌ Fail và ⚠️ Warning). Xem hướng dẫn tạo file ở section "Tạo file report" bên dưới.

Sau khi file report đã được tạo và thông báo kết quả Step 1:

**Nếu không có ❌ Fail** → tiếp tục Step 2 và Step 3 ngay.

**Nếu có ít nhất một ❌ Fail** → hỏi dev một câu ngắn:

> _"Có [Y] lỗi cần fix trước khi merge. Bạn muốn tôi fix luôn hay tự fix?"_

- **Dev tự fix:** Đánh dấu Step 2 và Step 3 trong report là `_(Chưa thực hiện — dev đang tự fix. Chạy lại review sau khi fix xong.)_`, rồi thông báo _"Fix xong thì chạy lại review nhé."_ Dừng tại đây.
- **AI fix:** Fix các ❌ Fail, sau đó tiếp tục Step 2 và Step 3 như bình thường.

---

## Re-review (Lần 2+)

Khi dev báo đã fix xong và yêu cầu review lại:

**Phạm vi re-review — chỉ kiểm tra:**
- Các tiêu chí đã ❌ Fail trong lần review trước
- Code mới / thay đổi trong bản fix (không đọc lại file ngoài phạm vi sửa đổi)

Kết quả ✅ Pass và N/A từ report lần trước được giữ nguyên — không re-run lại.

**Kiểm tra design drift (nếu có tài liệu design):**

Nếu project có `design.md` hoặc tài liệu thiết kế tương đương: đối chiếu code fix với tài liệu. Nếu code fix đi khác so với thiết kế đã ghi — dù fix đúng về mặt kỹ thuật — ghi vào report:

> `[Design Drift]` {mô tả điểm sai khác} — Dev cần cập nhật lại tài liệu design.

Áp dụng cho cả fix của AI lẫn fix của dev.

**Cập nhật file report hiện tại — không tạo file mới.** Re-review thuộc cùng phiên review ban đầu. Với mỗi entry đã ❌ Fail: cập nhật `[ ]` → `[x]` và emoji nếu đã resolve, **append** một dòng mới vào cuối field **History** — không xóa các dòng history trước đó:

```
- [x] #{n} ✅: {Tên tiêu chí}
  - **Hiện trạng:** {giữ nguyên nội dung gốc}
  - **Vấn đề / Rủi ro:** {giữ nguyên nội dung gốc}
  - **Vị trí:** [`path/to/file.go:line`]({relative-prefix}/path/to/file.go#Lline)
  - **Đề xuất:** {giữ nguyên hoặc bổ sung}
  - **Action:** {hành động — lý do}
  - **History:**
    - Lần 2 (YYYY-MM-DD HH:mm): {kết quả ngắn}
    - Lần 3 (YYYY-MM-DD HH:mm): {kết quả ngắn}  ← append, không xóa dòng trên
```

Nếu fix sinh ra lỗi mới, tạo entry mới theo đúng format Step 1 (với số thứ tự tiếp theo).

---

## Dev Self-Review Checklist

> **Mục tiêu:** Sinh danh sách checklist cho developer tự verify những điểm **chỉ con người mới có thể xác nhận** — đặc biệt là điểm AI agent thường bỏ sót hoặc làm sai trong thực tế.

Đọc `references/dev-review-guide.md` để biết toàn bộ tiêu chí tĩnh.

**Quan trọng — chỉ đưa vào checklist những mục phù hợp với scope:** Không liệt kê tất cả mọi tiêu chí. Dựa vào loại code đang review để lọc:

| Nhóm | Chỉ đưa vào khi |
|------|----------------|
| Xác nhận phạm vi ảnh hưởng | Luôn có |
| A — Đúng nghiệp vụ & tích hợp | Luôn có |
| B — Dữ liệu & Database | Có DB migration, query, hoặc thay đổi schema |
| C — Đặt tên & dễ đọc | Luôn có |

**Giới hạn tổng số mục: tối đa 10 checkbox** (gồm cả tĩnh và động). Checklist quá dài mất giá trị thực tế — người review dễ tick qua loa. Nếu sau khi lọc nhóm mà vẫn vượt 10, ưu tiên giữ những mục có rủi ro cao nhất và bỏ bớt mục ít khả năng AI sai với feature này.

**Tiêu chí động:** Chỉ thêm khi còn ngân sách (tổng < 10). Ưu tiên rủi ro cụ thể quan sát được ở Step 1 — không thêm tiêu chí chung chung đã có trong nhóm tĩnh.

**Format output:** Mỗi mục dùng format đầy đủ — cùng cấu trúc với entry AI Review. AI điền sẵn các trường có thể xác định từ code (Hiện trạng, Vị trí, Đề xuất); để trống Feedback và Action cho dev tự điền:

```
- [ ] #{n}: {nội dung tiêu chí}
  - **Hiện trạng:** {điều AI quan sát được liên quan đến tiêu chí này — fact}
  - **Vấn đề / Rủi ro:** {rủi ro nếu tiêu chí không được thỏa mãn — inference}
  - **Vị trí:** [`path/to/file.go:line`]({relative-prefix}/path/to/file.go#Lline)
  - **Đề xuất:** {gợi ý cụ thể để dev tự verify}
  - **Action:** _(Ghi: **hành động** — **lý do**. Ví dụ: "Thêm null check ở line 42 — tránh panic khi value rỗng")_
```

Dùng số thứ tự tiếp nối sau phần AI Review (không reset về #1). Dev sẽ tick `[x]` trong file report sau khi verify từng mục.

---

## Peer Review Suggestions (Tech Lead on MR)

> **Mục tiêu:** Gợi ý focus point cho tech lead khi review merge request. Peer review bổ sung góc nhìn hệ thống mà dev không thể tự thấy — không phải xác nhận lại những gì dev đã làm ở Step 2.

Đọc `references/peer-review-guide.md` để biết danh sách strategic lenses và hướng dẫn cách sinh gợi ý.

**Cách thực hiện:** Đọc diff của PR → chọn **2–4 câu hỏi cụ thể** từ các lens phù hợp với thay đổi thực tế trong diff. Không chọn đều tất cả lens — chỉ lens nào có liên quan mới sinh câu hỏi.

**Không lặp lại Step 2:** Những điểm dev đã xác nhận (test pass, nghiệp vụ đúng, thông báo các bên, DB safety, đặt tên) — tech lead không cần kiểm lại.

**Format output:** Danh sách gạch đầu dòng (`- câu hỏi cụ thể`). Đây là input gợi ý cho tech lead — không phải checklist cần tick trong file. Feedback sẽ được comment trực tiếp trên MR.

---

## Quy tắc viết output

Áp dụng cho tất cả nội dung trong report — entry AI Review, checklist Dev Self-Review, gợi ý Peer Review.

**Nguyên tắc diễn đạt:** Đọc và tuân theo toàn bộ `references/writing-principles.md` trước khi viết bất kỳ nội dung nào vào report.

**Giọng văn:** Viết như đồng nghiệp giải thích vấn đề cho nhau — không phải viết tài liệu kỹ thuật học thuật.

**Khi trích dẫn ID:** Mỗi ID phải kèm hai thứ — (1) tóm tắt nội dung 1 câu ngắn để người đọc hiểu ngay không cần tra cứu, và (2) link đến file nguồn nếu xác định được dòng.

- **Nếu biết file nguồn và dòng:** dùng markdown link `[ID](đường-dẫn-file#Lxx)`, tiếp theo là dấu gạch ngang và tóm tắt nội dung.
  - Ví dụ (report tại `{detail_dir}/review/`): `[BR-014](../requirements.md#L45) — số lượng tối đa 99 sản phẩm mỗi đơn hàng`, `[BR-014](../../../SRS.md#L45)` nếu ID nằm trong SRS
- **Nếu không xác định được file:line (fallback):** viết ID kèm tóm tắt trong ngoặc đơn — `BR-014 (số lượng tối đa 99 sản phẩm mỗi đơn hàng)`.
- **Không viết ID đơn độc** trong bất kỳ trường hợp nào.

Để tìm dòng của ID trong spec: grep `BR-014` trong `{detail_dir}/requirements.md`, `{detail_dir}/design.md` và `{spec_dir}/SRS.md`, `{spec_dir}/BD.md`. Để tìm tiêu chí kỹ thuật: grep ID trong `references/ai-review-criteria.md` và `references/dev-review-guide.md`.

**Tham chiếu file trong report:** Mọi đề cập đến file name ở bất kỳ chỗ nào trong report PHẢI dùng đường dẫn đầy đủ từ project root, dạng markdown link có số dòng:

```
✅ [`src/services/order_service.go:42`](../../../../../../src/services/order_service.go#L42)
❌ `order_service.go:42`                    — thiếu full path
❌ src/services/order_service.go:42         — thiếu markdown link
```

**Tham chiếu method/function trong report:** Mọi đề cập đến method name ở bất kỳ chỗ nào trong report PHẢI kèm đường dẫn đầy đủ file:method từ project root, dạng markdown link đến dòng định nghĩa:

```
✅ [`src/services/order_service.go:OrderService.Create`](../../../../../../src/services/order_service.go#L15)
❌ `Create()`          — không rõ file
❌ `OrderService.Create` — thiếu file path và link
```

**Đường dẫn tương đối trong markdown link:** File report nằm tại `{detail_dir}/review/`, không phải tại project root. Markdown link phải dùng đường dẫn tương đối so với vị trí file report — không phải từ project root.

Cách tính prefix ra project root — đếm số path segment trong `{specs_dir}/{spec}/details/{detail}/review`:
- `docs/specs/{spec}/details/{detail}/review/` (mặc định) → 6 segment → prefix = `../../../../../..`
- `specs/{spec}/details/{detail}/review/` → 5 segment → prefix = `../../../../..`

Áp dụng: display text giữ nguyên đường dẫn từ root; URL dùng prefix đã tính:

```
✅ [`src/services/order.go:42`](../../../../../../src/services/order.go#L42)   — report tại docs/specs/{spec}/details/{detail}/review/
❌ [`src/services/order.go:42`](src/services/order.go#L42)            — link không hoạt động vì thiếu prefix
```

**Cấu trúc entry ❌/⚠️:** Các trường **Hiện trạng**, **Vấn đề / Rủi ro**, **Đề xuất** phải là ba dòng riêng biệt — không nhồi cả ba vào một câu, không dùng parenthetical lồng nhau kiểu `[khẳng định] — [khái niệm] ([mã tham chiếu])`. **Hiện trạng** chỉ ghi fact; **Vấn đề / Rủi ro** chỉ ghi inference.

---

## Tạo file report

**Đọc template:** `templates/review-report.md`

**Vị trí:** `{detail_dir}/review/report-{task}-YYMMDD-HHmm.md`

**Xác định `{task}`** (kebab-case):

| Phạm vi review | `{task}` | Ví dụ tên file |
|----------------|----------|----------------|
| Một chức năng cụ thể | Tên chức năng | `report-comment-moderation-260920-1435.md` |
| Toàn bộ detail | `full` | `report-full-260920-1435.md` |
| Code theo `plan.md` | `plan` | `report-plan-260920-1435.md` |
| Code theo `cr_{cr}.md` | `cr-{cr}` | `report-cr-add-tag-filter-260920-1435.md` |
| Code theo `fixbug_{bug}.md` | `fixbug-{bug}` | `report-fixbug-login-timeout-260920-1435.md` |

Không rõ phạm vi → hỏi một câu ngắn trước khi tạo file.

Tạo thư mục `{detail_dir}/review/` nếu chưa tồn tại. Điền nội dung đầy đủ theo template — không để trống bất kỳ section nào.

---

## Thông báo kết quả

Sau khi tạo xong file report, thông báo ngắn:

1. Path đầy đủ của file report.
2. Tóm tắt Step 1: `X ✅ / Y ❌ / Z ⚠️`.
3. Nếu có ❌ Fail: liệt kê ngắn các item cần fix (`#{n}` + mô tả một dòng).
4. Nếu có ⚠️ Warning: liệt kê ngắn các item warning (`#{n}` + mô tả một dòng) và **đề xuất user đánh giá lại từng issue để quyết định có fix không trước khi merge**.
5. Nhắc dev review lại checklist ở mục `## Dev Self-Review`, tick [x] và điền field `action` (hành động đã thực hiện và lý do) cho từng mục trước khi mark done.
6. Nhắc dev phải check xong hết checklist `## Dev Self-Review` mới được tạo MR.
