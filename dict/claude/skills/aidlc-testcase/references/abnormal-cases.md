# Abnormal Cases — Reference File

Used to generate **Logic > Error cases** (Phase 4.6).

Each item is tagged: **ST** (exception flow — has steps) or **EG** (single trigger).

---

## How to Use

1. Read list → select cases applicable to spec (not all)
2. Consider: does feature have complex flow, session, network dependency, concurrent access?
3. For **ST** cases: write full scenario (precondition → steps → expected)
4. For **EG** cases: single trigger, no need for many steps

---

## Network & Connectivity

| Case | Type | Description |
|------|------|-------|
| Connection lost mid-operation | ST | User operating → network drops → submit → check behavior |
| Slow network (timeout) | ST | Request times out due to slow network → system shows message and fallback |
| Server error (5xx) | EG | API returns 500 for valid form submit |
| Service unavailable (503) | EG | Dependent service unavailable |
| Partial response | EG | API returns incomplete/malformed response |

---

## Session & Authentication

| Case | Type | Description |
|------|------|-------|
| Session expires mid-form | ST | User filling form → session expires → submit → redirected to login, data preserved? |
| Session expires mid-wizard | ST | User at step 3/5 → session expires → login again → returns to correct step? |
| Login simultaneously 2 devices | EG | Login tab B while tab A open → check tab A behavior |
| Token expires (API) | EG | Send request with expired JWT/Bearer token |
| Session invalidation after logout | EG | After logout, reuse old session token → must be rejected |

---

## Form & Data Entry

| Case | Type | Description |
|------|------|-------|
| Refresh mid-form | ST | Fill part of form → F5 refresh → data preserved? |
| Back button after successful submit | ST | Submit form → success → click Back → no re-submit, or show warning |
| Back button to previous step (wizard) | ST | Wizard step 3 → click Back to step 2 → step 2 data remains or reset? |
| Close tab mid-form | EG | User closes tab with unsaved form → draft auto-saved? |
| Paste unusual data | EG | Paste from clipboard containing HTML or special characters |
| Copy-paste from Excel | EG | Excel data may contain hidden tabs, newlines |

---

## Concurrent Operations

| Case | Type | Description |
|------|------|-------|
| Double-click Submit | EG | Click Submit 2x quickly → creates 1 record only |
| Submit 2 tabs simultaneously | ST | Open form in 2 tabs, submit nearly simultaneously → behavior |
| Concurrent edit | ST | User A and User B edit same record → User A save → User B save → conflict handling |
| Delete record being edited | EG | User A editing record → User B deletes it → User A save → behavior |
| Concurrent status change | EG | 2 admins approve same request → only 1 succeeds |

---

## Navigation & Workflow

| Case | Type | Description |
|------|------|-------|
| Direct access next step URL (skip step) | ST | Access step 3 URL directly when steps 1, 2 incomplete |
| Go back after completing workflow | ST | After Approve, press Back → cannot edit locked state |
| Deep link with invalid ID | EG | Access `/orders/99999999` with non-existent ID → 404 or redirect |
| Bookmark URL after resource deleted | ST | Visit bookmarked URL of deleted resource → 404 or redirect with message |
| Invalid state transition | EG | Try transition "Cancelled" → "Approved" (skip phase) |

---

## Data Integrity

| Case | Type | Description |
|------|------|-------|
| Delete record being referenced | ST | Delete Category with Products → show warning or cascade |
| Create duplicate records | EG | Submit form 2x quickly → creates 2 identical records |
| Import file with duplicates | ST | Import file with duplicate rows → system handling (skip/update/error) |
| Update record while in use | EG | Update Permission role while user session has old role |

---

## File Operations

| Case | Type | Description |
|------|------|-------|
| Upload interrupted | ST | Upload large file → connection lost mid-upload → file corrupted? |
| Download file being created | EG | Request download file still generating → behavior |
| Disk full | EG | Upload when server storage full |
| File deleted after upload | EG | Download link points to deleted file |

---

## Browser & Client

| Case | Type | Description |
|------|------|-------|
| Disable JavaScript | EG | Turn off JS → form still works? validation still runs? |
| Multiple browser tabs | EG | Same page in 2 tabs, act in 1 tab → other tab becomes stale? |
| Print page or PDF export | EG | Print with modals/tooltips showing |
| Browser autofill incorrect | EG | Browser autofill enters wrong field (e.g., password in wrong field) |

---

## Notes

- Do not apply all cases — only select those **realistically applicable** to spec
- Default priority: ST exception flow → P2; EG → P2/P3
- Session and token cases → see also `security-cases.md`
