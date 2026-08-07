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
The system must operate offline for core tasks (recording harvest, updating livestock, creating tasks). Data syncs when connectivity is available, no data loss when offline.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: agriculture] -->
#### PERF: Low Bandwidth
App must operate on 2G/3G connections (≤ 256kbps). Image upload compressed ≤ 200KB. API payload ≤ 50KB per request.
<!-- [END DOMAIN-DEFAULT] -->

### Security

<!-- [DOMAIN-DEFAULT: agriculture] -->
#### SEC: Farm Data Privacy
GPS farm boundaries, financial records, yield data are commercially sensitive. Only farm owner and authorized users may access. Do not share with third parties without consent.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: agriculture] -->
#### SEC: Mobile Money Integration
Mobile money transactions must be fully logged: transaction_id, phone_number (masked), amount, timestamp, status. PIN handling must go through provider SDK, do not store PIN.
<!-- [END DOMAIN-DEFAULT] -->

### Availability

<!-- [DOMAIN-DEFAULT: agriculture] -->
#### AVL: Offline Capability
Core features (data entry, viewing records) must be available 100% offline. Sync module must resolve conflicts on reconnect (last-write-wins or user-confirm for conflicts).
<!-- [END DOMAIN-DEFAULT] -->

### Logging

<!-- [DOMAIN-DEFAULT: agriculture] -->
#### LOG: Traceability Chain
All crop/livestock movement (harvest → collection → processing → export) must be logged: timestamp, GPS, actor, quantity, quality_grade. Ensure chain of custody for EUDR compliance.
<!-- [END DOMAIN-DEFAULT] -->

## Common Business Rules

- Farm boundary: GPS polygon capture, minimum 4 points, no overlap with other farms
- Livestock ID: each animal has a unique ID (tag/ear mark/RFID)
- Yield recording: quantity + quality grade + photo evidence
- Weather advisory: alert on forecast of frost/drought/flood
- EUDR DDS: deforestation-free declaration mandatory for export to EU

## Compliance Checklist

- [ ] Offline-first: core features work without internet
- [ ] Farm data privacy: GPS boundaries encrypted, consent-based sharing
- [ ] Traceability: complete chain of custody for EUDR
- [ ] Mobile money: transaction logging, no PIN storage
- [ ] Low bandwidth: operates on 2G/3G
- [ ] Multi-lingual: support for local languages
