---
name: srs-{screen / feature name, kebab-case}
version: 1.0.0
description: {One-sentence summary of which screen/feature is being specified — do not repeat Section 1.2 Product Functions content}
based-on: {Document path / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# SRS: {Screen / feature name}

## 1. Overview

### 1.1 Product Perspective

<!-- What is this system? Where does this screen/feature sit within the overall system? Which modules/systems does it interact with? -->

### 1.2 Product Functions

<!-- List of feature names within this screen. No detailed specification. -->

- 

### 1.3 Definitions

<!-- Terms, business concepts, and specialized vocabulary used in the document -->

- **{Term}:** {Definition}

### 1.4 Navigation

- **URL:** <!-- Web only. Leave blank if not applicable -->
- **Menu:** <!-- e.g., Left menu > List product. Leave blank if none -->
- **Screen Flow:** <!-- Where can this screen be accessed from? -->

### 1.5 Access Control

- **Authentication:** <!-- Whether login is required -->
- **Authorization:** <!-- Required permissions / role -->

### 1.6 References

<!-- Links to related documents: URD, mockup, other SRS... -->

- 

---

## 2. Business Rules

<!-- General business principles — applicable to multiple FRs/flows. BR must be clear enough for FRs to reference. -->

| ID | Rule | Source | Note |
|----|------|--------|------|
| BR-001 | <!-- General business principle, policy, or constraint. E.g., "Account is temporarily locked for 30 minutes after 5 consecutive failed login attempts" — applies to all login flows --> | <!-- Origin: URD section X, ticket #Y, user request, or [ASSUMPTION] --> | |

---

## 3. UI Specification

### Wireframe

<!-- Reference / Image: use markdown image for images `![Desc](wireframes/file.ext)`, markdown link for other formats `[file.ext](wireframes/file.ext)`. HTML: always point to `{name}_marked.html`. -->

| ID | Desc | Version | Format | Reference / Image | Note |
|----|------|---------|--------|-------------------|------|
| WF-01 | | | <!-- HTML / IMAGE / Figma / PDF / ... --> | | |

### UI Components

<!-- Each sub-element with its own Desc/Format/Behavior → create a separate UI-NN row. Format describes data format only, not CSS/visual style. -->

| ID | Desc | Label | Value | Control type | Format | Behavior | Note |
|----|------|-------|-------|--------------|--------|----------|------|
| UI-01 | | | <!-- Data meaning in business language. E.g., "Song name", "Order date". Do NOT use technical field names (userId, roomName...) --> | <!-- text, input, checkbox, dropdown, button, date-picker... --> | <!-- Data display format. E.g., YYYY/MM/DD HH:MM, #,###.##. Leave blank if none. Do NOT write CSS --> | <!-- Event bound to this element. E.g., FR-01 (click → submit form) --> | |

### Validations

| ID | UI Components | Trigger | Condition | Error Message | Note |
|----|---------------|---------|-----------|---------------|------|
| VAL-01 | <!-- Which control this applies to. E.g., UI-01 --> | <!-- When to validate. E.g., On blur, On submit --> | <!-- Validation condition. E.g., Must not be empty --> | <!-- e.g., ERR-001 --> | |

### Error Messages

| ID | Message | Note |
|----|---------|------|
| ERR-001 | | |

---

## 4. Functional Requirements

<!-- Detail for each function. Describe the processing flow. Reference BR when needed. Describe WHAT, not HOW. -->

| ID | Trigger | Main Flow | Alternative / Error | Source | Note |
|----|---------|-----------|---------------------|--------|------|
| FR-01 | <!-- Triggering event/condition. E.g., User clicks the "Save" button --> | 1. <br>2. <br>3. | <!-- Alternative flow or error handling. State "No exception" if none --> | <!-- Origin: URD section X, ticket #Y, user request, or [ASSUMPTION] --> | <!-- Tech constraints if mandatory. Main Flow describes WHAT only, not HOW --> |

---

## 5. Non-functional Requirements

<!-- Only write when there is a specific requirement. Hide categories with no content. Every NFR must have a specific metric (ms, %, count...). -->

### Performance

| ID | Scenario | Requirement | Note |
|----|----------|-------------|------|
| PERF-01 | <!-- e.g., Load a list of 1000 records --> | <!-- Specific metric. E.g., Response time ≤ 2s --> | |

### Security

| ID | Category | Requirement | Note |
|----|----------|-------------|------|
| SEC-01 | <!-- e.g., Data encryption, Input sanitization --> | | |

### Logging & Auditing

| ID | Event | Data | Retention | Note |
|----|-------|------|-----------|------|
| LOG-01 | <!-- e.g., User login, Record updated --> | <!-- Data to log --> | <!-- Retention period. E.g., 90 days --> | |

### Monitoring & Alerting

| ID | Metric | Condition | Alert Level | Alert Channel | Scope |
|----|--------|-----------|-------------|---------------|-------|
| MON-01 | <!-- e.g., Login failure rate --> | <!-- e.g., fail ≥ 5 times within 10 minutes --> | <!-- Warning / Critical --> | <!-- e.g., Email, Slack --> | |

### Availability

| ID | Requirement | Note |
|----|-------------|------|
| AVL-01 | <!-- e.g., Uptime ≥ 99.9% --> | |

### Compatibility

| ID | Name | Version | Support | Note |
|----|------|---------|---------|------|
| CMP-01 | <!-- Device, Browser name --> | | <!-- Fully / Partially --> | |

---

## 6. Appendix

<!-- Additional information, notes, attached documents. Always include this section.
     May include a Technical Appendix: Message Catalog, Resource Key Mapping,
     Code Reference, Traceability Matrix... This is the place where implementation detail for developers is permitted.
     Example: ERR-001 → resource key `MSG_LOGIN_001`; Screen → ViewModel class reference. -->

---

## 7. Open Questions

<!-- List of unresolved questions and proposals requiring user confirmation.
     Each item requires a user answer/decision before the SRS is considered complete. -->

| ID | Question / Proposal | Related to | Answer |
|----|---------------------|------------|--------|
| OQ-01 | | <!-- BR-xx, FR-xx, UI-xx... --> | <!-- Leave empty until resolved --> |
