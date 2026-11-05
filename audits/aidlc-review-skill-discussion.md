# Thảo luận: điều chỉnh skill `aidlc:review`

- **Ngày:** 2026-11-05
- **So sánh với:** `agent-skills:code-review-and-quality` (gọi qua `/agent-skills:review`)
- **Phạm vi:** cách điều tra và cách diễn đạt, trình bày report. Workflow để thảo luận sau, mục 4 chỉ ghi nhận sơ bộ.
- **Trạng thái:** đã chốt (mục 7) và đã sửa skill (mục 8). Workflow thảo luận sau.
- Khi sửa thì theo § Nguyên tắc refactor trong [aidlc-skills-workflow-review.md](aidlc-skills-workflow-review.md).

## Tóm tắt

`agent-skills` tốt hơn ở ba điểm:
- **Điều tra:** hỏi theo từng góc nhìn và kiểm chứng finding trước khi báo, thay vì chấm điểm toàn bộ checklist.
- **Diễn đạt:** mỗi finding ngắn, có mức độ nghiêm trọng rõ ràng, đề xuất cách sửa cụ thể, và đặt vấn đề quan trọng lên đầu.
- **Report:** ít chữ hơn vì không có các phần chỉ để ghi sổ (đếm tiêu chí, liệt kê mọi file, đường dẫn đầy đủ).

Skill của mình có ba thứ `agent-skills` không có và nên giữ: **phạm vi ảnh hưởng có evidence**, **checklist cho những điểm chỉ dev xác nhận được**, và **lịch sử re-review**. Hướng đề xuất: lấy cách điều tra và diễn đạt của `agent-skills`, giữ ba phần riêng này nhưng viết gọn lại.

---

## 1. Cách điều tra

| | `aidlc:review` hiện tại | `agent-skills` |
|---|---|---|
| Điểm bắt đầu | Đọc từng file trong scope | Hiểu ý định thay đổi (làm gì, theo spec nào, hành vi mong đợi) |
| Test | Không có bước riêng | **Đọc test trước**, vì test cho thấy ý định và độ phủ. Kiểm bằng thực nghiệm: đảo một điều kiện rồi chạy test, test vẫn xanh thì là finding |
| Cách soi code | Chấm **toàn bộ** ~30 tiêu chí (7 nhóm) để đếm ✅/❌/⚠️/N/A | 5 góc nhìn dạng **câu hỏi** (Correctness, Readability, Architecture, Security, Performance), chỉ báo cái tìm thấy |
| Trước khi báo finding | Không có bước kiểm lại | Đối chiếu với caller, guard và test liên quan; nếu chúng đã chặn được thì bỏ finding |
| Lỗi có sẵn và lỗi mới | Không phân biệt | Ghi riêng lỗi đã có từ trước và lỗi do thay đổi này gây ra |
| Không có finding | Vẫn phải in bảng tổng hợp | "Zero findings là kết quả hợp lệ, không bịa finding" |
| Kiểm tra việc verify | Không có | Hỏi test nào đã chạy, build có pass không, đã test tay chưa |

**Vấn đề của cách hiện tại:**
- **Công sức đi vào việc ghi sổ.** Agent phải xét đủ ~30 tiêu chí chỉ để ra con số `✅ X / ❌ Y / ⚠️ Z / N/A W`. Con số này không giúp ai quyết định merge.
- **Có tiêu chí không kiểm được bằng cách đọc code.** Ví dụ CORR-01 "Happy path chạy đúng end-to-end" cần chạy test, nhưng skill không yêu cầu chạy test hay lint.
- **Có tiêu chí là việc của tool.** CONV-02 (format, khoảng trắng) là việc của linter. Đưa vào review chỉ tạo noise.
- **Dễ báo nhầm.** Không có bước đối chiếu với caller, guard và test, nên agent có thể báo lỗi mà thực tế đã được chặn ở chỗ khác.

**Đề xuất:**
1. **Thứ tự điều tra:** hiểu ý định → đọc test → soi code theo các góc nhìn → kiểm lại từng finding → hỏi việc verify. Nếu repo có lệnh test/lint thì chạy.
2. **Đổi `ai-review-criteria.md`** từ checklist chấm điểm thành **danh sách câu hỏi gợi ý** theo góc nhìn. Giữ các điểm đặc thù cho code do AI viết, vì `agent-skills` không có, ví dụ: thêm tính năng ngoài spec (SCOPE), hardcode config, idempotency. Bỏ CONV-02 và những tiêu chí đã có linter lo.
3. **Bỏ bảng đếm theo tiêu chí.** Thay bằng số finding theo mức độ, ví dụ `1 Critical · 2 Required · 3 Optional`.
4. **Thêm bước kiểm lại finding** và **nhãn lỗi có sẵn / lỗi mới**.
5. **Phạm vi ảnh hưởng: giữ.** Phần này có giá trị riêng cho team, vì dev xác nhận impact. Nhưng `impact-analysis-strategy.md` dài 574 dòng; khi sửa nên xem lại phần nào agent thực sự cần.

---

## 2. Cách diễn đạt

| | `aidlc:review` hiện tại | `agent-skills` |
|---|---|---|
| Mức độ | ❌ Fail / ⚠️ Warning / N/A | **Critical** / Required (không nhãn) / **Optional** · **Consider** / **Nit** / **FYI**, mỗi mức nói rõ dev phải làm gì |
| Thứ tự | Đánh số theo thứ tự tiêu chí | **Vấn đề quan trọng lên trước**: correctness, security → cấu trúc → còn lại. "Một vấn đề cấu trúc và mười nit thì vấn đề cấu trúc chính là bài review" |
| Một finding | 5 field cố định: Hiện trạng / Vấn đề–Rủi ro / Vị trí / Đề xuất / Action | Một nhận xét ngắn: vấn đề + vì sao quan trọng + cách sửa, kèm `file:line` |
| Đề xuất sửa | "Đề xuất fix cụ thể \| Dev tự xác nhận \| để trống" | Đề xuất **một cách tái cấu trúc cụ thể**, không chỉ nói "phức tạp" |
| Giọng | Quy định chi tiết qua `writing-principles.md` (533 dòng) | Thẳng thắn, không nói giảm vấn đề thật, có số liệu khi được ("N+1 thêm ~50ms mỗi item") |

**Vấn đề của cách hiện tại:**
- **5 field bắt buộc làm finding nào cũng dài như nhau,** kể cả lỗi nhỏ. Việc bắt tách fact và inference thành hai field riêng dẫn tới câu lặp ý. Phân biệt fact với inference nên là nguyên tắc khi viết câu, không cần thành field.
- **❌ / ⚠️ không cho dev biết phải làm gì.** ⚠️ có thể là "nên sửa" hoặc "chỉ để biết".
- **Quy tắc trích dẫn ID quá nặng.** Mỗi ID phải có tóm tắt kèm link dòng, method phải có đường dẫn đầy đủ. Kết quả là câu dài và khó đọc.

**Đề xuất format một finding** (cùng một ví dụ):

Hiện tại:
```markdown
- [ ] #3 ❌: Edge case được xử lý
  - **Hiện trạng:** Hàm [`src/services/order_service.go:OrderService.Create`](../../../../../../src/services/order_service.go#L15) không kiểm tra `items` rỗng trước khi tính tổng.
  - **Vấn đề / Rủi ro:** Khi client gửi đơn không có sản phẩm, hệ thống có thể tạo đơn 0 đồng.
  - **Vị trí:** [`src/services/order_service.go:42`](../../../../../../src/services/order_service.go#L42), [`src/handlers/order_handler.go:18`](../../../../../../src/handlers/order_handler.go#L18), [`src/models/order.go:7`](../../../../../../src/models/order.go#L7)
  - **Đề xuất:** Thêm kiểm tra `items` rỗng.
  - **Action:** _(Ghi: **hành động** — **lý do**. …)_
```

Đề xuất:
```markdown
- [ ] #3 **Required** — Đơn không có sản phẩm vẫn được tạo · [order_service.go:42](../../../../../../src/services/order_service.go#L42)
  `Create` không kiểm tra `items` rỗng, nên request không có sản phẩm tạo ra đơn 0 đồng và vẫn trừ lượt khuyến mãi của khách.
  **Sửa:** trả `400` khi `items` rỗng, trước bước tính tổng; thêm test cho case này.
  **Action:** _(dev ghi: hành động — lý do)_
```

Format đề xuất thay đổi những gì:
- Title nói **hậu quả**, không lặp tên tiêu chí.
- Chỉ link **một vị trí: nơi vấn đề bắt nguồn.**
- Fact và inference vẫn tách nhau, nhưng bằng câu chữ, không bằng field.
- Giữ `Action` và checkbox, vì workflow re-review cần chúng.

---

## 3. Link và danh sách file trong report

**Hiện tại:**
- Text hiển thị phải là đường dẫn đầy đủ từ project root.
- URL thêm prefix tương đối, ví dụ `../../../../../../`.
- Method phải ghi `path/file.go:Class.Method`.
- Header liệt kê mọi file trong scope.
- Một finding liệt kê nhiều vị trí.

**Đề xuất:**
1. **Text hiển thị ngắn:** `order_service.go:42`, hoặc `OrderService.Create` khi nói về method. Nếu trùng tên file ở hai thư mục thì thêm một cấp thư mục cha (`services/order.go:42`).
2. **URL giữ đường dẫn tương đối** để bấm được, vì report nằm trong `{detail_dir}/review/`. Khi xem markdown đã render thì chỉ thấy text ngắn; chỉ khi đọc file thô mới thấy URL dài. Nếu muốn file thô cũng gọn thì phải bỏ link và mất khả năng bấm. Tôi đề xuất giữ link.
3. **Mỗi finding chỉ link nơi vấn đề bắt nguồn.** Caller hay file liên quan chỉ nhắc khi cần để hiểu vấn đề.
4. **Header bỏ danh sách file.** Thay bằng một dòng scope: tên feature, PR hoặc commit range, và số file.
5. **Bảng phạm vi ảnh hưởng:** cột `Refer` giữ dạng `nơi thay đổi → evidence`, mỗi đầu một vị trí, text ngắn.

---

## 4. Workflow — ghi nhận sơ bộ, thảo luận sau

- **`agent-skills` có 5 bước gọn:** hiểu ý định → test → code → phân loại finding → kiểm việc verify. Mỗi bước một việc, khớp với § Nguyên tắc refactor.
- **`aidlc:review` có 3 tầng AI / Dev / Tech Lead.** Đây là quy trình riêng của team và có giá trị (tầng Dev là những điểm chỉ người kiểm được). Nhưng các nhánh lỗi, AI fix và re-review vẫn đang đứt, như đã ghi ở mục 1 của [aidlc-skills-workflow-review.md](aidlc-skills-workflow-review.md).
- Khi sửa cách điều tra theo mục 1, Step 1 (AI Review) gần như sẽ dùng lại 5 bước của `agent-skills`. Các tầng Dev, Tech Lead và nhánh re-review sẽ chốt ở lần thảo luận workflow.

---

## 5. Những phần của `aidlc:review` nên giữ

| Phần | Lý do giữ | Cần chỉnh |
|---|---|---|
| Phạm vi ảnh hưởng có evidence | Giúp dev và tester biết test lại chỗ nào; `agent-skills` không có | Text link ngắn; xem lại độ dài file strategy |
| Dev Self-Review (tối đa 10 mục) | Những điểm chỉ người xác nhận được (ý định nghiệp vụ, rule ngầm, migration trên dữ liệu thật) | Dùng format finding mới |
| Gợi ý Peer Review (2–4 câu hỏi) | Tập trung tech lead vào góc nhìn hệ thống | Giữ nguyên |
| Action + History khi re-review | Truy vết ai sửa gì, sửa lần mấy | Giữ, gắn vào format finding mới |
| Light review | Không tốn công cho thay đổi nhỏ | Đã tham chiếu `shared/light-change.md` |

---

## 6. Cần chốt trước khi sửa

1. **Nhãn mức độ:** dùng nguyên tiếng Anh như `agent-skills` (`Critical`, `Required`, `Optional`, `Nit`, `FYI`), hay Việt hoá? Đề xuất: giữ tiếng Anh, vì đây là thuật ngữ quen thuộc trong code review.
2. **Bảng đếm tiêu chí:** bỏ và thay bằng số finding theo mức độ? Đề xuất: bỏ.
3. **`ai-review-criteria.md`:** đổi từ checklist chấm điểm sang câu hỏi gợi ý theo góc nhìn, giữ các điểm riêng cho code AI viết?
4. **Format finding:** dùng mẫu ở mục 2?
5. **Link:** text ngắn và URL tương đối như mục 3?
6. **Chạy test/lint trong lúc review** khi repo có lệnh: đồng ý không? Có rủi ro chạy lâu hoặc phụ thuộc môi trường.
7. **`writing-principles.md` (533 dòng):** rút gọn trong lần này, hay để sau? Workflow và testcase cũng có file cùng tên nhưng nội dung khác nhau, nên có thể cần gộp ra `shared/` sau.

---

## 7. Kết quả chốt (2026-11-05)

| # | Quyết định |
|---|---|
| 1 | Nhãn tiếng Anh, có icon đứng trước: **❌ Critical**, **❌ Required** (phải sửa trước merge); **⚠️ Optional / Consider**, **⚠️ Nit**, **⚠️ FYI** (không bắt buộc) |
| 2 | Bỏ bảng đếm theo tiêu chí; tóm tắt bằng số finding theo mức độ |
| 3 | `ai-review-criteria.md` đổi thành câu hỏi gợi ý theo góc nhìn, giữ các điểm riêng cho code AI viết |
| 4 | Dùng format finding như mẫu ở mục 2 |
| 5 | Link: text ngắn, URL tương đối; mỗi finding chỉ link nơi vấn đề bắt nguồn; header bỏ danh sách file |
| 6 | Chạy test/lint trong lúc review khi repo có lệnh |
| 7 | Rút gọn `writing-principles.md` của review trong lần này; việc gộp với bản của workflow/testcase ra `shared/` để sau |

---

## 8. Trạng thái sửa: ✅ Đã sửa (2026-11-05, review `3.0.0`) — chưa commit, chưa sync `dict/`, chưa chạy eval

Sửa theo mục 7 và § Nguyên tắc refactor. Workflow (các nhánh fix, re-review) chưa đổi.

- **`SKILL.md` — AI Review:** 7 bước, mỗi bước một việc: hiểu ý định → đọc test và chạy test/lint → phạm vi ảnh hưởng → soi code → kiểm chứng finding → phân loại và sắp xếp → ghi report. Bảng mức độ ❌/⚠️ và § Format finding là nơi định nghĩa duy nhất; template, re-review và writing-principles đều tham chiếu về đây.
- **`SKILL.md` — Quy tắc viết output:** text link ngắn, URL tương đối, chỉ link nơi phát sinh. Bỏ quy tắc trích dẫn tiêu chí (không còn mã tiêu chí).
- **`templates/review-report.md`:** header một dòng Scope và dòng Luồng; thêm dòng Kiểm chứng; tóm tắt theo mức độ; finding mẫu theo format mới.
- **`references/ai-review-criteria.md`:** câu hỏi theo 8 góc nhìn, mỗi góc có "AI hay sai ở đâu"; thêm Performance.
- **`references/writing-principles.md`:** 533 → 79 dòng.
- **`references/impact-analysis-strategy.md`:** chỉ sửa format cột `Refer` (574 dòng còn lại chưa rút gọn — chưa nằm trong quyết định mục 7).
- **Không làm:** thử nghiệm đảo điều kiện rồi chạy test (mutation) như `agent-skills` gợi ý, vì cách này sửa file trong working tree của dev khi đang review; hiện chỉ hỏi "test có bắt được không" bằng suy luận.
- **File liên quan:** plugin `README.md` (ví dụ perspective dùng nhãn mới), `CHANGELOG.md`.

---

## 9. Thảo luận workflow (2026-11-05)

> Đánh giá dựa trên `SKILL.md` bản `3.0.0`. Đề xuất theo § Nguyên tắc refactor: mỗi bước làm một việc, các bước không chồng chức năng, mỗi quy tắc chỉ định nghĩa ở một nơi.

### 9.1. Workflow hiện tại

Thứ tự thực hiện nằm rải ở 8 section và dùng 4 cách đánh số khác nhau:

| Section | Đánh số | Vai trò thực tế |
|---|---|---|
| Tổng quan | Step 1/2/3 | Ba **phần** của report, gắn với ba vai trò (AI, Dev, Tech Lead), không phải thứ tự AI thực hiện |
| Trước khi bắt đầu | 0–6 | Thu thập context |
| Phân loại luồng review | — | Chọn Full / Light |
| AI Review | 1–7 | Điều tra (vừa sửa ở `3.0.0`) |
| Sau AI Review | "Bước bắt buộc" | Tạo report, hỏi dev khi có ❌ |
| Re-review | — | Kiểm tra lại sau khi fix |
| Dev Self-Review, Peer Review | — | Sinh nội dung hai phần sau của report |
| Tạo file report, Thông báo kết quả | 1–6 | Ghi file, báo user |

### 9.2. Vấn đề

| # | Vấn đề | Hậu quả |
|---|---|---|
| W1 | **Không có mục điều hướng duy nhất.** Agent phải tự ghép thứ tự từ 8 section. "Step 1/2/3" dễ bị hiểu là thứ tự AI chạy, trong khi AI sinh cả ba phần trong một lượt. | Dễ chạy sai thứ tự hoặc bỏ bước |
| W2 | **Không xác định mode.** Không có bước phân biệt review mới với re-review; "cập nhật file report hiện tại" nhưng không nói cách tìm file. | Agent tạo report mới khi lẽ ra phải cập nhật, mất History |
| W3 | **Nhánh AI fix không kiểm lại.** Sau khi sửa chỉ ghi "tiếp tục Step 2 và Step 3": không chạy lại test, không đánh `[x]`, không ghi Action/History. | Report vẫn hiện ❌ dù code đã sửa |
| W4 | **Dev tự fix → re-review không sinh Step 2/3.** Re-review chỉ kiểm tra finding ❌, không nói phải sinh hai phần đang để placeholder. | Report thiếu checklist Dev Self-Review, trong khi checklist này là điều kiện tạo MR |
| W5 | **Light review gặp ❌.** Light review bỏ Step 2/3, nhưng không nói nhánh hỏi fix có áp dụng không. | Không rõ có hỏi dev fix hay không |
| W6 | **Re-review không biết code nào đã đổi.** "Chỉ đọc code mới trong bản fix", nhưng report không ghi commit lúc review. | Agent đoán phạm vi thay đổi; dễ bỏ sót hoặc đọc lại cả scope |
| W7 | **Design drift chỉ kiểm khi re-review.** Code lệch `design.md` ở lần review đầu thì không bị bắt. | Lệch design lọt qua lần đầu |
| W8 | **Thời điểm thông báo không rõ.** Có chỗ thông báo sau Step 1, có chỗ thông báo cuối cùng. | Báo hai lần hoặc báo thiếu |
| W9 | **Report format cũ (`2.x`).** Re-review trên report có ❌ Fail / 5 field chưa có cách xử lý. | Một report lẫn hai format |
| W10 | **Trùng lặp nhỏ.** "Trước khi bắt đầu" và bước 1 của AI Review (hiểu ý định) cùng nói về context. Placeholder Light review và "dev đang tự fix" được định nghĩa ở cả SKILL.md lẫn template. | Sửa một chỗ, quên chỗ kia |

### 9.3. So với `agent-skills`

- **Workflow 5 bước** (hiểu ý định → test → code → phân loại → kiểm việc verify), mỗi bước một việc. Bước AI Review của mình (`3.0.0`) đã theo khung này.
- **Người review không tự sửa:** "Model A viết, Model B review, A xử lý feedback, người quyết định cuối". Nhánh AI fix của mình khác điểm này: cùng một phiên vừa review vừa sửa vừa kiểm lại, nên dễ thiên vị.
- **Kiểm kích thước thay đổi:** ~100 dòng là tốt, ~300 dòng chấp nhận được, ~1000 dòng thì nên tách. Skill của mình chưa có.
- **Dead code:** liệt kê và **hỏi trước khi xoá**. Skill của mình hỏi qua câu hỏi soi code §3 nhưng không nói "hỏi trước khi xoá" khi AI fix.
- **Không có:** ba tầng AI / Dev / Tech Lead, phạm vi ảnh hưởng, re-review có History. Đây là phần riêng của mình, nên giữ.

### 9.4. Đề xuất: một section `## Quy trình` làm điều hướng duy nhất

Đặt ngay sau phần config. Các section hiện có giữ làm phần chi tiết và được các bước trỏ tới. Đổi tên "Step 1/2/3" thành **phần AI Review / Dev Self-Review / Peer Review** của report, để không lẫn với các bước AI thực hiện.

```
0. Xác định mode
   Tìm {detail_dir}/review/report-{task}-*.md mới nhất (theo thời gian trong tên file).
   - User báo đã fix / yêu cầu review lại, và report đó còn finding ❌ chưa [x]
     hoặc phần Dev/Peer còn placeholder → Re-review (bước R)
   - Còn lại → Review mới (bước 1)

1. Thu thập context và hiểu ý định     ← gộp "Trước khi bắt đầu" + bước "Hiểu ý định"
2. Chọn Full / Light review
3. AI Review (test → phạm vi ảnh hưởng → soi code → kiểm chứng finding → phân loại)
   → tạo report: header (có commit đang review) + phần AI Review;
     phần Dev/Peer để placeholder "Chưa thực hiện"
4. Xử lý finding ❌ (áp dụng cả Light review)
   - Không có ❌ → bước 5
   - Có ❌ → hỏi dev "fix luôn hay tự fix?"
     a. Dev tự fix → giữ placeholder → bước 7 → DỪNG
     b. AI fix → sửa → chạy lại test/lint → cập nhật từng finding
        ([x], ✅, Action, History "Lần 1 (AI fix)") → còn ❌ thì hỏi lại; hết ❌ → bước 5
5. Light review → bước 7. Full review → sinh phần Dev Self-Review
6. Sinh phần Peer Review
7. Thông báo kết quả (một lần, cuối lượt chạy)

R. Re-review
   R1. Đọc report; report format cũ → xử lý theo quyết định D4
   R2. Đọc diff từ commit ghi trong header tới HEAD; kiểm tra lại các finding ❌ chưa [x]
       và các finding ⚠️ đã có Action; soi phần code mới bằng câu hỏi của bước 3
   R3. Cập nhật finding: đạt → [x] ✅ + History; chưa đạt → History "Lần N: chưa đạt — lý do";
       lỗi mới → finding mới với số thứ tự tiếp theo; cập nhật dòng commit và Kiểm chứng
   R4. Còn ❌ → bước 4. Hết ❌ → bước 5 (sinh phần Dev/Peer nếu còn placeholder) → bước 7
```

**Vấn đề nào được giải quyết ở bước nào:**

| Vấn đề | Bước |
|---|---|
| W1 Không có điều hướng | Section Quy trình + đổi tên Step thành "phần" |
| W2 Không xác định mode | Bước 0 |
| W3 AI fix không kiểm lại | Bước 4b |
| W4 Không sinh Step 2/3 sau re-review | R4 → bước 5 |
| W5 Light review gặp ❌ | Bước 4 áp dụng cho cả Light, bước 5 mới rẽ Light |
| W6 Không biết code nào đã đổi | Header ghi commit; R2 đọc diff từ commit đó |
| W7 Design drift | Đưa vào câu hỏi soi code §1 (`ai-review-criteria.md`) → chạy cả lần đầu và re-review; bỏ mục riêng trong Re-review |
| W8 Thời điểm thông báo | Chỉ bước 7 |
| W9 Report format cũ | R1 theo D4 |
| W10 Trùng lặp | Gộp bước 1. Placeholder chỉ định nghĩa ở SKILL.md, template trỏ về |

### 9.5. Cần chốt

| # | Câu hỏi | Lựa chọn | Đề xuất |
|---|---|---|---|
| D1 | Giữ nhánh **AI fix** trong skill review? | (a) Giữ, có bước kiểm lại như 4b · (b) Bỏ, AI chỉ review, dev hoặc workflow skill sửa | **(a)** — tiện cho dev. History ghi rõ "(AI fix)" để reviewer biết đây là bản tự sửa trong cùng phiên |
| D2 | Sau AI fix, có khuyến nghị **re-review ở phiên mới** không? | (a) Luôn khuyến nghị · (b) Chỉ khi có ❌ Critical · (c) Không | **(b)** — Critical thường là bảo mật hoặc mất dữ liệu, đáng một lượt kiểm độc lập |
| D3 | Thêm **kiểm kích thước thay đổi** như `agent-skills`? | (a) Diff > ~1000 dòng → ⚠️ Consider "nên tách" · (b) Không | **(a)** — chỉ là gợi ý, không chặn |
| D4 | **Report format cũ** khi re-review? | (a) Chuyển các entry cũ sang format mới (❌ Fail → ❌ Required, ⚠️ Warning → ⚠️ Consider; Hiện trạng + Vấn đề → câu giải thích; Vị trí → một link; Đề xuất → Sửa; giữ Action/History) · (b) Coi như review mới: tạo report mới, link tới report cũ · (c) Giữ format cũ cho report đó | **(a)** — giữ được History và một report chỉ có một format. Ghi vào History "Lần N: chuyển sang format 3.0" |
| D5 | Tìm report để re-review khi có **nhiều report cùng `{task}`**? | (a) Lấy bản mới nhất theo thời gian trong tên · (b) Hỏi user khi có từ 2 bản trở lên còn ❌ chưa đóng | **(a)**, và nêu tên file đã chọn trong thông báo |
| D6 | **Dead code khi AI fix:** hỏi trước khi xoá như `agent-skills`? | (a) Có · (b) Không | **(a)** |

### 9.6. Kết quả chốt (2026-11-05)

- **D1–D6:** theo cột "Đề xuất" ở 9.5.
- **Thêm — config bỏ qua phân tích phạm vi ảnh hưởng:** key `review_impact_analysis` trong `aidlc.config.yml`, **mặc định `false`** (không phân tích), để các dự án không cần bước này không phải tốn công. `true` → bật bước phân tích, bảng "Phạm vi ảnh hưởng" trong report và mục dev xác nhận phạm vi ảnh hưởng.
- **Thêm — đổi tên Peer Review → Tech Review:** tên phần report, tên section trong SKILL.md, `references/peer-review-guide.md` → `references/tech-review-guide.md`.

### 9.7. Trạng thái sửa: ✅ Đã sửa (2026-11-05, review `4.0.0`) — chưa commit, chưa sync `dict/`, chưa chạy eval

- **`SKILL.md` viết lại theo thứ tự bước:** § Quy trình (0–7 + R) là điều hướng duy nhất; mỗi bước có section cùng số. Giải quyết W1–W10 như bảng ở 9.4; D1–D6 áp dụng đúng đề xuất.
- **Config `review_impact_analysis`** (mặc định `false`) trong `shared/config.md` và `shared/aidlc.config.yml`. Tắt → bỏ bước phân tích, bảng "Phạm vi ảnh hưởng" và mục dev xác nhận phạm vi ảnh hưởng.
- **Peer Review → Tech Review:** SKILL.md, template, `references/tech-review-guide.md` (đổi tên file), plugin `README.md`. Bỏ cách gọi "Step 1/2/3" ở mọi file của skill.
- **Template:** thêm dòng `Commit`; mục phạm vi ảnh hưởng ghi rõ chỉ có khi bật config; placeholder trỏ về bảng duy nhất ở SKILL.md § Tạo file report.
- **`ai-review-criteria.md` §1:** thêm câu hỏi lệch `design.md` / BD (thay mục Design Drift riêng của re-review).
- **Chưa kiểm:** chưa chạy thử với report thật, kể cả việc chuyển report format cũ.
