# Domain: Logistics

Fleet management, shipment tracking, warehouse, route optimization, supply chain.

## Profile

| Property | Value |
|----------|-------|
| Risk Level | Medium |
| Key Standards | DOT FMCSA, ISO 28000, IATA DGR, C-TPAT, Incoterms 2020 |
| Audit Requirement | DOT and customs compliance audits |
| Data Classification | Shipment Records, Driver Records, Dangerous Goods Manifests, Customs Declarations |

## NFR Defaults

### Performance

<!-- [DOMAIN-DEFAULT: logistics] -->
#### PERF: Real-time Tracking
Hệ thống phải update vị trí shipment ≤ 30 giây delay so với GPS device. Map rendering ≤ 2s khi zoom/pan.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: logistics] -->
#### PERF: ETA Accuracy
ETA prediction phải accurate ± 15% so với actual arrival time trên 90% shipments.
<!-- [END DOMAIN-DEFAULT] -->

### Availability

<!-- [DOMAIN-DEFAULT: logistics] -->
#### AVL: Tracking System
Tracking module phải đạt uptime ≥ 99.9%. GPS data ingestion không được mất packet > 0.1% trong 24h.
<!-- [END DOMAIN-DEFAULT] -->

### Security

<!-- [DOMAIN-DEFAULT: logistics] -->
#### SEC: Chain of Custody
Mỗi handoff (pickup, transfer, delivery) phải có digital proof: timestamp, GPS coordinates, photo evidence, signature. Data tamper-proof (hash chain).
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: logistics] -->
#### SEC: Driver Identity
Driver phải authenticate trước khi nhận shipment. Identity verification: photo + license number match.
<!-- [END DOMAIN-DEFAULT] -->

### Logging

<!-- [DOMAIN-DEFAULT: logistics] -->
#### LOG: Shipment Events
Mọi status change phải log: shipment_id, timestamp, event_type (picked_up, in_transit, delivered, exception), location, actor. Retention ≥ 3 năm.
<!-- [END DOMAIN-DEFAULT] -->

## Business Rules phổ biến

- Dangerous goods: pre-booking check bắt buộc, IATA DGR classification
- Hours of Service: driver không vượt quá 11h driving / 14h on-duty (DOT FMCSA)
- Temperature-sensitive: alert khi vượt ngưỡng nhiệt độ cho cold chain
- Customs documentation: phải complete trước khi shipment cross border
- POD (Proof of Delivery): bắt buộc photo + signature cho high-value items

## Compliance Checklist

- [ ] DOT: Hours of Service tracking cho driver
- [ ] IATA DGR: Dangerous goods classification check
- [ ] Chain of Custody: Digital proof cho mỗi handoff
- [ ] GPS tracking update ≤ 30s delay
- [ ] Customs documents complete trước border crossing
- [ ] Temperature monitoring alert cho cold chain
- [ ] POD evidence (photo + signature) cho high-value shipments
