# NFR Workflow — Quy trình viết Non-functional Requirements chi tiết

## Mục đích

Hướng dẫn bổ sung khi MH/chức năng cần NFR **chi tiết và có metric cụ thể** — vượt quá mức inject tự động từ domain file. Workflow này giúp AI agent viết NFR có thể verify được, không dùng từ mơ hồ.

> **Khi nào kích hoạt:** Không bắt buộc cho mọi SRS. Chỉ kích hoạt khi:
> - Domain yêu cầu compliance đặc biệt (finance, healthcare, government)
> - MH có yêu cầu performance cao (real-time, high concurrency)
> - User yêu cầu rõ ràng viết NFR chi tiết
> - MH xử lý dữ liệu nhạy cảm (PII, payment, health records)

---

## Phase 1: NFR Source Identification

### 1.1 Thu thập nguồn NFR

NFR không phát sinh từ hư không — phải có source. Xác định source cho mỗi NFR:

| Source type | Ví dụ | Priority |
|-------------|--------|----------|
| Explicit requirement | "Response time < 2s" trong URD | Cao nhất |
| Domain compliance | PCI-DSS, HIPAA, GDPR | Cao |
| Business goal/success criteria | "Giảm 50% thời gian xử lý" | Cao |
| Risk mitigation | "Hệ thống cũ hay bị timeout" | Trung bình |
| Domain default | Đọc từ `./references/domains/{domain}.md` | Thấp (có thể bỏ) |
| AI inference | Suy luận từ context | Thấp nhất — luôn `[PROVISIONAL]` |

### 1.2 NFR Candidate List

Trước khi viết NFR chính thức, liệt kê candidates:

| Candidate ID | Quality category | Statement (draft) | Source | Confidence |
|-------------|-----------------|-------------------|--------|------------|
| NFR-C-01 | Performance | API response ≤ 500ms | [Suy luận từ finance domain] | medium |
| NFR-C-02 | Security | Encrypt data in transit (TLS 1.2+) | PCI-DSS requirement | high |
| NFR-C-03 | Availability | Uptime ≥ 99.95% business hours | [Domain default] | low |

**Quy tắc:**
- Candidates có `confidence: low` → chuyển thành `[DOMAIN-DEFAULT]` trong SRS, user review
- Candidates có `confidence: high` → viết trực tiếp
- Candidates không có metric → **không viết vào SRS**, chuyển thành OQ

---

## Phase 2: NFR Writing Standards

### 2.1 Anatomy of a Good NFR

Mỗi NFR phải có đủ 5 thành phần:

```
Under [operating context],
the system shall [measurable behavior]
[threshold/metric]
because [source/rationale];
verify by [method].
```

**Ví dụ:**

> Under 100 concurrent users during business hours (9AM-5PM),
> the transfer confirmation API shall respond
> within ≤ 500ms at P95,
> because finance domain requires real-time feedback for transactions;
> verify by load test with k6/JMeter simulating peak traffic.

### 2.2 Quality Categories & Checklist

Cho mỗi category, verify:

#### Performance
- [ ] Có response time metric (ms, P95/P99)
- [ ] Có throughput metric (requests/sec, transactions/min)
- [ ] Có operating context (concurrent users, data volume)
- [ ] Có verification method (load test tool, scenario)

#### Security
- [ ] Có standard/compliance reference (PCI-DSS, OWASP, NIST)
- [ ] Có scope cụ thể (data at rest, in transit, authentication, authorization)
- [ ] Có verification method (penetration test, security audit, SAST/DAST)
- [ ] Không dùng từ mơ hồ ("secure", "protected" without context)

#### Availability
- [ ] Có uptime metric (%, SLA tier)
- [ ] Có time window (24/7, business hours, maintenance window)
- [ ] Có recovery target (RTO, RPO)
- [ ] Có verification method (failover drill, monitoring review)

#### Logging & Auditing
- [ ] Có event types cụ thể (login, data change, transaction)
- [ ] Có data fields cần log
- [ ] Có retention period (ngày/tháng)
- [ ] Có compliance reference nếu applicable

#### Monitoring & Alerting
- [ ] Có metric cụ thể (error rate, latency, queue depth)
- [ ] Có threshold trigger (≥ X trong Y phút)
- [ ] Có alert level và channel
- [ ] Có escalation path nếu applicable

#### Compatibility
- [ ] Có device/browser list cụ thể
- [ ] Có version support (fully/partially)
- [ ] Có verification method (cross-browser testing)

---

## Phase 3: Domain-specific NFR Injection

### 3.1 Đọc domain file

Khi domain đã detect ở STEP 0:

1. Đọc `./references/domains/{domain}.md`
2. Lọc các NFR relevant cho MH này (không inject tất cả)
3. Đánh dấu `[DOMAIN-DEFAULT]`

### 3.2 Filtering logic

Không phải mọi NFR trong domain file đều áp dụng cho mọi MH. Filter theo:

| Tiêu chí | Áp dụng khi |
|-----------|-------------|
| Performance | MH có user interaction (form, search, listing) |
| Security — encryption | MH xử lý data nhạy cảm (password, payment, PII) |
| Security — auth | MH có access control |
| Logging | MH có write operation (create/update/delete) |
| Monitoring | MH là critical path (login, payment, checkout) |
| Availability | MH là customer-facing |
| Compatibility | MH là web-based |

### 3.3 Override rules

- NFR từ explicit requirement (source: URD/ticket) → **override** domain default
- NFR từ domain default mà contradicts explicit requirement → **bỏ domain default**
- NFR từ domain default mà không relevant → **không inject**

---

## Phase 4: Measurability Audit

### 4.1 Banned vague patterns

Rà soát mọi NFR draft. Nếu match pattern sau → rewrite hoặc chuyển thành OQ:

| Pattern mơ hồ | Rewrite thành |
|----------------|---------------|
| "nhanh" / "fast" | ≤ Xms at P95 under Y concurrent users |
| "bảo mật" / "secure" | [specific security control] per [standard] |
| "available" / "sẵn sàng" | ≥ X% uptime in [time window], RTO ≤ Y min |
| "scalable" | Handle X→Y users with ≤ Z% latency increase |
| "reliable" / "ổn định" | Error rate ≤ X% over Y period |
| "user-friendly" | WCAG 2.2 AA compliant, task completion ≤ X clicks |
| "real-time" | Latency ≤ Xms end-to-end |

### 4.2 Metric estimation

Khi input không cung cấp metric cụ thể, AI estimate dựa trên:

| Domain | Typical response time | Typical availability | Source |
|--------|----------------------|---------------------|--------|
| Finance (transaction) | ≤ 500ms P95 | ≥ 99.95% | Industry standard |
| Healthcare (record access) | ≤ 2s P95 | ≥ 99.9% | HIPAA operational |
| Retail (checkout) | ≤ 1s P95 | ≥ 99.9% | E-commerce benchmark |
| General (CRUD) | ≤ 2s P95 | ≥ 99.5% | Baseline |

→ Ghi estimate + đánh dấu `[PROVISIONAL]` + OQ để user confirm.

---

## Phase 5: Feed vào SRS

| Output | Feed vào mục SRS |
|--------|-------------------|
| NFR chính thức (confidence: high) | Mục 5 — viết trực tiếp |
| NFR domain-default (confidence: medium) | Mục 5 — tag `[DOMAIN-DEFAULT]` |
| NFR provisional (confidence: low) | Mục 5 — tag `[PROVISIONAL]` + OQ |
| NFR không có metric | Mục 7 — Open Questions (không viết vào mục 5) |
| Security compliance notes | Mục 5 Security + Mục 2 BR (nếu là business rule) |

---

## Ví dụ output cho MH "Chuyển tiền nội bộ" (domain: finance)

### Performance

#### PERF-01
- **Scenario:** User submit form chuyển tiền (FR-01) trong giờ cao điểm (500 concurrent users)
- **Requirement:** API response time ≤ 500ms tại P95. UI loading indicator hiển thị trong ≤ 100ms sau click.
- **Source:** [PROVISIONAL — finance domain benchmark]
- **Note:** Đo trên production, không tính network latency client-side.

### Security

#### SEC-01
- **Category:** Data encryption
- **Requirement:** Mọi data truyền giữa client-server phải dùng TLS 1.2+. Payload chứa OTP và số tài khoản phải mask trong log.
- **Source:** PCI-DSS requirement 4.1 `[DOMAIN-DEFAULT]`
- **Note:** —

#### SEC-02
- **Category:** Transaction integrity
- **Requirement:** Mỗi giao dịch chuyển tiền phải atomic — nếu trừ tiền TK nguồn thành công mà cộng tiền TK đích thất bại → rollback toàn bộ trong ≤ 30s.
- **Source:** Finance domain — transaction atomicity `[DOMAIN-DEFAULT]`
- **Note:** —

### Logging & Auditing

#### LOG-01
- **Event:** Transfer created, Transfer completed, Transfer failed
- **Data:** transfer_id, user_id, source_account, dest_account, amount, status, timestamp, IP address
- **Retention:** 7 năm (SOX compliance)
- **Source:** SOX requirement `[DOMAIN-DEFAULT]`
- **Note:** Không log OTP value. Mask 4 số cuối tài khoản trong log display.

---

## Lưu ý

- Workflow này **bổ trợ**, không thay thế logic inject domain mặc định trong SKILL.md
- Nếu MH không thuộc critical path và không có explicit NFR request → dùng domain defaults trực tiếp, không cần chạy full workflow
- Output dạng phân tích nội bộ — kết quả cuối vẫn phải tuân theo format mục 5 trong template SRS
