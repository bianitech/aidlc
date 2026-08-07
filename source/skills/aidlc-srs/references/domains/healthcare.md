# Domain: Healthcare

Hospital, clinic, pharmacy, telehealth, health records, medical devices.

## Profile

| Property | Value |
|----------|-------|
| Risk Level | High |
| Key Standards | HIPAA Privacy/Security Rule, HL7 FHIR R4, ICD-10, FDA 21 CFR Part 11 |
| Audit Requirement | Mandatory — all PHI access must be logged |
| Data Classification | Protected Health Information (PHI), PII |

## NFR Defaults

### Security

<!-- [DOMAIN-DEFAULT: healthcare] -->
#### SEC: PHI Access Logging
Hệ thống phải log mọi truy cập vào PHI (Protected Health Information): user_id, timestamp, patient_id, data_accessed, action, reason. Log retention ≥ 6 năm (HIPAA requirement).
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: healthcare] -->
#### SEC: PHI Encryption
PHI phải được mã hóa at-rest (AES-256) và in-transit (TLS 1.2+). Backup chứa PHI cũng phải mã hóa.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: healthcare] -->
#### SEC: Role-Based Access
Truy cập PHI phải dựa trên role + relationship (treating physician, assigned nurse...). Break-the-glass access phải log lý do và notify admin.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: healthcare] -->
#### SEC: Session Management
Session timeout ≤ 10 phút cho workstation truy cập PHI. Auto-lock screen khi idle.
<!-- [END DOMAIN-DEFAULT] -->

### Availability

<!-- [DOMAIN-DEFAULT: healthcare] -->
#### AVL: Clinical Systems
Hệ thống lâm sàng (EMR, medication ordering) phải đạt uptime ≥ 99.9%. Downtime kế hoạch chỉ trong maintenance window (2AM–5AM).
<!-- [END DOMAIN-DEFAULT] -->

### Logging

<!-- [DOMAIN-DEFAULT: healthcare] -->
#### LOG: Patient Data Access
Mọi view/edit/export trên hồ sơ bệnh nhân phải log: who, when, which patient, what data, why (purpose). Patient có quyền xem access log của mình.
<!-- [END DOMAIN-DEFAULT] -->

## Business Rules phổ biến

- Patient consent phải được ghi nhận trước khi chia sẻ PHI với third party
- Minimum Necessary Rule: chỉ hiển thị PHI cần thiết cho task hiện tại
- Patient có quyền request export toàn bộ health record (Right of Access)
- Medication orders phải có double-check (prescriber + pharmacist verify)
- Allergies/alerts phải hiển thị prominent trên mọi MH clinical

## Compliance Checklist

- [ ] HIPAA: PHI encrypted at-rest và in-transit
- [ ] HIPAA: Access log cho mọi PHI access, retention ≥ 6 năm
- [ ] HIPAA: Consent management trước khi share PHI
- [ ] HIPAA: Minimum Necessary principle áp dụng
- [ ] HIPAA: Break-the-glass procedure có logging
- [ ] Patient có quyền xem audit log và export data
- [ ] Session timeout ≤ 10 phút cho workstation PHI
