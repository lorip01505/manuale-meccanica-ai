---
id: lock-nuts
it: ghiere
title: KM lock nuts and MB lock washers for bearings
section: 09 Machine elements
standards: [ISO 2982-2, DIN 981, DIN 5406]
keywords: [lock nut, bearing nut, KM nut, lock washer, MB washer, shaft nut, clamp a bearing, DIN 981, M20x1, bearing preload, hook spanner, slotted nut]
data: [ghiere-km.csv]
check: A
sources: [F151, F00]
---
# Lock nuts and lock washers

> In short: the KM nut clamps a bearing on a shaft with a fine thread; the MB washer, with a tab in a shaft keyway, stops it from unscrewing. The number follows the bore: KM4 for Ø20.

## Sizes, mm

Ready dimensions for the shaft: `python manuale.py cad lock-nut KM4`.

<!-- tabella: ghiere-km.csv | nut=sigla; thread=filetto; outside=D_mm; width=B_mm; contact face=appoggio_mm; washer=rosetta; tab=linguetta_mm; M=M_mm; thickness=rosetta_spessore_mm -->
| nut | thread | outside | width | contact face | washer | tab | M | thickness |
|---|---|---|---|---|---|---|---|---|
| KM0 | M10x0.75 | 18 | 4 | 13.5 | MB0 | 3 | 8.5 | 1 |
| KM1 | M12x1 | 22 | 4 | 17 | MB1 | 3 | 10.5 | 1 |
| KM2 | M15x1 | 25 | 5 | 21 | MB2 | 4 | 13.5 | 1 |
| KM3 | M17x1 | 28 | 5 | 24 | MB3 | 4 | 15.5 | 1 |
| KM4 | M20x1 | 32 | 6 | 26 | MB4 | 4 | 18.5 | 1 |
| KM5 | M25x1.5 | 38 | 7 | 32 | MB5 | 5 | 23 | 1.25 |
| KM6 | M30x1.5 | 45 | 7 | 38 | MB6 | 5 | 27.5 | 1.25 |
| KM7 | M35x1.5 | 52 | 8 | 44 | MB7 | 6 | 32.5 | 1.25 |
| KM8 | M40x1.5 | 58 | 9 | 50 | MB8 | 6 | 37.5 | 1.25 |
| KM9 | M45x1.5 | 65 | 10 | 56 | MB9 | 6 | 42.5 | 1.25 |
| KM10 | M50x1.5 | 70 | 11 | 61 | MB10 | 6 | 47.5 | 1.25 |
| KM11 | M55x2 | 75 | 11 | 67 | MB11 | 8 | 52.5 | 1.25 |
| KM12 | M60x2 | 80 | 11 | 73 | MB12 | 8 | 57.5 | 1.5 |
| KM13 | M65x2 | 85 | 12 | 79 | MB13 | 8 | 62.5 | 1.5 |
| KM14 | M70x2 | 92 | 12 | 85 | MB14 | 8 | 66.5 | 1.5 |
| KM15 | M75x2 | 98 | 13 | 90 | MB15 | 8 | 71.5 | 1.5 |
| KM16 | M80x2 | 105 | 15 | 95 | MB16 | 10 | 76.5 | 1.75 |
| KM17 | M85x2 | 110 | 16 | 102 | MB17 | 10 | 81.5 | 1.75 |
| KM18 | M90x2 | 120 | 16 | 108 | MB18 | 10 | 86.5 | 1.75 |
| KM19 | M95x2 | 125 | 17 | 113 | MB19 | 10 | 91.5 | 1.75 |
| KM20 | M100x2 | 130 | 18 | 120 | MB20 | 12 | 96.5 | 1.75 |
<!-- /tabella -->

M is the distance from the tab to the opposite side of the washer bore: the shaft keyway is at least d − M + 0.5 deep and as wide as the tab, tolerance H11.

## Fitting

- The thread must reach 1–2 pitches under the bearing, otherwise the nut tightens on the shaft and not on the ring.
- Fine 6g thread on the shaft, square nut face: a tilted nut tilts the ring.
- Tighten with a hook spanner; then bend **one** washer tab into the nearest slot. If it does not line up tighten a little more, never loosen.
- Angular contact or tapered bearings: the nut sets the preload. Turn the shaft while tightening and check the rolling torque.
- For high precision use ground nuts with radial set screws: the washer weakens the shaft with the keyway, which is a [notch](../08-mechanics/fatigue-notches.md).

## Alternatives

| Solution | When |
|---|---|
| circlip | low axial loads, no preload: [circlips](circlips.md) |
| washer and screw in the shaft end | bearing at the tip, shaft with a threaded centre hole |
| spacer between bearings | a single nut clamps the whole stack |
| self-locking fine-thread nut | few removals, no keyway |
