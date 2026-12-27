---
id: parallel-keys
it: linguette
title: Parallel keys and keyways
section: 09 Machine elements
standards: [DIN 6885-1, UNI 6604]
keywords: [parallel key, key, keyway, shaft key, key dimensions, hub keyway, shaft keyway, keyway depth, t1, t2, P9, N9, JS9]
data: [linguette-din6885.csv]
check: A
sources: [F15, F22, F24]
---
# Parallel keys

> In short: `python manuale.py key 25`. The diameter decides b × h; the torque decides the length.

## Dimensions, mm

Shaft “over – up to and including”. t1 keyway in the shaft, t2 keyway in the hub measured from the bore. Practical dimension: shaft d − t1, hub d + t2.

<!-- tabella: linguette-din6885.csv | over=d_oltre_mm; up to=d_fino_mm; b=b_mm; h=h_mm; t1 shaft=t1_albero_mm; t2 hub=t2_mozzo_mm; L min=L_min_mm; L max=L_max_mm -->
| over | up to | b | h | t1 shaft | t2 hub | L min | L max |
|---|---|---|---|---|---|---|---|
| 6 | 8 | 2 | 2 | 1.2 | 1 | 6 | 20 |
| 8 | 10 | 3 | 3 | 1.8 | 1.4 | 6 | 36 |
| 10 | 12 | 4 | 4 | 2.5 | 1.8 | 8 | 45 |
| 12 | 17 | 5 | 5 | 3 | 2.3 | 10 | 56 |
| 17 | 22 | 6 | 6 | 3.5 | 2.8 | 14 | 70 |
| 22 | 30 | 8 | 7 | 4 | 3.3 | 18 | 90 |
| 30 | 38 | 10 | 8 | 5 | 3.3 | 22 | 110 |
| 38 | 44 | 12 | 8 | 5 | 3.3 | 28 | 140 |
| 44 | 50 | 14 | 9 | 5.5 | 3.8 | 36 | 160 |
| 50 | 58 | 16 | 10 | 6 | 4.3 | 45 | 180 |
| 58 | 65 | 18 | 11 | 7 | 4.4 | 50 | 200 |
| 65 | 75 | 20 | 12 | 7.5 | 4.9 | 56 | 220 |
| 75 | 85 | 22 | 14 | 9 | 5.4 | 63 | 250 |
| 85 | 95 | 25 | 14 | 9 | 5.4 | 70 | 280 |
| 95 | 110 | 28 | 16 | 10 | 6.4 | 80 | 320 |
| 110 | 130 | 32 | 18 | 11 | 7.4 | 90 | 360 |
| 130 | 150 | 36 | 20 | 12 | 8.4 | 100 | 400 |
| 150 | 170 | 40 | 22 | 13 | 9.4 | – | – |
| 170 | 200 | 45 | 25 | 15 | 10.4 | – | – |
| 200 | 230 | 50 | 28 | 17 | 11.4 | – | – |
<!-- /tabella -->

Tolerance on t1 and t2: +0.1 / 0 up to b = 6; +0.2 / 0 up to b = 32.

## Tolerances on the keyway width b

| Fit | Shaft | Hub |
|---|---|---|
| normal | N9 | JS9 |
| tight, shocks and reversals | P9 | P9 |
| sliding along the axis | H9 | D10 |

Key: b in h9.

## Check

Direct calculation: `python manuale.py calc key d=25 T=50 L=32`.

- Tangential force F = 2·T / d.
- Pressure on the hub, usually the most severe: p = 2·T / (d · (h − t1) · Lu). Form A (round ends): Lu = L − b.
- Shear: τ = 2·T / (d · b · Lu).
- Compare p with the yield strength of the weakest material divided by the safety factor. Aluminium or plastic hubs fail long before steel.
- Effective length above 1.5·d does not help: the load concentrates at the beginning.

Example: d = 25, T = 50 N·m, 8×7×32 form A. Lu = 24; p = 2·50000 / (25·3·24) = 55.6 MPa; τ = 2·50000 / (25·8·24) = 20.8 MPa.
