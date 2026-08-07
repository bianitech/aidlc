# Domain: Government

Citizen portal, case management, document management, procurement, e-government services.

## Profile

| Property | Value |
|----------|-------|
| Risk Level | High |
| Key Standards | FISMA (NIST SP 800-53), FedRAMP, Section 508, GDPR / local data sovereignty laws |
| Audit Requirement | Mandatory — FISMA annual assessment, Inspector General audits |
| Data Classification | Controlled Unclassified Information (CUI), Citizen PII, Sensitive But Unclassified (SBU) |

## NFR Defaults

### Security

<!-- [DOMAIN-DEFAULT: government] -->
#### SEC: Identity Assurance
Citizen authentication phải đạt NIST SP 800-63 Identity Assurance Level phù hợp (tối thiểu IAL2 cho sensitive services). MFA bắt buộc cho government staff.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: government] -->
#### SEC: Data Sovereignty
Citizen data phải lưu trữ trong data center thuộc lãnh thổ quốc gia. Không transfer cross-border mà không có legal basis và approval.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: government] -->
#### SEC: Zero Trust
Mọi request phải authenticated và authorized bất kể network location. Không có implicit trust dựa trên IP range hay VPN.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: government] -->
#### SEC: Encryption (FIPS)
Sử dụng FIPS 140-2 validated cryptographic modules. AES-256 at-rest, TLS 1.2+ in-transit.
<!-- [END DOMAIN-DEFAULT] -->

### Accessibility

<!-- [DOMAIN-DEFAULT: government] -->
#### CMP: Section 508 / WCAG
Mọi citizen-facing interface phải đạt Section 508 compliance (WCAG 2.1 Level AA minimum). Keyboard navigable, screen reader compatible, contrast ≥ 4.5:1.
<!-- [END DOMAIN-DEFAULT] -->

### Availability

<!-- [DOMAIN-DEFAULT: government] -->
#### AVL: Citizen Services
Citizen-facing services phải đạt uptime ≥ 99.9% trong business hours. Downtime kế hoạch ngoài giờ hành chính, thông báo trước 48h.
<!-- [END DOMAIN-DEFAULT] -->

### Logging

<!-- [DOMAIN-DEFAULT: government] -->
#### LOG: Audit Trail (FISMA)
Mọi access và modification trên citizen data phải log: user, timestamp, action, resource, result. Log immutable, retention theo policy (tối thiểu 3 năm). Continuous monitoring per NIST SP 800-137.
<!-- [END DOMAIN-DEFAULT] -->

## Business Rules phổ biến

- FOIA: citizen có quyền request records, hệ thống phải support FOIA workflow
- Case SLA: mỗi case type có SLA riêng, alert khi approaching deadline
- Document classification: mỗi document phải gán classification level
- Procurement: transparent bidding, conflict-of-interest check
- Citizen notification: multi-channel (email, SMS, portal inbox)

## Compliance Checklist

- [ ] FISMA: NIST SP 800-53 controls implemented
- [ ] Section 508: WCAG 2.1 AA accessibility
- [ ] Data sovereignty: data stored in-country
- [ ] Identity assurance: NIST SP 800-63 level met
- [ ] MFA: mandatory cho government staff
- [ ] FIPS 140-2: validated crypto modules
- [ ] Audit trail: immutable, continuous monitoring
- [ ] FOIA: request handling workflow available
