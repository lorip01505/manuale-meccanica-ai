---
id: splines
it: scanalati
title: Splines and other shaft-hub connections
section: 09 Machine elements
standards: [ISO 14, ISO 4156-1, DIN 5480-1, ISO 3912]
keywords: [spline, splined shaft, involute spline, straight-sided spline, DIN 5480, ISO 14, locking assembly, shaft-hub connection, Woodruff key, scanalato, key is not enough, shaft that slides and carries torque, Hirth, Hirth coupling, face spline, face gear coupling]
data: [scanalati-iso14.csv]
check: A/C
sources: [F80, F00, F183]
---
# Splines

> In short: used when a key is not enough or the hub must slide under load. ISO 14 designation: number of teeth × d × D, for example 6×23×26.

## Straight-sided ISO 14, mm

d minor diameter (it centres the hub), D major diameter, B tooth width. Light series for fixed hubs, medium for sliding hubs or higher torque.

<!-- tabella: scanalati-iso14.csv | N×d×D=sigla; series=serie; d=d_mm; D=D_mm; B=B_mm -->
| N×d×D | series | d | D | B |
|---|---|---|---|---|
| 6x23x26 | light | 23 | 26 | 6 |
| 6x26x30 | light | 26 | 30 | 6 |
| 6x28x32 | light | 28 | 32 | 7 |
| 8x32x36 | light | 32 | 36 | 6 |
| 8x36x40 | light | 36 | 40 | 7 |
| 8x42x46 | light | 42 | 46 | 8 |
| 8x46x50 | light | 46 | 50 | 9 |
| 8x52x58 | light | 52 | 58 | 10 |
| 8x56x62 | light | 56 | 62 | 10 |
| 8x62x68 | light | 62 | 68 | 12 |
| 10x72x78 | light | 72 | 78 | 12 |
| 10x82x88 | light | 82 | 88 | 12 |
| 10x92x98 | light | 92 | 98 | 14 |
| 10x102x108 | light | 102 | 108 | 16 |
| 10x112x120 | light | 112 | 120 | 18 |
| 6x11x14 | medium | 11 | 14 | 3 |
| 6x13x16 | medium | 13 | 16 | 3.5 |
| 6x16x20 | medium | 16 | 20 | 4 |
| 6x18x22 | medium | 18 | 22 | 5 |
| 6x21x25 | medium | 21 | 25 | 5 |
| 6x23x28 | medium | 23 | 28 | 6 |
| 6x26x32 | medium | 26 | 32 | 6 |
| 6x28x34 | medium | 28 | 34 | 7 |
| 8x32x38 | medium | 32 | 38 | 6 |
| 8x36x42 | medium | 36 | 42 | 7 |
| 8x42x48 | medium | 42 | 48 | 8 |
| 8x46x54 | medium | 46 | 54 | 9 |
| 8x52x60 | medium | 52 | 60 | 10 |
| 8x56x65 | medium | 56 | 65 | 10 |
| 8x62x72 | medium | 62 | 72 | 12 |
| 10x72x82 | medium | 72 | 82 | 12 |
| 10x82x92 | medium | 82 | 92 | 12 |
| 10x92x102 | medium | 92 | 102 | 14 |
| 10x102x112 | medium | 102 | 112 | 16 |
| 10x112x125 | medium | 112 | 125 | 18 |
<!-- /tabella -->

| Fit | shaft B | shaft D | shaft d |
|---|---|---|---|
| sliding | d10 | a11 | f7 |
| close running | f9 | a11 | g7 |
| fixed | h10 | a11 | h7 |

Hub: B H9 (H11 if hardened after broaching), D H10, d H7.

Sizes for CAD: `python manuale.py cad spline 6x23x26`.

## Pressure check

- p = 2000·T / (k·N·h·L·dm), with h = (D − d)/2, dm = (D + d)/2, k = 0.75 because the teeth do not all carry equally.
- Example: 6×23×26, L = 30, T = 100 N·m: h = 1.5, dm = 24.5, p = 200 000 / (0.75·6·1.5·30·24.5) = 40.3 MPa.

| Condition (check C) | allowable p, soft flanks MPa | hardened MPa |
|---|---|---|
| fixed hub | 60–100 | 100–140 |
| slides unloaded | 20–30 | 30–60 |
| slides under load | do not use | 5–15 |

## Involute DIN 5480 and ISO 4156

- Involute flanks, 30° pressure angle, modules from 0.5 to 10 mm: self-centring, hobbed like gears.
- DIN 5480 designation: W (shaft) or N (hub), reference diameter × module × teeth, for example W 30×2×14. The full dimensions are not in this handbook.

## Hirth couplings

- Two faces with radial 60° teeth: they centre and index themselves; they repeat the position within 1–2 arc seconds (Voith data). From 24 to 144 teeth.
- Torque pushes them apart: axial thrust = 0.58·tangential force on the mean diameter. The central screw must press 1.8 to 3 times as much.
- Uses: rotary tables, built-up shafts, removable robot wrists and joints.

## Which connection to choose

| Connection | Torque | Backlash | Removal | Note |
|---|---|---|---|---|
| parallel key | medium | yes | easy | notch on the shaft, see [parallel-keys](parallel-keys.md) |
| Woodruff key (ISO 3912) | small | yes | easy | deep slot: only near the shaft end |
| spline | high | small | easy | can slide |
| press fit | high | no | hard | [press-fits](press-fits.md) |
| cone locking assembly | high | no | easy | torque from the catalogue; shaft h8, hub H8, Ra 3.2 |
| cross pin | small | no | medium | the pin can act as a fuse |
| clamp with screw | small | no | easy | robots and small motors: T = μ·Fv·d·π/2 about |
