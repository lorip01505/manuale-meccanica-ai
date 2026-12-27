---
id: aluminium
it: alluminio
title: Aluminium alloys for extrusions and bars
section: 06 Materials
standards: [EN 755-2, EN 573-3, EN 515]
keywords: [aluminium, aluminum, 6060, 6063, 6082, 6061, 7075, 2024, 2011, 5083, 5754, T6, T66, temper, extrusion, aluminium profile, aluminium strength]
data: [materiali-metallici.csv]
check: A/B
sources: [F08, F09, F10]
---
# Aluminium alloys

> In short: the value depends on alloy, temper **and** thickness. A 6060-T6 profile (150 MPa) is not 6082-T6 (250–260 MPa): do not swap them.

## Minimum properties (EN 755-2, extrusions)

Wall thickness for profiles, diameter for bars.

<!-- tabella: materiali-metallici.csv | alloy=materiale; temper=stato; over mm=oltre_mm; up to mm=fino_mm; Rm MPa min=Rm_min_MPa; Rp0.2 min=Re_min_MPa; A % min=A_min_pct; HB=HB; check=verifica | norma=EN 755-2 -->
| alloy | temper | over mm | up to mm | Rm MPa min | Rp0.2 min | A % min | HB | check |
|---|---|---|---|---|---|---|---|---|
| EN AW-6060 | T6 profile | 0 | 5 | 190 | 150 | 8 | 60 | A |
| EN AW-6060 | T6 profile | 5 | 25 | 170 | 140 | 8 | 60 | A |
| EN AW-6060 | T66 profile | 0 | 5 | 215 | 160 | 8 | 75 | A |
| EN AW-6060 | T66 profile | 5 | 25 | 195 | 150 | 8 | 75 | A |
| EN AW-6063 | T6 profile | 0 | 10 | 215 | 170 | 8 | 75 | B |
| EN AW-6063 | T6 profile | 10 | 25 | 195 | 160 | 8 | 75 | B |
| EN AW-6082 | T6 profile | 0 | 5 | 290 | 250 | 8 | – | B |
| EN AW-6082 | T6 profile | 5 | 25 | 310 | 260 | 10 | – | B |
| EN AW-6082 | T6 round bar | 0 | 20 | 295 | 250 | 8 | 95 | B |
| EN AW-6082 | T6 round bar | 20 | 150 | 310 | 260 | 8 | 95 | B |
| EN AW-6082 | T6 round bar | 150 | 200 | 280 | 240 | 6 | 95 | B |
| EN AW-6082 | T6 round bar | 200 | 250 | 270 | 200 | 6 | 95 | B |
| EN AW-6061 | T6 profile | 0 | 5 | 260 | 240 | 9 | 95 | A |
| EN AW-6061 | T6 profile | 5 | 25 | 260 | 240 | 10 | 95 | A |
| EN AW-7075 | T6 profile | 0 | 25 | 530 | 460 | 6 | 150 | A |
| EN AW-7075 | T6 profile | 25 | 60 | 540 | 470 | 6 | 150 | A |
| EN AW-7075 | T6 round bar | 0 | 25 | 540 | 480 | 7 | 150 | B |
| EN AW-7075 | T6 round bar | 25 | 100 | 560 | 500 | 7 | 150 | B |
| EN AW-7075 | T6 round bar | 100 | 150 | 530 | 470 | 6 | 150 | B |
| EN AW-7075 | T6 round bar | 150 | 200 | 470 | 400 | 5 | 150 | B |
| EN AW-2024 | T3 round bar | 0 | 50 | 450 | 310 | 8 | 120 | B |
| EN AW-2024 | T3 round bar | 50 | 100 | 440 | 300 | 8 | 120 | B |
| EN AW-2024 | T3 round bar | 100 | 200 | 420 | 280 | 8 | 120 | B |
| EN AW-2011 | T6 round bar | 0 | 75 | 310 | 230 | 8 | 110 | B |
| EN AW-2011 | T6 round bar | 75 | 200 | 295 | 195 | 6 | 110 | B |
| EN AW-5083 | O/H111 round bar | 0 | 200 | 270 | 110 | 12 | 70 | B |
| EN AW-5754 | O/H111 round bar | 0 | 150 | 180 | 80 | 17 | 45 | B |
<!-- /tabella -->

## Tempers

| Temper | Meaning |
|---|---|
| F | as fabricated, no guaranteed limit |
| O | annealed |
| H111 | slightly strain hardened |
| T4 | solution treated and naturally aged |
| T5 | cooled from the press and artificially aged |
| T6 | solution treated and artificially aged |
| T66 | like T6 with higher guaranteed properties |

## Practical rules (check C)

- Stiffness: E about 70 000 MPa, one third of steel. With the same section the deflection triples.
- Welding destroys the T6 temper in the heat affected zone: do not use the table values near the weld.
- 2024 and 7075 are not fusion welding alloys; 5083, 5754, 6060 and 6082 are.
- Threads in aluminium: see the minimum engagement in [metric threads](../09-machine-elements/metric-threads.md).

## Trade names

Anticorodal: 6060/6082 family. Ergal: 7075. Avional: 2024/2017. Peraluman: 5754/5083. The trade name is not enough on a drawing: write EN AW-xxxx and the temper.
