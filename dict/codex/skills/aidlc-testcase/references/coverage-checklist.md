# QA Coverage Checklist

Use this checklist to find coverage gaps after reading the requirements. Only apply relevant items — don't add generic, meaningless cases.

---

## 1. Navigation (if there's a UI)

- [ ] Navigate to the main page/screen
- [ ] Breadcrumb displays the correct hierarchy
- [ ] Tab/menu navigation works
- [ ] Deep link / direct URL access
- [ ] Back/forward browser button behavior
- [ ] Redirect after login/logout/action
- [ ] Mobile navigation (hamburger menu, swipe)
- [ ] 404 / page not found handling

## 2. UI

### Layout & Style
- [ ] Responsive design (mobile, tablet, desktop)
- [ ] Font, color, spacing follow the design system
- [ ] Alignment, grouping logic
- [ ] Dark mode / theme (if available)

### Elements
- [ ] Labels/text display correctly (no typos, correct language)
- [ ] Placeholder text
- [ ] Tooltip / help text
- [ ] Hint / description text
- [ ] Icons with clear meaning
- [ ] Required field indicator (*)

### Conditions
- [ ] Conditions for showing/hiding an element
- [ ] Enable/disable states
- [ ] Read-only states
- [ ] Loading states
- [ ] Empty states
- [ ] Error states

### Validation
- [ ] Required field validation (submitting an empty form)
- [ ] Format validation (email, phone, date)
- [ ] Range validation (min/max)
- [ ] Real-time validation vs on-submit
- [ ] Error message shown in the correct position, with correct content

### Events
- [ ] Click, double-click
- [ ] Hover
- [ ] Focus/blur
- [ ] Keyboard events (Enter submit, Tab navigation, Escape close)
- [ ] Scroll behavior
- [ ] Drag & drop (if available)

## 3. Response (API)

- [ ] Success response (200, 201)
- [ ] Validation error (400, 422)
- [ ] Authentication error (401)
- [ ] Authorization error (403)
- [ ] Not found (404)
- [ ] Server error (500)
- [ ] Timeout handling
- [ ] Retry mechanism
- [ ] Correct response body structure
- [ ] Error message from the API displays correctly in the UI

## 4. Data Flow

- [ ] User input → correctly sent in the API request body
- [ ] API request → correctly saved to the DB
- [ ] DB data → correctly displayed on the result screen
- [ ] Edit flow: load old data → edit → save → verify the new data
- [ ] Delete flow: delete → verify it's no longer in the list/DB
- [ ] Data type conversion (string → number, date format)
- [ ] Data truncation / overflow handling
- [ ] Data persistence after refresh, logout/login, close/reopen

## 5. Performance

- [ ] Page load time (first load, subsequent load)
- [ ] API response time under normal load
- [ ] Large dataset handling (1000+ records)
- [ ] Search/filter performance with a lot of data
- [ ] File upload/download speed with large files
- [ ] Concurrent users (if required)
- [ ] Memory leaks during prolonged use
- [ ] Lazy loading / pagination effectiveness

## 6. Security

- [ ] Authentication required for protected resources
- [ ] Authorization — role-based access control
- [ ] SQL injection prevention
- [ ] XSS prevention
- [ ] CSRF protection
- [ ] Sensitive data not exposed in URL/response/log
- [ ] Password masking, not shown as plain text
- [ ] Session timeout & invalidation
- [ ] Rate limiting for sensitive endpoints
- [ ] File upload type/content validation (not just the extension)

## 7. Impact (Cross-module)

- [ ] Data change in module A → correctly displayed in module B
- [ ] Delete a record → how is the reference handled in other modules
- [ ] Permission change → immediate effect or requires re-login
- [ ] Config change → applied immediately or requires a restart
- [ ] Cache invalidation when data changes
- [ ] Notification/email trigger when an action occurs
- [ ] Audit log correctly recorded on action
- [ ] Backward compatibility (if there's an API version)

---

## Checklist by Feature Type

| Feature type | Mandatory areas | Optional areas |
|-------------|-----------------|----------------|
| CRUD form | UI, Response, Data Flow, Security | Navigation, Performance, Impact |
| List/Search | UI, Response, Data Flow, Performance | Navigation, Impact |
| Workflow/Approval | UI, Response, Data Flow, Security, Impact | Performance |
| File upload/export | UI, Response, Data Flow, Performance, Security | Impact |
| Dashboard/Report | UI, Response, Performance, Data Flow | Navigation |
| Auth/Permission | Security, Response, UI, Impact | — |
| API-only (no UI) | Response, Data Flow, Security, Performance | Impact |
