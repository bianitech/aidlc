# QA Coverage Checklist

Use this checklist to find coverage gaps after reading requirements. Only apply relevant items — do not add meaningless generic cases.

---

## 1. Navigation (if UI exists)

- [ ] Navigate to main page/screen
- [ ] Breadcrumb displays correct hierarchy
- [ ] Tab/menu navigation works
- [ ] Deep link / direct URL access
- [ ] Back/forward browser button behavior
- [ ] Redirect after login/logout/action
- [ ] Mobile navigation (hamburger menu, swipe)
- [ ] 404 / page not found handling

## 2. UI

### Layout & Style
- [ ] Responsive design (mobile, tablet, desktop)
- [ ] Font, color, spacing per design system
- [ ] Alignment, grouping logic
- [ ] Dark mode / theme (if applicable)

### Elements
- [ ] Label/text displays correctly (no typos, correct language)
- [ ] Placeholder text
- [ ] Tooltip / help text
- [ ] Hint / description text
- [ ] Icon meaning is clear
- [ ] Required field indicator (*)

### Conditions
- [ ] Show/hide element conditions
- [ ] Enable/disable states
- [ ] Read-only states
- [ ] Loading states
- [ ] Empty states
- [ ] Error states

### Validation
- [ ] Required field validation (submit empty form)
- [ ] Format validation (email, phone, date)
- [ ] Range validation (min/max)
- [ ] Real-time validation vs on-submit
- [ ] Error message displays at correct position with correct content

### Events
- [ ] Click, double-click
- [ ] Hover
- [ ] Focus/blur
- [ ] Keyboard events (Enter submit, Tab navigation, Escape close)
- [ ] Scroll behavior
- [ ] Drag & drop (if applicable)

## 3. Response (API)

- [ ] Success response (200, 201)
- [ ] Validation error (400, 422)
- [ ] Authentication error (401)
- [ ] Authorization error (403)
- [ ] Not found (404)
- [ ] Server error (500)
- [ ] Timeout handling
- [ ] Retry mechanism
- [ ] Response body structure is correct
- [ ] Error message from API displays correctly on UI

## 4. Data Flow

- [ ] User input → sent correctly in API request body
- [ ] API request → saved correctly in DB
- [ ] DB data → displays correctly on result screen
- [ ] Edit flow: load old data → edit → save → verify new data
- [ ] Delete flow: delete → verify no longer in list/DB
- [ ] Data type conversion (string → number, date format)
- [ ] Data truncation / overflow handling
- [ ] Data persistence after refresh, logout/login, close/reopen

## 5. Performance

- [ ] Page load time (first load, subsequent load)
- [ ] API response time under normal load
- [ ] Large dataset handling (1000+ records)
- [ ] Search/filter performance with lots of data
- [ ] File upload/download speed with large files
- [ ] Concurrent users (if required)
- [ ] Memory leak with prolonged use
- [ ] Lazy loading / pagination effectiveness

## 6. Security

- [ ] Authentication required for protected resources
- [ ] Authorization — role-based access control
- [ ] SQL injection prevention
- [ ] XSS prevention
- [ ] CSRF protection
- [ ] Sensitive data not exposed in URL/response/log
- [ ] Password masking, no plain text display
- [ ] Session timeout & invalidation
- [ ] Rate limiting for sensitive endpoints
- [ ] File upload type/content validation (not just extension)

## 7. Impact (Cross-module)

- [ ] Data change in module A → displays correctly in module B
- [ ] Delete record → how references in other modules are handled
- [ ] Permission change → immediate effect or needs re-login
- [ ] Config change → applies immediately or needs restart
- [ ] Cache invalidation when data changes
- [ ] Notification/email triggers when action occurs
- [ ] Audit log records correctly on operation
- [ ] Backward compatibility (if API versioning exists)

---

## Checklist by feature type

| Feature type | Required areas | Optional areas |
|-------------|----------------|----------------|
| CRUD form | UI, Response, Data Flow, Security | Navigation, Performance, Impact |
| List/Search | UI, Response, Data Flow, Performance | Navigation, Impact |
| Workflow/Approval | UI, Response, Data Flow, Security, Impact | Performance |
| File upload/export | UI, Response, Data Flow, Performance, Security | Impact |
| Dashboard/Report | UI, Response, Performance, Data Flow | Navigation |
| Auth/Permission | Security, Response, UI, Impact | — |
| API-only (no UI) | Response, Data Flow, Security, Performance | Impact |
