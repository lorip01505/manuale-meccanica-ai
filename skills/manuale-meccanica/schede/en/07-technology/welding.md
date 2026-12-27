---
id: welding
it: saldatura
title: Welding: fillet welds, quality levels, standards
section: 07 Manufacturing
standards: [EN 1993-1-8, ISO 2553, ISO 5817, ISO 13920, ISO 9606-1, ISO 15614-1, ISO 3834-2, ISO 4063, ISO 9692-1, EN 1011-2]
keywords: [weld, welding, fillet weld, throat, leg length, MIG, TIG, quality level B C D, weld symbol, fvw, weld strength, preheat, carbon equivalent, CEV, weldability, 135, 141, welding processes, weld thin sheet, weld aluminium]
data: []
check: A/C
sources: [F01, F05, F42, F120]
---
# Welding

> In short: a = throat thickness, z = leg length, a = 0.707 · z. A “5 mm weld” without a or z is ambiguous: ask which one.

## Fillet weld, simplified method (EN 1993-1-8)

Direct calculation: `python manuale.py calc weld a=4 steel=S355 F=50000`.

Check per unit length: F_Ed ≤ f_vw,d · a, with f_vw,d = f_u / (√3 · β_w · γ_M2) and γ_M2 = 1.25.

| Parent steel | f_u MPa | β_w | f_vw,d MPa | with a = 3 | with a = 5 |
|---|---|---|---|---|---|
| S235 | 360 | 0.80 | 208 | 624 N/mm | 1039 N/mm |
| S275 | 410 | 0.85 | 223 | 668 N/mm | 1114 N/mm |
| S355 | 470 | 0.90 | 241 | 724 N/mm | 1206 N/mm |

- f_u is the product minimum (EN 10025-2); F_Ed is the resultant of all forces on the weld, in N/mm.
- Minimum throat 3 mm; minimum effective length the larger of 30 mm and 6a.
- Valid for static loads. Fatigue needs the detail categories of EN 1993-1-9, not included here.
- EN 1993-1-8 has a second generation: check which edition the project requires.

## Quality levels for imperfections (ISO 5817)

| Level | Severity | Indicative use (check C) |
|---|---|---|
| B | stringent | dynamic loads, critical components |
| C | intermediate | ordinary structural work |
| D | moderate | secondary elements |

## Processes (ISO 4063)

| No. | Process | Thickness mm (check C) | Use |
|---|---|---|---|
| 111 | coated electrode | 3–50 | site work, repairs |
| 135 | MAG, solid wire | 0.8–30 | steel, production |
| 136 | MAG, flux-cored wire | 3–50 | heavy fabrication, in position |
| 131 | MIG | 2–30 | aluminium |
| 141 | TIG | 0.5–6 | stainless, aluminium, pipes, root pass |
| 121 | submerged arc | 5–100 | long flat joints |
| 21 | spot | 0.5–3 per sheet | thin sheet |
| 52 | laser | 0.2–15 | little distortion |
| 42 | friction | – | bars, mixed materials |
| 91, 94 | brazing, braze welding | – | copper, carbide |

## Weldability of steel

- Carbon equivalent (IIW): CEV = C + Mn/6 + (Cr + Mo + V)/5 + (Ni + Cu)/15.

| CEV | Indicative preheat (check C) |
|---|---|
| up to 0.41 | not needed below 25–30 mm |
| 0.41–0.60 | 100–200 °C, low hydrogen consumables |
| above 0.60 | 200–350 °C and stress relief: avoid if you can |

Example: C45 with 0.45 % C and 0.65 % Mn: CEV = 0.56: weld only with preheat. 42CrMo4 and case hardened steels: do not weld after treatment.

- Heat input: Q = k·U·I / v (kJ/mm with v in mm/s divided by 1000), k = 1 submerged arc, 0.8 MIG, MAG and electrode, 0.6 TIG.
- Aluminium 6082 T6: near the weld it loses about half its strength.

## Designing a welded part

- Prepare the edges above 4–5 mm: 60° V with 1–2 mm root face and 2–3 mm gap (ISO 9692-1); from both sides (X) above 12–15 mm.
- Small, symmetric welds: volume grows with the square of the throat, and shrinkage with it (about 1 mm across for a V joint in 10 mm).
- Machine accurate seats **after** welding and stress relief (550–620 °C, 1 hour per 25 mm).
- Leave room for the torch: about 45° and 60–80 mm free. No crossing welds, no closed cavities if galvanised.

## Reading the symbol (ISO 2553)

- Arrow on the joint; symbol on the solid line = arrow side, on the dashed line = other side (system A).
- `a5 ▷ 3×50 (100)`: fillet weld, throat 5, 3 lengths of 50, spaced 100. With z instead of a the size is the leg.
- Circle at the elbow = all around; flag = on site; tail = process and quality, for example 135 and ISO 5817-C.

## Standards by topic

| Topic | Standard |
|---|---|
| symbols on drawings | ISO 2553 |
| general tolerances of welded structures | ISO 13920 |
| welder qualification, steel | ISO 9606-1 |
| welding procedure qualification, steel | ISO 15614-1 |
| welding quality system | ISO 3834-2 |
