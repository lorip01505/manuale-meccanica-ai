---
id: helical-bevel-worm-gears
it: ruote-speciali
title: Helical and bevel gears, worm drives, harmonic and cycloidal reducers
section: 09 Machine elements
standards: [ISO 21771-1, ISO 23509, ISO 10828, ISO 54]
keywords: [helical gear, bevel gear, worm gear, worm drive, harmonic drive, strain wave, cycloidal, self-locking, helix angle, cone angle, reducer efficiency, vite senza fine, planetary ratio, worm efficiency, perpendicular shafts, right angle drive, cycloidal reducer]
data: []
check: A/C
sources: [F96, F98, F00]
---
# Helical, bevel and worm gears

> In short: helical for quietness and load, bevel for crossing axes, worm for high ratios in one stage (with low efficiency), harmonic and cycloidal for backlash-free robots.

## Helical gears

| Quantity | Formula |
|---|---|
| transverse module | mt = mn / cos β |
| pitch diameter | d = mn·z / cos β |
| tip, root | da = d + 2·mn; df = d − 2.5·mn |
| centre distance | a = mn·(z1 + z2) / (2·cos β) |
| overlap ratio | εβ = b·sin β / (π·mn); better ≥ 1 |
| virtual teeth | zv = z / cos³ β |
| forces | Fr = Ft·tan 20° / cos β; Fa = Ft·tan β |

- β usually 8–20°; the two gears have opposite hands. The axial thrust goes to the bearings.
- With β you can hit a given centre distance: cos β = mn·(z1 + z2) / (2·a). Example: mn = 2, z 20 and 40, a = 62 → cos β = 0.9677, β = 14.59°.

## Straight bevel gears, axes at 90°

| Quantity | Formula |
|---|---|
| pitch cone angles | tan δ1 = z1 / z2; δ2 = 90° − δ1 |
| outer pitch diameter | de = me·z |
| cone distance | Re = de1 / (2·sin δ1) |
| face width | b ≤ Re/3 and b ≤ 10·me |
| mean diameter | dm = de − b·sin δ |
| tip diameter | dae = de + 2·me·cos δ |
| virtual teeth | zv = z / cos δ |
| forces on the pinion | Ft = 2000·T/dm1; Fr1 = Ft·tan 20°·cos δ1; Fa1 = Ft·tan 20°·sin δ1 |

On the wheel the two values swap: Fr2 = Fa1, Fa2 = Fr1. Shims set the position: if the cone apexes do not coincide the contact moves to the tip.

## Worm drive

Direct calculation: `python manuale.py calc worm m=2 z1=1 z2=40 q=10 n=1400 T=2`.

| Quantity | Formula |
|---|---|
| worm: pitch, tip | d1 = q·m; da1 = d1 + 2·m |
| lead angle | tan γ = z1 / q |
| wheel | d2 = m·z2; throat da2 = d2 + 2·m |
| centre distance | a = m·(q + z2) / 2 |
| ratio | i = z2 / z1 |
| efficiency, worm driving | η = tan γ / tan(γ + ρ'), tan ρ' = μ / cos 20° |

- q usually 8, 10, 12.5, 16; z1 from 1 to 4; z2 at least 28.

| Sliding speed m/s (check C) | 0.1 | 0.5 | 1 | 2 | 5 | 10 |
|---|---|---|---|---|---|---|
| μ, hardened ground worm on bronze | 0.08 | 0.055 | 0.044 | 0.033 | 0.023 | 0.018 |

- Self-locking only if γ < ρ' at rest, in practice below 5°. With vibration it can still move: safety needs a brake.
- Worm in hardened steel (58–62 HRC), wheel in CuSn12 bronze: never steel against steel.

## Reducers for robots

| Type (check C) | Ratio per stage | Backlash | Efficiency |
|---|---|---|---|
| planetary | 3–10 | 1–15' | 94–97 % |
| harmonic (strain wave) | 30–160 | < 1' | 65–85 % |
| cycloidal | 10–120 | < 1–2' | 80–93 % |
| worm | 5–80 | 5–20' | 40–90 % |

- Harmonic: i = z1 / (z2 − z1), with z1 teeth of the flexspline and z2 = z1 + 2 of the circular spline; example 200 and 202 → 100. Input and output turn in opposite directions.
- Cycloidal with one tooth of difference: i = number of lobes of the disc = ring pins − 1; example 11 pins → 10.
- Planetary: formulas in the sheet [gears](gears.md).
