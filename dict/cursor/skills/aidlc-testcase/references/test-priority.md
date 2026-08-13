# Test Priority & Distribution

## Priority Definitions

| Level | Name | Definition | Impact when a defect is found |
|-------|-----|-----------|-------------------------------|
| **P0** | Blocking | Core function, unusable = system is broken | Blocks release |
| **P1** | Critical | Main functionality, affects the business flow | Must be fixed before release |
| **P2** | Major | Secondary functionality, doesn't affect the main flow | Can be released with a known issue |
| **P3** | Minor | UX, edge case, cosmetic | Fixed when resources are available |

## Target Distribution Ratio

| Priority | Ratio | Too high means | Too low means |
|----------|--------|-------------------|-------------------|
| P0 | 10–15% | Priority inflation | Missing core cases |
| P1 | 30–40% | — | — |
| P2 | 30–40% | — | — |
| P3 | 10–15% | Too many edge cases | — |

### Imbalance signals

- P0 > 25% → priorities set too high, needs to be lowered
- P0 < 5% → missing cases for the core flow, needs additions
- P3 > 30% → too many edge cases, needs trimming

## Priority Assignment Rules

### Step 1: Default priority by test design method

| Case source | Default priority |
|------------|-------------------|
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
|-----------|-------|
| Related to money | Payment, refund, balance calculation |
| Related to security | Login, permissions, sensitive data |
| High-frequency function | Login, search, place order |
| Module with defect history | Based on experience/bug logs |
| Related to external dependency | Payment gateway, SMS service |

### Step 3: Conditions to DECREASE priority (-1 level)

| Condition | Example |
|-----------|-------|
| Rarely used function | Advanced settings, advanced export |
| Has a fallback on failure | Recommendation fails → uses the default list |
| Only affects UX | Animation, spacing, cosmetics |

### Step 4: Clamp

- Maximum: P0
- Minimum: P3

## Regression Test Mapping

| Priority | Regression Set | When to run |
|----------|---------------|--------------|
| P0 | Smoke Test | Every build |
| P0 + P1 | Core Regression | Every day / every test submission |
| All | Full Regression | Before release |

## Quality Gate Check

Before output, check:

1. Calculate P0% = number of P0 cases / total cases
2. If P0% is outside [10%, 15%] → adjust
3. Same for P1, P2, P3
4. If the total case count < 10 → allow more flexibility (±5%)
5. Record the result in the Quality Gate Results section
