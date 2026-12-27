---
id: robot-interfaces
it: interfacce-robot
title: ISO 9409-1 robot flanges and NEMA motors
section: 15 Robotics
standards: [ISO 9409-1, ISO 9787, ISO 9283, NEMA ICS 16]
keywords: [robot flange, ISO 9409, tool flange, gripper, end effector, wrist, NEMA 17, NEMA 23, stepper motor, motor hole spacing, repeatability]
data: [flange-robot-iso9409-1.csv, motori-nema.csv]
check: A/B/C
sources: [F01, F16, F21, F28, F29, F38, F39, F40]
---
# Robot flanges and NEMA motors

> In short: `python manuale.py flange 50`, `python manuale.py motor 17`. ISO 9409-1-50-4-M6 = pitch circle 50 mm, 4 M6 holes, locating bore Ø31.5 H7, pin Ø6 H7. It is the flange of the most common cobots: adopting it makes grippers and tools on the market fit.

## ISO 9409-1 flanges, mm

<!-- tabella: flange-robot-iso9409-1.csv | designation=designazione; pitch circle d1=d1_interasse_mm; holes=n_fori; thread=filetto; locating bore H7=d3_centraggio_H7_mm; outside h8=d2_esterno_h8_mm; pin H7=d5_spina_H7_mm; check=verifica; note=nota -->
| designation | pitch circle d1 | holes | thread | locating bore H7 | outside h8 | pin H7 | check | note |
|---|---|---|---|---|---|---|---|---|
| 31.5-4-M5 | 31.5 | 4 | M5 | 20 | 40 | 5 | A | ABB IRB 120: thread depth 8, locating bore depth 6, pin depth 7 |
| 40-4-M6 | 40 | 4 | M6 | 25 | 50 | 6 | A | – |
| 50-4-M6 | 50 | 4 | M6 | 31.5 | 63 | 6 | A | UR5: thread depth 6, pin depth 6.2 |
| 63-4-M6 | 63 | 4 | M6 | 40 | 80 | 6 | B | – |
| 80-6-M8 | 80 | 6 | M8 | 50 | 100 | 8 | B | – |
| 100-6-M8 | 100 | 6 | M8 | 63 | 125 | 8 | C | to be confirmed in the robot manual |
| 125-6-M10 | 125 | 6 | M10 | 80 | 160 | 10 | C | to be confirmed in the robot manual |
<!-- /tabella -->

- The designation only tells pitch circle, number of holes and thread. Thread and pin depths change from robot to robot: read the manual.
- Locating bore plus **one** pin: the first fixes the axis, the second the rotation. Screw holes stay clearance holes.
- Values read on manufacturers' drawings: UR5 (50-4-M6) and ABB IRB 120 (31.5-4-M5); for 40, 63 and 80 Zimmer catalogues.

## NEMA stepper motors, mm

<!-- tabella: motori-nema.csv | size=taglia; flange □=flangia_mm; hole spacing □=interasse_fori_mm; Ø pilot=centraggio_mm; pilot height=sporgenza_centraggio_mm; Ø shaft=albero_mm; fixing=fissaggio; check=verifica; note=nota -->
| size | flange □ | hole spacing □ | Ø pilot | pilot height | Ø shaft | fixing | check | note |
|---|---|---|---|---|---|---|---|---|
| NEMA 8 | 20.3 | 16 | 15 | 1.5 | 4 | M2 / M2.5 | C | hole spacing 15.4 or 16 depending on the maker: measure |
| NEMA 11 | 28.2 | 23 | 22 | 2 | 5 | M2.5 | A | – |
| NEMA 14 | 35.2 | 26 | 22 | 2 | 5 | M3 | A | – |
| NEMA 17 | 42.3 | 31 | 22 | 2 | 5 | M3 | A | original US standard 4-40 UNC; M3 on the market |
| NEMA 23 | 56.4 | 47.14 | 38.1 | 1.6 | 6.35 | through hole 5 | A | shaft also 8 mm; flange 56.4-57.2 |
| NEMA 34 | 86 | 69.6 | 73 | 1.6 | 9,5-14 | through hole 5.5-6.5 | B | shaft depends on the model |
<!-- /tabella -->

Pilot hole in the bracket: nominal + 0.1–0.3 mm (check C). Motor length and shaft are not fixed by the size.

## Coordinate systems and performance

- ISO 9787: base, mechanical interface and tool (TCP) reference systems and names of the motions.
- ISO 9283: how to measure pose repeatability and accuracy. A repeatability figure without ISO 9283 cannot be compared.

Safety and CE marking: [machines and robots](../02-safety/machines-and-robots.md).
