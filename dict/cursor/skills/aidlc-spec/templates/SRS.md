---
name: srs-{screen / feature name, kebab-case}
version: 1.0.0
description: {One-sentence summary of which screen/feature is being specified — do not repeat Section 1.4 Product Functions content}
based-on: {Document path / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# SRS: {Screen / feature name}

## 1. Overview

### 1.1 Customer Request

<!-- Core desire or change the customer is requesting. Use business language, understandable to non-technical readers.
     - The business problem or goal to be solved.
     - The audience or function affected.
     Do not repeat this content in subsequent sections. -->

### 1.2 Scope / Impact

<!-- Scope of change:
     - Screens, functions, or modules affected.
     - Existing functions to adjust / new functions to add.
     - Related data objects or user groups.
     - Content outside scope (if needed for clarity).
     Describe scope and impact only — do not write processing details here. -->

### 1.3 Product Perspective

<!-- What is this system? Where does this screen/feature sit within the overall system? Which modules/systems does it interact with? -->

### 1.4 Product Functions

<!-- List of high-level function names for this screen/feature. Do not list individual cases or sub-steps. -->

- 

### 1.5 Definitions

<!-- Terms, keywords, abbreviations that need explanation in this document. Do not include business logic, FR, or validation rules here. -->

- **{Term}:** {Definition}

### 1.6 Navigation

- **URL:** <!-- Web only. Leave blank if not applicable -->
- **Menu:** <!-- e.g., Left menu > List product. Leave blank if none -->
- **Screen Flow:** <!-- Navigation between screens/pages. Do not describe UI interactions within the screen. -->

### 1.7 Access Control

- **Authentication:** <!-- Whether login is required -->
- **Authorization:** <!-- Required permissions / role -->

### 1.8 References

<!-- Links to related documents: URD, mockup, other SRS... -->

- 

---

## 2. Business Rules

<!-- General business principles — each BR represents one main business requirement (Requirement Group).
     One BR can apply to multiple FRs/flows. Do not split BRs solely because of multiple options, states, or cases. -->

| ID | Rule | Source | Note |
|----|------|--------|------|
| BR-001 | <!-- General business principle, policy, or constraint. E.g., "Users can configure Public mode with On and Off options. The system applies behavior corresponding to the configured selection." — On/Off cases go to FR. --> | <!-- Origin: URD section X, ticket #Y, user request, or [ASSUMPTION] --> | |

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

<!-- Detail for each function. Describe the processing flow and specific cases. Reference BR when needed. Describe WHAT, not HOW.
     FR refines BR but does not create a copy of BR. -->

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

<!-- Genuinely supplementary information only: supplementary reference, Technical Appendix (Message Catalog, Resource Key Mapping, Code Reference, Traceability Matrix).
     Do not repeat or re-interpret BR/FR already fully described in the main sections. Leave empty if there is no supplementary content. -->

---

## 7. Open Questions

<!-- List of unresolved questions and proposals requiring user confirmation.
     Each item requires a user answer/decision before the SRS is considered complete. -->

| ID | Question / Proposal | Related to | Answer |
|----|---------------------|------------|--------|
| OQ-01 | | <!-- BR-xx, FR-xx, UI-xx... --> | <!-- Leave empty until resolved --> |
