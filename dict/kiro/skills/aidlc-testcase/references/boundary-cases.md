# Boundary Cases — Reference File

Used to **look up specific boundary values** for each field type in Phase 4.5 Step 3 (BVA).

**How to use**: Identify field type and boundary from requirement → Check table → Take 4 boundary points: `min-1`, `min`, `max`, `max+1`.

- `min-1` and `max+1` → **invalid boundary cases** (in Logic > Invalid cases group)
- `min` and `max` → **happy case** (in Logic > Happy cases group)

---

## Number (Integer)

| Scenario | min-1 | min | max | max+1 |
|----------|-------|-----|-----|-------|
| Range [1, 100] | `0` | `1` | `100` | `101` |
| Range [0, 999] | `-1` | `0` | `999` | `1000` |
| Range [-10, 10] | `-11` | `-10` | `10` | `11` |
| Positive only (>0) | `0` | `1` | From spec | — |
| Non-negative (≥0) | `-1` | `0` | From spec | — |

**Special points to test additionally (if not in range above):**
- `0` (zero)
- `-1` (negative one)
- `2147483647` (INT_MAX)
- `2147483648` (INT_MAX + 1, overflow)
- `-2147483648` (INT_MIN)

---

## Number (Decimal / Float)

| Scenario | min-1 | min | max | max+1 |
|----------|-------|-----|-----|-------|
| Range [0.0, 100.0] | `-0.01` | `0.0` | `100.0` | `100.01` |
| Range [0.01, 99.99] | `0.00` | `0.01` | `99.99` | `100.00` |
| Precision 2 decimal places | `min - 0.01` | `min` | `max` | `max + 0.01` |

**Special points:**
- `0.1 + 0.2 = 0.30000000000000004` (floating point precision)
- Small negative value: `-0.01`
- Many decimal places: `1.123456789`

---

## String Length

| Scenario | min-1 | min | max | max+1 |
|----------|-------|-----|-----|-------|
| Length [3, 50] | 2 chars | 3 chars | 50 chars | 51 chars |
| Length [0, 255] | — | 0 chars (empty) | 255 chars | 256 chars |
| Length [1, 100] | 0 chars (empty) | 1 char | 100 chars | 101 chars |

**Notes:**
- String length min = value itself: test with exact character count
- Use typical characters (a-z, A-Z, 0-9) for boundary data
- Test additionally with multi-byte characters (Vietnamese, Japanese) if field supports Unicode — 1 Unicode char may use 2-4 bytes but typically counts as 1 character

---

## Date Range

| Scenario | min-1 | min | max | max+1 |
|----------|-------|-----|-----|-------|
| Date [2024-01-01, 2024-12-31] | `2023-12-31` | `2024-01-01` | `2024-12-31` | `2025-01-01` |
| From today onwards | Yesterday | Today | From spec or unlimited | — |
| No future dates | — | — | Today | Tomorrow |

**Special dates to test:**
- Month-end dates: 28, 29, 30, 31 (varies by month)
- Feb 29: `2024-02-29` (leap year), `2023-02-28` (non-leap year)
- Year boundaries: `2024-01-01`, `2024-12-31`
- Timezone boundary: date including timezone shift (if system is multi-timezone)

---

## Time (HH:MM)

| Scenario | min-1 | min | max | max+1 |
|----------|-------|-----|-----|-------|
| [08:00, 17:00] | `07:59` | `08:00` | `17:00` | `17:01` |
| [00:00, 23:59] | — | `00:00` | `23:59` | — |

**Special points:**
- `24:00` (invalid per ISO)
- `12:00 AM` vs `12:00 PM` (12-hour format)
- Midnight: `00:00` and `24:00`

---

## Quantity / Count

| Scenario | min-1 | min | max | max+1 |
|----------|-------|-----|-----|-------|
| Cart [1, 99] items | `0` | `1` | `99` | `100` |
| Upload [1, 10] files | `0` | `1` | `10` | `11` |

---

## Percentage

| Scenario | min-1 | min | max | max+1 |
|----------|-------|-----|-----|-------|
| [0%, 100%] | `-1%` | `0%` | `100%` | `101%` |
| [1%, 99%] | `0%` | `1%` | `99%` | `100%` |

---

## File Size

| Scenario | min-1 | min | max | max+1 |
|----------|-------|-----|-----|-------|
| Max 10 MB | 9.99 MB | — | 10 MB (10,240 KB) | 10 MB + 1 byte |
| Max 5 MB | 4.99 MB | — | 5 MB (5,120 KB) | 5 MB + 1 byte |
| Min 1 KB (no empty files) | 0 byte | 1 KB | — | — |

**Note:** 1 MB = 1,024 KB = 1,048,576 bytes (binary) or 1,000,000 bytes (decimal) — check spec for definition.

---

## Pagination

| Scenario | min-1 | min | max | max+1 |
|----------|-------|-----|-----|-------|
| Page size [10, 100] | `9` | `10` | `100` | `101` |
| Page number starts at 1 | `0` | `1` | Total pages | Total pages + 1 |

---

## How to Apply

1. Identify from requirement which field has range/length/size constraint
2. Check matching table → take 4 boundary values
3. Create invalid case for `min-1` and `max+1`
4. Create happy case for `min` and `max` (in Phase 4.7)
5. Tag as `BVA` in Design Method
