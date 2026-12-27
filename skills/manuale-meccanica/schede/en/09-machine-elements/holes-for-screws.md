---
id: holes-for-screws
it: fori-lamature
title: Clearance holes, counterbores and countersinks for screws
section: 09 Machine elements
standards: [ISO 273, DIN 974-1, DIN 74]
keywords: [clearance hole, through hole, hole for screw, counterbore, countersink, spotface, bolt hole size, hole clearance]
data: [filettature-metriche.csv, viti-iso4762.csv, viti-iso10642.csv]
check: A
sources: [F15, F16, F19, F36]
---
# Clearance holes, counterbores and countersinks

> In short: use the **medium** series unless there is a reason not to (M8 → 9 mm). Counterbore for an M8 socket head cap screw: Ø15 × 8.6.

## Clearance holes ISO 273, mm

<!-- tabella: filettature-metriche.csv | d=sigla; fine (H12)=foro_fine_mm; medium (H13)=foro_medio_mm; coarse (H14)=foro_largo_mm | serie=grosso & d_mm<=36 -->
| d | fine (H12) | medium (H13) | coarse (H14) |
|---|---|---|---|
| M1.6 | 1.7 | 1.8 | 2 |
| M2 | 2.2 | 2.4 | 2.6 |
| M2.5 | 2.7 | 2.9 | 3.1 |
| M3 | 3.2 | 3.4 | 3.6 |
| M4 | 4.3 | 4.5 | 4.8 |
| M5 | 5.3 | 5.5 | 5.8 |
| M6 | 6.4 | 6.6 | 7 |
| M8 | 8.4 | 9 | 10 |
| M10 | 10.5 | 11 | 12 |
| M12 | 13 | 13.5 | 14.5 |
| M14 | 15 | 15.5 | 16.5 |
| M16 | 17 | 17.5 | 18.5 |
| M18 | 19 | 20 | 21 |
| M20 | 21 | 22 | 24 |
| M22 | 23 | 24 | 26 |
| M24 | 25 | 26 | 28 |
| M27 | 28 | 30 | 32 |
| M30 | 31 | 33 | 35 |
| M33 | 34 | 36 | 38 |
| M36 | 37 | 39 | 42 |
<!-- /tabella -->

## Counterbores for ISO 4762, mm

Depth that leaves the head below the surface, without washer (DIN 974-1).

<!-- tabella: viti-iso4762.csv | d=d; Ø counterbore=lamatura_d_mm; depth=lamatura_t_mm | lamatura_d_mm>=1 -->
| d | Ø counterbore | depth |
|---|---|---|
| M3 | 6.5 | 3.4 |
| M4 | 8 | 4.4 |
| M5 | 10 | 5.4 |
| M6 | 11 | 6.4 |
| M8 | 15 | 8.6 |
| M10 | 18 | 10.6 |
| M12 | 20 | 12.6 |
| M14 | 24 | 14.6 |
| M16 | 26 | 16.6 |
| M18 | 30 | 18.6 |
| M20 | 33 | 20.6 |
| M22 | 36 | 22.8 |
| M24 | 40 | 24.8 |
<!-- /tabella -->

- M3: sources give 6.5 (DIN 974-1) or 6.0 (old DIN 74): here 6.5. M2 and M2.5: sources disagree, no value; start from dk max + 0.8 mm.
- With a washer under the head: diameter larger than the washer and depth increased by its thickness.

## 90° countersinks for ISO 10642, mm

<!-- tabella: viti-iso10642.csv | d=d; Ø countersink=svasatura_d_mm; theoretical head dk=dk_teorico_max_mm -->
| d | Ø countersink | theoretical head dk |
|---|---|---|
| M3 | 6.94 | 6.72 |
| M4 | 9.18 | 8.96 |
| M5 | 11.47 | 11.2 |
| M6 | 13.71 | 13.44 |
| M8 | 18.25 | 17.92 |
| M10 | 22.73 | 22.4 |
| M12 | 27.21 | 26.88 |
| M16 | 33.99 | 33.6 |
| M20 | 40.71 | 40.32 |
<!-- /tabella -->

Countersink diameter from DIN 74 form F. Minimum sheet thickness: more than the head height k.

## 3D printing

Printed vertical holes come out smaller than the model: use the coarse series or correct with a test piece.
