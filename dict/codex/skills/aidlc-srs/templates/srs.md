---
name: srs-{screen-or-feature-name, kebab-case}
version: 1.0.0
description: {One-sentence summary of which screen/feature is specified — do not repeat Section 1.2 Product Functions content}
based-on: {Document path / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# SRS: {Screen / Feature Name}

## 1. Overview

### 1.1 Product Perspective

<!-- What is this system? Where does this screen/feature fit in the overall system? Which modules/systems does it interact with? -->

### 1.2 Product Functions

<!-- List function names in this screen. No detailed specification. -->

- 

### 1.3 Definitions

<!-- Business terminology and domain-specific terms used in this document -->

- **{Term}:** {Definition}

### 1.4 Navigation

- **URL:** <!-- Web only. Leave blank if not applicable -->
- **Menu:** <!-- E.g.: Left menu > List product. Leave blank if none -->
- **Screen Flow:** <!-- Where can user navigate to this screen from? -->

### 1.5 Access Control

- **Authentication:** <!-- Whether login is required -->
- **Authorization:** <!-- Required permissions / roles -->

### 1.6 References

<!-- Links to related documents: URD, mockup, other SRS... -->

- 

---

## 2. Business Rules

<!-- Business rules — important requirements from stakeholders. Each rule must be testable. -->

### BR-001

- **Rule:** <!-- Specific, measurable condition. E.g.: If login fails 5 times → Lock account for 30 minutes -->
- **Source:** <!-- Origin: URD section X, ticket #Y, user request, or [ASSUMPTION] -->
- **Note:**

---

## 3. UI Specification

### Wireframe

#### WF-01

- **Desc:**
- **Version:** <!-- E.g.: 1.0 -->
- **Reference / Image:** <!-- URL, file path, or `![Description](image-name.png)` -->

### UI Components

#### UI-01

- **Desc:**
- **Label:**
- **Value:** <!-- Data source, default value, dropdown list... -->
- **Control type:** <!-- text, input, checkbox, dropdown, button, date-picker... -->
- **Format:** <!-- E.g.: YYYY-MM-DD, #,###.## -->
- **Behavior:** <!-- Event assigned to this element. E.g.: FR-01 (click → submit form) -->
- **Note:**

### Validations

#### VAL-01

- **UI Components:** <!-- Which control this applies to. E.g.: UI-01 -->
- **Trigger:** <!-- When to validate. E.g.: On blur, On submit -->
- **Condition:** <!-- Validation condition. E.g.: Must not be empty -->
- **Error Message:** <!-- E.g.: ERR-001 -->
- **Note:**

### Error Messages

#### ERR-001

- **Message:**
- **Note:**

---

## 4. Functional Requirements

<!-- Detail each function. Describe processing flow. Reference BR when needed. -->

### FR-01

- **Trigger:** <!-- Event/condition that activates. E.g.: User clicks "Save" button -->
- **Main Flow:**
  1. 
  2. 
  3. 
- **Alternative / Error:** <!-- Alternative flow or error handling. Write "No exceptions" if none -->
- **Source:** <!-- Origin: URD section X, ticket #Y, user request, or [ASSUMPTION] -->
- **Note:** <!-- Write tech constraints here if mandatory. Main Flow describes WHAT only, not HOW -->

---

## 5. Non-functional Requirements

<!-- Only write when there are specific requirements. Hide categories with no content. -->

### Performance

#### PERF-01

- **Scenario:** <!-- E.g.: Load list of 1000 records -->
- **Requirement:** <!-- Specific metric. E.g.: Response time ≤ 2s -->
- **Note:**

### Security

#### SEC-01

- **Category:** <!-- E.g.: Data encryption, Input sanitization -->
- **Requirement:**
- **Note:**

### Logging & Auditing

#### LOG-01

- **Event:** <!-- E.g.: User login, Record updated -->
- **Data:** <!-- Data to log -->
- **Retention:** <!-- Retention period. E.g.: 90 days -->
- **Note:**

### Monitoring & Alerting

#### MON-01

- **Metric:** <!-- E.g.: Login failure rate -->
- **Condition:** <!-- E.g.: fail ≥ 5 times within 10 minutes -->
- **Alert Level:** <!-- E.g.: Warning, Critical -->
- **Alert Channel:** <!-- E.g.: Email, Slack -->
- **Scope:**

### Availability

#### AVL-01

- **Requirement:** <!-- E.g.: Uptime ≥ 99.9% -->
- **Note:**

### Compatibility

#### CMP-01

- **Name:** <!-- Device, Browser name -->
- **Version:**
- **Support:** <!-- Fully / Partially -->
- **Note:**

---

## 6. Appendix

<!-- Additional information, notes, attachments. Always include this section. -->

---

## 7. Open Questions

<!-- List of unanswered questions and proposals needing user confirmation.
     Each item needs user response/decision before SRS is considered complete. -->

### OQ-01

- **Question / Proposal:**
- **Related to:** <!-- BR-xx, FR-xx, UI-xx... -->
- **Answer:** <!-- Leave empty until resolved -->
