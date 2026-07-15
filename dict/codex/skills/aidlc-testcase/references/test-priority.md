# Test Priority & Distribution

## Priority Definitions

| Level | Name | Definition | Impact when defect found |
|-------|------|-----------|--------------------------|
| **P0** | Blocking | Core function, unusable = system dead | Block release |
| **P1** | Critical | Main functionality, affects business flow | Must fix before release |
| **P2** | Major | Secondary functionality, does not affect main flow | Can release with known issue |
| **P3** | Minor | UX, edge case, cosmetic | Fix when resources available |

## Target Distribution

| Priority | Ratio | Too high means | Too low means |
|----------|-------|----------------|---------------|
| P0 | 10–15% | Priority inflation | Missing core cases |
| P1 | 30–40% | — | — |
| P2 | 30–40% | — | — |
| P3 | 10–15% | Too many edge cases | — |

### Imbalance signals

- P0 > 25% → priorities too high, need to lower
- P0 < 5% → missing core flow cases, need to add
- P3 > 30% → too many edge cases, need to cut

## Priority Assignment Rules

### Step 1: Default priority by test design method

| Case source | Default priority |
|-------------|-----------------|
| Basic flow (ST) | P0 |
| Valid equivalence class — core input (EP) | P0/P1 |
| Boundary value (BVA) | P1 |
| Alternate flow (ST) | P1 |
| Invalid equivalence class (EP) | P1/P2 |
| Exception flow (ST) | P2 |
| Error guessing — common (EG) | P2 |
| Error guessing — edge (EG) | P3 |

### Step 2: Conditions to INCREASE priority (+1 level)

| Condition | Example |
|-----------|---------|
| Relates to money | Payment, refund, balance calculation |
| Relates to security | Login, permissions, sensitive data |
| High-frequency function | Login, search, place order |
| Module with defect history | Based on experience/bug logs |
| Relates to external dependency | Payment gateway, SMS service |

### Step 3: Conditions to DECREASE priority (-1 level)

| Condition | Example |
|-----------|---------|
| Rarely used function | Advanced settings, advanced export |
| Has fallback on failure | Recommendation fails → use default list |
| Only affects UX | Animation, spacing, cosmetic |

### Step 4: Clamp

- Maximum: P0
- Minimum: P3

## Regression Test Mapping

| Priority | Regression Set | When to run |
|----------|---------------|-------------|
| P0 | Smoke Test | Every build |
| P0 + P1 | Core Regression | Daily / every test submission |
| All | Full Regression | Before release |

## Quality Gate Check

Before output, verify:

1. Calculate P0% = P0 case count / total cases
2. If P0% outside [10%, 15%] → adjust
3. Same for P1, P2, P3
4. If total cases < 10 → allow more flexibility (±5%)
5. Record results in Quality Gate Results section
