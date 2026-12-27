---
id: bolt-tightening
it: serraggio-viti
title: Bolt tightening: torque and preload
section: 09 Machine elements
standards: [VDI 2230, ISO 898-1, ISO 16047]
keywords: [tightening torque, torque, preload, bolt torque, torque wrench, friction coefficient, loosening, threadlocker, spring washer, torque for M8, tighten a screw, comes loose with vibration, lock washer]
data: [coppie-serraggio.csv]
check: A
sources: [F11, F15, F45]
---
# Bolt tightening

> In short: torque depends on friction more than on the screw. M8 8.8: 24.6 N·m with μ 0.12, but 18.5 with μ 0.08. Command: `python manuale.py screw M8 8.8 --mu 0.12`.

## Maximum torque with friction 0.12

F preload in kN, M torque in N·m; 90 % of Rp0.2, coarse pitch, hexagon or socket head, medium hole ISO 273.

<!-- tabella: coppie-serraggio.csv | d=d; F 8.8=F_8.8_kN; M 8.8=M_8.8_Nm; F 10.9=F_10.9_kN; M 10.9=M_10.9_Nm; F 12.9=F_12.9_kN; M 12.9=M_12.9_Nm | mu=0.12 -->
| d | F 8.8 | M 8.8 | F 10.9 | M 10.9 | F 12.9 | M 12.9 |
|---|---|---|---|---|---|---|
| M3 | 2.55 | 1.29 | 3.74 | 1.89 | 4.38 | 2.21 |
| M4 | 4.42 | 2.96 | 6.49 | 4.35 | 7.6 | 5.09 |
| M5 | 7.2 | 5.84 | 10.6 | 8.58 | 12.4 | 10 |
| M6 | 10.2 | 10.1 | 15 | 14.9 | 17.5 | 17.4 |
| M8 | 18.6 | 24.6 | 27.4 | 36.1 | 32 | 42.2 |
| M10 | 29.6 | 48.5 | 43.5 | 71.2 | 50.9 | 83.3 |
| M12 | 43.1 | 83.6 | 63.3 | 123 | 74.1 | 144 |
| M14 | 59.1 | 134 | 86.9 | 196 | 102 | 230 |
| M16 | 81 | 206 | 119 | 302 | 139 | 354 |
| M18 | 102 | 296 | 145 | 421 | 170 | 493 |
| M20 | 130 | 416 | 186 | 592 | 217 | 693 |
| M22 | 163 | 567 | 232 | 808 | 271 | 945 |
| M24 | 188 | 715 | 268 | 1020 | 313 | 1190 |
| M27 | 246 | 1050 | 351 | 1500 | 411 | 1750 |
| M30 | 300 | 1430 | 427 | 2030 | 500 | 2380 |
| M33 | 373 | 1930 | 531 | 2750 | 621 | 3220 |
| M36 | 438 | 2480 | 624 | 3540 | 730 | 4140 |
<!-- /tabella -->

Other friction values (0.08 – 0.20) in `dati/coppie-serraggio.csv`. Values recalculated and compared with Würth (F11): 284 of 288 within 2 %.

## Friction to use (typical values, check C)

| Surface | μ |
|---|---|
| grease or MoS₂ paste | 0.08 |
| zinc flake with lubricant | 0.10 |
| oiled, phosphated and oiled | 0.12 |
| zinc plated, dry | 0.14 |
| black oxide or plain, dry | 0.16 |
| stainless, dry (seizes) | 0.20 |

If you do not know the friction use the torque calculated with the **lowest** possible μ: the screw will not yield. The guaranteed minimum preload must be calculated with the highest μ.

## Formulas (VDI 2230)

- M = F · (0.16·P + 0.58·d2·μ + D_Km/2 · μ), D_Km = (dw + hole) / 2.
- F_max = 0.9 · Rp0.2 · As / √(1 + 3·k²), k = 1.5 · (d2/ds) · (P/(π·d2) + 1.155·μ), ds = (d2 + d3)/2.
- Preload scatter with a torque wrench: maximum/minimum ratio about 1.4–1.7 (check C).

## When the table does not apply

- Tapped aluminium, plastic or an insert: the weak thread decides. Check the [engagement](metric-threads.md) and reduce.
- Head on aluminium, plastic or slots: check the pressure p = F / A_bearing, add a large washer.
- Countersunk or button heads, slotted or small Torx screws: the head fails first.
- Low classes and stainless: use the right class in the command, for example `screw M6 A2-70 --mu 0.2`.

## Against loosening

The split spring washer (DIN 127) is flat once the screw is tight and locks nothing: NASA says so (F45). What works: adequate preload, long screw (grip ≥ 3–5 d), threadlocker, prevailing torque nuts, wedge-locking washers.
