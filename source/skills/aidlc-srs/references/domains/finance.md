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
Hệ thống phải duy trì audit log bất biến (immutable) cho mọi thao tác CRUD trên dữ liệu tài chính. Log entry chứa: user_id, timestamp, action, transaction_id, account_id, amount, outcome. Log không được sửa hoặc xóa.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: finance] -->
#### SEC: Card Data (PCI-DSS)
Hệ thống không được lưu PAN (Primary Account Number) dạng plaintext ngoài CDE (Cardholder Data Environment). Mọi PAN lưu trữ phải được tokenize hoặc mã hóa AES-256.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: finance] -->
#### SEC: Encryption
Dữ liệu nhạy cảm (PII, tài khoản, số dư) phải mã hóa at-rest (AES-256) và in-transit (TLS 1.2+). Key management qua HSM hoặc KMS.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: finance] -->
#### SEC: Maker-Checker
Giao dịch có giá trị ≥ ngưỡng (configurable) phải qua quy trình phê duyệt maker-checker. Maker không được approve chính giao dịch mình tạo.
<!-- [END DOMAIN-DEFAULT] -->

### Performance

<!-- [DOMAIN-DEFAULT: finance] -->
#### PERF: Transaction Processing
Hệ thống phải xử lý và phản hồi giao dịch thanh toán trong ≤ 200ms tại P99 dưới tải production bình thường.
<!-- [END DOMAIN-DEFAULT] -->

### Availability

<!-- [DOMAIN-DEFAULT: finance] -->
#### AVL: Transaction Module
Module xử lý giao dịch phải đạt uptime ≥ 99.99% (≤ 52.6 phút downtime/năm), đo rolling 12 tháng.
<!-- [END DOMAIN-DEFAULT] -->

### Logging

<!-- [DOMAIN-DEFAULT: finance] -->
#### LOG: Financial Transaction
Mọi giao dịch tài chính phải log đầy đủ: timestamp, user, account_from, account_to, amount, currency, status, approval_chain. Retention ≥ 7 năm (SOX requirement).
<!-- [END DOMAIN-DEFAULT] -->

## Business Rules phổ biến

- Transaction atomicity: ACID — nếu 1 leg fail, toàn bộ giao dịch rollback
- Số tiền format: luôn chỉ định currency, decimal places (VND: 0 decimal, USD: 2 decimal)
- Session timeout: ≤ 15 phút cho banking web
- Đăng nhập sai 5 lần → khóa tài khoản 30 phút
- OTP hết hạn sau 3 phút, tối đa 3 lần nhập sai

## Compliance Checklist

- [ ] PCI-DSS: PAN không lưu plaintext
- [ ] SOX: Audit trail immutable, retention ≥ 7 năm
- [ ] AML: Giao dịch bất thường phải flag để review
- [ ] KYC: Identity verification trước khi mở tài khoản
- [ ] Maker-Checker cho giao dịch giá trị cao
- [ ] Session timeout ≤ 15 phút
- [ ] Mã hóa AES-256 at-rest cho dữ liệu tài chính
