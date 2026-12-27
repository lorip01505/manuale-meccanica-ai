---
id: v-belts
it: cinghie-trapezoidali
title: V-belts and ribbed belts: sections, pulleys, selection
section: 09 Machine elements
standards: [ISO 4183, ISO 4184, DIN 2211, DIN 2215, DIN 7753-1, ISO 5292, ISO 9982]
keywords: [v-belt, V-belts, wedge belt, ribbed belt, poly-V, SPZ, SPA, SPB, SPC, sheave, V-pulley, groove, number of belts, wrap angle, cinghia trapezoidale, V belt, number of grooves, belt slips]
data: [cinghie-trapezoidali.csv]
check: A/C
sources: [F73, F74, F75, F76]
---
# V-belts

> In short: choose the profile from power and speed, keep the small pulley above the minimum, count the belts with z = P·c2 / (PN·c1·c3).

## Sections and grooves, mm

<!-- tabella: cinghie-trapezoidali.csv | profile=profilo; width b=b_mm; height h=h_mm; bd=bd_mm; dd min=dd_min_mm; groove t=t_gola_mm; e=e_mm; f=f_mm; angle up to dd=angolo_piccolo; dd=dd_limite_mm; angle above=angolo_grande -->
| profile | width b | height h | bd | dd min | groove t | e | f | angle up to dd | dd | angle above |
|---|---|---|---|---|---|---|---|---|---|---|
| Z | 10 | 6 | 8.5 | 50 | 11 | 12 | 8 | 34 | 80 | 38 |
| A | 13 | 8 | 11 | 71 | 14 | 15 | 10 | 34 | 118 | 38 |
| B | 17 | 11 | 14 | 112 | 18 | 19 | 12.5 | 34 | 190 | 38 |
| C | 22 | 14 | 19 | 180 | 24 | 25.5 | 17 | 34 | 315 | 38 |
| D | 32 | 19 | 27 | 355 | 28 | 37 | 24 | 36 | 500 | 38 |
| SPZ | 9.7 | 8 | 8.5 | 63 | 11 | 12 | 8 | 34 | 80 | 38 |
| SPA | 12.7 | 10 | 11 | 90 | 14 | 15 | 10 | 34 | 118 | 38 |
| SPB | 16.3 | 13 | 14 | 140 | 18 | 19 | 12.5 | 34 | 190 | 38 |
| SPC | 22 | 18 | 19 | 224 | 24 | 25.5 | 17 | 34 | 315 | 38 |
<!-- /tabella -->

- dd is the datum diameter; the outside diameter is dd + 2·c, with c = 2 (Z, SPZ), 2.8 (A, SPA), 3.5 (B, SPB), 4.8 (C, SPC).
- e groove spacing, f distance from the edge; pulley width (z − 1)·e + 2·f.
- Standard diameters: 63, 71, 80, 90, 100, 112, 125, 140, 160, 180, 200, 224, 250, 280, 315, 355, 400, 450, 500 mm.
- The belt must touch the flanks, never the bottom of the groove.

Sizes for CAD: `python manuale.py cad v-pulley SPA 100 2`.

## Selection and number of belts

Direct calculation: `python manuale.py calc v-belt profile=SPA d1=100 d2=200 n=1450 P=5.5 C=400`.

| Quantity | Formula |
|---|---|
| ratio | i = dd2 / dd1 |
| speed | v = π·dd1·n1 / 60 000 (m/s); wedge up to 42, classical up to 30 |
| datum length | Ld = 2·C + π·(dd1 + dd2)/2 + (dd2 − dd1)² / (4·C) |
| centre distance | 0.7·(dd1 + dd2) < C < 2·(dd1 + dd2) |
| arc on the small pulley | β = 180° − 2·asin((dd2 − dd1) / (2·C)) |
| arc factor | c1 = 1.25·(1 − 5^(−β/180°)): 1 at 180°, 0.95 at 160°, 0.82 at 120° |
| number of belts | z = P·c2 / (PN·c1·c3) |

| Driven machine (check C) | c2 |
|---|---|
| fans, centrifugal pumps, light conveyors | 1–1.2 |
| machine tools, screw compressors, line shafts | 1.1–1.4 |
| piston compressors, presses, heavy conveyors | 1.2–1.6 |
| crushers, mills, full-load starting | 1.3–1.8 |

PN in the calculator: the ISO 5292 formula fitted to the Optibelt tables and reduced by 10 %. On the published DIN 7753-2 example (SPZ, 140 mm, 2940 rpm, i = 4) it gives 6.9 kW against 7.02. For the order use the tables of the chosen manufacturer.

## Fitting and tension

- Effective pull F = 1000·P / v (N). Static tension per belt, estimate: T = 500·(2.5 − c1)·P·c2 / (c1·z·v) + m·v².
- Load on the shaft about 2·T·z·sin(β/2): check bearings and shaft with this value.
- Leave an adjustment range: +3 % of Ld to tighten, −1.5 % to slip the belt on (check C).
- Several belts: always a matched set, never a new one with old ones. Efficiency 94–97 %.

## Ribbed belts (ISO 9982)

| Profile | pitch e mm | height about mm | smallest pulley mm |
|---|---|---|---|
| PH | 1.60 | 2.5 | 13 |
| PJ | 2.34 | 3.3 | 20 |
| PK | 3.56 | 4.6 | 45 |
| PL | 4.70 | 7.0 | 75 |
| PM | 9.40 | 13.0 | 180 |

Groove angle 40°. Good for small pulleys, high speed and ratios up to about 10.

Flat belts and comparison with the others: [choosing a drive](choosing-a-drive.md).
