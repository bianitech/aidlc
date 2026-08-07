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
The system must not store card data directly. Use payment gateway tokenization. PAN only displays last 4 digits (masked).
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: retail] -->
#### SEC: Consumer Data Protection
The system must support consumer data rights: view personal data, request deletion, opt-out of marketing. Cookie consent must be displayed before collecting data.
<!-- [END DOMAIN-DEFAULT] -->

### Performance

<!-- [DOMAIN-DEFAULT: retail] -->
#### PERF: Checkout
Checkout flow (add to cart → payment confirmation) must complete ≤ 3s at P95. Cart must not lose data on network timeout.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: retail] -->
#### PERF: Search & Catalog
Product search must return results ≤ 500ms at P95 with catalog ≤ 100K SKU.
<!-- [END DOMAIN-DEFAULT] -->

### Availability

<!-- [DOMAIN-DEFAULT: retail] -->
#### AVL: E-commerce
Storefront must achieve uptime ≥ 99.9% during peak sales period (flash sale, seasonal events). Planned downtime only during off-peak hours.
<!-- [END DOMAIN-DEFAULT] -->

### Logging

<!-- [DOMAIN-DEFAULT: retail] -->
#### LOG: Transaction & Inventory
All purchase/sale/return transactions must be logged: order_id, timestamp, items, amounts, payment_method, user. Inventory adjustments must be logged: who, when, item, qty_change, reason.
<!-- [END DOMAIN-DEFAULT] -->

## Common Business Rules

- Price display: always show price after tax (or clearly state "excluding VAT")
- Stock: do not allow purchase when quantity = 0 (except pre-order)
- Return policy: return period (7/14/30 days), conditions (unused, with receipt)
- Promotion: do not stack multiple coupons unless rules allow
- Cart expiry: hold cart for 30 minutes, release reserved stock after expiry

## Compliance Checklist

- [ ] PCI-DSS: Payment tokenization, no card data stored
- [ ] GDPR/CCPA: Cookie consent, data export/deletion rights
- [ ] Price accuracy: displayed price = charged price
- [ ] Inventory sync: stock level realtime ± 5 minutes
- [ ] Return/refund has approval workflow
- [ ] Promotion stacking rules enforced
