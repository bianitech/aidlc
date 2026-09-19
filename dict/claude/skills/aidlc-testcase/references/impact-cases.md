# Impact Cases — Reference File

Used to generate **Impact group** (Phase 4.8) — impact on other modules/features when changes made.

Only apply when feature has dependencies with other modules. Omit if feature is completely isolated.

---

## Scope Determination

Before writing impact cases, identify:
1. Feature **changes what data** → that data **read by which modules**?
2. Feature **changes permission/role** → who is affected?
3. Feature **changes config/setting** → where is config used?
4. Feature **creates side effects** (send email, trigger job, update cache)?

---

## Data Propagation (Data Flow)

| Case | Description | Priority |
|------|-------|----------|
| Create record → shows correctly in related module | Create Product → appears in Order dropdown | P1 |
| Update record → other modules reflect change | Edit Product name → Order history shows new or old name? | P1 |
| Delete record → dependent modules handle correctly | Delete Category → Products in category handled (null, cascade, block) | P1 |
| Soft delete → other modules filter correctly | Archive User → doesn't appear in active list, but history still shows | P1 |
| Bulk update → all dependent modules update | Update price for many products → Cart, Invoice use new or old price? | P1 |

---

## Permission Propagation (Permission Flow)

| Case | Description | Priority |
|------|-------|----------|
| Change user role → system-wide permission updates immediately | Upgrade from Viewer → Editor → instantly can edit | P1 |
| Delete role → affected users lose permissions | Delete "Approver" role → users in this role lose Approve button | P1 |
| Change role permission → current sessions update | Admin revokes permission → current user loses access | P1 |
| Assign user to group → receives group permissions | User added to group → gets all group permissions | P1 |
| Create resource with special permission → permission initialized correctly | Create private Project → only owner and invited users see it | P1 |

---

## Config & Cache Invalidation (Settings Flow)

| Case | Description | Priority |
|------|-------|----------|
| Change setting → feature changes immediately | Enable "Maintenance mode" → all users blocked | P1 |
| Change setting → cache invalidated | Update "Homepage banner" → page doesn't show old cached banner | P1 |
| Change email config → subsequent emails use new config | Change SMTP config → next email uses new SMTP | P2 |
| Feature flag toggle → feature on/off immediately | Enable feature flag → feature appears for users | P1 |
| Rate limit config change → takes effect immediately | Increase limit from 10 → 100 req/min → next request uses new limit | P2 |

---

## Side Effects (Actions)

| Case | Description | Priority |
|------|-------|----------|
| Submit form → email notification sent correctly | Create Order → confirmation email to customer | P1 |
| Submit form → email sent to correct recipients | Approve request → email to requester only, not whole team | P1 |
| Action → webhook triggered | Create/update/delete record → webhook payload correct, sent to endpoint | P2 |
| Action → audit log recorded | Delete record → audit log captures who, when, what | P1 |
| Action → background job scheduled | Upload file → job queued and runs | P2 |
| Cancel/Undo → side effects rolled back | Cancel order → cancellation email sent; no extra email | P1 |

---

## Cross-Module Data Consistency (Calculations)

| Case | Description | Priority |
|------|-------|----------|
| Calculated from multiple modules | Invoice total = sum(Order items) × tax → correct with discount module | P1 |
| Report aggregates from multiple modules | Dashboard count correct after add/delete record | P1 |
| Search index updated | Create/edit record → search results reflect change immediately or per design interval | P2 |
| Notification count updated | Receive notification → badge count increases; read notification → count decreases | P2 |

---

## Cascade Operations (Relationships)

| Case | Description | Priority |
|------|-------|----------|
| Delete parent → cascade to child | Delete User → also delete Profile, Settings, Preferences | P1 |
| Delete parent → block if child active | Delete Department → blocked if Employees active | P1 |
| Archive instead of delete → links remain active | Archive User → Order still shows user name, not "Deleted" | P1 |
| Restore after archive → state correct | Restore User → regain permissions, old data intact | P2 |

---

## Notes

- Impact cases usually **ST** or **EG** — write full scenario
- Expected Results scope must be clear: check which module, which field
- Distinguish from Happy case: happy case verifies outcome in same module; impact case verifies outcome in **different module**
- Example boundary: "Save successfully → display confirmation page" = happy case; "Save successfully → warehouse module reduces stock" = impact case
