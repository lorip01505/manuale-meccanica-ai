---
id: metric-threads
it: filettature-metriche
title: ISO metric threads: pitch, tap drill, stress area, engagement
section: 09 Machine elements
standards: [ISO 68-1, ISO 261, ISO 262, ISO 724, ISO 965-1, ISO 273]
keywords: [thread, metric thread, pitch, coarse pitch, fine pitch, tap drill, tapping, tap, tensile stress area, As, M3, M8, 6H, 6g, thread engagement, thread depth, tapped hole, blind hole, drill bit, drill size, minimum depth, how deep, blind hole depth, DIN 76]
data: [filettature-metriche.csv, fori-ciechi-din76.csv]
check: A
sources: [F13, F15, F16, F19, F69, F70]
---
# ISO metric threads

> In short: tap drill = d − P (M8 → 6.8). `python manuale.py screw M8` prints pitch, tap drill, clearance holes, heads and torque.

## Coarse pitch

<!-- tabella: filettature-metriche.csv | d=sigla; P=P_mm; d2=d2_mm; d3=d3_mm; D1=D1_mm; As mm²=As_mm2; tap drill=preforo_mm | serie=grosso & d_mm<=36 -->
| d | P | d2 | d3 | D1 | As mm² | tap drill |
|---|---|---|---|---|---|---|
| M1.6 | 0.35 | 1.373 | 1.171 | 1.221 | 1.27 | 1.25 |
| M2 | 0.4 | 1.74 | 1.509 | 1.567 | 2.07 | 1.6 |
| M2.5 | 0.45 | 2.208 | 1.948 | 2.013 | 3.39 | 2.05 |
| M3 | 0.5 | 2.675 | 2.387 | 2.459 | 5.03 | 2.5 |
| M4 | 0.7 | 3.545 | 3.141 | 3.242 | 8.78 | 3.3 |
| M5 | 0.8 | 4.48 | 4.019 | 4.134 | 14.18 | 4.2 |
| M6 | 1 | 5.35 | 4.773 | 4.917 | 20.1 | 5 |
| M8 | 1.25 | 7.188 | 6.466 | 6.647 | 36.6 | 6.8 |
| M10 | 1.5 | 9.026 | 8.16 | 8.376 | 58 | 8.5 |
| M12 | 1.75 | 10.863 | 9.853 | 10.106 | 84.3 | 10.2 |
| M14 | 2 | 12.701 | 11.546 | 11.835 | 115.4 | 12 |
| M16 | 2 | 14.701 | 13.546 | 13.835 | 156.7 | 14 |
| M18 | 2.5 | 16.376 | 14.933 | 15.294 | 192.5 | 15.5 |
| M20 | 2.5 | 18.376 | 16.933 | 17.294 | 244.8 | 17.5 |
| M22 | 2.5 | 20.376 | 18.933 | 19.294 | 303.4 | 19.5 |
| M24 | 3 | 22.051 | 20.319 | 20.752 | 352.5 | 21 |
| M27 | 3 | 25.051 | 23.319 | 23.752 | 459.4 | 24 |
| M30 | 3.5 | 27.727 | 25.706 | 26.211 | 560.6 | 26.5 |
| M33 | 3.5 | 30.727 | 28.706 | 29.211 | 693.6 | 29.5 |
| M36 | 4 | 33.402 | 31.093 | 31.67 | 816.7 | 32 |
<!-- /tabella -->

## Fine pitch

<!-- tabella: filettature-metriche.csv | d × P=sigla; d2=d2_mm; d3=d3_mm; As mm²=As_mm2; tap drill=preforo_mm | serie=fine & d_mm<=36 -->
| d × P | d2 | d3 | As mm² | tap drill |
|---|---|---|---|---|
| M8x1 | 7.35 | 6.773 | 39.2 | 7 |
| M10x1.25 | 9.188 | 8.466 | 61.2 | 8.8 |
| M10x1 | 9.35 | 8.773 | 64.5 | 9 |
| M12x1.5 | 11.026 | 10.16 | 88.1 | 10.5 |
| M12x1.25 | 11.188 | 10.466 | 92.1 | 10.8 |
| M14x1.5 | 13.026 | 12.16 | 124.5 | 12.5 |
| M16x1.5 | 15.026 | 14.16 | 167.2 | 14.5 |
| M18x2 | 16.701 | 15.546 | 204.2 | 16 |
| M18x1.5 | 17.026 | 16.16 | 216.2 | 16.5 |
| M20x2 | 18.701 | 17.546 | 258 | 18 |
| M20x1.5 | 19.026 | 18.16 | 271.5 | 18.5 |
| M22x2 | 20.701 | 19.546 | 318.1 | 20 |
| M22x1.5 | 21.026 | 20.16 | 333.1 | 20.5 |
| M24x2 | 22.701 | 21.546 | 384.4 | 22 |
| M27x2 | 25.701 | 24.546 | 495.7 | 25 |
| M30x2 | 28.701 | 27.546 | 621.2 | 28 |
| M33x2 | 31.701 | 30.546 | 760.8 | 31 |
| M36x3 | 34.051 | 32.319 | 864.9 | 33 |
<!-- /tabella -->

Up to M48 in `dati/filettature-metriche.csv`.

## Formulas

- d2 = d − 0.6495·P; d3 = d − 1.2269·P (screw root); D1 = d − 1.0825·P (nut minor diameter).
- Tensile stress area As = π/4 · ((d2 + d3) / 2)². Tension: σ = F / As.
- Usual tolerance: 6g screw, 6H nut. On a drawing: `M8 – 6H`, fine pitch `M8×1 – 6H`.

## Blind tapped hole (DIN 76-1, F69 and F70)

The tap does not thread down to the bottom: tap drill depth ≥ full thread + e1. Entry chamfer 120°, diameter from 1 to 1.05·d. All at once: `python manuale.py cad tapped-hole M5 aluminium`.

<!-- tabella: fori-ciechi-din76.csv | pitch P=P_mm; e1=e1_mm | P_mm<=3 -->
| pitch P | e1 |
|---|---|
| 0.35 | 2.1 |
| 0.4 | 2.3 |
| 0.45 | 2.6 |
| 0.5 | 2.8 |
| 0.6 | 3.4 |
| 0.7 | 3.8 |
| 0.75 | 4 |
| 0.8 | 4.2 |
| 1 | 5.1 |
| 1.25 | 6.2 |
| 1.5 | 7.3 |
| 1.75 | 8.3 |
| 2 | 9.3 |
| 2.5 | 11.2 |
| 3 | 13.1 |
<!-- /tabella -->

## Minimum engagement length (guide, check C, F15)

| Tapped material | Engagement |
|---|---|
| steel S355, C45 | 0.8–1 d |
| quenched and tempered 42CrMo4 | 0.8 d |
| ductile iron GJS-500 | 1–1.25 d |
| grey iron GJL-250 | 1.25–1.5 d |
| aluminium 7075-T6 | 1.25–1.5 d |
| aluminium 6082-T6, brass | 1.5–2 d |
| cast aluminium | 2–2.5 d |

With 10.9 and 12.9 screws stay on the high value. If there is no room use a [threaded insert](heat-set-inserts.md). Estimate from the material: `python manuale.py calc engagement screw=M6 class=8.8 Rm=290`.

ISO 965-1 has a new 2026 edition, not compared here: it concerns tolerances, not the nominal diameters of the table.
