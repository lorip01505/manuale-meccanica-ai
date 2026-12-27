---
id: timing-belts
it: cinghie-dentate
title: Timing belts: profiles, pulleys, length and centre distance
section: 09 Machine elements
standards: [ISO 13050, ISO 17396, ISO 19347, ISO 5296, ISO 5294, ISO 5295]
keywords: [timing belt, synchronous belt, toothed belt, pulley, pulley outside diameter, GT2, HTD, 3M, 5M, 8M, T5, T10, AT5, AT10, MXL, XL, belt pitch, belt centre distance, teeth in mesh, belt tension]
data: [cinghie-dentate.csv]
check: A
sources: [F01, F47, F48, F49, F50, F51]
---
# Timing belts

> In short: `python manuale.py belt GT2 20` for the profile and the 20-tooth pulley; `python manuale.py calc belt profile=GT2 z1=20 z2=60 C=150` for teeth and centre distance. Belt and pulley need the same **profile**, not just the same pitch.

## Profiles, mm

<!-- tabella: cinghie-dentate.csv | profile=profilo; pitch=passo_mm; tooth=altezza_dente_mm; thickness=spessore_mm; Δ=d0_meno_de_mm; standard=norma; note=nota -->
| profile | pitch | tooth | thickness | Δ | standard | note |
|---|---|---|---|---|---|---|
| GT2 2M | 2 | 0.71 | 1.52 | 0.508 | – | 2MGT, 2MR, GT3 2 mm: same pitch; pulley of the same profile |
| GT2 3M | 3 | 1.12 | 2.41 | 0.762 | – | 3MGT, 3MR |
| GT2 5M | 5 | 1.92 | 3.81 | 1.143 | – | 5MGT, 5MR |
| HTD 3M | 3 | 1.2 | 2.4 | 0.762 | ISO 13050 | tooth height 1.1-1.3 depending on the maker |
| HTD 5M | 5 | 2.1 | 3.7 | 1.143 | ISO 13050 | thickness 3.6-3.8 depending on the maker |
| HTD 8M | 8 | 3.4 | 5.8 | 1.372 | ISO 13050 | thickness 5.6-6.0 depending on the maker |
| HTD 14M | 14 | 6.05 | 10 | 2.794 | ISO 13050 | tooth height 6.0-6.1 |
| STD S3M | 3 | 1.14 | 2.3 | 0.762 | ISO 13050 | – |
| STD S5M | 5 | 1.9 | 3.4 | 0.96 | ISO 13050 | – |
| STD S8M | 8 | 3 | 5.2 | 1.372 | ISO 13050 | – |
| T2.5 | 2.5 | 0.7 | 1.3 | 0.52 | ISO 17396 | – |
| T5 | 5 | 1.2 | 2.2 | 0.83 | ISO 17396 | – |
| T10 | 10 | 2.5 | 4.5 | 1.85 | ISO 17396 | – |
| AT3 | 3 | 1.1 | 1.9 | 0.41 | ISO 17396 | – |
| AT5 | 5 | 1.2 | 2.7 | 1.22 | ISO 17396 | – |
| AT10 | 10 | 2.5 | 4.5 | 1.82 | ISO 17396 | – |
| AT20 | 20 | 5 | 8 | 2.82 | ISO 17396 | – |
| MXL | 2.032 | 0.51 | 1.14 | 0.508 | ISO 19347 | 0.080 inch |
| XL | 5.08 | 1.27 | 2.3 | 0.508 | ISO 19347 | 1/5 inch |
| L | 9.525 | 1.91 | 3.6 | 0.762 | ISO 19347 | 3/8 inch |
| H | 12.7 | 2.29 | 4.3 | 1.372 | ISO 19347 | 1/2 inch |
<!-- /tabella -->

Pulley: pitch diameter d0 = z·p/π, outside diameter de = d0 − Δ. The pitch line runs in the belt cords, so it lies **outside** the pulley: turning the pulley to the pitch diameter makes it too large.

## Confusing names

- GT2, HTD and STD with the same pitch are not interchangeable: the tooth shape changes. The same goes for T5 and AT5.
- “GT2”, “2GT”, “2MGT”, “2MR” all mean the Gates profile with 2 mm pitch.
- HTD and STD: ISO 13050. T and AT: ISO 17396. Inch pitches MXL–XXH: ISO 19347; ISO 5296 is withdrawn.

## Geometry, open drive

| Quantity | Formula |
|---|---|
| angle | β = arcsin((d2 − d1) / (2·C)) |
| pitch length | L = 2·C·cos β + π·(d1 + d2)/2 + β·(d2 − d1), β in radians |
| belt teeth | L / p, to be rounded to a number on the market |
| teeth in mesh on the small pulley | z1·(π − 2β) / (2π) |
| tangential force | F = 2·T / d1 |

Example: GT2, z 20 and 60, wanted centre distance 150 mm. It takes 190.5 teeth: with 191 teeth (382 mm) the centre distance becomes 150.46 mm.

## Practical rules (check C)

- At least 6 teeth in mesh on the small pulley; below that the capacity drops.
- Provide an adjustment of the centre distance or a tensioner: lengths go in steps of one tooth.
- Tensioner: smooth on the outside, toothed or smooth on the inside, always on the slack side.
- The permitted force per mm of width depends on the belt: take it from the catalogue.

Comparison with the other drives: [choosing a drive](choosing-a-drive.md).
