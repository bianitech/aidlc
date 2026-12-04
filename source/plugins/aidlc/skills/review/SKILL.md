---
name: review
version: 6.0.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Review code và sinh report 3 phần (Code Review, Domain Review, Architecture Review); dùng khi user yêu cầu review hoặc ngụ ý cần review trước khi merge.
---

# aidlc:review

## Khi nào dùng

Report gồm: (1) Code Review — AI đọc test, chạy test/lint, soi code theo từng góc nhìn, chỉ báo finding đã kiểm chứng, phân mức Critical/Required/Consider/Nit/FYI, có thể phân tích phạm vi ảnh hưởng (bật bằng config); (2) Domain Review — checklist cho dev tự verify những điểm AI thường bỏ sót hoặc làm sai; (3) Architecture Review — checklist câu hỏi ở góc nhìn hệ thống cho người review (tech lead trên merge request, hoặc dev khi dự án không dùng MR). Hỗ trợ review lại sau khi fix (cập nhật cùng report, giữ lịch sử). Dùng được với bất kỳ codebase nào — không yêu cầu quy trình AIDLC. Output là file `report-{task}-YYMMDD-HHmm.md` trong `{detail_dir}/reviews/`.

Dùng khi người dùng đề cập: "review code", "quality gate", "kiểm tra code", "báo cáo review", "aidlc review", "code review", "verify output", "gen review report", "review PR", "review feature", "review lại", "fix xong rồi" — kể cả khi nói ngắn như "review đi", "check code", "kiểm tra đi", "cho tôi xem kết quả review"; hoặc ngụ ý cần review: "code này có ổn không?", "có lỗi gì không?", "nhìn qua code này giúp tôi", "chuẩn bị merge/ship/push".

## Biến đường dẫn

Đọc `../../shared/conventions.md` (tính từ thư mục skill này) trước. Skill này dùng `{steering_dir}`, `{spec_dir}`, `{detail_dir}`, `{perspective_dir}` và `{review_impact_analysis}`. Report luôn nằm trong `{detail_dir}/reviews/`.

---

## Tổng quan

Report gồm 3 phần. AI sinh cả 3 phần trong một lượt chạy; con người xử lý sau:

| Phần trong report | AI làm | Con người làm |
|-------------------|--------|---------------|
| **Code Review** | Review code, ghi finding | Dev/agent fix finding ❌, ghi **Action** |
| **Domain Review** | Sinh checklist những điểm chỉ người xác nhận được | Dev tick `[x]` và ghi **Action** — điều kiện trước khi tạo MR hoặc merge |
| **Architecture Review** | Sinh checklist 2–4 câu hỏi ở góc nhìn hệ thống | Người review (tech lead trên MR, hoặc dev khi dự án không dùng MR) tick `[x]` và ghi **Action** |

Review được code bất kỳ, nhưng report luôn gắn với một spec và một detail (tìm spec phù hợp, không có thì tạo mới — xem `shared/conventions.md`).

---

## Quy trình

Mỗi bước dưới đây có section chi tiết cùng số.

```
0. Xác định mode → Review mới (bước 1) hoặc Re-review (bước R)
1. Thu thập context và hiểu ý định
2. Chọn Full / Light review
3. Code Review → tạo report
4. Xử lý finding ❌            (áp dụng cả Light review)
   - Dev tự fix → bước 7 → DỪNG
   - AI fix / không có ❌ → bước 5
5. Light → bước 7 · Full → sinh phần Domain Review
6. Sinh phần Architecture Review
7. Thông báo kết quả           (một lần, cuối lượt chạy)

R. Re-review → cập nhật report → còn ❌: bước 4 · hết ❌: bước 5
```

---

## 0. Xác định mode

Xác định `{spec}`, `{detail}` (bước 1.2) và `{task}` (bước 1.3) trước, rồi tìm `{detail_dir}/reviews/report-{task}-*.md` mới nhất theo thời gian trong tên file.

- User báo đã fix / yêu cầu review lại, **và** report đó còn finding ❌ chưa `[x]` hoặc phần Domain Review / Architecture Review còn placeholder (không tính placeholder Light review) → **Re-review** (bước R).
- Còn lại → **Review mới** (bước 1).

---

## 1. Thu thập context và hiểu ý định

Hỏi user một câu ngắn nếu thiếu thông tin không tự xác định được. Mục đã xác định ở bước 0 (spec, detail, `{task}`) → dùng lại, không xác định lại.

1. **Scope review:** file/module/PR/feature cần review. Detail có `tasks.md` / `plan.md` / `cr_*.md` / `fixbug_*.md` tương ứng → đọc để lấy danh sách file. Ghi lại commit HEAD hiện tại (dòng **Commit** trong report — dùng khi re-review).
2. **Spec và detail** (quyết định nơi lưu report): theo `shared/conventions.md` § Xác định `{spec}` / § Xác định `{detail}`.
3. **`{task}`:** theo § Tạo file report.
4. **Steering** (nếu có): đọc theo `shared/conventions.md` § Đọc steering (`overview.md` + steering của `{project}`) để nắm convention, kiến trúc, lệnh test/lint. Không có → áp dụng best practice của tech stack.
5. **Tài liệu spec** (nếu có): `{detail_dir}/requirements.md`, `{detail_dir}/design.md`, `{spec_dir}/SRS.md`, `{spec_dir}/BD.md`.
6. **Perspective** (nếu có): `{perspective_dir}/review.md` — dự án ưu tiên kiểm tra gì, mức nghiêm trọng, lỗi hay gặp. Áp dụng theo `shared/conventions.md` § Perspective; checklist trong perspective bổ sung vào câu hỏi ở bước "Soi code".
7. **Tải dự kiến:** từ steering `tech.md`, README, deploy config (số replica, cron, serverless…) — một người chạy script, hay nhiều user/process chạy cùng lúc. Không tìm thấy → tự giả định theo loại code. Ghi vào dòng **Tải giả định**; finding performance/concurrency đánh giá theo mức tải này.
8. **Hiểu ý định:** từ các nguồn trên cùng PR description, commit message — thay đổi nhằm làm gì, theo spec/task nào, hành vi mong đợi là gì.

---

## 2. Chọn Full / Light review

| Luồng | Khi nào | Phần trong report |
|-------|---------|-------------------|
| **Full review** | Còn lại | Code Review + Domain Review + Architecture Review |
| **Light review** | User yêu cầu Light review, hoặc là light change | Chỉ Code Review; hai phần còn lại ghi placeholder Light review |

User đã chỉ định luồng → làm theo, không xét tiêu chí. Không chỉ định → xét **tiêu chí light change**, không thỏa → Full review:

Đọc `../../shared/light-change.md` (tính từ thư mục skill này).

---

## 3. Code Review

> **Mục tiêu:** AI tự review code trước khi dev tốn thời gian đọc. Chỉ báo vấn đề đã kiểm chứng; vấn đề quan trọng lên trước. Không có finding nào là kết quả hợp lệ — không tạo finding để báo cho đủ.

1. **Đọc test và chạy kiểm chứng** — có test cho thay đổi không; test kiểm hành vi hay chi tiết implementation; edge case có được cover; nếu code bị sửa sai thì test có bắt được không. Repo có lệnh test/lint (theo steering `tech.md`, `package.json`, `Makefile`…) → chạy, ghi kết quả vào dòng **Kiểm chứng**. Không chạy được (thiếu môi trường, quá lâu) → ghi lý do.
2. **Phân tích phạm vi ảnh hưởng** — chỉ khi `{review_impact_analysis}` = `true`: làm theo `references/impact-analysis-strategy.md`, điền bảng "Phạm vi ảnh hưởng". `false` → bỏ bước này và bỏ bảng khỏi report.
3. **Soi code** — đọc từng file trong scope, dùng câu hỏi theo từng góc nhìn trong `references/code-review-criteria.md`. Bổ sung câu hỏi đặc thù nếu ngữ cảnh cần (VD: idempotency cho payment, rate limiting cho public API, RBAC cho phân quyền). Diff có nghĩa (không tính file/code test) > ~1000 dòng → thêm finding ⚠️ Consider đề xuất tách thay đổi.
   Thay đổi đổi signature, giá trị trả về hoặc hành vi của hàm → grep mọi caller, kể cả ngoài scope. Fix ở một caller trong khi hàm dùng chung vẫn sai → ghi finding.
4. **Kiểm chứng và hiệu chỉnh từng finding** — mỗi finding phải đạt cả 3 câu hỏi; không đạt câu nào → xử lý theo cột bên phải:

   | Câu hỏi | Không đạt |
   |---------|-----------|
   | **Evidence:** chỉ ra được dòng code và tình huống cụ thể (input/trạng thái nào → kết quả sai nào)? Caller, guard, test liên quan không chặn được vấn đề? | Bỏ finding. Rủi ro cao nhưng chưa đủ evidence → chuyển thành mục động ở Domain Review (bước 5) hoặc gợi ý Architecture Review (bước 6) |
   | **Rủi ro thật:** với **Tải giả định** và cách dùng thực tế, vấn đề có xảy ra không; không sửa thì hậu quả là gì? | Chỉ xảy ra trên lý thuyết → hạ mức hoặc bỏ |
   | **Đáng thời gian người đọc:** một senior trong team có muốn đọc và xử lý mục này không? | Bỏ |

   Lỗi đã có từ trước, không do thay đổi này gây ra → giữ nhưng gắn `[có sẵn]`.
   Điều quan trọng nhưng không kiểm được (code ngoài workspace, thiếu môi trường, thiếu quyền truy cập) → ghi vào dòng **Chưa kiểm**.
5. **Phân loại và sắp xếp** — gán mức độ theo bảng dưới, dựa trên hậu quả ở câu **Rủi ro thật**. Tối đa **5 finding ⚠️** (Consider + Nit + FYI); vượt → giữ mục giá trị nhất, bỏ phần còn lại. Thứ tự: ❌ Critical → ❌ Required → ⚠️ Consider → ⚠️ Nit → ⚠️ FYI; trong cùng mức, correctness/security trước, rồi cấu trúc, rồi còn lại. Đánh số `#1`, `#2`… theo thứ tự này.
6. **Tạo report** — theo § Tạo file report: header + phần Code Review (finding theo § Format finding); phần Domain Review và Architecture Review ghi placeholder "Chưa thực hiện" (hoặc placeholder Light review).

**Mức độ:**

| Nhãn | Khi nào | Dev cần làm |
|------|---------|-------------|
| ❌ **Critical** | Lỗ hổng bảo mật, mất/hỏng dữ liệu, chức năng hỏng | Sửa trước merge — chặn merge |
| ❌ **Required** | Sai logic, thiếu error path, lệch spec/design, vi phạm convention đã định | Sửa trước merge |
| ⚠️ **Consider** | Đề xuất đáng cân nhắc (đơn giản hoá, cấu trúc tốt hơn, tách thay đổi lớn) | Không bắt buộc |
| ⚠️ **Nit** | Nhỏ, thuộc về trình bày | Có thể bỏ qua |
| ⚠️ **FYI** | Thông tin để biết | Không cần làm gì |

### Format finding

```
- [ ] #{n} {❌|⚠️} **{Critical|Required|Consider|Nit|FYI}** — {vấn đề / hậu quả} · [{file}:{line}]({url})
  {1–3 câu: code đang làm gì → vì sao là vấn đề, hậu quả gì (có số liệu nếu được).}
  **Sửa:** {cách sửa cụ thể}
  **Action:** _(dev/agent ghi: hành động — lý do)_
```

- **Title** nói vấn đề hoặc hậu quả, không lặp tên câu hỏi/góc nhìn. Lỗi có sẵn → `**Required** [có sẵn] — …`.
- **Link** chỉ một vị trí: nơi vấn đề bắt nguồn. Vị trí khác chỉ nhắc trong câu khi cần để hiểu. Cách viết link: § Quy tắc viết output.
- **Câu giải thích** viết theo `references/writing-principles.md` (fact khẳng định, inference theo điều kiện, chưa chắc → câu hỏi cần xác nhận).
- **Sửa:** vấn đề cấu trúc → nêu cách tái cấu trúc cụ thể, không chỉ nói "phức tạp". Chưa chắc cách sửa → `Cần dev xác nhận: {điều cần xác nhận}`.
- ⚠️ **FYI** bỏ dòng **Sửa** và **Action**.
- Dev hoặc agent fix phải ghi **Action**; reviewer chỉ chuyển `[ ]` → `[x]` sau khi verify.
- **History** (chỉ thêm khi finding được fix hoặc re-review) — append, không xoá dòng cũ:

```
  **History:**
  - Lần 1 (YYYY-MM-DD HH:mm, AI fix): {kết quả ngắn}
  - Lần 2 (YYYY-MM-DD HH:mm): {kết quả ngắn}
```

Finding đã resolve: `[ ]` → `[x]`, icon → ✅, giữ nguyên nhãn và nội dung.

**Dòng tóm tắt** (đầu phần Kết quả review): số finding chưa resolve theo mức, bỏ mức bằng 0 — VD: `❌ 1 Critical · ❌ 2 Required · ⚠️ 3 Consider`. Không có finding → `✅ Không phát hiện vấn đề.` và không ghi thêm.

---

## 4. Xử lý finding ❌

- **Không có finding ❌ chưa resolve** → bước 5.
- **Có** → hỏi dev: _"Có {N} lỗi cần fix trước khi merge. Bạn muốn tôi fix luôn hay tự fix?"_
  - **Dev tự fix:** phần Domain Review và Architecture Review giữ placeholder "dev đang tự fix" → bước 7 → dừng.
  - **AI fix:**
    1. Sửa các finding ❌. Code trở thành không dùng nữa (hàm, biến, file) → liệt kê và **hỏi user trước khi xoá**.
    2. Chạy lại test/lint như bước 3.1, cập nhật dòng **Kiểm chứng**.
    3. Cập nhật từng finding đã sửa: ghi **Action**, thêm **History** `Lần {N} (…, AI fix)`, resolve nếu test/lint pass và vấn đề đã hết. Fix sinh lỗi mới → finding mới, số thứ tự tiếp theo.
    4. Còn finding ❌ chưa resolve → hỏi lại dev như trên. Hết → bước 5.

---

## 5. Domain Review

Light review → ghi placeholder Light review cho phần này và phần Architecture Review → bước 7.

> **Mục tiêu:** checklist cho dev tự verify những điểm **chỉ con người mới xác nhận được** — đặc biệt là điểm AI thường bỏ sót hoặc làm sai.

Đọc `references/domain-review-guide.md`. Chỉ đưa vào mục phù hợp với scope:

| Nhóm | Chỉ đưa vào khi |
|------|----------------|
| Xác nhận phạm vi ảnh hưởng | `{review_impact_analysis}` = `true` |
| A — Đúng nghiệp vụ & tích hợp | Luôn có |
| B — Dữ liệu & Database | Có DB migration, query, hoặc thay đổi schema |
| C — Đặt tên & dễ đọc | Luôn có |

- **Tối đa 10 mục** (cả tĩnh và động). Vượt 10 → giữ mục rủi ro cao nhất, bỏ mục ít khả năng AI sai với feature này.
- **Mục động:** chỉ thêm khi còn ngân sách; ưu tiên rủi ro cụ thể quan sát được ở bước 3 (kể cả câu hỏi chưa đủ evidence chuyển từ bước 3.4), không thêm mục chung chung đã có trong nhóm tĩnh.
- Số thứ tự tiếp nối phần Code Review (không reset về #1).

```
- [ ] #{n}: {điều dev cần xác nhận}
  {Điều AI thấy trong code liên quan đến mục này, và rủi ro nếu không thỏa. Gợi ý cách verify.} · [{file}:{line}]({url})
  **Action:** _(dev ghi: hành động — lý do)_
```

Link chỉ khi xác định được vị trí cụ thể.

---

## 6. Architecture Review

> **Mục tiêu:** gợi ý focus point ở góc nhìn hệ thống cho người review (tech lead trên MR, hoặc dev khi dự án không dùng MR) — điều dễ bỏ sót khi chỉ nhìn trong phạm vi task, không xác nhận lại những gì đã làm ở phần Domain Review.

Đọc `references/architecture-review-guide.md`. Đọc diff → chọn **2–4 câu hỏi cụ thể** từ các lens liên quan đến thay đổi thực tế; không chọn đều mọi lens. Số thứ tự tiếp nối phần Domain Review.

```
- [ ] #{n}: {câu hỏi cụ thể}
  {Điều AI thấy trong diff khiến câu hỏi này đáng hỏi.} · [{file}:{line}]({url})
  **Action:** _(người review ghi: kết luận — lý do)_
```

Link chỉ khi xác định được vị trí cụ thể.

---

## 7. Thông báo kết quả

Thông báo ngắn, một lần cuối lượt chạy:

1. Path file report. Re-review → nêu rõ đã cập nhật report nào.
2. Dòng tóm tắt (số finding chưa resolve theo mức), kết quả kiểm chứng (test/lint) và dòng **Chưa kiểm** nếu có.
3. Finding ❌ chưa resolve: liệt kê ngắn (`#{n}` + title). Dev đang tự fix → thêm _"Fix xong thì chạy lại review nhé."_
4. ⚠️ Consider: liệt kê ngắn (`#{n}` + title) và **đề xuất user đánh giá lại từng mục để quyết định có fix không trước khi merge**. ⚠️ Nit/FYI chỉ nêu số lượng.
5. Full review: nhắc dev tick `[x]` và ghi **Action** cho từng mục ở phần Domain Review — **xong hết mới được tạo MR hoặc merge**.
6. AI đã fix finding ❌ **Critical** trong lượt này → khuyến nghị chạy re-review ở **một phiên mới** để có lượt kiểm độc lập.

---

## R. Re-review

1. **Đọc report** đã chọn ở bước 0. Report dùng tên phần cũ (bản skill < 6.0) → đổi heading: AI Review → Code Review, Dev Self-Review → Domain Review, Tech Review → Architecture Review; gợi ý Architecture Review dạng gạch đầu dòng giữ nguyên. Report format cũ (bản skill < 3.0: nhãn ❌ Fail / ⚠️ Warning, entry 5 field) → chuyển các entry sang § Format finding trước:

   | Format cũ | Format mới |
   |-----------|------------|
   | ❌ Fail | ❌ Required (hoặc ❌ Critical nếu là bảo mật / mất dữ liệu / chức năng hỏng) |
   | ⚠️ Warning | ⚠️ Consider |
   | Tên tiêu chí | Title nói vấn đề / hậu quả |
   | Hiện trạng + Vấn đề / Rủi ro | Câu giải thích |
   | Vị trí | Một link — nơi vấn đề bắt nguồn |
   | Đề xuất | **Sửa** |
   | Action, History, trạng thái `[ ]`/`[x]`, số thứ tự | Giữ nguyên |

   Thêm vào History của mỗi entry đã chuyển: `Lần {N} (…): chuyển sang format 3.0`. Bảng đếm tiêu chí cũ → thay bằng dòng tóm tắt.
2. **Xác định phần cần kiểm** — diff từ commit ghi ở dòng **Commit** tới HEAD. Report không có dòng Commit → hỏi user phạm vi code đã đổi.
3. **Kiểm tra lại:**
   - Các finding ❌ chưa `[x]`, và finding ⚠️ đã có **Action**.
   - Finding cũ giữ nguyên mức. Chỉ đổi mức khi có evidence mới (code đổi, phát hiện tình huống cụ thể mới) — ghi lý do vào History.
   - Finding ⚠️ có **Action** từ chối kèm lý do hợp lý → coi là đạt; không nâng mức, không nêu lại dưới dạng finding mới.
   - Phần code mới trong diff: chạy lại bước 3.1 (test/lint), 3.3–3.5 cho riêng phần này — finding mới cũng phải đạt 3 câu hỏi ở bước 3.4.
   - Finding đã resolve và finding không liên quan tới diff giữ nguyên, không kiểm lại.
4. **Cập nhật report** (cùng file, không tạo file mới):
   - Đạt → resolve + History `Lần {N} (…): đạt`. Chưa đạt → History `Lần {N} (…): chưa đạt — {lý do}`.
   - Lỗi mới → finding mới, số thứ tự tiếp theo.
   - Cập nhật dòng **Commit**, **Kiểm chứng**, **Chưa kiểm**, dòng tóm tắt.
5. Còn finding ❌ chưa resolve → bước 4. Hết → bước 5 (sinh phần Domain Review / Architecture Review nếu còn placeholder; đã có thì giữ nguyên) → bước 7. Luồng giữ theo dòng **Luồng** trong report: Light review → giữ placeholder Light review, không sinh hai phần này.

---

## Quy tắc viết output

Áp dụng cho mọi nội dung trong report — finding Code Review, checklist Domain Review, gợi ý Architecture Review.

**Diễn đạt:** theo `references/writing-principles.md`. Giọng đồng nghiệp giải thích cho nhau: thẳng thắn, không nói giảm vấn đề thật, không phóng đại khi chưa có evidence.

**Link đến code:**

- **Text hiển thị ngắn:** `order_service.go:42`, hoặc `OrderService.Create` khi nói về method. Trùng tên file ở hai thư mục → thêm một cấp thư mục cha (`services/order.go:42`). Không viết đường dẫn đầy đủ trong text.
- **URL tương đối từ vị trí report** (`{detail_dir}/reviews/`) ra project root rồi tới file: đếm số segment của `{specs_dir}/{spec}/details/{detail}/reviews`. Mặc định `docs/specs/{spec}/details/{detail}/reviews/` → 6 segment → `../../../../../..`.
- **Chỉ link nơi vấn đề bắt nguồn** — không liệt kê mọi file liên quan.

```
✅ [order_service.go:42](../../../../../../src/services/order_service.go#L42)
❌ [`src/services/order_service.go:42`](../../../../../../src/services/order_service.go#L42)   — text dài
❌ [order_service.go:42](src/services/order_service.go#L42)                                   — URL thiếu prefix, link hỏng
```

**ID trong spec** (BR-014, FR-02…): luôn kèm tóm tắt ngắn; link tới dòng nếu tìm được (grep ID trong `{detail_dir}/requirements.md`, `{detail_dir}/design.md`, `{spec_dir}/SRS.md`, `{spec_dir}/BD.md`) — VD: `[BR-014](../requirements.md#L45) (tối đa 99 sản phẩm mỗi đơn)`. Không viết ID đơn độc.

---

## Tạo file report

**Template:** `templates/review-report.md`

**Vị trí:** `{detail_dir}/reviews/report-{task}-YYMMDD-HHmm.md` — tạo thư mục nếu chưa có.

**Xác định `{task}`** (kebab-case). Không rõ phạm vi → hỏi một câu ngắn.

| Phạm vi review | `{task}` | Ví dụ tên file |
|----------------|----------|----------------|
| Một chức năng cụ thể | Tên chức năng | `report-comment-moderation-260920-1435.md` |
| Toàn bộ detail | `full` | `report-full-260920-1435.md` |
| Code theo `plan.md` | `plan` | `report-plan-260920-1435.md` |
| Code theo `cr_{cr}.md` | `cr-{cr}` | `report-cr-add-tag-filter-260920-1435.md` |
| Code theo `fixbug_{bug}.md` | `fixbug-{bug}` | `report-fixbug-login-timeout-260920-1435.md` |

**Placeholder** cho phần Domain Review và Architecture Review (thay toàn bộ nội dung phần đó):

| Khi nào | Nội dung |
|---------|----------|
| Vừa tạo report ở bước 3, chưa tới bước 5–6 | `_(Chưa thực hiện.)_` |
| Dev tự fix (bước 4) | `_(Chưa thực hiện — dev đang tự fix. Chạy lại review sau khi fix xong.)_` |
| Light review | `_(Bỏ qua — Light review: thay đổi nhỏ, rủi ro thấp. Chỉ cần Code Review là đủ để merge.)_` |

Trước khi thông báo (bước 7), mọi phần trong report phải có nội dung thật hoặc một placeholder ở bảng trên.
