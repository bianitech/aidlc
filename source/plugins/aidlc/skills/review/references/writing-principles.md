# Nguyên tắc diễn đạt trong report review

> Format finding, nhãn mức độ và cách viết link nằm ở `SKILL.md` (§ Format finding, § Quy tắc viết output). File này chỉ nói cách viết câu.

## 1. Mục tiêu

Người đọc hiểu đúng vấn đề, hiểu hậu quả và biết cần làm gì — mà không phải tự giải mã cách AI diễn đạt. Ưu tiên theo thứ tự: **dễ hiểu → đúng và đủ → ngắn → giữ đúng technical context**.

Chỉ đưa thông tin giúp người đọc hiểu, quyết định hoặc hành động. Không viết để chứng tỏ AI đã đọc nhiều.

## 2. Viết cho người đọc, không chép lại quá trình suy luận

Mỗi phần của report có người đọc riêng:

| Phần | Viết ở góc nhìn | Người đọc | Dùng để | Đã biết |
|------|-----------------|-----------|---------|---------|
| Code Review | Reviewer | Dev | Sửa finding | Code change; chưa biết vấn đề |
| Domain Review | Người soạn checklist cho dev | Dev | Tự kiểm và xác nhận trước khi tạo MR hoặc merge | Code change |
| Architecture Review | Người gợi ý cho người review | Tech lead trên MR, hoặc dev khi không dùng MR | Biết cần soi gì ở góc nhìn hệ thống, quyết định merge | Hệ thống; có thể chưa đọc diff |

- **Điều quan trọng nhất trước:** vấn đề và hậu quả → giải thích cần thiết → chi tiết kỹ thuật. Không mở đầu bằng implementation detail khi người đọc chưa biết vấn đề là gì.
- **Không chép chuỗi suy luận nội bộ** dạng `A` → `B` → `C`. Viết thành câu tự nhiên, chỉ giữ những bước người đọc cần.
- **Không dump evidence.** Bỏ một chi tiết mà người đọc vẫn hiểu "vấn đề là gì → vì sao → cần làm gì" thì bỏ chi tiết đó.
- **Không trộn nhiều tầng trong một đoạn** (nghiệp vụ → internals của DB → UI → deployment). Cần nhiều tầng thì tách câu theo thứ tự: hành vi → nguyên nhân kỹ thuật → hậu quả → việc cần làm.

## 3. Câu

- **Một câu một ý.** Tách câu khi chuyển từ hiện trạng → ngoại lệ → hậu quả → câu hỏi. Không nối nhiều ý độc lập bằng dấu phẩy, `;`, "nhưng", "đồng thời".
- **Chủ thể rõ ràng, câu chủ động:** nói rõ ai làm gì — hệ thống, function, DB, client, team.

## 4. Thuật ngữ và ngôn ngữ

- **Giữ nguyên** technical term phổ biến (`API`, `cache`, `queue`, `GSI`, `RCU`, `endpoint`, `latency`…) và mọi identifier trong code (`is_limit_reached`, `ERR_BUSINESS_DSP_LIMIT_BLOCKED`) — chính xác từng ký tự.
- **Phần còn lại của câu dùng ngôn ngữ output** cho động từ, quan hệ, mô tả hành vi.
- Tránh hai lỗi ngược nhau:
  - Dịch máy móc: `party` (listening party) → "phòng tiệc".
  - Giữ quá nhiều tiếng Anh: "Khi party chưa full, function vẫn scan all pages để accumulate Count." → "Khi phòng còn vắng, function vẫn phải quét toàn bộ các trang để cộng dồn sĩ số."
- **Một khái niệm một tên** trong cả report: đã gọi "phòng" thì không đổi sang "party", "room"; `Fan` không đổi sang `user`; `limit` không đổi sang `threshold` — trừ khi là khái niệm khác.

## 5. Fact, inference, câu hỏi — nói đúng mức

| Loại | Cách viết | Ví dụ |
|------|-----------|-------|
| **Fact** — có evidence từ code/config/test | Khẳng định | `prod.yaml` không có `s3.paths.limit`. |
| **Inference** — hệ quả suy ra | Theo điều kiện: "khi…", "sẽ… nếu…", "có thể…" | Khi deploy production với config này, handler có thể trả HTTP 500. |
| **Chưa đủ evidence** | Câu hỏi cần xác nhận | Cần xác nhận RCU có nằm trong budget khi nhiều Fan cùng gọi `check-limit` không. |

- Không dùng "chắc chắn", "rất nghiêm trọng", "ảnh hưởng lớn" khi evidence không chứng minh được mức đó.
- Có số liệu thì nêu: "thêm ~50ms mỗi item" tốt hơn "có thể chậm".
- **Đừng gọi là bug khi behavior không sai.** Code đúng nhưng khó đọc là ⚠️ Nit/Consider, nói rõ "không sai behavior, nhưng…".
- **Hậu quả** trả lời "nếu chuyện này xảy ra thì điều gì thay đổi?", không lặp lại implementation ("query nhiều page nên query nhiều page").
- **Câu hỏi tốt** có đủ: điều kiện xảy ra + hành vi đáng lo + tiêu chí cần xác nhận.
- **Finding ❌ phải có fact và tình huống cụ thể** (input/trạng thái nào → kết quả sai nào). Chỉ có câu hỏi, không có fact → không phải finding Code Review; đưa vào Domain Review hoặc Architecture Review (SKILL.md bước 3.4).

## 6. Đề xuất sửa

- Gắn trực tiếp với vấn đề. "Tối ưu DynamoDB" là quá chung.
- Vấn đề cấu trúc → nêu cách tái cấu trúc cụ thể, ưu tiên cách làm bớt thành phần thay vì dời độ phức tạp sang chỗ khác:
  - Thay chuỗi điều kiện bằng model có kiểu hoặc dispatcher rõ ràng.
  - Gộp các nhánh trùng nhau thành một flow.
  - Tách điều phối khỏi logic nghiệp vụ.
  - Đưa logic riêng của feature ra khỏi module dùng chung.
  - Dùng helper chuẩn đã có thay vì bản gần giống tự viết.
  - Xoá wrapper chỉ chuyển tiếp mà không làm API rõ hơn.
- Trade-off quan trọng thì nêu vài phương án, nhưng không trình bày một phương án như kết luận khi chưa đủ thông tin.

## 7. Ví dụ

Không nên — một câu dài, chuỗi suy luận nội bộ, khẳng định quá mức, đường dẫn dài:

```markdown
- [ ] #2 ⚠️: Scalability
  - **Hiện trạng:** [`src/check_limit/lambda_function.py:is_limit_reached`](../../../../../../src/check_limit/lambda_function.py#L243) early-stop khi `total >= limit`, nhưng khi party còn xa ngưỡng, mỗi call vẫn scan toàn bộ pages GSI để accumulate `Count`, RCU per call ~ Fan connected.
  - **Vấn đề / Rủi ro:** Tải cao sẽ vượt RCU budget.
```

Nên:

```markdown
- [ ] #2 ⚠️ **Consider** — Mỗi lần kiểm tra giới hạn phải đọc toàn bộ danh sách Fan khi phòng còn vắng · [lambda_function.py:243](../../../../../../src/check_limit/lambda_function.py#L243)
  `is_limit_reached` dừng sớm khi đủ `limit`. Tuy nhiên, khi phòng còn xa ngưỡng — ví dụ 50/1000 Fan — hàm vẫn quét từng trang của GSI để cộng dồn sĩ số, nên RCU mỗi lần gọi tăng theo số Fan trong phòng. Cần xác nhận mức RCU này có nằm trong budget khi nhiều Fan cùng gọi `check-limit` trước khi connect không.
  **Sửa:** Nếu vượt budget, thay cách đếm bằng một counter cập nhật khi Fan connect/disconnect.
  **Action:** _(dev ghi)_
```

## 8. Tự kiểm trước khi ghi

Đọc to từng finding. Đúng về kỹ thuật nhưng khó đọc → viết lại. Mục tiêu là truyền cùng một insight với ít công đọc nhất mà không mất độ chính xác.
