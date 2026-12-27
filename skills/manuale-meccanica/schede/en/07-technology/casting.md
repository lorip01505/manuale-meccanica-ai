---
id: casting
it: fonderia
title: Casting: processes, shrinkage, casting tolerances
section: 07 Manufacturing
standards: [ISO 8062-3, ISO 8062-1, ISO 8062-4, EN 12680-1]
keywords: [casting, foundry, sand casting, die casting, investment casting, lost wax, permanent mould, shrinkage allowance, riser, machining allowance, draft, DCTG, getto, fonderia, pour, cast part, shrink holes]
data: [tolleranze-getti-iso8062.csv, sovrametalli-getti-iso8062.csv]
check: A/C
sources: [F116, F117, F00]
---
# Casting

> In short: even thickness, generous radii, draft on every face, and write ISO 8062-3 on the drawing with the DCTG grade and RMAG allowance. Machine only where needed.

## Which process (check C)

| Process | Min wall mm | DCTG | Ra µm | Draft | Batch |
|---|---|---|---|---|---|
| green sand | 3–6 | 11–13 | 6–25 | 1–5° | 1–1000 |
| shell moulding | 3–5 | 8–10 | 6–12 | 1° | from 100 |
| investment (lost wax) | 0.5–2 | 4–6 | 1.6–3.2 | 0–1° | 10–5000 |
| gravity die | 3–5 | 7–9 | 3–12 | 2–5° | from 500 |
| high pressure die | 0.6–2 | 5–7 | 0.8–3.2 | 0.5–2° | from 5000 |
| lost foam | 3–4 | 8–12 | 6–25 | 0° | from 500 |

High pressure die casting only for aluminium, zinc, magnesium; it normally cannot be welded or heat treated because trapped gas swells.

## Linear shrinkage for the pattern (check C)

| Alloy | % |
|---|---|
| grey cast iron | 1.0 |
| ductile iron | 0.8 |
| steel | 2.0 |
| aluminium | 1.3 |
| bronze | 1.5 |
| brass | 1.6 |
| zinc alloy | 0.6 |

Pattern size = casting size · (1 + shrinkage/100). Castings with ribs or cores shrink less.

## Dimensional tolerances ISO 8062-3, mm (total width)

<!-- tabella: tolleranze-getti-iso8062.csv | over=oltre_mm; up to=fino_mm; DCTG 4=DCTG4; 5=DCTG5; 6=DCTG6; 7=DCTG7; 8=DCTG8; 9=DCTG9; 10=DCTG10; 11=DCTG11; 12=DCTG12 -->
| over | up to | DCTG 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 10 | 0.26 | 0.36 | 0.52 | 0.74 | 1 | 1.5 | 2 | 2.8 | 4.2 |
| 10 | 16 | 0.28 | 0.38 | 0.54 | 0.78 | 1.1 | 1.6 | 2.2 | 3 | 4.4 |
| 16 | 25 | 0.3 | 0.42 | 0.58 | 0.82 | 1.2 | 1.7 | 2.4 | 3.2 | 4.6 |
| 25 | 40 | 0.32 | 0.46 | 0.64 | 0.9 | 1.3 | 1.8 | 2.6 | 3.6 | 5 |
| 40 | 63 | 0.36 | 0.5 | 0.7 | 1 | 1.4 | 2 | 2.8 | 4 | 5.6 |
| 63 | 100 | 0.4 | 0.56 | 0.78 | 1.1 | 1.6 | 2.2 | 3.2 | 4.4 | 6 |
| 100 | 160 | 0.44 | 0.62 | 0.88 | 1.2 | 1.8 | 2.5 | 3.6 | 5 | 7 |
| 160 | 250 | 0.5 | 0.7 | 1 | 1.4 | 2 | 2.8 | 4 | 5.6 | 8 |
| 250 | 400 | 0.56 | 0.78 | 1.1 | 1.6 | 2.2 | 3.2 | 4.4 | 6.2 | 9 |
| 400 | 630 | 0.64 | 0.9 | 1.2 | 1.8 | 2.6 | 3.6 | 5 | 7 | 10 |
| 630 | 1000 | 0.72 | 1 | 1.4 | 2 | 2.8 | 4 | 6 | 8 | 11 |
<!-- /tabella -->

Split in half: DCTG 10 on 50 mm = 2.8 mm, that is ±1.4. For wall thickness use one grade coarser.

## Machining allowance ISO 8062-3, mm per face

<!-- tabella: sovrametalli-getti-iso8062.csv | largest size over=oltre_mm; up to=fino_mm; A=RMAG_A; B=RMAG_B; C=RMAG_C; D=RMAG_D; E=RMAG_E; F=RMAG_F; G=RMAG_G; H=RMAG_H; J=RMAG_J; K=RMAG_K -->
| largest size over | up to | A | B | C | D | E | F | G | H | J | K |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 40 | 0.1 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.5 | 0.7 | 1 | 1.4 |
| 40 | 63 | 0.1 | 0.2 | 0.3 | 0.3 | 0.4 | 0.5 | 0.7 | 1 | 1.4 | 2 |
| 63 | 100 | 0.2 | 0.3 | 0.4 | 0.5 | 0.7 | 1 | 1.4 | 2 | 2.8 | 4 |
| 100 | 160 | 0.3 | 0.4 | 0.5 | 0.8 | 1.1 | 1.5 | 2.2 | 3 | 4 | 6 |
| 160 | 250 | 0.3 | 0.5 | 0.7 | 1 | 1.4 | 2 | 2.8 | 4 | 5.5 | 8 |
| 250 | 400 | 0.4 | 0.7 | 0.9 | 1.3 | 1.8 | 2.5 | 3.5 | 5 | 7 | 10 |
| 400 | 630 | 0.5 | 0.8 | 1.1 | 1.5 | 2.2 | 3 | 4 | 6 | 9 | 12 |
| 630 | 1000 | 0.6 | 0.9 | 1.2 | 1.8 | 2.5 | 3.5 | 5 | 7 | 10 | 14 |
<!-- /tabella -->

Typical grade: F–H in sand, D–F in gravity die, B–D in die casting, E in investment casting. Raw size of a face = finished + RMA + half tolerance; of an outside diameter = finished + 2·RMA + half tolerance.

On the drawing: `ISO 8062-3 – DCTG 10 – RMA 3 (RMAG H)`.

## Design rules

- Solidification time (Chvorinov): t = B·(V/A)². The riser must solidify last: modulus V/A at least 1.2 times that of the thickest spot of the casting.
- No isolated masses: ribs are 0.6–0.8 times the wall and meet in a T, not in an X.
- Inner radii about 1/3–1/2 of the sum of the meeting thicknesses; gradual thickness changes, slope 1:4.
- Holes: cored from Ø8–10 in sand, Ø2–3 in die casting; drill smaller ones.
- Put important faces at the bottom or vertical: inclusions float up.
- Provide 3 raw resting points and the datums for the first machine set-up.

## Defects

| Defect | Cause | Remedy |
|---|---|---|
| shrinkage cavity | isolated mass, small riser | even wall, chills |
| blowholes, porosity | gas, moisture | vents, degassing |
| hot tear | sharp corner, restrained shrinkage | radii, collapsible cores |
| misrun, cold shut | thin wall, cold metal | more thickness or temperature |

Comparison with the other processes: [choosing a process](choosing-a-process.md).
