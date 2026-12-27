---
id: general-tolerances
it: tolleranze-generali
title: General tolerances (ISO 2768:2026, formerly ISO 2768-1 and 2768-2)
section: 05 Drawing and design
standards: [ISO 2768, ISO 2768-1, ISO 2768-2, ISO 22081, ISO 13715]
keywords: [general tolerances, untoleranced dimensions, 2768-m, 2768-mK, class m, class f, chamfers, radii, angles, hole spacing]
data: [tolleranze-generali-iso2768.csv]
check: A
sources: [F01, F18, F37]
---
# General tolerances

> In short: the old note “ISO 2768-mK” cites **withdrawn** standards. Since November 2026 ISO 2768:2026 applies (classes f m c v, same values) and covers only linear sizes and angles: **not** hole spacing, distances, chamfers and radii.

## What has changed

| Standard | Status | Consequence |
|---|---|---|
| ISO 2768-1:1989 | withdrawn in 2026 → ISO 2768:2026 | same values f m c v for linear sizes and angles |
| ISO 2768-2:1989 | withdrawn in 2021 → ISO 22081:2021 | classes H K L can no longer be specified |

According to the analysis of the new edition (F37): distances such as hole spacing are excluded; values for chamfers and external radii are gone; the scope is extended to any material and process.

## What to write on a new drawing

1. General note with the year: ISO 2768:2026, class m (take the exact form of the indication from the text of the standard).
2. Hole spacing and positions: individual tolerance or position tolerance, see [geometrical tolerances](geometrical-tolerances.md).
3. Chamfers and radii: dimension with its own tolerance, or ISO 13715 for edges.
4. General form and orientation: ISO 22081:2021, with values chosen by the designer.

## Linear sizes, ± mm

<!-- tabella: tolleranze-generali-iso2768.csv | over=oltre_mm; up to=fino_mm; f=f; m=m; c=c; v=v | tipo~lineari -->
| over | up to | f | m | c | v |
|---|---|---|---|---|---|
| 0.5 | 3 | 0.05 | 0.1 | 0.2 | – |
| 3 | 6 | 0.05 | 0.1 | 0.3 | 0.5 |
| 6 | 30 | 0.1 | 0.2 | 0.5 | 1 |
| 30 | 120 | 0.15 | 0.3 | 0.8 | 1.5 |
| 120 | 400 | 0.2 | 0.5 | 1.2 | 2.5 |
| 400 | 1000 | 0.3 | 0.8 | 2 | 4 |
| 1000 | 2000 | 0.5 | 1.2 | 3 | 6 |
| 2000 | 4000 | – | 2 | 4 | 8 |
<!-- /tabella -->

The first range starts at 0.5 mm included; below 0.5 mm write the tolerance next to the dimension.

## Angles, ± (shorter side of the angle in mm)

<!-- tabella: tolleranze-generali-iso2768.csv | over=oltre_mm; up to=fino_mm; f=f; m=m; c=c; v=v | tipo~angoli -->
| over | up to | f | m | c | v |
|---|---|---|---|---|---|
| 0 | 10 | 1° | 1° | 1°30' | 3° |
| 10 | 50 | 0°30' | 0°30' | 1° | 2° |
| 50 | 120 | 0°20' | 0°20' | 0°30' | 1° |
| 120 | 400 | 0°10' | 0°10' | 0°15' | 0°30' |
| 400 | – | 0°5' | 0°5' | 0°10' | 0°20' |
<!-- /tabella -->

## Chamfers and external radii, ± mm: only to read old drawings with ISO 2768-1:1989

<!-- tabella: tolleranze-generali-iso2768.csv | over=oltre_mm; up to=fino_mm; f=f; m=m; c=c; v=v | tipo~smussi -->
| over | up to | f | m | c | v |
|---|---|---|---|---|---|
| 0.5 | 3 | 0.2 | 0.2 | 0.4 | 0.4 |
| 3 | 6 | 0.5 | 0.5 | 1 | 1 |
| 6 | – | 1 | 1 | 2 | 2 |
<!-- /tabella -->

## Classes H K L: only to read old drawings with ISO 2768-2:1989

Straightness and flatness, in mm:

| Class | ≤10 | 10–30 | 30–100 | 100–300 | 300–1000 | 1000–3000 |
|---|---|---|---|---|---|---|
| H | 0.02 | 0.05 | 0.1 | 0.2 | 0.3 | 0.4 |
| K | 0.05 | 0.1 | 0.2 | 0.4 | 0.6 | 0.8 |
| L | 0.1 | 0.2 | 0.4 | 0.8 | 1.2 | 1.6 |

Perpendicularity (shorter side) and symmetry, in mm:

| Class | Perp. ≤100 | 100–300 | 300–1000 | 1000–3000 | Symm. ≤100 | 100–300 | 300–1000 | 1000–3000 |
|---|---|---|---|---|---|---|---|---|
| H | 0.2 | 0.3 | 0.4 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 |
| K | 0.4 | 0.6 | 0.8 | 1 | 0.6 | 0.6 | 0.8 | 1 |
| L | 0.6 | 1 | 1.5 | 2 | 0.6 | 1 | 1.5 | 2 |

Circular run-out: H 0.1 – K 0.2 – L 0.5 mm.
