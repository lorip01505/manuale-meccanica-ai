---
id: lead-screws
it: viti-trapezie
title: Trapezoidal lead screws (Tr)
section: 09 Machine elements
standards: [ISO 2901, ISO 2902, ISO 2903, ISO 2904]
keywords: [lead screw, trapezoidal thread, Tr8x2, Tr16x4, T8, power screw, lead screw nut, efficiency, self-locking, back-driving, z axis, z axis drops]
data: [filettature-trapezie.csv]
check: A
sources: [F01, F57, F58, F59]
---
# Trapezoidal lead screws

> In short: `python manuale.py thread Tr16x4` for the dimensions; `python manuale.py calc lead-screw name=Tr16x4 F=1000` for torque, efficiency and self-locking.

## ISO 2904 preferred series, mm

<!-- tabella: filettature-trapezie.csv | designation=sigla; pitch diameter d2=d2_mm; screw root d3=d3_mm; nut minor D1=D1_mm; nut major D4=D4_mm; root area mm²=A3_mm2; note=nota -->
| designation | pitch diameter d2 | screw root d3 | nut minor D1 | nut major D4 | root area mm² | note |
|---|---|---|---|---|---|---|
| Tr8x1.5 | 7.25 | 6.2 | 6.5 | 8.3 | 30.2 | – |
| Tr8x2 | 7 | 5.5 | 6 | 8.5 | 23.8 | not in ISO 2904; pitch of the T8 screws of 3D printers |
| Tr9x2 | 8 | 6.5 | 7 | 9.5 | 33.2 | – |
| Tr10x2 | 9 | 7.5 | 8 | 10.5 | 44.2 | – |
| Tr11x2 | 10 | 8.5 | 9 | 11.5 | 56.7 | – |
| Tr12x3 | 10.5 | 8.5 | 9 | 12.5 | 56.7 | – |
| Tr14x3 | 12.5 | 10.5 | 11 | 14.5 | 86.6 | – |
| Tr16x4 | 14 | 11.5 | 12 | 16.5 | 103.9 | – |
| Tr18x4 | 16 | 13.5 | 14 | 18.5 | 143.1 | – |
| Tr20x4 | 18 | 15.5 | 16 | 20.5 | 188.7 | – |
| Tr22x5 | 19.5 | 16.5 | 17 | 22.5 | 213.8 | – |
| Tr24x5 | 21.5 | 18.5 | 19 | 24.5 | 268.8 | – |
| Tr26x5 | 23.5 | 20.5 | 21 | 26.5 | 330.1 | – |
| Tr28x5 | 25.5 | 22.5 | 23 | 28.5 | 397.6 | – |
| Tr30x6 | 27 | 23 | 24 | 31 | 415.5 | – |
| Tr32x6 | 29 | 25 | 26 | 33 | 490.9 | – |
| Tr34x6 | 31 | 27 | 28 | 35 | 572.6 | – |
| Tr36x6 | 33 | 29 | 30 | 37 | 660.5 | – |
| Tr38x7 | 34.5 | 30 | 31 | 39 | 706.9 | – |
| Tr40x7 | 36.5 | 32 | 33 | 41 | 804.2 | – |
| Tr42x7 | 38.5 | 34 | 35 | 43 | 907.9 | – |
| Tr44x7 | 40.5 | 36 | 37 | 45 | 1017.9 | – |
| Tr46x8 | 42 | 37 | 38 | 47 | 1075.2 | – |
| Tr48x8 | 44 | 39 | 40 | 49 | 1194.6 | – |
| Tr50x8 | 46 | 41 | 42 | 51 | 1320.3 | – |
| Tr52x8 | 48 | 43 | 44 | 53 | 1452.2 | – |
| Tr55x9 | 50.5 | 45 | 46 | 56 | 1590.4 | – |
| Tr60x9 | 55.5 | 50 | 51 | 61 | 1963.5 | – |
<!-- /tabella -->

Thread angle 30°. d2 = d − 0.5·P; d3 = d − P − 2·ac; D1 = d − P; D4 = d + 2·ac, with clearance ac 0.15 (P 1.5), 0.25 (P 2–5), 0.5 (P 6–12). Usual tolerance 7e screw, 7H nut.

The “T8” of 3D printers is 8 mm with pitch 2 and 1, 2 or 4 starts: lead 2, 4 or 8 mm per turn. Pitch and lead are not the same thing.

## Formulas

| Quantity | Formula |
|---|---|
| lead angle | φ = arctan(lead / (π·d2)), lead = P · number of starts |
| friction angle | ρ' = arctan(μ / cos 15°) |
| torque to raise | T = F·d2/2 · tan(φ + ρ') |
| torque to lower | T = F·d2/2 · tan(ρ' − φ) |
| efficiency | η = tan φ / tan(φ + ρ') |
| self-locking if | ρ' > φ |

Example: Tr16×4, F = 1000 N, μ 0.15: φ = 5.2°, η = 36 %, torque 1.75 N·m to raise and 0.44 to lower. With a single start it is self-locking; a T8 with 4 starts (φ = 20°) is not: without power the axis drops.

## Friction (typical values, check C)

| Nut on a steel screw | dry μ | greased μ |
|---|---|---|
| steel | 0.15 | 0.10 |
| bronze | 0.10 | 0.05 |
| engineering plastics for nuts | 0.05–0.30 | – |

## Limits

- Static self-locking is not a safety device: vibration and grease can let the load down. If it can hurt someone fit a brake.
- Long compressed screw: check [buckling](../08-mechanics/buckling.md) with diameter d3.
- Thread pressure and speed: limits from the nut catalogue.
- Friction of the collar or of the bearings adds to the torque.
- Differential screw: two threads with pitches P1 and P2 of the same hand advance by P1 − P2 per turn. With M10 (1.5) and M8 (1.25) it is 0.25 mm: fine adjustment without special screws.
