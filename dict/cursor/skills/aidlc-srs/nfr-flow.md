# NFR Workflow — Detailed Non-functional Requirements Writing Process

## Purpose

Supplementary guidance when screen/feature needs **detailed NFRs with specific metrics** — beyond the level of auto-injection from domain files. This workflow helps AI agent write verifiable NFRs, avoiding vague language.

> **When to activate:** Not mandatory for every SRS. Only activate when:
> - Domain requires special compliance (finance, healthcare, government)
> - Screen has high performance requirements (real-time, high concurrency)
> - User explicitly requests detailed NFR writing
> - Screen processes sensitive data (PII, payment, health records)

---

## Phase 1: NFR Source Identification

### 1.1 Gather NFR Sources

NFRs don't come from nowhere — must have a source. Identify source for each NFR:

| Source type | Example | Priority |
|-------------|---------|----------|
| Explicit requirement | "Response time < 2s" in URD | Highest |
| Domain compliance | PCI-DSS, HIPAA, GDPR | High |
| Business goal/success criteria | "Reduce processing time by 50%" | High |
| Risk mitigation | "Old system had frequent timeouts" | Medium |
| Domain default | Read from `./references/domains/{domain}.md` | Low (can be dropped) |
| AI inference | Inferred from context | Lowest — always `[PROVISIONAL]` |

### 1.2 NFR Candidate List

Before writing formal NFRs, list candidates:

| Candidate ID | Quality category | Statement (draft) | Source | Confidence |
|-------------|-----------------|-------------------|--------|------------|
| NFR-C-01 | Performance | API response ≤ 500ms | [Inferred from finance domain] | medium |
| NFR-C-02 | Security | Encrypt data in transit (TLS 1.2+) | PCI-DSS requirement | high |
| NFR-C-03 | Availability | Uptime ≥ 99.95% business hours | [Domain default] | low |

**Rules:**
- Candidates with `confidence: low` → become `[DOMAIN-DEFAULT]` in SRS, user reviews
- Candidates with `confidence: high` → write directly
- Candidates without metric → **do not write in SRS**, convert to OQ

---

## Phase 2: NFR Writing Standards

### 2.1 Anatomy of a Good NFR

Each NFR must have all 5 components:

```
Under [operating context],
the system shall [measurable behavior]
[threshold/metric]
because [source/rationale];
verify by [method].
```

**Example:**

> Under 100 concurrent users during business hours (9AM-5PM),
> the transfer confirmation API shall respond
> within ≤ 500ms at P95,
> because finance domain requires real-time feedback for transactions;
> verify by load test with k6/JMeter simulating peak traffic.

### 2.2 Quality Categories & Checklist

For each category, verify:

#### Performance
- [ ] Has response time metric (ms, P95/P99)
- [ ] Has throughput metric (requests/sec, transactions/min)
- [ ] Has operating context (concurrent users, data volume)
- [ ] Has verification method (load test tool, scenario)

#### Security
- [ ] Has standard/compliance reference (PCI-DSS, OWASP, NIST)
- [ ] Has specific scope (data at rest, in transit, authentication, authorization)
- [ ] Has verification method (penetration test, security audit, SAST/DAST)
- [ ] Does not use vague words ("secure", "protected" without context)

#### Availability
- [ ] Has uptime metric (%, SLA tier)
- [ ] Has time window (24/7, business hours, maintenance window)
- [ ] Has recovery target (RTO, RPO)
- [ ] Has verification method (failover drill, monitoring review)

#### Logging & Auditing
- [ ] Has specific event types (login, data change, transaction)
- [ ] Has data fields to log
- [ ] Has retention period (days/months)
- [ ] Has compliance reference if applicable

#### Monitoring & Alerting
- [ ] Has specific metric (error rate, latency, queue depth)
- [ ] Has threshold trigger (≥ X within Y minutes)
- [ ] Has alert level and channel
- [ ] Has escalation path if applicable

#### Compatibility
- [ ] Has specific device/browser list
- [ ] Has version support (fully/partially)
- [ ] Has verification method (cross-browser testing)

---

## Phase 3: Domain-specific NFR Injection

### 3.1 Read domain file

When domain is detected at STEP 0:

1. Read `./references/domains/{domain}.md`
2. Filter NFRs relevant to this screen (do not inject all)
3. Mark `[DOMAIN-DEFAULT]`

### 3.2 Filtering logic

Not all NFRs in domain file apply to every screen. Filter by:

| Criterion | Applies when |
|-----------|--------------|
| Performance | Screen has user interaction (form, search, listing) |
| Security — encryption | Screen processes sensitive data (password, payment, PII) |
| Security — auth | Screen has access control |
| Logging | Screen has write operation (create/update/delete) |
| Monitoring | Screen is critical path (login, payment, checkout) |
| Availability | Screen is customer-facing |
| Compatibility | Screen is web-based |

### 3.3 Override rules

- NFR from explicit requirement (source: URD/ticket) → **overrides** domain default
- NFR from domain default that contradicts explicit requirement → **drop domain default**
- NFR from domain default that is not relevant → **do not inject**

---

## Phase 4: Measurability Audit

### 4.1 Banned vague patterns

Review all NFR drafts. If matches following patterns → rewrite or convert to OQ:

| Vague pattern | Rewrite to |
|---------------|------------|
| "fast" | ≤ Xms at P95 under Y concurrent users |
| "secure" | [specific security control] per [standard] |
| "available" | ≥ X% uptime in [time window], RTO ≤ Y min |
| "scalable" | Handle X→Y users with ≤ Z% latency increase |
| "reliable" | Error rate ≤ X% over Y period |
| "user-friendly" | WCAG 2.2 AA compliant, task completion ≤ X clicks |
| "real-time" | Latency ≤ Xms end-to-end |

### 4.2 Metric estimation

When input doesn't provide specific metrics, AI estimates based on:

| Domain | Typical response time | Typical availability | Source |
|--------|----------------------|---------------------|--------|
| Finance (transaction) | ≤ 500ms P95 | ≥ 99.95% | Industry standard |
| Healthcare (record access) | ≤ 2s P95 | ≥ 99.9% | HIPAA operational |
| Retail (checkout) | ≤ 1s P95 | ≥ 99.9% | E-commerce benchmark |
| General (CRUD) | ≤ 2s P95 | ≥ 99.5% | Baseline |

→ Write estimate + mark `[PROVISIONAL]` + OQ for user to confirm.

---

## Phase 5: Feed into SRS

| Output | Feeds into SRS section |
|--------|------------------------|
| Formal NFR (confidence: high) | Section 5 — write directly |
| Domain-default NFR (confidence: medium) | Section 5 — tag `[DOMAIN-DEFAULT]` |
| Provisional NFR (confidence: low) | Section 5 — tag `[PROVISIONAL]` + OQ |
| NFR without metric | Section 7 — Open Questions (do not write in section 5) |
| Security compliance notes | Section 5 Security + Section 2 BR (if it's a business rule) |

---

## Example output for "Internal Fund Transfer" screen (domain: finance)

### Performance

#### PERF-01
- **Scenario:** User submits transfer form (FR-01) during peak hours (500 concurrent users)
- **Requirement:** API response time ≤ 500ms at P95. UI loading indicator displays within ≤ 100ms after click.
- **Source:** [PROVISIONAL — finance domain benchmark]
- **Note:** Measured on production, excluding client-side network latency.

### Security

#### SEC-01
- **Category:** Data encryption
- **Requirement:** All data transmitted between client-server must use TLS 1.2+. Payload containing OTP and account numbers must be masked in logs.
- **Source:** PCI-DSS requirement 4.1 `[DOMAIN-DEFAULT]`
- **Note:** —

#### SEC-02
- **Category:** Transaction integrity
- **Requirement:** Each fund transfer must be atomic — if source account debit succeeds but destination account credit fails → rollback entirely within ≤ 30s.
- **Source:** Finance domain — transaction atomicity `[DOMAIN-DEFAULT]`
- **Note:** —

### Logging & Auditing

#### LOG-01
- **Event:** Transfer created, Transfer completed, Transfer failed
- **Data:** transfer_id, user_id, source_account, dest_account, amount, status, timestamp, IP address
- **Retention:** 7 years (SOX compliance)
- **Source:** SOX requirement `[DOMAIN-DEFAULT]`
- **Note:** Do not log OTP value. Mask last 4 digits of account in log display.

---

## Notes

- This workflow is **supplementary**, does not replace default domain injection logic in SKILL.md
- If screen is not critical path and has no explicit NFR request → use domain defaults directly, no need to run full workflow
- Output is internal analysis — final result must still follow section 5 format in SRS template
