# Navigation Cases — Reference File

Used to generate **Navigation group** (Phase 4.1).

Select cases applicable to spec's navigation structure. Omit non-applicable cases.

---

## Direct URL Access

| Case | Description | Priority |
|------|-------|----------|
| Access valid URL when logged in | Enter URL directly → load correct page | P1 |
| Access URL when not logged in | Redirect to login, then to original URL after login | P1 |
| Access URL with non-existent ID | `/resource/99999` → show 404 or redirect to list | P1 |
| Access URL with ID not belonging to user | `/orders/123` (another user's) → 403 or redirect | P1 |
| Bookmark URL after resource deleted | Access deleted resource bookmark → 404 or redirect with message | P2 |

---

## Menu & Sidebar Navigation

| Case | Description | Priority |
|------|-------|----------|
| Click menu item → navigate to correct page | Each menu item leads to correct page | P0 |
| Active state correct | Current page's menu item highlighted | P1 |
| Menu item disabled by permission | User lacks permission → menu item hidden or disabled | P1 |
| Menu collapse/expand (sidebar) | Click collapse → sidebar collapses, main content expands | P2 |
| Sub-menu dropdown | Hover/click menu with sub-menu → dropdown displays correctly | P1 |

---

## Tab Navigation

| Case | Description | Priority |
|------|-------|----------|
| Click tab → correct content shows | Content switches correctly, no mixing | P0 |
| Active tab style correct | Selected tab shows distinct style | P1 |
| Switch tabs → no data loss | Tab A data not reset when switching to tab B then back | P1 |
| Default tab on page load | Page opens → default tab selected | P1 |
| First / last tab | First tab has no Previous, last tab has no Next | P2 |

---

## Breadcrumb

| Case | Description | Priority |
|------|-------|----------|
| Breadcrumb shows correct hierarchy | Current page appears correctly in breadcrumb path | P1 |
| Click breadcrumb item → navigate correctly | Click parent node → return to parent page | P1 |
| Current page node not clickable | Current page in breadcrumb is not a link | P2 |
| Deep breadcrumb (nested) | Long path → breadcrumb truncates or scrolls correctly | P2 |

---

## Pagination

| Case | Description | Priority |
|------|-------|----------|
| Click Next → next page loads | Page 2 items different from page 1, no duplicates | P1 |
| Click Previous → previous page loads | Return to previous page with correct data | P1 |
| Click specific page number | Jump to correct page | P1 |
| First page → Previous disabled | Cannot go to page 0 | P1 |
| Last page → Next disabled | Cannot go beyond last page | P1 |
| Change page size → reset to page 1 | After changing 10→25 items/page, go to page 1 | P2 |
| URL reflects page number | URL changes when switching pages (allows bookmarking) | P2 |
| Total items and page count display correct | "Showing 21-30 of 150 items" is accurate | P1 |

---

## Back & Forward Button

| Case | Description | Priority |
|------|-------|----------|
| Browser Back → return to previous page | Back button works correctly | P1 |
| Back after form submit → no re-submit | After successful submit → Back → no duplicate submit | P1 |
| Back after redirect → no loop | After redirect A→B → Back from B returns correctly, no loop | P2 |
| Forward after Back | Browser Forward works correctly | P2 |

---

## Deep Link & URL State

| Case | Description | Priority |
|------|-------|----------|
| URL reflects current state | Filter/search/sort encoded in URL | P2 |
| Share URL → others see same view | Copy URL, open in new tab → same results | P2 |
| URL with valid query params | `?page=2&sort=name&order=asc` → loads correctly | P1 |
| URL with invalid query params | `?page=abc` → fallback to default, no crash | P2 |
| Hash navigation | Click anchor link → scroll to correct section | P2 |

---

## Scroll Behavior

| Case | Description | Priority |
|------|-------|----------|
| Navigate to new page → scroll to top | Not preserving scroll position from previous page | P1 |
| Scroll position preserved on Back (if required) | Back to list → scroll position maintained | P2 |
| Sticky header/navbar | Header visible when scrolling down | P1 |
| Infinite scroll load more | Scroll to bottom → next items load | P1 |

---

## Loading States

| Case | Description | Priority |
|------|-------|----------|
| Loading indicator shown during navigation | Spinner or skeleton appears while loading | P1 |
| Loading state not stuck | After max timeout → error or empty state shows | P2 |
| Multiple clicks during load | Cannot create duplicate requests or flash content | P2 |
