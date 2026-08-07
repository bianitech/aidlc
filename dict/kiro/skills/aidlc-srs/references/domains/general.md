# Domain: General

Defaults applied to all domains when no specific requirements exist.

## NFR Defaults

### Security Baseline

<!-- [DOMAIN-DEFAULT: general] -->
#### SEC: Input Validation
The system shall validate and sanitize all user input before processing. SQL injection, XSS, and command injection must not be allowed.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: general] -->
#### SEC: HTTPS
All client-server communication must be over HTTPS (TLS 1.2+). HTTP plaintext is not allowed in production.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: general] -->
#### SEC: Authentication Token
Session token / JWT must have expiry. Access token ≤ 30 minutes, refresh token ≤ 7 days.
<!-- [END DOMAIN-DEFAULT] -->

### Logging Baseline

<!-- [DOMAIN-DEFAULT: general] -->
#### LOG: Audit Trail
The system shall log events: login/logout, critical data changes, permission changes. Log entry contains: user_id, timestamp, action, resource, result (success/fail).
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: general] -->
#### LOG: Retention
Logs must be retained for a minimum of 90 days. Logs must not be modified or deleted during retention period.
<!-- [END DOMAIN-DEFAULT] -->

### Availability Baseline

<!-- [DOMAIN-DEFAULT: general] -->
#### AVL: Uptime
The system shall achieve uptime ≥ 99.5% (≤ 43.8 hours downtime/year), measured on rolling 30 days.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: general] -->
#### AVL: Recovery
When an incident occurs, the system shall recover within RTO ≤ 4 hours. Maximum data loss RPO ≤ 1 hour.
<!-- [END DOMAIN-DEFAULT] -->

### Performance Baseline

<!-- [DOMAIN-DEFAULT: general] -->
#### PERF: Response Time
API response time ≤ 500ms at P95 under normal load. Page load time ≤ 3s on 4G connection.
<!-- [END DOMAIN-DEFAULT] -->

## Common Business Rules

- Default pagination: 20 items/page, maximum 100 items/page
- Default date format: ISO 8601 (YYYY-MM-DD) for storage, local format for display
- Soft delete instead of hard delete for business data

## Compliance Checklist

- [ ] Input validation for all form fields
- [ ] HTTPS enforced
- [ ] Authentication required for protected routes
- [ ] Audit log for CRUD operations on critical data
- [ ] Error messages must not expose internal information (stack trace, DB schema)
