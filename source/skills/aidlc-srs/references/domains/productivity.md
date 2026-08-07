# Domain: Productivity

Knowledge management, desktop apps, document management, note-taking, personal tools.

## Profile

| Property | Value |
|----------|-------|
| Risk Level | Medium |
| Key Standards | GDPR (opt-in cloud only), WCAG 2.2 AA, ISO/IEC 25010, ISO/IEC 27001-aligned hygiene |
| Audit Requirement | Privacy self-assessment (DPIA) trước khi ship feature gửi data off-device. WCAG conformance là release gate. |
| Data Classification | User-Owned Content (documents, notes), Catalogue Metadata, Provider Secrets (API keys), AI History & Embeddings |

## NFR Defaults

### Performance

<!-- [DOMAIN-DEFAULT: productivity] -->
#### PERF: Cold Start
App cold start ≤ 3s. Catalogue load (≤ 10K items) ≤ 2s. User không phải chờ trước khi bắt đầu đọc/viết.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: productivity] -->
#### PERF: Search
Full-text search trả kết quả ≤ 300ms tại P95 trên corpus ≤ 50K documents. Incremental indexing không block UI.
<!-- [END DOMAIN-DEFAULT] -->

### Security

<!-- [DOMAIN-DEFAULT: productivity] -->
#### SEC: Local-First Privacy
Mặc định mọi data ở local device. Mỗi feature gửi data off-device phải: (1) opt-in explicit, (2) preview payload trước khi send, (3) user có thể revoke + delete remote data.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: productivity] -->
#### SEC: API Key Storage
Provider API keys (AI, cloud services) phải lưu trong OS credential storage (Keychain / Credential Manager). Không lưu plaintext trong config file.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: productivity] -->
#### SEC: Untrusted Documents
Khi mở PDF/document từ nguồn bên ngoài, render trong sandbox. Không execute embedded scripts. Không auto-load external resources.
<!-- [END DOMAIN-DEFAULT] -->

### Availability

<!-- [DOMAIN-DEFAULT: productivity] -->
#### AVL: Offline Operation
Core features (đọc, viết, tìm kiếm, tổ chức) phải hoạt động 100% offline. Cloud features degrade gracefully khi mất internet (hiển thị cached data, queue actions).
<!-- [END DOMAIN-DEFAULT] -->

### Accessibility

<!-- [DOMAIN-DEFAULT: productivity] -->
#### CMP: WCAG 2.2 AA
Mọi interface phải keyboard navigable, screen reader compatible, contrast ≥ 4.5:1, text resizable 200%. Accessibility là release gate — không ship nếu fail.
<!-- [END DOMAIN-DEFAULT] -->

### Logging

<!-- [DOMAIN-DEFAULT: productivity] -->
#### LOG: Local Audit
Log sensitive actions (delete file, share content, change permissions) locally. Log không gửi lên server mà không consent. User có thể xem và clear local log.
<!-- [END DOMAIN-DEFAULT] -->

## Business Rules phổ biến

- Data portability: export ở open format (JSON, CSV, Markdown), không proprietary lock-in
- Destructive operations (delete, bulk edit): phải reversible (undo/trash) trong 30 ngày
- Auto-save: draft tự động lưu ≤ 5s interval, không mất data khi crash
- AI features: per-tier consent (offline model vs cloud API), không train trên user data

## Compliance Checklist

- [ ] Local-first: core features hoạt động offline
- [ ] Privacy: opt-in explicit cho off-device data
- [ ] WCAG 2.2 AA: accessibility audit passed
- [ ] API keys: stored in OS credential storage
- [ ] Data portability: export open format
- [ ] Untrusted document: sandboxed rendering
- [ ] Destructive actions: reversible (trash/undo)
