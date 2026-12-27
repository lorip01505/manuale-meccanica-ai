---
id: couplings
it: giunti
title: Shaft couplings: types, misalignment, selection
section: 09 Machine elements
standards: [DIN 740-2]
keywords: [coupling, couplings, flexible coupling, jaw coupling, rigid coupling, universal joint, Oldham, bellows, misalignment, giunto, stepper motor coupling, spider coupling, connect motor and screw, misaligned shafts]
data: [giunti-elastomero.csv]
check: B/C
sources: [F91, F96]
---
# Shaft couplings

> In short: rated torque of the coupling ≥ required torque × service factor; then check bore, speed and misalignment. A flexible coupling corrects mounting errors, not bad alignment.

## Which type

Typical values (check C).

| Type | Offset mm | Angle | Backlash | Use |
|---|---|---|---|---|
| rigid (sleeve, flanges) | 0 | 0° | none | perfectly aligned shafts |
| jaw with elastomer | 0.2–0.4 | 1° | small; none if preloaded | motors, pumps, general use |
| bellows | 0.1–0.3 | 1–2° | none | encoders, ball screws, robots |
| disc | 0–0.3 | 0.25–0.5° per pack | none | servo, high speed |
| Oldham | 1–3 | 0.5–1° | small | large offset, low speed |
| gear | 0.1–0.3 per half | 1.5° per half | medium | high torque |
| universal joint | – | 15–30° | small | angled shafts |

## Choosing the torque

- T = 9550·P / n (N·m, kW, rpm). Selection torque T·SB, to compare with the rated TKN; the peak must not exceed TKmax (usually 2·TKN).

| Load (check C) | SB |
|---|---|
| uniform: fans, centrifugal pumps | 1–1.25 |
| moderate shocks: machine tools, conveyors | 1.5–2 |
| heavy shocks: piston compressors, crushers | 2.5–3 |

With a combustion engine add 0.5–1.

## Jaw coupling with elastomer: sizes

KTR ROTEX values (check B); other makers use the same sizes, but check their catalogue.

<!-- tabella: giunti-elastomero.csv | size=taglia; TKN 92 ShA N·m=T_92ShA_Nm; TKN 98 ShA N·m=T_98ShA_Nm; bore max mm=foro_max_acciaio_mm; outside mm=D_est_mm; length mm=L_tot_mm; hub gap mm=gioco_E_mm -->
| size | TKN 92 ShA N·m | TKN 98 ShA N·m | bore max mm | outside mm | length mm | hub gap mm |
|---|---|---|---|---|---|---|
| 14 | 7.5 | 12.5 | 16 | 30 | 35 | 13 |
| 19 | 10 | 17 | 25 | 40 | 66 | 16 |
| 24 | 35 | 60 | 35 | 55 | 78 | 18 |
| 28 | 95 | 160 | 40 | 65 | 90 | 20 |
| 38 | 190 | 325 | 48 | 80 | 114 | 24 |
| 42 | 265 | 450 | 55 | 95 | 126 | 26 |
| 48 | 310 | 525 | 62 | 105 | 140 | 28 |
| 55 | 410 | 685 | 74 | 120 | 160 | 30 |
| 65 | 625 | 940 | 80 | 135 | 185 | 35 |
| 75 | 1280 | 1920 | 95 | 160 | 210 | 40 |
<!-- /tabella -->

Maximum bore for steel hubs; smaller with aluminium hubs.

## Universal joint

- With angle β a single joint gives an uneven output speed: from ω1·cos β to ω1 / cos β, twice per turn. Example: β = 20° → from 0.94 to 1.064 times ω1.
- Two joints give uniform motion if the angles are equal and the yokes of the middle shaft lie in the same plane.

## Flanged coupling with screws

- Torque by friction: T = μ·Fv·z·Dv / 2, with Fv screw preload, z screws, Dv hole circle, μ 0.12–0.15 dry. The preload comes from `python manuale.py screw M8 8.8`.
- Screws must not work in shear: add dowels or a spigot if needed.
