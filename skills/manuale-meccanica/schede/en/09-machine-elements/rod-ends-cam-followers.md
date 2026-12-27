---
id: rod-ends-cam-followers
it: snodi-perni-folli
title: Rod ends and cam followers: sizes, mounting, adjustment
section: 09 Machine elements
standards: [ISO 12240-4]
keywords: [rod end, heim joint, ball joint, spherical bearing, adjustable rod, tie rod, cam follower, track roller, stud type roller, KR22, guide roller, misalignment, ISO 12240]
data: [snodi-iso12240-4.csv, perni-folli.csv]
check: B
sources: [F163, F164, F00]
---
# Rod ends and cam followers

> In short: a rod end joins a rod that must also tilt (about 13°) and is adjusted by its thread; a cam follower is a sturdy roller already mounted on a stud, for cams and guides.

## Rod ends series K, mm

<!-- tabella: snodi-iso12240-4.csv | bore d=d_mm; thread=filetto; ball B=B_mm; head C1=C1_mm; head Ø=testa_mm; female h=h_femmina_mm; male h=h_maschio_mm; male thread=filetto_maschio_mm; wrench=chiave_mm; tilt °=inclinazione_gradi -->
| bore d | thread | ball B | head C1 | head Ø | female h | male h | male thread | wrench | tilt ° |
|---|---|---|---|---|---|---|---|---|---|
| 5 | M5 | 8 | 6 | 18 | 27 | 33 | 20 | 9 | 13 |
| 6 | M6 | 9 | 6.75 | 20 | 30 | 36 | 22 | 11 | 13 |
| 8 | M8 | 12 | 9 | 24 | 36 | 42 | 25 | 14 | 14 |
| 10 | M10 | 14 | 10.5 | 28 | 43 | 48 | 29 | 17 | 13 |
| 12 | M12 | 16 | 12 | 32 | 50 | 54 | 33 | 19 | 13 |
| 14 | M14 | 19 | 13.5 | 36 | 57 | 60 | 36 | 22 | 16 |
| 16 | M16 | 21 | 15 | 42 | 64 | 66 | 40 | 22 | 15 |
| 20 | M20x1.5 | 25 | 18 | 50 | 77 | 78 | 47 | 30 | 14 |
<!-- /tabella -->

h = from ball centre to end. CAD dimensions: `python manuale.py cad rod-end 8`

- Adjustable rod: one rod end with right-hand and one with left-hand thread; turning the rod makes it longer or shorter. One lock nut each side.
- Screw in at least 1.5 times the diameter. A sight hole in the rod shows whether the thread goes in far enough.
- It works well pulled or pushed along its axis; a side load pulls it out. Mount it in a fork, not overhung.
- Capacity depends on the maker: a steel M8 with PTFE carries about 10 kN static and much less when moving.
- In a robot arm the play of the rod end adds up: for precision use preloaded versions or bearings.

## Cam followers KR, mm

<!-- tabella: perni-folli.csv | type=sigla; roller Ø=D_mm; roller C=C_mm; stud Ø=perno_mm; total B=B_mm; stud length=gambo_mm; thread=filetto; contact face Ø min=appoggio_mm; torque N·m=coppia_Nm -->
| type | roller Ø | roller C | stud Ø | total B | stud length | thread | contact face Ø min | torque N·m |
|---|---|---|---|---|---|---|---|---|
| KR16 | 16 | 11 | 6 | 28 | 16 | M6 | 12.5 | 3 |
| KR19 | 19 | 11 | 8 | 32 | 20 | M8 | 15 | 8 |
| KR22 | 22 | 12 | 10 | 36 | 23 | M10x1 | 17.5 | 15 |
| KR26 | 26 | 12 | 10 | 36 | 23 | M10x1 | 17.5 | 15 |
| KR30 | 30 | 14 | 12 | 40 | 25 | M12x1.5 | 23 | 22 |
| KR32 | 32 | 14 | 12 | 40 | 25 | M12x1.5 | 23 | 22 |
| KR35 | 35 | 18 | 16 | 52 | 32.5 | M16x1.5 | 27.6 | 58 |
| KR40 | 40 | 20 | 18 | 58 | 36.5 | M18x1.5 | 31.5 | 87 |
| KR47 | 47 | 24 | 20 | 66 | 40.5 | M20x1.5 | 36.5 | 120 |
<!-- /tabella -->

CAD dimensions, with the right plate thickness: `python manuale.py cad cam-follower KR22`

- Hole H7, flat contact face at least as wide as in the table, nut at the stated torque.
- KR22 and KR26 have thread M10 × 1 (SKF) or M10 × 1.25 (NTN): check before ordering the nut.
- Crowned roller for tracks that are not perfectly parallel; eccentric version (KRE) to remove play against the guide.
- Hard track: a hardened roller marks mild steel. Check the pressure with [Hertz](../08-mechanics/hertz-contact.md).
- An ordinary ball bearing is not a cam follower: its outer ring is thin and goes oval under a concentrated load.
