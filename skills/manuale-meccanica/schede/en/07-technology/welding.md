---
id: welding
it: saldatura
title: Welding: fillet welds, quality levels, standards
section: 07 Manufacturing
standards: [EN 1993-1-8, ISO 2553, ISO 5817, ISO 13920, ISO 9606-1, ISO 15614-1, ISO 3834-2]
keywords: [weld, welding, fillet weld, throat, leg length, MIG, TIG, quality level B C D, weld symbol, fvw, weld strength]
data: []
check: A
sources: [F01, F05, F42]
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

## Standards by topic

| Topic | Standard |
|---|---|
| symbols on drawings | ISO 2553 |
| general tolerances of welded structures | ISO 13920 |
| welder qualification, steel | ISO 9606-1 |
| welding procedure qualification, steel | ISO 15614-1 |
| welding quality system | ISO 3834-2 |
