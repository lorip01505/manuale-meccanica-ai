---
id: strength
it: resistenza
title: Static and fatigue strength check
section: 08 Mechanics
standards: []
keywords: [von Mises, equivalent stress, Tresca, safety factor, fatigue, Goodman, notch, allowable stress, shear, torsion, bending, stress, combined stress, will it break, Mohr's circle, principal stresses, biaxial bending, combined bending and torsion, core of a section, eccentric load, combined loads]
data: []
check: A/C
sources: [F00, F144, F190]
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

## Special cases

| Case | Formula |
|---|---|
| principal stresses | σ₁,₂ = (σx + σy)/2 ± √(((σx − σy)/2)² + τ²) |
| maximum in-plane shear | τ_max = (σ₁ − σ₂)/2 |
| strain (Hooke) | ε = σ/E; lateral contraction ν·ε; G = E/(2·(1 + ν)) |
| blocked bar heated by ΔT | σ = E·α·ΔT: steel 2.5 MPa per °C |
| torsion of a thin closed tube | τ = T/(2·Am·s), with Am the enclosed area |
| shear in a pin or rivet | τ = F/(n·A), with n shear planes |
| bearing in a hole | p = F/(d·s) |
| impact | multiply the static stress by 1 + √(1 + 2·h/δ), see [dynamics](dynamics.md) |

Curved beam (hooks, tight brackets), section b × h with inside radius ri and outside radius re = ri + h: the neutral axis moves inwards, rn = h / ln(re/ri). Stress at the inside σ = M·(rn − ri) / (b·h·e·ri), with e = ri + h/2 − rn. With ri = h/2 it is 1.52 times M/W; with ri = 2·h only 1.15 times.

## Mohr's circle

Direct calculation: `python manuale.py calc stress-state sx=80 sy=20 txy=40 Re=235`

- Centre (σx + σy)/2, radius √(((σx − σy)/2)² + τ²). The ends on the axis are the principal stresses, the top point is the maximum shear.
- Angles on the circle are **twice** those on the part: tan 2θ = 2·τ/(σx − σy).
- Example 80, 20, 40: centre 50, radius 50, so 100 and 0 MPa, at 26.6° from the x axis.
- Pure torsion: σ₁ = τ and σ₂ = −τ at 45°. That is why twisted cast iron breaks along a helix, mild steel flat across.

## Combined loads

| Case | Formula |
|---|---|
| tension or compression with bending | σ = N/A ± M/W |
| bending in two planes, at the corner | σ = My/Wy + Mz/Wz |
| bending and torsion on a round bar | σ_id = √(M² + 0.75·T²) / W |
| pull off axis by e | σ = F/A + F·e/W |
| compression that must not open the joint | e ≤ h/6 (rectangle), e ≤ d/8 (round): core of the section |

Add stresses only at the same point and with their sign; then apply von Mises.

## Fatigue and other failures

- Load repeated more than a few thousand times: [fatigue and notches](fatigue-notches.md), with the calculation `calc fatigue`.
- Compressed bars: [buckling](buckling.md). Contacts on points or lines: [Hertz contact](hertz-contact.md). Flat sheets under pressure: [plates](plates-shells.md).
- In the cold common steels become brittle: below 0 °C check the impact energy, see [mechanical testing](../06-materials/mechanical-testing.md).
- In the heat yield strength drops: for boiler steel P265GH from 265 MPa cold to 205 at 200 °C, 173 at 300 °C and 150 at 400 °C (EN 10028-2, check A); beyond that, creep begins.
