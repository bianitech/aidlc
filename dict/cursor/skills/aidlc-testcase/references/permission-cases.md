# Permission Cases — Reference File

Used to generate **Permission group** (Phase 4.2).

Select cases matching role/workflow of current spec. Omit non-applicable categories.

---

## Authentication (Verification)

| Case | Description | Priority |
|------|-------|----------|
| Access protected page when not logged in | Redirect to login page | P0 |
| Access protected page after login | Display correct content | P0 |
| Session expires → access protected page | Redirect to login, then to original page after login | P1 |
| Access public page when logged in | No redirect, display normally (or redirect to home if designed so) | P1 |
| Logout → access previously logged-in URL | Redirect to login | P1 |
| Remember me / persistent session | After closing and reopening browser → still logged in or not (by design) | P2 |

---

## Role-Based Access Control (RBAC)

Apply each role in spec to each feature requiring verification.

### Read Access

| Case | Description | Priority |
|------|-------|----------|
| Role HAS read permission → see content | List/detail displays completely | P0 |
| Role LACKS read permission → blocked | 403 or redirect or hidden menu | P1 |
| Role can read but not edit → no Edit button | Edit button hidden or disabled | P1 |

### Write Access

| Case | Description | Priority |
|------|-------|----------|
| Role HAS create permission → successful create | Submit form → record created | P0 |
| Role LACKS create permission → blocked | "Create new" button hidden; direct API → 403 | P1 |
| Role HAS edit permission → successful edit | Edit and save → changes persisted | P0 |
| Role LACKS edit permission → blocked | Form shows read-only or redirect | P1 |

### Delete Access

| Case | Description | Priority |
|------|-------|----------|
| Role HAS delete permission → successful delete | Click Delete → confirm → record deleted | P0 |
| Role LACKS delete permission → button hidden/disabled | No Delete button; direct API delete → 403 | P1 |
| Admin deletes another user's record | Success if admin has cross-user delete permission | P1 |

---

## Resource-Level Permission

| Case | Description | Priority |
|------|-------|----------|
| User views own resource | Success | P0 |
| User views another user's resource | 403 or 404 (by design) | P0 |
| User edits own resource | Success | P0 |
| User edits another user's resource | 403 — blocked even if same role | P0 |
| User deletes own resource | Success | P1 |
| User deletes another user's resource | 403 | P1 |
| Admin views/edits any user's resource | Success (if admin has permission) | P1 |

---

## Workflow Stage Permission

For features with workflow states (Draft → Pending → Approved → Rejected).

| Case | Description | Priority |
|------|-------|----------|
| Creator can edit when status = Draft | Success | P0 |
| Creator CANNOT edit when status = Pending | Form read-only or blocked | P1 |
| Approver can Approve/Reject when Pending | Approve/Reject buttons show and work | P0 |
| Creator CANNOT self-Approve | Approve button hidden or 403 | P1 |
| After Approved → no one can edit (except Admin) | Form locked | P1 |
| Reverse transition blocked if not allowed (Approved → Draft) | "Revert to Draft" button hidden or 403 | P1 |
| Reviewer role: comment only, no Approve | Approve button hidden for Reviewer role | P1 |

---

## API-Level Permission Bypass

Check backend enforcement, not just UI.

| Case | Description | Priority |
|------|-------|----------|
| Call API create without permission | HTTP 403, no record created | P1 |
| Call API delete another user's record (not admin) | HTTP 403 | P1 |
| Call API with expired/invalid token | HTTP 401 | P1 |
| Call API with token from lower role for endpoint requiring higher | HTTP 403 | P1 |

---

## UI Permission Visibility

| Case | Description | Priority |
|------|-------|----------|
| User lacks permission → action button hidden/disabled | Cannot see "Delete", "Approve", "Export" if no permission | P1 |
| Menu item hidden by permission | "Manage users" only visible to Admin | P1 |
| Field read-only by permission | Regular user cannot edit "Status" field | P1 |
| Sensitive data hidden by permission | Account number, salary visible only to authorized users | P1 |

---

## Notes

- For each role in spec, verify: Read, Create, Update, Delete for each resource
- Prioritize testing API-level bypass — UI is only first line of defense
- Permission and Security cases may overlap — see `security-cases.md` for attacker perspective
