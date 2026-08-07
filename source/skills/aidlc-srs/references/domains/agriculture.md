# Domain: Agriculture

Farm management, crop/livestock tracking, supply chain traceability, cooperative management, agritech.

## Profile

| Property | Value |
|----------|-------|
| Risk Level | Medium |
| Key Standards | Uganda DPA 2019, EUDR 2023/1115, GlobalGAP, RainForest Alliance/UTZ, ISO 22000, Codex Alimentarius |
| Audit Requirement | Moderate — financial audit trail, traceability chain of custody, EUDR DDS records |
| Data Classification | Farm boundaries (GPS), farmer identity (NIN, mobile money), export compliance (traceability, GeoJSON) |

## NFR Defaults

### Performance

<!-- [DOMAIN-DEFAULT: agriculture] -->
#### PERF: Offline-First
Hệ thống phải hoạt động offline cho các tác vụ cốt lõi (ghi nhận harvest, cập nhật livestock, tạo task). Data sync khi có kết nối, không mất dữ liệu khi offline.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: agriculture] -->
#### PERF: Low Bandwidth
App phải hoạt động trên kết nối 2G/3G (≤ 256kbps). Image upload compress ≤ 200KB. API payload ≤ 50KB per request.
<!-- [END DOMAIN-DEFAULT] -->

### Security

<!-- [DOMAIN-DEFAULT: agriculture] -->
#### SEC: Farm Data Privacy
GPS farm boundaries, financial records, yield data là commercially sensitive. Chỉ farm owner và authorized users được truy cập. Không share với third party mà không có consent.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: agriculture] -->
#### SEC: Mobile Money Integration
Giao dịch mobile money phải log đầy đủ: transaction_id, phone_number (masked), amount, timestamp, status. PIN handling phải qua provider SDK, không lưu PIN.
<!-- [END DOMAIN-DEFAULT] -->

### Availability

<!-- [DOMAIN-DEFAULT: agriculture] -->
#### AVL: Offline Capability
Core features (data entry, viewing records) phải available 100% offline. Sync module phải resolve conflicts khi reconnect (last-write-wins hoặc user-confirm cho conflicts).
<!-- [END DOMAIN-DEFAULT] -->

### Logging

<!-- [DOMAIN-DEFAULT: agriculture] -->
#### LOG: Traceability Chain
Mọi crop/livestock movement (harvest → collection → processing → export) phải log: timestamp, GPS, actor, quantity, quality_grade. Đảm bảo chain of custody cho EUDR compliance.
<!-- [END DOMAIN-DEFAULT] -->

## Business Rules phổ biến

- Farm boundary: GPS polygon capture, tối thiểu 4 points, không overlap với farm khác
- Livestock ID: mỗi con vật có unique ID (tag/ear mark/RFID)
- Yield recording: quantity + quality grade + photo evidence
- Weather advisory: alert khi dự báo frost/drought/flood
- EUDR DDS: deforestation-free declaration bắt buộc cho export sang EU

## Compliance Checklist

- [ ] Offline-first: core features hoạt động không cần internet
- [ ] Farm data privacy: GPS boundaries encrypted, consent-based sharing
- [ ] Traceability: chain of custody đầy đủ cho EUDR
- [ ] Mobile money: transaction logging, không lưu PIN
- [ ] Low bandwidth: hoạt động trên 2G/3G
- [ ] Multi-lingual: hỗ trợ ngôn ngữ địa phương
