---
id: roller-thrust-bearings
it: cuscinetti-rulli
title: Angular contact, roller, tapered, thrust and needle bearings
section: 09 Machine elements
standards: [ISO 15, ISO 355, ISO 104, ISO 281, ISO 76, ISO 3245]
keywords: [roller bearing, tapered roller bearing, cylindrical roller bearing, angular contact bearing, thrust bearing, needle bearing, drawn cup, self-aligning, spherical roller bearing, 30206, NU206, 7206, 51106, HK1612, back-to-back, face-to-face, preload, axial and radial load together, heavy load, paired bearings, needles]
data: [cuscinetti-altri.csv]
check: A/C
sources: [F67, F81, F82]
---
# Angular contact, roller, tapered and thrust bearings

> In short: `python manuale.py bearing 30206`. Angular contact ball and tapered roller bearings carry radial and axial load together, NU cylindrical and needle bearings radial only, thrust bearings axial only.

Deep groove ball bearings are in the sheet [bearings](bearings.md).

## Which type

| Type | Designations | Radial | Axial | Misalignment |
|---|---|---|---|---|
| angular contact ball 40° | 72..B, 73..B | good | good, one direction | 2' |
| double row angular contact | 32.., 33.. | good | good, both directions | 2' |
| self-aligning ball | 12.., 13.., 22.. | medium | small | 1.5–3° |
| cylindrical roller NU | NU2.., NU3.., NU22.. | very good | none: lets the shaft expand | 3–4' |
| tapered roller | 302.., 303.., 320..X, 322.., 323.. | very good | very good, one direction | 2–4' |
| spherical roller | 222.. | highest | medium, both directions | 1–2° |
| thrust ball | 511.., 512.., 513.. | none | good, one direction | 0 |
| needle | HK, NA49, AXK | good in little space (AXK: axial only) | none (HK, NA49) | 1–2' |

## Sizes up to d 40, mm

B is the total width: T for tapered bearings, height H for thrust bearings. C and C0 are typical values, the lowest among the catalogues compared (check C). Other diameters: `bearing <name>` or `table roller-bearings 30`.

<!-- tabella: cuscinetti-altri.csv | name=sigla; d=d_mm; D=D_mm; B=B_mm; C kN=C_kN; C0 kN=C0_kN; e=e; Y=Y2; Y0=Y0 | d_mm<=40 & tipo=obliquo a sfere 40°,rulli conici -->
| name | d | D | B | C kN | C0 kN | e | Y | Y0 |
|---|---|---|---|---|---|---|---|---|
| 7200B | 10 | 30 | 9 | 5.5 | 2.5 | 1.14 | 0.57 | 0.26 |
| 7201B | 12 | 32 | 10 | 7.7 | 3.6 | 1.14 | 0.57 | 0.26 |
| 7202B | 15 | 35 | 11 | 7.4 | 3.9 | 1.14 | 0.57 | 0.26 |
| 7203B | 17 | 40 | 12 | 11 | 6.1 | 1.14 | 0.57 | 0.26 |
| 7204B | 20 | 47 | 14 | 14 | 7.7 | 1.14 | 0.57 | 0.26 |
| 7205B | 25 | 52 | 15 | 15 | 9.4 | 1.14 | 0.57 | 0.26 |
| 7206B | 30 | 62 | 16 | 20 | 13 | 1.14 | 0.57 | 0.26 |
| 7207B | 35 | 72 | 17 | 28 | 18 | 1.14 | 0.57 | 0.26 |
| 7208B | 40 | 80 | 18 | 32 | 23 | 1.14 | 0.57 | 0.26 |
| 7300B | 10 | 35 | 11 | 10 | 4.6 | 1.14 | 0.57 | 0.26 |
| 7301B | 12 | 37 | 12 | 11 | 4.9 | 1.14 | 0.57 | 0.26 |
| 7302B | 15 | 42 | 13 | 12 | 6.5 | 1.14 | 0.57 | 0.26 |
| 7303B | 17 | 47 | 14 | 14 | 8 | 1.14 | 0.57 | 0.26 |
| 7304B | 20 | 52 | 15 | 17 | 9.6 | 1.14 | 0.57 | 0.26 |
| 7305B | 25 | 62 | 17 | 24 | 14 | 1.14 | 0.57 | 0.26 |
| 7306B | 30 | 72 | 19 | 29 | 19 | 1.14 | 0.57 | 0.26 |
| 7307B | 35 | 80 | 21 | 36 | 24 | 1.14 | 0.57 | 0.26 |
| 7308B | 40 | 90 | 23 | 44 | 30 | 1.14 | 0.57 | 0.26 |
| 30203 | 17 | 40 | 13.25 | 18 | 19 | 0.35 | 1.74 | 0.96 |
| 30204 | 20 | 47 | 15.25 | 25 | 26 | 0.35 | 1.74 | 0.96 |
| 30205 | 25 | 52 | 16.25 | 30 | 32 | 0.37 | 1.6 | 0.88 |
| 30206 | 30 | 62 | 17.25 | 40 | 45 | 0.37 | 1.6 | 0.88 |
| 30207 | 35 | 72 | 18.25 | 50 | 54 | 0.37 | 1.6 | 0.88 |
| 30208 | 40 | 80 | 19.75 | 57 | 62 | 0.37 | 1.6 | 0.88 |
| 30302 | 15 | 42 | 14.25 | 21 | 19 | 0.29 | 2.11 | 1.16 |
| 30303 | 17 | 47 | 15.25 | 26 | 24 | 0.29 | 2.11 | 1.16 |
| 30304 | 20 | 52 | 16.25 | 32 | 32 | 0.3 | 2 | 1.1 |
| 30305 | 25 | 62 | 18.25 | 43 | 43 | 0.3 | 2 | 1.1 |
| 30306 | 30 | 72 | 20.75 | 52 | 51 | 0.31 | 1.9 | 1.05 |
| 30307 | 35 | 80 | 22.75 | 71 | 72 | 0.31 | 1.9 | 1.05 |
| 30308 | 40 | 90 | 25.25 | 83 | 91 | 0.35 | 1.74 | 0.96 |
| 32004X | 20 | 42 | 15 | 26 | 27 | 0.37 | 1.6 | 0.88 |
| 32005X | 25 | 47 | 15 | 26 | 33 | 0.43 | 1.39 | 0.77 |
| 32006X | 30 | 55 | 17 | 34 | 45 | 0.43 | 1.39 | 0.77 |
| 32007X | 35 | 62 | 18 | 35 | 52 | 0.45 | 1.32 | 0.73 |
| 32008X | 40 | 68 | 19 | 48 | 65 | 0.38 | 1.58 | 0.87 |
| 32206 | 30 | 62 | 21.25 | 49 | 61 | 0.37 | 1.6 | 0.88 |
| 32207 | 35 | 72 | 24.25 | 66 | 77 | 0.37 | 1.6 | 0.88 |
| 32208 | 40 | 80 | 24.75 | 66 | 79 | 0.37 | 1.6 | 0.88 |
| 32304 | 20 | 52 | 22.25 | 42 | 47 | 0.3 | 2 | 1.1 |
| 32305 | 25 | 62 | 25.25 | 58 | 60 | 0.3 | 2 | 1.1 |
| 32306 | 30 | 72 | 28.75 | 75 | 82 | 0.31 | 1.9 | 1.05 |
| 32307 | 35 | 80 | 32.75 | 95 | 100 | 0.31 | 1.9 | 1.05 |
| 32308 | 40 | 90 | 35.25 | 100 | 120 | 0.35 | 1.74 | 0.96 |
<!-- /tabella -->

<!-- tabella: cuscinetti-altri.csv | name=sigla; d=d_mm; D=D_mm; B=B_mm; C kN=C_kN; C0 kN=C0_kN | d_mm<=40 & tipo=rulli cilindrici,assiale a sfere,obliquo a due corone -->
| name | d | D | B | C kN | C0 kN |
|---|---|---|---|---|---|
| 3200 | 10 | 30 | 14.3 | 7.1 | 3.9 |
| 3201 | 12 | 32 | 15.9 | 10 | 5.8 |
| 3202 | 15 | 35 | 15.9 | 11 | 7 |
| 3203 | 17 | 40 | 17.5 | 14 | 9 |
| 3204 | 20 | 47 | 20.6 | 19 | 12 |
| 3205 | 25 | 52 | 20.6 | 21 | 14 |
| 3206 | 30 | 62 | 23.8 | 29 | 21 |
| 3207 | 35 | 72 | 27 | 39 | 28 |
| 3208 | 40 | 80 | 30.2 | 44 | 33 |
| 3302 | 15 | 42 | 19 | 17 | 10 |
| 3303 | 17 | 47 | 22.2 | 21 | 12 |
| 3304 | 20 | 52 | 22.2 | 24 | 15 |
| 3305 | 25 | 62 | 25.4 | 32 | 20 |
| 3306 | 30 | 72 | 30.2 | 40 | 28 |
| 3307 | 35 | 80 | 34.9 | 51 | 36 |
| 3308 | 40 | 90 | 36.5 | 56 | 41 |
| NU204 | 20 | 47 | 14 | 27 | 24 |
| NU205 | 25 | 52 | 15 | 29 | 27 |
| NU206 | 30 | 62 | 16 | 39 | 37 |
| NU207 | 35 | 72 | 17 | 1.7 | 50 |
| NU208 | 40 | 80 | 18 | 48 | 43 |
| NU304 | 20 | 52 | 15 | 31 | 26 |
| NU305 | 25 | 62 | 17 | 41 | 37 |
| NU306 | 30 | 72 | 19 | 51 | 48 |
| NU307 | 35 | 80 | 21 | 66 | 65 |
| NU308 | 40 | 90 | 23 | 65 | 57 |
| NU2204 | 20 | 47 | 18 | 32 | 31 |
| NU2205 | 25 | 52 | 18 | 34 | 34 |
| NU2206 | 30 | 62 | 20 | 49 | 50 |
| NU2207 | 35 | 72 | 23 | 2.9 | 65 |
| NU2208 | 40 | 80 | 23 | 64 | 62 |
| 51104 | 20 | 35 | 10 | 14 | 24 |
| 51105 | 25 | 42 | 11 | 15 | 30 |
| 51106 | 30 | 47 | 11 | 18 | 39 |
| 51107 | 35 | 52 | 12 | 19 | 44 |
| 51108 | 40 | 60 | 13 | 26 | 62 |
| 51200 | 10 | 26 | 11 | 12 | 17 |
| 51201 | 12 | 28 | 11 | 13 | 19 |
| 51202 | 15 | 32 | 12 | 16 | 24 |
| 51203 | 17 | 35 | 12 | 17 | 27 |
| 51204 | 20 | 40 | 14 | 22 | 37 |
| 51205 | 25 | 47 | 15 | 27 | 50 |
| 51206 | 30 | 52 | 16 | 28 | 54 |
| 51207 | 35 | 62 | 18 | 38 | 78 |
| 51208 | 40 | 68 | 19 | 46 | 98 |
| 51305 | 25 | 52 | 18 | 35 | 61 |
| 51306 | 30 | 60 | 21 | 42 | 78 |
| 51307 | 35 | 68 | 24 | 55 | 100 |
| 51308 | 40 | 78 | 26 | 68 | 130 |
<!-- /tabella -->

## Equivalent load and life

Direct calculation: `python manuale.py calc life name=30206 Fr=3000 Fa=1500 n=1000`.

- L10 = (C/P)^p million revolutions: p = 3 for balls, p = 10/3 for rollers.

| Type | Fa/Fr ≤ e | Fa/Fr > e | static P0 |
|---|---|---|---|
| angular contact 40° | P = Fr | P = 0.35·Fr + 0.57·Fa; e = 1.14 | 0.5·Fr + 0.26·Fa |
| double row 30° | P = Fr + 0.78·Fa | P = 0.63·Fr + 1.24·Fa; e = 0.80 | Fr + 0.66·Fa |
| tapered roller | P = Fr | P = 0.4·Fr + Y·Fa | 0.5·Fr + Y0·Fa |
| self-aligning ball | P = Fr + Y1·Fa | P = 0.65·Fr + Y2·Fa | Fr + Y0·Fa |
| spherical roller | P = Fr + Y1·Fa | P = 0.67·Fr + Y2·Fa | Fr + Y0·Fa |
| thrust ball | – | P = Fa | Fa |

P0 is never less than Fr. An angular contact or tapered bearing loaded only radially creates its own axial thrust: Fr/(2·Y) for tapered, 1.14·Fr for 40° angular contact. This is why they are mounted in pairs, and the thrust of one must be added to the other.

## Paired mounting

| Arrangement | Effect |
|---|---|
| back-to-back (O, DB) | stiff against moments: hubs, arms, robot joints; shaft expansion loosens it |
| face-to-face (X, DF) | tolerates misalignment; shaft expansion tightens it |
| tandem (DT) | axial load shared, one direction only |

- On two supports: one fixed axially, the other free (NU, or a ball bearing with a sliding outer ring).
- Light preload: 1–2 % of C; more preload gives stiffness but costs life (check C).
- Fits for rollers with rotating inner ring and normal load: shaft k5 up to 40 mm, m5 up to 100, m6 up to 140; housing H7. Needle HK: housing N7, hardened shaft h6.

Sizes for CAD: `python manuale.py cad bearing-seat 30206`.

Preload and clamping: [lock nuts](lock-nuts.md).
