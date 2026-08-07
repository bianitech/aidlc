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
Hệ thống phải restrict truy cập education records theo FERPA: chỉ "school officials with legitimate educational interest" được truy cập. Cha mẹ/học sinh có quyền xem và yêu cầu sửa record.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: education] -->
#### SEC: Parental Consent (COPPA)
Nếu user dưới 13 tuổi, hệ thống phải có verifiable parental consent trước khi collect bất kỳ personal information nào.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: education] -->
#### SEC: Data Sharing
Không chia sẻ student data với third party mà không có consent (trừ các ngoại lệ FERPA: health/safety emergency, judicial order, directory information với opt-out).
<!-- [END DOMAIN-DEFAULT] -->

### Accessibility

<!-- [DOMAIN-DEFAULT: education] -->
#### CMP: WCAG 2.1 AA
Mọi giao diện phải đạt WCAG 2.1 Level AA: keyboard navigable, screen reader compatible, contrast ratio ≥ 4.5:1, text resizable 200%.
<!-- [END DOMAIN-DEFAULT] -->

### Availability

<!-- [DOMAIN-DEFAULT: education] -->
#### AVL: Learning Platform
LMS phải đạt uptime ≥ 99.5% trong giờ học (7AM–10PM local time). Submission deadline không được bị ảnh hưởng bởi downtime.
<!-- [END DOMAIN-DEFAULT] -->

### Logging

<!-- [DOMAIN-DEFAULT: education] -->
#### LOG: Access to Education Records
Mọi truy cập vào education records phải log: who, when, which student, what record, purpose. Log phải available cho parent/student review theo FERPA.
<!-- [END DOMAIN-DEFAULT] -->

## Business Rules phổ biến

- Grade calculation: xác định rõ trọng số, phương pháp làm tròn
- Late submission policy: penalty rõ ràng (% trừ/ngày, deadline cứng/mềm)
- Attendance: threshold cảnh báo (vắng X buổi → notify guardian)
- Academic integrity: plagiarism check trước khi chấm
- Directory information: student có quyền opt-out khỏi public directory

## Compliance Checklist

- [ ] FERPA: Education records restricted by role + legitimate interest
- [ ] FERPA: Student/parent có quyền access và request amendment
- [ ] COPPA: Parental consent cho user < 13 tuổi
- [ ] WCAG 2.1 AA: Accessibility audit passed
- [ ] Data sharing: Không share student data với third party không consent
- [ ] Audit log cho access to education records
