# Security Cases — Reference File

Used to generate **Security group** (Phase 4.8).

Only apply when feature handles sensitive data, user-generated content, or has access control. Do not apply mechanically — select cases matching spec's actual attack surface.

---

## Input Validation & Injection

| Case | Description | Apply when | Priority |
|------|-------|-------------|----------|
| SQL Injection — basic | `' OR 1=1 --` in search/filter field | Input used in DB query | P1 |
| SQL Injection — advanced | `'; DROP TABLE users; --` | Input in DB query | P1 |
| XSS — stored | `<script>alert('xss')</script>` in saved text field displayed later | Field saves and renders user content | P1 |
| XSS — reflected | `<script>alert(1)</script>` in URL param | URL param rendered in HTML | P1 |
| XSS — DOM-based | Payload via hash/fragment | SPA with DOM manipulation | P2 |
| Command injection | `; ls -la` in field | Field value used in shell command | P1 |
| LDAP injection | `*)(uid=*)` | Field in LDAP query | P2 |
| Template injection | `{{7*7}}`, `${7*7}` | Template rendering with user input | P2 |

---

## Authentication & Session

| Case | Description | Priority |
|------|-------|----------|
| Brute force login | Try many passwords rapidly → account lock or rate limit | P1 |
| Credential enumeration | "Email not found" vs "password wrong" leaks info | P1 |
| Session fixation | Inject session ID before login → stays same after login | P2 |
| Session hijacking via cookie | Cookie lacks HttpOnly → readable via JS | P1 |
| CSRF | Form submit from different domain not blocked | P1 |
| Expired token still accepted | Use expired JWT/session | P1 |
| Token in URL | Token in URL param → appears in server log | P2 |
| Logout doesn't invalidate server-side session | After logout, reuse old cookie → still access | P1 |

---

## Authorization (IDOR & Privilege Escalation)

| Case | Description | Priority |
|------|-------|----------|
| IDOR — read | Change ID in URL to view another user's record: `/orders/123` → `/orders/124` | P0 |
| IDOR — update | Send PUT/PATCH with another user's record ID | P0 |
| IDOR — delete | Send DELETE with another user's record ID | P0 |
| Horizontal privilege escalation | User A access User B's resource (same role) | P1 |
| Vertical privilege escalation | Regular user calls admin API: POST /admin/users | P1 |
| Mass assignment | Send extra field `role: "admin"` in request body | P1 |

---

## Data Exposure

| Case | Description | Priority |
|------|-------|----------|
| Sensitive data in response | API response contains password hash, full card number, SSN unnecessarily | P1 |
| Sensitive data in URL | Password, token in query string: `?token=xxxxx` | P1 |
| Sensitive data in log | Request/response logs contain sensitive info | P2 |
| Directory listing | Access `/uploads/` → see file list | P2 |
| Stack trace in response | 500 error returns full stack trace | P2 |
| Version disclosure | Response header reveals server/framework version | P3 |

---

## File Upload Security

| Case | Description | Priority |
|------|-------|----------|
| Upload executable file | Upload `.php`, `.exe`, `.sh` → not executable | P1 |
| Upload with spoofed Content-Type | `.exe` renamed to `.jpg` | P1 |
| Path traversal in filename | Filename: `../../etc/passwd` | P1 |
| Upload malicious image | Image with embedded script (EXIF data) | P2 |
| Stored XSS via SVG | Upload SVG containing JavaScript | P1 |

---

## Transport Security

| Case | Description | Priority |
|------|-------|----------|
| HTTP → HTTPS redirect | Access HTTP → auto-redirect to HTTPS | P1 |
| Mixed content | HTTPS page loads HTTP resource | P1 |
| Sensitive API only over HTTPS | Credential API doesn't work over HTTP | P1 |

---

## Rate Limiting & Abuse Prevention

| Case | Description | Priority |
|------|-------|----------|
| Rate limit sensitive API | Login, register, OTP send: limited after N requests | P1 |
| Rate limit response | Exceed limit → HTTP 429, clear message, has retry-after | P1 |
| Account lockout after failed login | N failures → account locked, email notification | P1 |

---

## Distinction from Permission Cases

| Aspect | Permission case | Security case |
|-----------|----------------|---------------|
| **Perspective** | Legitimate user denied access due to no permission | Attacker deliberately bypasses access control |
| **Method** | Test via UI with correct user | Test via API manipulation, URL tampering |
| **Example** | User role "Viewer" doesn't see Delete button | User sends DELETE API with another user's ID |

If case applies from both angles → create 2 separate cases (different angle and expected result).

---

## Notes

- These are **EG cases** — no separate suggestion file by EP/BVA
- Design Method: `EG` for all security cases
- Priority: usually P1 for IDOR, injection; P2 for information disclosure
- For injection: test not just frontend validation — must test API bypass frontend
