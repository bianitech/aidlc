# Domain: Productivity

Knowledge management, desktop apps, document management, note-taking, personal tools.

## Profile

| Property | Value |
|----------|-------|
| Risk Level | Medium |
| Key Standards | GDPR (opt-in cloud only), WCAG 2.2 AA, ISO/IEC 25010, ISO/IEC 27001-aligned hygiene |
| Audit Requirement | Privacy self-assessment (DPIA) before shipping features that send data off-device. WCAG conformance is a release gate. |
| Data Classification | User-Owned Content (documents, notes), Catalogue Metadata, Provider Secrets (API keys), AI History & Embeddings |

## NFR Defaults

### Performance

<!-- [DOMAIN-DEFAULT: productivity] -->
#### PERF: Cold Start
App cold start ≤ 3s. Catalogue load (≤ 10K items) ≤ 2s. User must not wait before starting to read/write.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: productivity] -->
#### PERF: Search
Full-text search must return results ≤ 300ms at P95 on a corpus ≤ 50K documents. Incremental indexing must not block UI.
<!-- [END DOMAIN-DEFAULT] -->

### Security

<!-- [DOMAIN-DEFAULT: productivity] -->
#### SEC: Local-First Privacy
By default all data stays on local device. Each feature that sends data off-device must: (1) require explicit opt-in, (2) preview payload before sending, (3) allow user to revoke + delete remote data.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: productivity] -->
#### SEC: API Key Storage
Provider API keys (AI, cloud services) must be stored in OS credential storage (Keychain / Credential Manager). Do not store plaintext in config files.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: productivity] -->
#### SEC: Untrusted Documents
When opening PDF/documents from external sources, render in sandbox. Do not execute embedded scripts. Do not auto-load external resources.
<!-- [END DOMAIN-DEFAULT] -->

### Availability

<!-- [DOMAIN-DEFAULT: productivity] -->
#### AVL: Offline Operation
Core features (read, write, search, organize) must work 100% offline. Cloud features degrade gracefully when internet is lost (display cached data, queue actions).
<!-- [END DOMAIN-DEFAULT] -->

### Accessibility

<!-- [DOMAIN-DEFAULT: productivity] -->
#### CMP: WCAG 2.2 AA
All interfaces must be keyboard navigable, screen reader compatible, contrast ≥ 4.5:1, text resizable 200%. Accessibility is a release gate — do not ship if it fails.
<!-- [END DOMAIN-DEFAULT] -->

### Logging

<!-- [DOMAIN-DEFAULT: productivity] -->
#### LOG: Local Audit
Log sensitive actions (delete file, share content, change permissions) locally. Logs must not be sent to server without consent. User can view and clear local log.
<!-- [END DOMAIN-DEFAULT] -->

## Common Business Rules

- Data portability: export in open format (JSON, CSV, Markdown), no proprietary lock-in
- Destructive operations (delete, bulk edit): must be reversible (undo/trash) within 30 days
- Auto-save: draft automatically saved ≤ 5s interval, no data loss on crash
- AI features: per-tier consent (offline model vs cloud API), do not train on user data

## Compliance Checklist

- [ ] Local-first: core features work offline
- [ ] Privacy: explicit opt-in for off-device data
- [ ] WCAG 2.2 AA: accessibility audit passed
- [ ] API keys: stored in OS credential storage
- [ ] Data portability: export in open format
- [ ] Untrusted documents: sandboxed rendering
- [ ] Destructive actions: reversible (trash/undo)
