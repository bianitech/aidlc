# Domain: Automotive

Workshop management, vehicle inspection, fleet management, parts inventory, customer portal.

## Profile

| Property | Value |
|----------|-------|
| Risk Level | Medium |
| Key Standards | PCI-DSS v4.0, OBD-II (SAE J1979), VIN (ISO 3779/3780), GDPR, e-invoicing (EFRIS/ZATCA/KRA TIMS) |
| Audit Requirement | PCI-DSS when handling card data, e-invoicing certifications |
| Data Classification | Cardholder Data, Consumer PII, Vehicle ID (VIN, plate), Service History, Parts Inventory Valuation |

## NFR Defaults

### Performance

<!-- [DOMAIN-DEFAULT: automotive] -->
#### PERF: Workshop Mobile
Status update and inspection photo upload must complete ≤ 30s round-trip on mobile (including network). Camera capture → upload → confirm must be smooth on low-end Android.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: automotive] -->
#### PERF: Barcode Scan
Barcode/QR scan for parts must recognize ≤ 2s. Fallback to manual entry when scan fails.
<!-- [END DOMAIN-DEFAULT] -->

### Security

<!-- [DOMAIN-DEFAULT: automotive] -->
#### SEC: Payment Tokenization
Card data must be tokenized via payment gateway. Do not store card number. PCI scope minimization.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: automotive] -->
#### SEC: Vehicle Data
Vehicle service history, owner info must be restricted by tenant + role. Technician can only view assigned job cards. Customer can only view their own vehicles.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: automotive] -->
#### SEC: Photo Evidence Integrity
Inspection photos must have metadata: timestamp, GPS (if available), technician_id. Photos must not be edited after upload (append-only).
<!-- [END DOMAIN-DEFAULT] -->

### Availability

<!-- [DOMAIN-DEFAULT: automotive] -->
#### AVL: Offline Workshop
Workshop bay board and job card updates must work offline. Sync when connectivity is available. Must not block technician workflow when internet is lost.
<!-- [END DOMAIN-DEFAULT] -->

### Logging

<!-- [DOMAIN-DEFAULT: automotive] -->
#### LOG: Job Card Lifecycle
All status changes of a job card must be logged: job_id, timestamp, from_status, to_status, actor, reason. No status skipping allowed (state machine enforced).
<!-- [END DOMAIN-DEFAULT] -->

## Common Business Rules

- VIN: validate format (17 chars, ISO 3779), decode make/model/year
- Odometer: monotonically increasing — flag if reading decreases
- Job card states: Created → Assigned → In-Progress → QC → Ready → Delivered
- Parts reservation: reserve stock when estimate approved, release if cancelled
- Warranty: track warranty end date, alert when approaching expiry

## Compliance Checklist

- [ ] PCI-DSS: Card data tokenized
- [ ] VIN validation: ISO 3779 format check
- [ ] Odometer monotonicity enforced
- [ ] Job card state machine: no skip-status
- [ ] Photo evidence: immutable after upload
- [ ] E-invoicing: compliant with local authority (EFRIS/ZATCA/...)
- [ ] Multi-tenant data isolation
