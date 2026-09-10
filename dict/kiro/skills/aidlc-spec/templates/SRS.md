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

<!-- Describe business rules — key requirements from the customer. Each rule must be testable. -->

### BR-001

- **Rule:** <!-- Specific, measurable condition. E.g., If login fails 5 times → lock the account for 30 minutes -->
- **Source:** <!-- Origin: URD section X, ticket #Y, user request, or [ASSUMPTION] -->
- **Note:**

---

## 3. UI Specification

### Wireframe

#### WF-01

- **Desc:**
- **Version:** <!-- e.g., 1.0 -->
- **Format:** <!-- HTML / IMAGE / Figma / PDF / ... -->
- **Reference / Image:** <!-- File copied to the same directory as srs.md. Use markdown image for images: `![Description](file.ext)`; markdown link for other formats: `[file.ext](file.ext)`. HTML: point to the _marked.html version with component IDs annotated. -->
- **Note:**

### UI Components

#### UI-01

- **Desc:**
- **Label:**
- **Value:** <!-- Describe the data meaning/source in business language. E.g., "Song name", "Order date", "Account status". Do NOT use technical field names (userId, roomName...) -->
- **Control type:** <!-- text, input, checkbox, dropdown, button, date-picker... -->
- **Format:** <!-- Display format for the data value. e.g., YYYY/MM/DD HH:MM ~, #,###.##, "X days". Leave blank if no special format. Do NOT write CSS/visual style here — style goes in Note -->
- **Behavior:** <!-- Event bound to this element. E.g., FR-01 (click → submit form) -->
- **Note:**

### Validations

#### VAL-01

- **UI Components:** <!-- Which control this applies to. E.g., UI-01 -->
- **Trigger:** <!-- When to validate. E.g., On blur, On submit -->
- **Condition:** <!-- Validation condition. E.g., Must not be empty -->
- **Error Message:** <!-- e.g., ERR-001 -->
- **Note:**

### Error Messages

#### ERR-001

- **Message:**
- **Note:**

---

## 4. Functional Requirements

<!-- Detail for each function. Describe the processing flow. Reference BR when needed. -->

### FR-01

- **Trigger:** <!-- Triggering event/condition. E.g., User clicks the "Save" button -->
- **Main Flow:**
  1. 
  2. 
  3. 
- **Alternative / Error:** <!-- Alternative flow or error handling. State "No exception" if none -->
- **Source:** <!-- Origin: URD section X, ticket #Y, user request, or [ASSUMPTION] -->
- **Note:** <!-- Note tech constraints here if mandatory. Main Flow describes WHAT only, not HOW -->

---

## 5. Non-functional Requirements

<!-- Only write when there is a specific requirement. Hide categories with no content. -->

### Performance

#### PERF-01

- **Scenario:** <!-- e.g., Load a list of 1000 records -->
- **Requirement:** <!-- Specific metric. E.g., Response time ≤ 2s -->
- **Note:**

### Security

#### SEC-01

- **Category:** <!-- e.g., Data encryption, Input sanitization -->
- **Requirement:**
- **Note:**

### Logging & Auditing

#### LOG-01

- **Event:** <!-- e.g., User login, Record updated -->
- **Data:** <!-- Data to log -->
- **Retention:** <!-- Retention period. E.g., 90 days -->
- **Note:**

### Monitoring & Alerting

#### MON-01

- **Metric:** <!-- e.g., Login failure rate -->
- **Condition:** <!-- e.g., fail ≥ 5 times within 10 minutes -->
- **Alert Level:** <!-- e.g., Warning, Critical -->
- **Alert Channel:** <!-- e.g., Email, Slack -->
- **Scope:**

### Availability

#### AVL-01

- **Requirement:** <!-- e.g., Uptime ≥ 99.9% -->
- **Note:**

### Compatibility

#### CMP-01

- **Name:** <!-- Device, Browser name -->
- **Version:**
- **Support:** <!-- Fully / Partially -->
- **Note:**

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

### OQ-01

- **Question / Proposal:**
- **Related to:** <!-- BR-xx, FR-xx, UI-xx... -->
- **Answer:** <!-- Leave empty until resolved -->
