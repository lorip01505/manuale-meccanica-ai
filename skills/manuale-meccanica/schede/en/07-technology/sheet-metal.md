---
id: sheet-metal
it: lamiera
title: Sheet metal: bending, punching, deep drawing
section: 07 Manufacturing
standards: [DIN 6935, ISO 7438, EN 10131, EN 10051, ISO 2768-1]
keywords: [sheet metal, bending, bend radius, flat pattern, K factor, bend allowance, bend deduction, minimum flange, press brake, punching, blanking, deep drawing, lamiera, piegatura, force to bend, crack on the bend, hole near the bend, springback, plate rolling, three-roll bending, rolling a cylinder, metal spinning]
data: []
check: B/C
sources: [F113, F114, F00, F187]
---
# Sheet metal

> In short: inside radius about equal to the thickness, flange at least 0.7 times the V die, holes at least 2.5·s + r from the bend. Calculate the flat length with the K factor, then correct it with a trial.

## Flat length

Direct calculation: `python manuale.py calc bend s=2 r=2 a=50 b=30 L=500`.

| Quantity | Formula |
|---|---|
| K factor (DIN 6935) | K = 0.325 + 0.25·log₁₀(r/s), 0.5 at most |
| bend allowance | BA = π·α/180·(r + K·s) |
| bend deduction, α up to 90° | BD = 2·(r + s)·tan(α/2) − BA |
| flat length | sum of outside legs − BD |

α is the angle the sheet is bent by (90° for an L bracket). Example: s = 2, r = 2, legs 50 and 30: K = 0.325, BA = 4.16, BD = 3.84, flat length 76.16 mm.

SolidWorks uses the same K. The real value depends on die, punch and batch: ask the shop for its table.

## Die, flange and force, 90° air bend

| s mm | V die mm | minimum outside flange mm | steel S235 kN/m | stainless 304 kN/m | aluminium 5754 kN/m |
|---|---|---|---|---|---|
| 0.8 | 6 | 4.2 | 68 | 106 | 38 |
| 1 | 8 | 5.6 | 80 | 124 | 44 |
| 1.5 | 12 | 8.4 | 120 | 186 | 67 |
| 2 | 16 | 11.2 | 160 | 248 | 89 |
| 3 | 24 | 16.8 | 240 | 373 | 133 |
| 4 | 30 | 21.0 | 341 | 530 | 189 |
| 5 | 40 | 28.0 | 399 | 621 | 222 |
| 6 | 50 | 35.0 | 460 | 716 | 256 |
| 8 | 63 | 44.1 | 649 | 1010 | 361 |

- Force: F = (1 + 4·s/V)·Rm·s²·L / V. The die sets the inside radius: about 0.16·V for steel, 0.22·V for stainless, 0.14·V for 5754 aluminium.
- Springback: 1–2° mild steel, 2–4° stainless, 2–5° hard aluminium: overbend.

## Minimum bend radius (check C)

| Sheet material | minimum inside radius |
|---|---|
| mild steel DC01, S235 | 0.5–1·s |
| S355 | 1.5–2·s |
| stainless 304 | 1–1.5·s |
| aluminium 5754 H22 | 1–1.5·s |
| aluminium 6082 T6 | 2–4·s: cracks, bend it in T4 |

Bend across the rolling direction: along the rolling direction the radius must be about half as large again.

## Design rules

- Hole edge at least 2.5·s + r from the bend line: closer holes deform.
- Corner relief: at least s wide, r + s deep.
- One radius and one thickness for the whole part: no tool changes.
- Threads in thin sheet: clinch inserts or extruded holes, see [pins-rivets-adhesives](../09-machine-elements/pins-rivets-adhesives.md).
- Realistic tolerances: ±0.2 mm on one bend, ±0.5 mm across several bends, ±1° (check C).

## Blanking and punching

Direct calculation: `python manuale.py calc punching s=2 L=100 Rm=450`.

- Force F = L·s·τ, with L perimeter and τ about 0.8·Rm. Take a press with 30 % more.
- Clearance per side: 5 % of thickness for aluminium, 7 % mild steel, 10 % stainless (check C).
- Sizes: the punch sets the hole, the die sets the blank.
- Smallest hole 1–1.2·s; distance between holes and from the edge at least 2·s.

## Deep drawing

Direct calculation: `python manuale.py calc deep-drawing d=50 h=40 s=1`.

- Blank for a cup: D₀ = √(d² + 4·d·h), plus 3–5 % trimming.
- Ratio β = D₀/d: at most 1.8–2.0 on the first draw, 1.2–1.3 on the next (after annealing start again at 1.5–1.6).
- Die radius 6–10·s, punch radius 4–6·s, clearance 1.1–1.25·s.
- Wrinkles: more blank holder force. Tearing at the bottom: less blank holder force, larger radii, more lubricant.

Cones, cylinders and elbows: [developments](../05-drawing/axonometry-developments.md). Other processes: [choosing a process](choosing-a-process.md).

## Springback and plate rolling

- Radius before and after: Ri/Rf = 4·x³ − 3·x + 1, with x = Ri·Re/(E·s).
- S235 thickness 2, bent to radius 50: x = 0.028, it opens to 54.6. With small radii you do not see it, with large radii it rules.
- Three-roll bending: both edges stay flat for about half the distance between the lower rolls. Pre-bend the edges or trim them afterwards.
- Cylinder: blank length = π·(inside diameter + s).
- Metal spinning: round parts in small series, from a disc up to about 1.7 times the part.
