---
id: steels
it: acciai
title: Structural, heat-treatable and stainless steels
section: 06 Materials
standards: [EN 10025-2, ISO 683-1, ISO 683-2, EN 10083-2, EN 10083-3, EN 10088-3, EN 10027-1, EN 10277, EN 10346]
keywords: [steel, S235, S275, S355, C45, 42CrMo4, 4140, 1045, 39NiCrMo3, stainless, 304, 316, yield strength, tensile strength, quenched and tempered, cold drawn, mechanical properties of steel, free-cutting steel, 11SMn30, free machining steel, galvanised sheet, zinc coated sheet, DX51D, S250GD, Z275]
data: [materiali-metallici.csv]
check: A/B
sources: [F04, F05, F06, F07, F15, F185]
---
# Steels

> In short: yield and tensile strength **drop with thickness**: pick the row of the size at heat treatment, not of the finished part. `python manuale.py material 42CrMo4` prints every row.

## Rolled structural steels (EN 10025-2)

<!-- tabella: materiali-metallici.csv | steel=materiale; number=numero; over mm=oltre_mm; up to mm=fino_mm; Rm MPa min=Rm_min_MPa; max=Rm_max_MPa; ReH min=Re_min_MPa; A % min=A_min_pct; check=verifica | norma=EN 10025-2 -->
| steel | number | over mm | up to mm | Rm MPa min | max | ReH min | A % min | check |
|---|---|---|---|---|---|---|---|---|
| S235JR | 1.0038 | 0 | 16 | 360 | 510 | 235 | 26 | A |
| S235JR | 1.0038 | 16 | 40 | 360 | 510 | 225 | 26 | A |
| S235JR | 1.0038 | 40 | 63 | 360 | 510 | 215 | – | A |
| S235JR | 1.0038 | 63 | 80 | 360 | 510 | 215 | – | A |
| S235JR | 1.0038 | 80 | 100 | 360 | 510 | 215 | – | A |
| S275JR | 1.0044 | 0 | 16 | 410 | 560 | 275 | 23 | A |
| S275JR | 1.0044 | 16 | 40 | 410 | 560 | 265 | 23 | A |
| S275JR | 1.0044 | 40 | 63 | 410 | 560 | 255 | – | A |
| S275JR | 1.0044 | 63 | 80 | 410 | 560 | 245 | – | A |
| S275JR | 1.0044 | 80 | 100 | 410 | 560 | 235 | – | A |
| S355J2 | 1.0577 | 0 | 16 | 470 | 630 | 355 | 22 | A |
| S355J2 | 1.0577 | 16 | 40 | 470 | 630 | 345 | 22 | A |
| S355J2 | 1.0577 | 40 | 63 | 470 | 630 | 335 | – | A |
| S355J2 | 1.0577 | 63 | 80 | 470 | 630 | 325 | – | A |
| S355J2 | 1.0577 | 80 | 100 | 470 | 630 | 315 | – | A |
<!-- /tabella -->

## Heat-treatable steels

<!-- tabella: materiali-metallici.csv | steel=materiale; condition=stato; over mm=oltre_mm; up to mm=fino_mm; Rm MPa min=Rm_min_MPa; max=Rm_max_MPa; Re min=Re_min_MPa; A % min=A_min_pct; HB=HB; check=verifica | materiale=C45E,42CrMo4,39NiCrMo3 -->
| steel | condition | over mm | up to mm | Rm MPa min | max | Re min | A % min | HB | check |
|---|---|---|---|---|---|---|---|---|---|
| C45E | +N normalised | 0 | 16 | 620 | – | 340 | 14 | 190 | B |
| C45E | +N normalised | 16 | 100 | 580 | – | 305 | 16 | 172 | B |
| C45E | +N normalised | 100 | 250 | 560 | – | 275 | 16 | 162 | B |
| C45E | +QT quenched and tempered | 0 | 16 | 700 | 850 | 490 | 14 | 213-253 | A |
| C45E | +QT quenched and tempered | 16 | 40 | 650 | 800 | 430 | 16 | 200-240 | A |
| C45E | +QT quenched and tempered | 40 | 100 | 630 | 780 | 370 | 17 | 192-232 | A |
| C45E | +C cold drawn | 5 | 10 | 750 | 1050 | 565 | 5 | – | B |
| C45E | +C cold drawn | 10 | 16 | 710 | 1030 | 500 | 6 | – | B |
| C45E | +C cold drawn | 16 | 40 | 650 | 1000 | 410 | 7 | – | B |
| C45E | +C cold drawn | 40 | 63 | 630 | 900 | 360 | 8 | – | B |
| C45E | +C cold drawn | 63 | 100 | 580 | 850 | 310 | 8 | – | B |
| 42CrMo4 | +QT quenched and tempered | 0 | 16 | 1100 | 1300 | 900 | 10 | 331-380 | A |
| 42CrMo4 | +QT quenched and tempered | 16 | 40 | 1000 | 1200 | 750 | 11 | 298-359 | A |
| 42CrMo4 | +QT quenched and tempered | 40 | 100 | 900 | 1100 | 650 | 12 | 271-331 | A |
| 42CrMo4 | +QT quenched and tempered | 100 | 160 | 800 | 950 | 550 | 13 | 240-286 | A |
| 42CrMo4 | +QT quenched and tempered | 160 | 250 | 750 | 900 | 500 | 14 | 225-271 | A |
| 39NiCrMo3 | +QT quenched and tempered | 0 | 16 | 980 | 1180 | 785 | 11 | 295-354 | B |
| 39NiCrMo3 | +QT quenched and tempered | 16 | 40 | 930 | 1130 | 735 | 11 | 278-339 | B |
| 39NiCrMo3 | +QT quenched and tempered | 40 | 100 | 880 | 1080 | 685 | 12 | 263-327 | B |
| 39NiCrMo3 | +QT quenched and tempered | 100 | 160 | 830 | 980 | 635 | 12 | 249-295 | B |
| 39NiCrMo3 | +QT quenched and tempered | 160 | 250 | 740 | 880 | 540 | 13 | 224-263 | B |
<!-- /tabella -->

## Austenitic stainless, bars up to 160 mm (EN 10088-3)

<!-- tabella: materiali-metallici.csv | steel=materiale; number=numero; Rm MPa min=Rm_min_MPa; max=Rm_max_MPa; Rp0.2 min=Re_min_MPa; A % min=A_min_pct; check=verifica | norma=EN 10088-3 -->
| steel | number | Rm MPa min | max | Rp0.2 min | A % min | check |
|---|---|---|---|---|---|---|
| X5CrNi18-10 (AISI 304) | 1.4301 | 500 | 700 | 190 | 45 | B |
| X2CrNi18-9 (AISI 304L) | 1.4307 | 500 | 700 | 175 | 45 | B |
| X8CrNiS18-9 (AISI 303) | 1.4305 | 500 | 750 | 190 | 35 | B |
| X2CrNiMo17-12-2 (AISI 316L) | 1.4404 | 500 | 700 | 200 | 40 | B |
| X6CrNiMoTi17-12-2 (AISI 316Ti) | 1.4571 | 500 | 700 | 200 | 40 | B |
<!-- /tabella -->

Cold drawn stainless bars are stronger: use the certificate.

## Free-cutting steels (EN 10277)

Cold drawn 11SMn30+C (11SMnPb30 the same, with lead):

| Ø mm | 5–10 | 10–16 | 16–40 | 40–63 | 63–100 |
|---|---|---|---|---|---|
| Rp0.2 min MPa | 440 | 410 | 375 | 305 | 245 |
| Rm MPa | 510–810 | 490–760 | 460–710 | 400–650 | 360–630 |

Sulphur (0.27–0.33 %) breaks the chip: excellent for turned series parts. **Do not weld it** and do not use it with shocks or fatigue.

## Hot-dip galvanised sheet (EN 10346)

| Steel | Re MPa | Rm MPa | A80 % | Use |
|---|---|---|---|---|
| DX51D | – | 270–500 | 22 | bending, profiles, ducts |
| DX53D | 140–260 | 270–380 | 30 | deep drawing |
| S250GD | 250 | 330 | 19 | light structures |
| S350GD | 350 | 420 | 16 | light structures, more load |

Zinc per side: Z100 7 µm, Z140 10 µm, Z275 20 µm. When welded the zinc evaporates: remove the layer in that area and extract the fumes.

## Reading the designation (EN 10027-1)

| Designation | Meaning |
|---|---|
| S355J2 | S = structural, 355 = minimum ReH in MPa up to 16 mm, J2 = 27 J at −20 °C (JR at +20 °C, J0 at 0 °C) |
| C45 | 0.45 % average carbon |
| 42CrMo4 | 0.42 % C; final numbers divided by 4 (Cr Co Mn Ni Si W) or by 10 (Al Cu Mo Ti V…): Cr about 1 % |
| X5CrNi18-10 | X = high alloy: 0.05 % C, 18 % Cr, 10 % Ni |

## Cross reference

| EN | Old UNI | AISI |
|---|---|---|
| S235 | Fe 360 | – |
| S275 | Fe 430 | – |
| S355 | Fe 510 | – |
| C45 | C45 | 1045 |
| 42CrMo4 | 42CrMo4 | 4140 |
| 39NiCrMo3 | 39NiCrMo3 | 9840 |
| 1.4301 / 1.4307 | X5CrNi18-10 / X2CrNi18-11 | 304 / 304L |
| 1.4404 / 1.4571 | X2CrNiMo17-12-2 / X6CrNiMoTi17-12-2 | 316L / 316Ti |

AISI equivalents of the heat-treatable steels come from the Lucefin sheets (F04). Equivalent designations do not guarantee the same limits.

## Quick choice (guide, check C)

- Welded frames: S235JR, S275JR, S355J2.
- Ordinary shafts, pins, keys: C45.
- Highly stressed shafts: 42CrMo4; large sections: 39NiCrMo3.
- Corrosion: 1.4301; turning without welding: 1.4305; chlorides: 1.4404.
