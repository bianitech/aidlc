# Content writing principles

## 1. Goal

Output must help the reader **understand the problem correctly, understand the impact, and know what to consider or do next**, without having to decode the AI's phrasing.

Priority order:

1. **Easy to understand**
2. **Correct and complete**
3. **Concise**
4. **Preserve technical context**

Do not write to show that the AI has understood a lot of information. Only include what the reader needs to understand, decide, or act.

---

## 2. Core principles

### 2.1. Write for the reader, not by dumping internal reasoning structure

Do not carry the AI's internal analysis structure directly into the output.

For example, avoid:

> `party chưa đầy` → `scan toàn bộ page` → `RCU tương đương Fan connected` → `high load` → `budget`

Turn it into a natural paragraph instead:

> Khi phòng còn vắng — ví dụ mới có 50/1000 Fan — hệ thống vẫn phải quét qua từng trang của GSI để cộng dồn sĩ số. Vì vậy, chi phí RCU của mỗi lần gọi tăng theo số lượng Fan đang có trong phòng. Khi nhiều Fan cùng gọi `check-limit`, cần xác nhận mức tiêu thụ này có nằm trong RCU budget hay không.

**Principle:** the AI may reason through many steps, but the output should only keep the steps the reader needs to understand the problem.

---

### 2.2. One sentence should carry only one main idea

Do not chain too many clauses with commas, semicolons, or connectors like "but", "and", "while" when they form multiple independent ideas.

Instead of:

> `is_limit_reached` early-stop khi `total >= limit`, nhưng khi party còn xa ngưỡng, mỗi lần gọi vẫn phải quét toàn bộ các trang GSI để cộng dồn `Count`.

Write:

> Hàm `is_limit_reached` có cơ chế early-stop khi `total >= limit`. Tuy nhiên, khi phòng còn xa ngưỡng, hệ thống vẫn phải quét toàn bộ các trang GSI để cộng dồn sĩ số.

Split sentences at transitions such as **current state → exception → impact → question/risk**.

---

### 2.3. Prefer active voice with a clear subject

Avoid sentences that force the reader to guess "who does what."

Avoid:

> Chi phí RCU tiêu thụ tương đương với số lượng Fan connected.

Prefer:

> Mỗi lần gọi phải đọc dữ liệu của các Fan đang connected, nên lượng RCU tiêu thụ tăng theo số lượng Fan trong phòng.

When the subject can be identified, state it explicitly:

- What the **system** does
- What the **function** does
- What **DynamoDB** must do
- What the **client/app** receives
- What the **team** needs to confirm

---

## 3. Default structure for a finding

A finding should follow the flow:

> **Current state → Problem → Impact/Risk → What needs to be confirmed or done**

All four parts are not required if the finding is simple.

### 3.1. Current state

Briefly state what the code currently does.

Example:

> Trong `lambda_function.py` (dòng 243), hàm `is_limit_reached` sử dụng `early-stop` khi tổng số Fan đạt `limit`.

### 3.2. Problem

Explain the notable behavior or the unclear point.

> Tuy nhiên, khi phòng còn xa ngưỡng — ví dụ mới có 50/1000 Fan — hàm vẫn phải quét qua từng trang của GSI để cộng dồn sĩ số.

### 3.3. Impact / Risk

State the consequence clearly, not just restate the behavior.

> Vì vậy, lượng RCU tiêu thụ cho mỗi lần gọi tăng theo số lượng Fan đang có trong phòng. Nếu nhiều Fan cùng gọi `check-limit`, chi phí đọc DynamoDB có thể tăng nhanh theo số request đồng thời.

### 3.4. What needs to be confirmed / done

If there isn't enough information to conclude, phrase it as a verification question instead of an assertion.

> Cần xác nhận mức RCU này có nằm trong budget khi có nhiều Fan gọi `check-limit` đồng thời hay không.

---

## 4. How to phrase technical terms

### 4.1. Keep important technical terms as-is

Do not mechanically translate terms that are already common in IT or that are specific names in the codebase.

Keep words such as:

`API`, `database`, `DynamoDB`, `GSI`, `RCU`, `cache`, `deployment`, `endpoint`, `branch`, `commit`, `queue`, `worker`, `pipeline`, `latency`, `early-stop`, `limit`, `request`, `response`, `handler`, `function`.

If a term is a name in the code, **keep it exactly as-is**.

Example:

- `is_limit_reached`
- `dsp_limit_blocked`
- `ERR_BUSINESS_DSP_LIMIT_BLOCKED`

### 4.2. Phrase the text around technical terms in the output language

Not needing to translate technical terms does not mean the whole sentence should stay in the technical term's language.

The text surrounding technical terms must use the language specified for the output, while keeping common technical terms or necessary identifiers as-is.

Avoid:

> `party` chưa đầy → `query` toàn bộ pages → `Count` accumulation.

Prefer:

> Khi phòng còn vắng, hệ thống vẫn phải quét qua từng trang của GSI để cộng dồn sĩ số.

Avoid:

> `RCU consumption per call` tương đương `Fan connected`.

Prefer:

> Lượng RCU tiêu thụ cho mỗi lần gọi tăng theo số lượng Fan đang có trong phòng.

**Rule:**
    - The sentence's language = the requested output language.
    - Keep technical concept names as-is, but use the output language for verbs, relations, and behavior descriptions so the sentence reads naturally.
    - Common technical terms = kept as-is if translating would break naturalness or accuracy.
    - Code identifiers / API / error codes / config keys = always kept exactly as-is.

---

## 5. Do not localize the technical concept, but do localize the sentence

There are two opposite mistakes:

### Mistake 1 — Mechanical translation

> "phòng tiệc chưa đầy"

if in context `party` is actually a listening party.

Use a natural, consistent name instead, such as:

> "phòng còn vắng"
> "phòng đang có 50/1000 Fan"

### Mistake 2 — Keeping too much English

> Khi party chưa full, function vẫn scan all pages của GSI để accumulate Count.

This sentence keeps the technical terms but isn't natural.

Prefer:

> Khi phòng còn vắng, function vẫn phải quét toàn bộ các trang của GSI để cộng dồn sĩ số.

---

## 6. Consistent terminology

A single concept should use **only one name** within the same report.

For example, if you've chosen:

> "phòng"

do not switch to:

> "party" → "room" → "phòng nghe" → "listening party"

unless the concepts are genuinely different.

Similarly:

- `Fan` → do not switch to `user` when referring to the correct Fan entity.
- `limit` → do not switch to `threshold` without a reason.
- `RCU` → do not call it "DynamoDB capacity" at one point and "read cost" at another when referring to the same concept.

---

## 7. Progressive disclosure

Information should appear in this order:

> **Most important → necessary explanation → technical detail → edge case**

Do not open with an implementation detail if the reader doesn't yet know what the problem is.

### Avoid

> `lambda_function.py:243` gọi `query` với `ExclusiveStartKey`, sau đó kiểm tra `LastEvaluatedKey`...

if the finding's purpose is to warn about RCU cost.

### Prefer

> Khi phòng còn vắng, hệ thống vẫn phải đọc toàn bộ danh sách Fan qua nhiều trang của GSI. Điều này làm chi phí RCU tăng theo số lượng Fan.

Then add:

> Implementation nằm tại `lambda_function.py:243`, nơi function tiếp tục query khi còn `LastEvaluatedKey`.

---

## 8. Do not dump evidence

Evidence exists to **prove the finding**, not to recount the entire analysis process.

Only include:

- the file/line directly relevant;
- the behavior that needs proving;
- the dependency or data flow, if needed to understand the impact.

Do not include a long list of code details if they don't change the conclusion.

### Practical rule

If, after removing a detail, the reader still understands:

> **What the finding is → why it's a problem → what needs to be done**

then that detail can be moved to a reference or dropped from the main write-up.

---

## 9. Distinguish fact, inference, and question

This is a mandatory principle in code review.

### Fact

State directly when there is evidence from code/config/test.

> `prod.yaml` không có `s3.paths.limit`.

### Inference

Must be phrased with an appropriate level of certainty.

Avoid:

> Production chắc chắn sẽ fail.

Prefer:

> Khi deploy production với config hiện tại, `YAMLConfig(env='prod').get('s3.paths.limit')` sẽ không có giá trị. Handler có thể trả HTTP 500 cho request này.

### Question / needs confirmation

Do not turn a technical question into a conclusion.

Avoid:

> RCU chắc chắn vượt budget.

Prefer:

> Cần xác nhận mức RCU tiêu thụ này có nằm trong budget khi nhiều Fan gọi `check-limit` đồng thời hay không.

---

## 10. Phrase risk at the right level

Do not exaggerate risk.

Distinguish:

- **Bug:** incorrect behavior or a requirement violation.
- **Risk:** current behavior could cause a problem under a specific condition.
- **Concern:** a point the team needs to confirm or consider.
- **Readability / maintainability:** does not affect behavior but makes the code harder to understand or maintain.

Example:

> `return total >= limit` luôn trả `False` sau khi loop kết thúc bình thường.

If the behavior isn't actually wrong, don't call it a bug.

Write instead:

> Code không sai behavior, nhưng biểu thức `total >= limit` khiến intent khó đọc hơn vì ở nhánh này `total` đã biết là nhỏ hơn `limit`. Có thể đổi thành `return False` để thể hiện rõ intent.

---

## 11. How to write questions in a review

A question must help the reader know **what exactly needs to be verified**.

Avoid:

> RCU có vừa budget không?

Prefer:

> Khi nhiều Fan cùng gọi `check-limit` trước khi connect, tổng RCU tiêu thụ có nằm trong budget của Lambda/DynamoDB không?

A good question usually contains:

1. **The triggering condition**
2. **The behavior causing concern**
3. **The criterion to confirm**

Example:

> Khi nhiều Fan cùng gọi `check-limit` trước khi connect, lượng RCU phát sinh từ việc quét toàn bộ GSI có nằm trong budget dự kiến không?

---

## 12. How to write impact

Impact must answer:

> "If this behavior occurs, what changes or could happen?"

Do not restate the implementation.

### Avoid

> Function query nhiều page nên query nhiều page.

### Prefer

> Mỗi request phải đọc nhiều page của GSI, nên chi phí RCU tăng theo số lượng Fan trong phòng.

If the impact can't yet be determined from evidence, use conditional language:

- "could cause..."
- "will happen if..."
- "needs to be confirmed whether..."
- "there is a risk of..."

Do not use:

- "definitely"
- "very severe"
- "major impact"

if the evidence doesn't support that level.

---

## 13. How to write a suggestion / action

A suggestion must tie directly to the problem.

### Avoid

> Tối ưu DynamoDB.

Too generic.

### Prefer

> Xác nhận RCU budget của `check-limit` ở tải cao. Nếu không đáp ứng, cân nhắc thay cách đếm hiện tại bằng một counter được cập nhật khi Fan connect/disconnect.

A suggestion can offer multiple options when the trade-off matters, but must not present one option as an absolute conclusion if there isn't enough information yet.

---

## 14. A finding should not mix multiple abstraction levels

Do not jump abruptly between:

> Business behavior → DynamoDB internals → App UI → deployment

within the same paragraph if those parts aren't directly related.

If multiple levels are needed, split into paragraphs with a clear flow:

1. Feature behavior
2. Technical cause
3. Impact
4. Cross-team / action

---

## 15. Formatting

Use formatting to help the reader scan faster, not to decorate.

Prefer:

- **Heading** for a group of issues.
- **Bullet** for independent findings.
- **Table** when comparing multiple items with the same structure.
- `inline code` for symbols, functions, classes, config keys, error codes.
- Code block only when an actual code snippet needs to be shown.

Do not turn every sentence into its own bullet if the sentences describe the same finding.

---

## 16. Rules specific to Code Review

Each finding should be readable independently and answer three questions:

> **What is the code doing? → Where is the problem? → What should the reader do with this information?**

Default format:

```text
**<Category> — <short problem statement>:** <Current behavior>.
<Why this matters / impact>.
<What needs to be confirmed or done>.
See `<file>:<line>`.
```

If a longer explanation is needed, split into 2–4 sentences instead of stretching one sentence.

### Example

Avoid:

> **Scalability — DynamoDB query khi party chưa đầy:** `is_limit_reached` early-stop khi `total >= limit`, nhưng khi party còn xa ngưỡng (ví dụ 50 Fan / limit 1000), mỗi lần gọi vẫn phải quét toàn bộ các trang GSI để cộng dồn `Count`. Với party đông, số RCU tiêu thụ mỗi call tương đương số lượng Fan connected. Ở tải cao (nhiều Fan gọi check-limit đồng thời trước khi connect), mức RCU này có vừa trong budget không? Xem `lambda_function.py:243`.

Prefer:

> **Scalability — DynamoDB query khi phòng chưa đầy:** Trong `lambda_function.py` (dòng 243), hàm `is_limit_reached` có cơ chế early-stop khi `total >= limit`. Tuy nhiên, khi phòng còn xa ngưỡng — ví dụ mới có 50/1000 Fan — hệ thống vẫn phải quét qua từng trang của GSI để cộng dồn sĩ số. Vì vậy, lượng RCU tiêu thụ cho mỗi lần gọi tăng theo số lượng Fan đang có trong phòng. Khi nhiều Fan cùng gọi `check-limit` trước khi connect, cần xác nhận mức RCU này có nằm trong budget cho phép hay không.

Key differences to keep:

- `Scalability`, `DynamoDB`, `GSI`, `RCU`, `early-stop`, `check-limit` are kept as-is because they are technical terms.
- `party chưa đầy` is rephrased as `phòng còn xa ngưỡng` / `phòng chưa đầy`.
- `scan`, `accumulate`, `per call` are turned into natural Vietnamese sentences.
- The logic is split into **current state → problem → impact → question**.
- No conclusion is added that RCU "exceeds budget" when the review has no evidence for that.

---

## 17. Rules for title / summary

The title must state the **problem**, not describe the implementation.

Avoid:

> `DynamoDB query sử dụng LastEvaluatedKey`

Prefer:

> `DynamoDB phải đọc toàn bộ GSI khi phòng còn xa limit`

Avoid:

> `Function return total >= limit`

Prefer:

> `Return expression làm intent của early-stop khó đọc`

The title should be as short as possible while still letting the reader understand the finding before reading the detail.

---

## 18. Rules for Summary

The summary should only answer:

> "What did the review find that matters?"

Do not put all evidence or reasoning into the summary.

A good summary usually includes:

- the number of findings by severity/status;
- issues that must be resolved before merge;
- items that need confirmation from another team;
- concerns that need a Tech Lead decision.

Do not repeat each finding verbatim.

---

## 19. Self-check before output

Before returning the result, the AI must self-check:

### Readability
- Can the reader understand the first sentence without reading the source code?
- Does any sentence contain too many independent ideas?
- Does any passage read more like internal reasoning notes than review text?

### Terminology
- Have important technical terms been kept as-is?
- Have any technical terms been mechanically translated?
- Is any concept called by more than one name?

### Logic
- Does the finding follow `Current state → Problem → Impact → Action/Question`?
- Are fact and inference mixed together?
- Is risk stated more strongly than the evidence supports?

### Relevance
- Does every sentence help the reader understand, decide, or act?
- Is any evidence included "just to be thorough"?
- Should any implementation detail be moved down to a reference?

### Actionability
- Does the reader know what needs to be confirmed or done next?
- Does the suggestion solve the actual problem?
- If there isn't enough information for a solution, does the output clearly say "needs confirmation" instead of concluding on its own?

### Final quality gate

If a finding is **technically correct but hard to read aloud**, it must be rewritten.

The end goal is not to make the output "more complete," but to convey **the same insight with the least reading effort, without losing technical precision**.
