---
id: section-properties
it: sezioni
title: Geometrical properties of cross sections
section: 08 Mechanics
standards: []
keywords: [second moment of area, moment of inertia, section modulus, W, rectangular section, tube, round bar, torsion, radius of gyration, parallel axis theorem, hollow section, square tube, stiffness of a tube]
data: []
check: A
sources: [F00]
---
# Geometrical properties of cross sections

> In short: bending σ = M / W, torsion τ = T / Wt. For the same weight the distance from the axis matters: a tube beats a solid bar.

## Bending

Direct calculation: `python manuale.py calc section section=box:40x20x2`.

| Section | Area | I (horizontal centroidal axis) | W |
|---|---|---|---|
| rectangle b × h (h vertical) | b·h | b·h³ / 12 | b·h² / 6 |
| hollow rectangle B × H outside, b × h inside | B·H − b·h | (B·H³ − b·h³) / 12 | 2·I / H |
| circle d | π·d² / 4 | π·d⁴ / 64 | π·d³ / 32 |
| tube D, d | π·(D² − d²) / 4 | π·(D⁴ − d⁴) / 64 | 2·I / D |
| thin tube, mean diameter Dm, wall s | π·Dm·s | π·Dm³·s / 8 | π·Dm²·s / 4 |

- Parallel axis theorem: I = I₀ + A·e², with e distance between the parallel axes.
- Radius of gyration: i = √(I / A).

## Torsion

| Section | Wt (τ = T / Wt) | J (φ = T·L / (G·J)) |
|---|---|---|
| circle d | π·d³ / 16 | π·d⁴ / 32 |
| tube D, d | π·(D⁴ − d⁴) / (16·D) | π·(D⁴ − d⁴) / 32 |
| solid rectangle, sides b ≥ h | α·b·h² | β·b·h³ |
| closed thin-walled tube | 2·Am·s | 4·Am²·s / p |

Am = area enclosed by the mid line, p = its perimeter, s = constant wall thickness.

| b/h | 1 | 1.5 | 2 | 3 | 4 | 6 | 10 |
|---|---|---|---|---|---|---|---|
| α | 0.208 | 0.231 | 0.246 | 0.267 | 0.282 | 0.298 | 0.312 |
| β | 0.141 | 0.196 | 0.229 | 0.263 | 0.281 | 0.298 | 0.312 |

Coefficients recalculated with the Saint-Venant series. An **open** (slit) tube loses almost all its torsional stiffness.
