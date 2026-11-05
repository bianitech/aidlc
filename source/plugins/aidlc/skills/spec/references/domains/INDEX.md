# Domain Knowledge Index

Mỗi domain file cung cấp NFR mặc định, business rules phổ biến, security baseline và compliance checklist để inject vào SRS khi domain được detect.

## Cách sử dụng

1. AI detect domain từ input/context ở STEP 0
2. Đọc file domain tương ứng
3. Inject relevant items vào mục 2 (BR) với tag `[DOMAIN-DEFAULT]`; mục 5 (NFR) chỉ khi SRS có Mục 5 (có yêu cầu NFR hoặc domain bắt buộc — xem `srs-flow.md` STEP 3)
4. User review → keep / remove / edit

## Available Domains

| Domain | File | Risk Level | Key Standards |
|--------|------|-----------|---------------|
| General | [general.md](general.md) | Low–Medium | Logging, availability, security baseline |
| Finance | [finance.md](finance.md) | High | PCI-DSS, SOX, AML/KYC |
| Healthcare | [healthcare.md](healthcare.md) | High | HIPAA, HL7/FHIR, FDA 21 CFR |
| Retail | [retail.md](retail.md) | Medium–High | PCI-DSS, GDPR, consumer protection |
| Education | [education.md](education.md) | Medium | FERPA, COPPA, WCAG |
| Logistics | [logistics.md](logistics.md) | Medium | DOT, ISO 28000, IATA DGR |
| Agriculture | [agriculture.md](agriculture.md) | Medium | Uganda DPA, EUDR, GlobalGAP, offline-first |
| Automotive | [automotive.md](automotive.md) | Medium | PCI-DSS, OBD-II, VIN ISO 3779, e-invoicing |
| Government | [government.md](government.md) | High | FISMA, NIST SP 800-53, FedRAMP, Section 508 |
| Productivity | [productivity.md](productivity.md) | Medium | GDPR (opt-in cloud), WCAG 2.2 AA, local-first |
