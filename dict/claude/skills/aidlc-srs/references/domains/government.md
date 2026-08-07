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
Citizen authentication must meet NIST SP 800-63 Identity Assurance Level appropriate for the service (minimum IAL2 for sensitive services). MFA mandatory for government staff.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: government] -->
#### SEC: Data Sovereignty
Citizen data must be stored in data centers within national territory. No cross-border transfer without legal basis and approval.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: government] -->
#### SEC: Zero Trust
All requests must be authenticated and authorized regardless of network location. No implicit trust based on IP range or VPN.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: government] -->
#### SEC: Encryption (FIPS)
Use FIPS 140-2 validated cryptographic modules. AES-256 at-rest, TLS 1.2+ in-transit.
<!-- [END DOMAIN-DEFAULT] -->

### Accessibility

<!-- [DOMAIN-DEFAULT: government] -->
#### CMP: Section 508 / WCAG
All citizen-facing interfaces must meet Section 508 compliance (WCAG 2.1 Level AA minimum). Keyboard navigable, screen reader compatible, contrast ≥ 4.5:1.
<!-- [END DOMAIN-DEFAULT] -->

### Availability

<!-- [DOMAIN-DEFAULT: government] -->
#### AVL: Citizen Services
Citizen-facing services must achieve uptime ≥ 99.9% during business hours. Planned downtime outside business hours, with 48h advance notice.
<!-- [END DOMAIN-DEFAULT] -->

### Logging

<!-- [DOMAIN-DEFAULT: government] -->
#### LOG: Audit Trail (FISMA)
All access and modifications to citizen data must be logged: user, timestamp, action, resource, result. Log immutable, retention per policy (minimum 3 years). Continuous monitoring per NIST SP 800-137.
<!-- [END DOMAIN-DEFAULT] -->

## Common Business Rules

- FOIA: citizens have the right to request records, system must support FOIA workflow
- Case SLA: each case type has its own SLA, alert when approaching deadline
- Document classification: each document must be assigned a classification level
- Procurement: transparent bidding, conflict-of-interest check
- Citizen notification: multi-channel (email, SMS, portal inbox)

## Compliance Checklist

- [ ] FISMA: NIST SP 800-53 controls implemented
- [ ] Section 508: WCAG 2.1 AA accessibility
- [ ] Data sovereignty: data stored in-country
- [ ] Identity assurance: NIST SP 800-63 level met
- [ ] MFA: mandatory for government staff
- [ ] FIPS 140-2: validated crypto modules
- [ ] Audit trail: immutable, continuous monitoring
- [ ] FOIA: request handling workflow available
