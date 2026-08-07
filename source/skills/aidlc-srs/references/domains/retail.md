# Domain: Retail

E-commerce, POS, inventory, loyalty, omnichannel, store operations.

## Profile

| Property | Value |
|----------|-------|
| Risk Level | Medium–High |
| Key Standards | PCI-DSS v4.0, GDPR/CCPA, WCAG 2.2 AA, consumer protection law |
| Audit Requirement | PCI-DSS scope review, payment evidence, inventory reconciliation |
| Data Classification | Cardholder data, consumer PII, order history, loyalty data, inventory value |

## NFR Defaults

### Security

<!-- [DOMAIN-DEFAULT: retail] -->
#### SEC: Payment Tokenization
Hệ thống không lưu card data trực tiếp. Sử dụng payment gateway tokenization. PAN chỉ hiển thị 4 số cuối (masked).
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: retail] -->
#### SEC: Consumer Data Protection
Hệ thống phải hỗ trợ consumer data rights: xem dữ liệu cá nhân, yêu cầu xóa, opt-out marketing. Cookie consent phải hiển thị trước khi collect data.
<!-- [END DOMAIN-DEFAULT] -->

### Performance

<!-- [DOMAIN-DEFAULT: retail] -->
#### PERF: Checkout
Checkout flow (add to cart → payment confirmation) phải hoàn thành ≤ 3s tại P95. Cart không được mất dữ liệu khi network timeout.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: retail] -->
#### PERF: Search & Catalog
Product search phải trả kết quả ≤ 500ms tại P95 với catalog ≤ 100K SKU.
<!-- [END DOMAIN-DEFAULT] -->

### Availability

<!-- [DOMAIN-DEFAULT: retail] -->
#### AVL: E-commerce
Storefront phải đạt uptime ≥ 99.9% trong peak sales period (flash sale, seasonal events). Downtime kế hoạch chỉ trong off-peak hours.
<!-- [END DOMAIN-DEFAULT] -->

### Logging

<!-- [DOMAIN-DEFAULT: retail] -->
#### LOG: Transaction & Inventory
Mọi giao dịch mua/bán/trả hàng phải log: order_id, timestamp, items, amounts, payment_method, user. Inventory adjustments phải log: who, when, item, qty_change, reason.
<!-- [END DOMAIN-DEFAULT] -->

## Business Rules phổ biến

- Price display: luôn hiển thị giá sau thuế (hoặc ghi rõ "chưa VAT")
- Stock: không cho phép mua khi quantity = 0 (trừ pre-order)
- Return policy: thời hạn trả hàng (7/14/30 ngày), điều kiện (chưa sử dụng, có hóa đơn)
- Promotion: không stack nhiều coupon trừ khi rule cho phép
- Cart expiry: giữ cart 30 phút, release reserved stock sau khi expire

## Compliance Checklist

- [ ] PCI-DSS: Payment tokenization, không lưu card data
- [ ] GDPR/CCPA: Cookie consent, data export/deletion rights
- [ ] Price accuracy: giá hiển thị = giá charge
- [ ] Inventory sync: stock level realtime ± 5 phút
- [ ] Return/refund có approval workflow
- [ ] Promotion stacking rules enforced
