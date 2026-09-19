# Test Priority & Distribution

## Priority Definition

| Level | Name | Definition | Impact when bug found |
|-------|-----|-----------|-------------------------------|
| **P0** | Blocking | Core function broken = system dead | Blocks release |
| **P1** | Critical | Core function affected, impacts business | Must fix before release |
| **P2** | Major | Secondary function, doesn't affect main flow | Can release with known issue |
| **P3** | Minor | UX, edge case, cosmetic | Fix when resource available |

## Target Distribution Ratio

| Priority | Ratio | Too high means | Too low means |
|----------|--------|-------------------|-------------------|
| P0 | 10–15% | Priority inflation | Missing core coverage |
| P1 | 30–40% | — | — |
| P2 | 30–40% | — | — |
| P3 | 10–15% | Too many edge cases | — |

### Imbalance Signals

- P0 > 25% → priority too high, lower some
- P0 < 5% → missing core flow cases, add more
- P3 > 30% → too many edge cases, trim

## Priority Assignment Rules

### Step 1: Default priority by design method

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

### Step 2: INCREASE priority (+1 level) if

| Condition | Example |
|-----------|-------|
| Money-related | Payment, refund, balance calculation |
| Security-related | Login, permission, sensitive data |
| High-frequency function | Login, search, order |
| Module with defect history | Based on previous bugs |
| External dependency | Payment gateway, SMS service |

### Step 3: DECREASE priority (-1 level) if

| Condition | Example |
|-----------|-------|
| Low-frequency function | Advanced settings, advanced export |
| Has fallback | Recommendation fails → use default |
| UX-only impact | Animation, spacing, cosmetic |

### Step 4: Clamp

- Maximum: P0
- Minimum: P3

## Regression Test Mapping

| Priority | Regression Set | When to run |
|----------|---------------|--------------|
| P0 | Smoke Test | Every build |
| P0 + P1 | Core Regression | Daily / per test submission |
| All | Full Regression | Before release |

## Quality Gate Check

Before output, verify:

1. Calculate P0% = P0 count / total count
2. If P0% outside [10%, 15%] → adjust
3. Same for P1, P2, P3
4. If total < 10 cases → allow ±5% flexibility
5. Record results in Quality Gate Results section
