---
id: channels-angles
it: profilati-u-l
title: Channels UPN, UPE and equal angles
section: 09 Machine elements
standards: [EN 10365, EN 10056-1, EN 10279, EN 10056-2, EN 10219-2, EN 10210-2]
keywords: [UPN, UPE, channel, U section, equal angle, L section, angle iron, hollow section, shear centre, angolare, angle section, angle weight, weight per metre of a channel, channel iron]
data: [profilati-u-l.csv]
check: A
sources: [F78, F79, F00]
---
# Channels and angles

> In short: `python manuale.py section UPN100` or `section L50x5`. I and H beams are in the sheet [steel-sections](steel-sections.md).

## UPN and UPE

UPN tapered flanges (8 % up to 300, 5 % above), UPE parallel flanges: lighter and easier to bolt. h, b, tw web, tf flange, mm.

<!-- tabella: profilati-u-l.csv | name=sigla; h=h_mm; b=b_mm; tw=tw_mm; tf=tf_mm; kg/m=massa_kg_m; A cm²=A_cm2; Iy cm⁴=Iy_cm4; Wy cm³=Wy_cm3; Iz cm⁴=Iz_cm4; Wz cm³=Wz_cm3; centroid mm=baricentro_mm | sigla~^UP -->
| name | h | b | tw | tf | kg/m | A cm² | Iy cm⁴ | Wy cm³ | Iz cm⁴ | Wz cm³ | centroid mm |
|---|---|---|---|---|---|---|---|---|---|---|---|
| UPN50 | 50 | 38 | 5 | 7 | 5.6 | 7.12 | 26.5 | 10.6 | 9.1 | 3.74 | 13.7 |
| UPN65 | 65 | 42 | 5.5 | 7.5 | 7.1 | 9.03 | 57.53 | 17.7 | 14 | 5.04 | 14.2 |
| UPN80 | 80 | 45 | 6 | 8 | 8.6 | 11 | 105.9 | 26.48 | 19.4 | 6.35 | 14.5 |
| UPN100 | 100 | 50 | 6 | 8.5 | 10.6 | 13.5 | 205.3 | 41.07 | 29.1 | 8.45 | 15.5 |
| UPN120 | 120 | 55 | 7 | 9 | 13.4 | 17 | 364.3 | 60.72 | 43.1 | 11.1 | 16.1 |
| UPN140 | 140 | 60 | 7 | 10 | 16 | 20.4 | 604.9 | 86.41 | 62.5 | 14.7 | 17.6 |
| UPN160 | 160 | 65 | 7.5 | 10.5 | 18.8 | 24 | 924.8 | 115.6 | 85.1 | 18.3 | 18.4 |
| UPN180 | 180 | 70 | 8 | 11 | 22 | 28 | 1354 | 150.4 | 113 | 22.4 | 19.3 |
| UPN200 | 200 | 75 | 8.5 | 11.5 | 25.3 | 32.2 | 1911 | 191.1 | 148 | 26.9 | 20.1 |
| UPN220 | 220 | 80 | 9 | 12.5 | 29.4 | 37.4 | 2691 | 244.6 | 196 | 33.5 | 21.4 |
| UPN240 | 240 | 85 | 9.5 | 13 | 33.2 | 42.3 | 3599 | 299.9 | 247 | 39.5 | 22.4 |
| UPN260 | 260 | 90 | 10 | 14 | 37.9 | 48.3 | 4824 | 371 | 317 | 47.8 | 23.7 |
| UPN280 | 280 | 95 | 10 | 15 | 41.8 | 53.4 | 6276 | 448.3 | 398 | 57.2 | 25.3 |
| UPN300 | 300 | 100 | 10 | 16 | 46.2 | 58.8 | 8028 | 535.2 | 493 | 67.6 | 27 |
| UPN320 | 320 | 100 | 14 | 17.5 | 59.5 | 75.8 | 10868 | 679.3 | 596 | 80.6 | 26 |
| UPN350 | 350 | 100 | 14 | 16 | 60.6 | 77.3 | 12845 | 734 | 571 | 75.1 | 24 |
| UPN380 | 380 | 102 | 13.5 | 16 | 63.1 | 80.3 | 15753 | 829.1 | 615 | 78.7 | 23.8 |
| UPN400 | 400 | 110 | 14 | 18 | 71.8 | 91.5 | 20352 | 1018 | 851 | 102 | 26.8 |
| UPE80 | 80 | 50 | 4 | 7 | 7.90 | 10.1 | 107.2 | 26.8 | 25.4 | 7.98 | 18.2 |
| UPE100 | 100 | 55 | 4.5 | 7.5 | 9.82 | 12.5 | 206.9 | 41.37 | 38.2 | 10.6 | 19.1 |
| UPE120 | 120 | 60 | 5 | 8 | 12.1 | 15.4 | 363.5 | 60.58 | 55.4 | 13.8 | 19.8 |
| UPE140 | 140 | 65 | 5 | 9 | 14.5 | 18.4 | 599.5 | 85.64 | 78.7 | 18.2 | 21.7 |
| UPE160 | 160 | 70 | 5.5 | 9.5 | 17.0 | 21.7 | 911.1 | 113.9 | 107 | 22.6 | 22.7 |
| UPE180 | 180 | 75 | 5.5 | 10.5 | 19.7 | 25.1 | 1353 | 150.4 | 144 | 28.6 | 24.7 |
| UPE200 | 200 | 80 | 6 | 11 | 22.8 | 29 | 1909 | 190.9 | 187 | 34.4 | 25.6 |
| UPE220 | 220 | 85 | 6.5 | 12 | 26.6 | 33.9 | 2682 | 243.9 | 246 | 42.5 | 27 |
| UPE240 | 240 | 90 | 7 | 12.5 | 30.2 | 38.5 | 3599 | 299.9 | 311 | 50.1 | 27.9 |
| UPE270 | 270 | 95 | 7.5 | 13.5 | 35.2 | 44.8 | 5255 | 389.2 | 401 | 60.7 | 28.9 |
| UPE300 | 300 | 100 | 9.5 | 15 | 44.4 | 56.6 | 7823 | 521.5 | 538 | 75.6 | 28.9 |
<!-- /tabella -->

## Equal angles

<!-- tabella: profilati-u-l.csv | name=sigla; r=r1_mm; kg/m=massa_kg_m; A cm²=A_cm2; I cm⁴=Iy_cm4; W cm³=Wy_cm3; i cm=iy_cm; min i cm=i_min_cm; centroid mm=baricentro_mm | sigla~^L -->
| name | r | kg/m | A cm² | I cm⁴ | W cm³ | i cm | min i cm | centroid mm |
|---|---|---|---|---|---|---|---|---|
| L20x3 | 3.5 | 0.882 | 1.12 | 0.392 | 0.279 | 0.59 | 0.383 | 5.98 |
| L25x3 | 3.5 | 1.12 | 1.42 | 0.803 | 0.452 | 0.751 | 0.484 | 7.23 |
| L25x4 | 3.5 | 1.45 | 1.85 | 1.02 | 0.586 | 0.741 | 0.482 | 7.62 |
| L30x3 | 5 | 1.36 | 1.74 | 1.4 | 0.649 | 0.899 | 0.581 | 8.35 |
| L30x4 | 5 | 1.78 | 2.27 | 1.8 | 0.85 | 0.892 | 0.577 | 8.78 |
| L35x4 | 5 | 2.09 | 2.67 | 2.95 | 1.18 | 1.05 | 0.678 | 10 |
| L40x4 | 6 | 2.42 | 3.08 | 4.47 | 1.55 | 1.21 | 0.777 | 11.2 |
| L40x5 | 6 | 2.97 | 3.79 | 5.43 | 1.91 | 1.2 | 0.773 | 11.6 |
| L45x4.5 | 7 | 3.06 | 3.9 | 7.15 | 2.2 | 1.35 | 0.873 | 12.6 |
| L45x5 | 7 | 3.38 | 4.3 | 7.84 | 2.43 | 1.35 | 0.871 | 12.8 |
| L50x4 | 7 | 3.06 | 3.89 | 8.97 | 2.46 | 1.52 | 0.979 | 13.6 |
| L50x5 | 7 | 3.77 | 4.8 | 11 | 3.05 | 1.51 | 0.973 | 14 |
| L50x6 | 7 | 4.47 | 5.69 | 12.8 | 3.61 | 1.5 | 0.968 | 14.5 |
| L60x5 | 8 | 4.57 | 5.82 | 19.4 | 4.45 | 1.82 | 1.17 | 16.4 |
| L60x6 | 8 | 5.42 | 6.91 | 22.8 | 5.29 | 1.82 | 1.17 | 16.9 |
| L60x8 | 8 | 7.09 | 9.03 | 29.2 | 6.89 | 1.8 | 1.16 | 17.7 |
| L65x7 | 9 | 6.83 | 8.7 | 33.4 | 7.18 | 1.96 | 1.26 | 18.5 |
| L70x6 | 9 | 6.38 | 8.13 | 36.9 | 7.27 | 2.13 | 1.37 | 19.3 |
| L70x7 | 9 | 7.38 | 9.4 | 42.3 | 8.41 | 2.12 | 1.36 | 19.7 |
| L75x6 | 9 | 6.85 | 8.73 | 45.8 | 8.41 | 2.29 | 1.47 | 20.5 |
| L75x8 | 9 | 8.99 | 11.4 | 59.1 | 11 | 2.27 | 1.46 | 21.4 |
| L80x8 | 10 | 9.63 | 12.3 | 72.2 | 12.6 | 2.43 | 1.56 | 22.6 |
| L80x10 | 10 | 11.9 | 15.1 | 87.5 | 15.4 | 2.41 | 1.55 | 23.4 |
| L90x7 | 11 | 9.61 | 12.2 | 92.6 | 14.1 | 2.75 | 1.77 | 24.5 |
| L90x8 | 11 | 10.9 | 13.9 | 104 | 16 | 2.74 | 1.76 | 25 |
| L90x9 | 11 | 12.2 | 15.5 | 116 | 17.9 | 2.73 | 1.76 | 25.4 |
| L100x8 | 12 | 12.2 | 15.5 | 145 | 19.9 | 3.06 | 1.96 | 27.4 |
| L100x10 | 12 | 15 | 19.2 | 177 | 24.6 | 3.04 | 1.95 | 28.2 |
| L100x12 | 12 | 17.8 | 22.7 | 207 | 29.1 | 3.02 | 1.94 | 29 |
| L120x10 | 13 | 18.2 | 23.2 | 313 | 36 | 3.67 | 2.36 | 33.1 |
| L120x12 | 13 | 21.6 | 27.5 | 368 | 42.7 | 3.65 | 2.35 | 34 |
| L130x12 | 14 | 23.5 | 30 | 472 | 50.4 | 3.97 | 2.55 | 36.4 |
| L150x12 | 16 | 27.3 | 34.8 | 737 | 67.7 | 4.6 | 2.95 | 41.2 |
| L150x15 | 16 | 33.8 | 43 | 898 | 83.5 | 4.57 | 2.93 | 42.5 |
| L160x15 | 17 | 36.1 | 46 | 1099 | 95.5 | 4.88 | 3.13 | 44.9 |
| L180x16 | 18 | 43.5 | 55.4 | 1682 | 130 | 5.51 | 3.53 | 50.2 |
| L180x18 | 18 | 48.6 | 61.9 | 1866 | 145 | 5.49 | 3.52 | 51 |
| L200x16 | 18 | 48.5 | 61.8 | 2341 | 162 | 6.16 | 3.94 | 55.2 |
| L200x20 | 18 | 59.9 | 76.3 | 2851 | 199 | 6.11 | 3.92 | 56.8 |
<!-- /tabella -->

Centroid measured from the back of the web or leg. I and W about axes parallel to the legs.

## Watch out

- A channel loaded at its centroid **twists**: the shear centre lies outside the section, behind the web. Use two channels side by side, or bring the load onto the web.
- An angle in compression buckles about its minimum axis: use min i, not i.
- Member bolted on one leg only: the force is eccentric, check bending too.
- UPN: a tapered washer is needed under the screw heads (DIN 434, 8 %).

The properties are calculated by integration of the geometry with its fillets: maximum difference 1 % from the published tables, apart from small rounded values.

## Square and rectangular hollow sections

Cold formed EN 10219-2, hot finished EN 10210-2. Common sizes: 20×20×2, 30×30×2, 40×40×3, 50×50×3, 60×60×4, 80×80×4, 100×100×5; rectangular 40×20×2, 50×30×3, 60×40×3, 80×40×3, 100×50×4.

Properties with sharp corners: `python manuale.py calc section section=box:40x40x3` (with rounded corners the real inertia is 5–8 % lower).
