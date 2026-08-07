# Domain: Finance

Banking, fintech, payment, insurance, lending, accounting systems.

## Profile

| Property | Value |
|----------|-------|
| Risk Level | High |
| Key Standards | PCI-DSS v4.0, SOX Sections 302/404, AML (BSA), KYC (FinCEN), Basel III |
| Audit Requirement | Mandatory — SOX requires immutable audit trails |
| Data Classification | Financial Account Data, Cardholder Data (CHD), PII |

## NFR Defaults

### Security

<!-- [DOMAIN-DEFAULT: finance] -->
#### SEC: Audit Trail (SOX)
The system shall maintain immutable audit logs for all CRUD operations on financial data. Log entry contains: user_id, timestamp, action, transaction_id, account_id, amount, outcome. Logs must not be modified or deleted.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: finance] -->
#### SEC: Card Data (PCI-DSS)
The system shall not store PAN (Primary Account Number) in plaintext outside CDE (Cardholder Data Environment). All stored PANs must be tokenized or encrypted with AES-256.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: finance] -->
#### SEC: Encryption
Sensitive data (PII, accounts, balances) must be encrypted at-rest (AES-256) and in-transit (TLS 1.2+). Key management via HSM or KMS.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: finance] -->
#### SEC: Maker-Checker
Transactions with value ≥ threshold (configurable) must go through maker-checker approval process. Maker cannot approve their own transaction.
<!-- [END DOMAIN-DEFAULT] -->

### Performance

<!-- [DOMAIN-DEFAULT: finance] -->
#### PERF: Transaction Processing
The system shall process and respond to payment transactions within ≤ 200ms at P99 under normal production load.
<!-- [END DOMAIN-DEFAULT] -->

### Availability

<!-- [DOMAIN-DEFAULT: finance] -->
#### AVL: Transaction Module
Transaction processing module shall achieve uptime ≥ 99.99% (≤ 52.6 minutes downtime/year), measured rolling 12 months.
<!-- [END DOMAIN-DEFAULT] -->

### Logging

<!-- [DOMAIN-DEFAULT: finance] -->
#### LOG: Financial Transaction
All financial transactions must be fully logged: timestamp, user, account_from, account_to, amount, currency, status, approval_chain. Retention ≥ 7 years (SOX requirement).
<!-- [END DOMAIN-DEFAULT] -->

## Common Business Rules

- Transaction atomicity: ACID — if any leg fails, entire transaction rolls back
- Amount format: always specify currency, decimal places (VND: 0 decimal, USD: 2 decimal)
- Session timeout: ≤ 15 minutes for banking web
- 5 consecutive failed logins → lock account for 30 minutes
- OTP expires after 3 minutes, maximum 3 incorrect attempts

## Compliance Checklist

- [ ] PCI-DSS: PAN not stored in plaintext
- [ ] SOX: Immutable audit trail, retention ≥ 7 years
- [ ] AML: Suspicious transactions must be flagged for review
- [ ] KYC: Identity verification before account opening
- [ ] Maker-Checker for high-value transactions
- [ ] Session timeout ≤ 15 minutes
- [ ] AES-256 at-rest encryption for financial data
