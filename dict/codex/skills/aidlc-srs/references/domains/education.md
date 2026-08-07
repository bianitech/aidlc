# Domain: Education

LMS, student information system, e-learning, assessment, school management.

## Profile

| Property | Value |
|----------|-------|
| Risk Level | Medium |
| Key Standards | FERPA (20 U.S.C. §1232g), COPPA (15 U.S.C. §6501), WCAG 2.1 AA, Section 508 |
| Audit Requirement | Required for FERPA compliance |
| Data Classification | Education Records (FERPA), Student PII, Child Online Data (COPPA) |

## NFR Defaults

### Security

<!-- [DOMAIN-DEFAULT: education] -->
#### SEC: Student Record Confidentiality
The system must restrict access to education records per FERPA: only "school officials with legitimate educational interest" may access. Parents/students have the right to view and request amendments to records.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: education] -->
#### SEC: Parental Consent (COPPA)
If the user is under 13 years old, the system must obtain verifiable parental consent before collecting any personal information.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: education] -->
#### SEC: Data Sharing
Do not share student data with third parties without consent (except FERPA exceptions: health/safety emergency, judicial order, directory information with opt-out).
<!-- [END DOMAIN-DEFAULT] -->

### Accessibility

<!-- [DOMAIN-DEFAULT: education] -->
#### CMP: WCAG 2.1 AA
All interfaces must meet WCAG 2.1 Level AA: keyboard navigable, screen reader compatible, contrast ratio ≥ 4.5:1, text resizable 200%.
<!-- [END DOMAIN-DEFAULT] -->

### Availability

<!-- [DOMAIN-DEFAULT: education] -->
#### AVL: Learning Platform
LMS must achieve uptime ≥ 99.5% during school hours (7AM–10PM local time). Submission deadlines must not be affected by downtime.
<!-- [END DOMAIN-DEFAULT] -->

### Logging

<!-- [DOMAIN-DEFAULT: education] -->
#### LOG: Access to Education Records
All access to education records must be logged: who, when, which student, what record, purpose. Log must be available for parent/student review per FERPA.
<!-- [END DOMAIN-DEFAULT] -->

## Common Business Rules

- Grade calculation: clearly define weights, rounding method
- Late submission policy: clear penalty (% deduction/day, hard/soft deadline)
- Attendance: warning threshold (absent X sessions → notify guardian)
- Academic integrity: plagiarism check before grading
- Directory information: student has the right to opt-out of public directory

## Compliance Checklist

- [ ] FERPA: Education records restricted by role + legitimate interest
- [ ] FERPA: Student/parent has right to access and request amendment
- [ ] COPPA: Parental consent for users < 13 years old
- [ ] WCAG 2.1 AA: Accessibility audit passed
- [ ] Data sharing: No sharing student data with third parties without consent
- [ ] Audit log for access to education records
