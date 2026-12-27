---
id: buckling
it: instabilita
title: Buckling of columns: Euler and Johnson
section: 08 Mechanics
standards: []
keywords: [buckling, column, Euler, Johnson, slenderness, effective length, critical load, compression member, strut, slender bar, compressed bar]
data: []
check: A
sources: [F00]
---
# Buckling of columns

> In short: check slenderness before yield. If λ exceeds the limit use Euler, otherwise Johnson. A high safety factor is needed, at least 3 (check C).

## Formulas

Direct calculation: `python manuale.py calc column section=tube:30x2 L=1000 Re=235 F=5000`.

- Effective length L₀ = β·L; slenderness λ = L₀ / i_min, with i_min = √(I_min / A).
- Euler: N_cr = π²·E·I_min / L₀², that is σ_cr = π²·E / λ².
- Johnson, stocky columns: σ_cr = Re − (Re·λ / (2π))² / E.
- Transition between the two: λ_lim = √(2·π²·E / Re).

| Ends | theoretical β |
|---|---|
| fixed – free | 2 |
| pinned – pinned | 1 |
| fixed – pinned | 0.7 |
| fixed – fixed | 0.5 |

In practice fixed ends yield: use 0.8 and 0.65 instead of 0.7 and 0.5 (check C).

| Steel | λ_lim |
|---|---|
| Re 235 MPa | 133 |
| Re 355 MPa | 108 |
| Re 640 MPa | 80 |

## Limits

- These are ideal critical loads: centred load, straight member. Eccentricity reduces the capacity a lot.
- Civil steel structures: use the buckling curves of EN 1993-1-1, not these formulas.
