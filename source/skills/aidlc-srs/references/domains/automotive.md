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
Status update và inspection photo upload phải complete ≤ 30s round-trip trên mobile (bao gồm network). Camera capture → upload → confirm phải smooth trên low-end Android.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: automotive] -->
#### PERF: Barcode Scan
Barcode/QR scan cho parts phải recognize ≤ 2s. Fallback manual entry khi scan fail.
<!-- [END DOMAIN-DEFAULT] -->

### Security

<!-- [DOMAIN-DEFAULT: automotive] -->
#### SEC: Payment Tokenization
Card data phải tokenize qua payment gateway. Không lưu card number. PCI scope minimization.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: automotive] -->
#### SEC: Vehicle Data
Vehicle service history, owner info phải restricted by tenant + role. Technician chỉ xem job cards assigned. Customer chỉ xem xe của mình.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: automotive] -->
#### SEC: Photo Evidence Integrity
Inspection photos phải có metadata: timestamp, GPS (nếu có), technician_id. Photos không được edit sau upload (append-only).
<!-- [END DOMAIN-DEFAULT] -->

### Availability

<!-- [DOMAIN-DEFAULT: automotive] -->
#### AVL: Offline Workshop
Workshop bay board và job card update phải hoạt động offline. Sync khi có kết nối. Không block technician workflow khi mất internet.
<!-- [END DOMAIN-DEFAULT] -->

### Logging

<!-- [DOMAIN-DEFAULT: automotive] -->
#### LOG: Job Card Lifecycle
Mọi status change của job card phải log: job_id, timestamp, from_status, to_status, actor, reason. Không cho phép skip status (state machine enforced).
<!-- [END DOMAIN-DEFAULT] -->

## Business Rules phổ biến

- VIN: validate format (17 chars, ISO 3779), decode make/model/year
- Odometer: monotonically increasing — flag nếu reading giảm
- Job card states: Created → Assigned → In-Progress → QC → Ready → Delivered
- Parts reservation: reserve stock khi estimate approved, release nếu cancelled
- Warranty: track warranty end date, alert khi sắp hết

## Compliance Checklist

- [ ] PCI-DSS: Card data tokenized
- [ ] VIN validation: ISO 3779 format check
- [ ] Odometer monotonicity enforced
- [ ] Job card state machine: no skip-status
- [ ] Photo evidence: immutable after upload
- [ ] E-invoicing: compliant với local authority (EFRIS/ZATCA/...)
- [ ] Multi-tenant data isolation
