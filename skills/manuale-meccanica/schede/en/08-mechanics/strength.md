---
id: strength
it: resistenza
title: Static and fatigue strength check
section: 08 Mechanics
standards: []
keywords: [von Mises, equivalent stress, Tresca, safety factor, fatigue, Goodman, notch, allowable stress, shear, torsion, bending, stress, combined stress, will it break]
data: []
check: A/C
sources: [F00]
---
# Strength check

> In short: add the stresses at the **same point**, compute the equivalent stress, compare it with yield (ductile material) or with tensile strength (brittle material).

## Simple stresses

| Load | Formula |
|---|---|
| tension, compression | σ = F / A |
| bending | σ = M / W |
| torsion | τ = T / Wt |
| shear, maximum on a rectangle | τ = 1.5·V / A |
| shear, maximum on a circle | τ = 4/3 · V / A |
| bearing pressure on a pin | p = F / (d·s) |
| thin vessel, hoop | σ = p·D / (2·s) |

W and Wt: [section properties](section-properties.md).

## Equivalent stress

- Von Mises, σ and τ at the same point: σ_eq = √(σ² + 3·τ²).
- Von Mises, plane stress: σ_eq = √(σx² + σy² − σx·σy + 3·τ²).
- Tresca: σ_eq = √(σ² + 4·τ²), more conservative.
- Static safety: n = Re / σ_eq for ductile materials, n = Rm / σ_max for brittle ones (grey iron).

## Safety factor (guide, check C)

| Case | n |
|---|---|
| known loads, certified ductile material | 1.5–2 |
| uncertain loads or moderate shocks | 2–3 |
| brittle material or 3D print | 3–4 and tests |
| lifting and safety of people | set by the product standard |

## Fatigue, preliminary estimate for steel (check C)

- Reversed bending limit on a sample: about 0.5·Rm up to Rm 1400 MPa; for the real part multiply by finish, size and reliability factors.
- With a notch: multiply the nominal stress by the concentration factor.
- Goodman: σ_a / σ_D + σ_m / Rm ≤ 1 / n, with σ_a amplitude and σ_m mean.
- Aluminium has no true fatigue limit: the S–N curve at a stated number of cycles is needed.
- These estimates guide the design: the final check needs data for the material and the detail.
