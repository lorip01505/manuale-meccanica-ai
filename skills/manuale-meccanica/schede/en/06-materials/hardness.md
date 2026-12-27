---
id: hardness
it: durezza
title: Steel hardness: HV, HB, HRC and tensile strength
section: 06 Materials
standards: [ISO 18265, ISO 6506-1, ISO 6507-1, ISO 6508-1]
keywords: [hardness, HRC, HB, HBW, HV, HRB, Rockwell, Brinell, Vickers, hardness conversion, HRC to HB, quenching, tensile strength from hardness]
data: [durezza-acciai.csv]
check: A
sources: [F01, F62, F63, F64]
---
# Steel hardness

> In short: `python manuale.py hardness 45 HRC` converts between HV, HB, HRB, HRC and tensile strength. Rule of thumb: Rm ≈ 3.2·HV ≈ 3.4·HB in MPa.

## Conversion (ISO 18265:2013, carbon and low-alloy steels)

<!-- tabella: durezza-acciai.csv | HV=HV; HB=HB; HRB=HRB; HRC=HRC; Rm MPa=Rm_MPa -->
| HV | HB | HRB | HRC | Rm MPa |
|---|---|---|---|---|
| 80 | 76 | – | – | 255 |
| 90 | 85.5 | 48 | – | 285 |
| 100 | 95 | 56.2 | – | 320 |
| 110 | 105 | 62.3 | – | 350 |
| 120 | 114 | 66.7 | – | 385 |
| 130 | 124 | 71.2 | – | 415 |
| 140 | 133 | 75 | – | 450 |
| 150 | 143 | 78.7 | – | 480 |
| 160 | 152 | 81.7 | – | 510 |
| 170 | 162 | 85 | – | 545 |
| 180 | 171 | 87.1 | – | 575 |
| 190 | 181 | 89.5 | – | 610 |
| 200 | 190 | 91.5 | – | 640 |
| 210 | 199 | 93.5 | – | 675 |
| 220 | 209 | 95 | – | 705 |
| 230 | 219 | 96.7 | – | 740 |
| 240 | 228 | 98.1 | 20.3 | 770 |
| 250 | 238 | 99.5 | 22.2 | 800 |
| 260 | 247 | – | 24 | 835 |
| 280 | 266 | – | 27.1 | 900 |
| 300 | 285 | – | 29.8 | 965 |
| 320 | 304 | – | 32.2 | 1030 |
| 340 | 323 | – | 34.4 | 1095 |
| 360 | 342 | – | 36.6 | 1155 |
| 380 | 361 | – | 38.8 | 1220 |
| 400 | 380 | – | 40.8 | 1290 |
| 420 | 399 | – | 42.7 | 1350 |
| 440 | 418 | – | 44.5 | 1420 |
| 460 | 437 | – | 46.1 | 1485 |
| 480 | 456 | – | 47.7 | 1555 |
| 500 | 475 | – | 49.1 | 1630 |
| 520 | 494 | – | 50.5 | 1700 |
| 540 | 513 | – | 51.7 | 1775 |
| 560 | 532 | – | 53 | 1845 |
| 580 | 551 | – | 54.1 | 1920 |
| 600 | 570 | – | 55.2 | 1995 |
| 620 | 589 | – | 56.3 | 2070 |
| 640 | 608 | – | 57.3 | 2145 |
| 660 | – | – | 58.3 | – |
| 680 | – | – | 59.2 | – |
| 700 | – | – | 60.1 | – |
| 720 | – | – | 61 | – |
| 740 | – | – | 61.8 | – |
| 760 | – | – | 62.5 | – |
| 780 | – | – | 63.3 | – |
| 800 | – | – | 64 | – |
| 840 | – | – | 65.3 | – |
| 880 | – | – | 66.4 | – |
| 940 | – | – | 68 | – |
<!-- /tabella -->

## Limits

- Approximate values: conversion does not replace the test. The one to Rm is the least reliable.
- Not valid for austenitic stainless, high-speed steels, cast irons, aluminium and case-hardened layers: they have other tables.
- HRC makes sense roughly from 20 to 68; below that use HRB, HB or HV. Rm is not tabulated above 650 HV.
- A thin hardened layer under the indenter gives a lower reading: use low loads in HV.

## Where you meet it

| Part | Usual hardness |
|---|---|
| screw 8.8 up to M16 | 250–320 HV |
| screw 12.9 | 385–435 HV |
| bearing rings | 58–65 HRC (check C) |
| hardened ISO 8734 dowel pins | 550–650 HV (check C) |
| normalised C45 steel | about 170–210 HB (check C) |

Screw values from the sheet [property classes](../09-machine-elements/property-classes.md).
