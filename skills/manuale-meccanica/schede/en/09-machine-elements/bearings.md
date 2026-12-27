---
id: bearings
it: cuscinetti
title: Deep groove ball bearings: dimensions, life, seats
section: 09 Machine elements
standards: [ISO 15, ISO 281, ISO 76, ISO 492, ISO 5753-1]
keywords: [bearing, ball bearing, deep groove, 608, 6204, 6804, 61804, bearing life, L10, dynamic load rating, bearing seat, shaft tolerance for bearing, housing tolerance for bearing, 2RS, ZZ, shoulder, fillet radius, abutment]
data: [cuscinetti-radiali-sfere.csv, spallamenti-cuscinetti.csv]
check: A/B/C
sources: [F03, F14, F15, F19, F67, F68]
---
# Deep groove ball bearings

> In short: `python manuale.py bearing 6204` or `d=20`. The ring that rotates relative to the load: **tight** fit; the stationary ring: loose. The commercial 6804 is 61804.

Angular contact, roller, tapered, thrust and needle: [roller-thrust-bearings](roller-thrust-bearings.md). Bushings: [plain-bearings](plain-bearings.md).

## Series 60, 62, 63

<!-- tabella: cuscinetti-radiali-sfere.csv | designation=sigla; d=d_mm; D=D_mm; B=B_mm; C kN=C_kN; C0 kN=C0_kN | serie=60,62,63,60x,62x & d_mm<=50 -->
| designation | d | D | B | C kN | C0 kN |
|---|---|---|---|---|---|
| 623 | 3 | 10 | 4 | – | – |
| 604 | 4 | 12 | 4 | 0.806 | 0.28 |
| 624 | 4 | 13 | 5 | – | – |
| 625 | 5 | 16 | 5 | – | – |
| 626 | 6 | 19 | 6 | – | – |
| 607 | 7 | 19 | 6 | 2.34 | 0.95 |
| 627 | 7 | 22 | 7 | 3.45 | 1.37 |
| 608 | 8 | 22 | 7 | 3.45 | 1.37 |
| 628 | 8 | 24 | 8 | 3.9 | 1.66 |
| 609 | 9 | 24 | 7 | 3.9 | 1.66 |
| 629 | 9 | 26 | 8 | 4.75 | 1.96 |
| 6000 | 10 | 26 | 8 | 4.75 | 1.96 |
| 6200 | 10 | 30 | 9 | 5.4 | 2.36 |
| 6300 | 10 | 35 | 11 | 8.52 | 3.4 |
| 6001 | 12 | 28 | 8 | 5.4 | 2.36 |
| 6201 | 12 | 32 | 10 | 7.28 | 3.1 |
| 6301 | 12 | 37 | 12 | 10.1 | 4.15 |
| 6002 | 15 | 32 | 9 | 5.85 | 2.85 |
| 6202 | 15 | 35 | 11 | 8.06 | 3.75 |
| 6302 | 15 | 42 | 13 | 11.9 | 5.4 |
| 6003 | 17 | 35 | 10 | 6.37 | 3.25 |
| 6203 | 17 | 40 | 12 | 9.95 | 4.75 |
| 6303 | 17 | 47 | 14 | 14.3 | 6.55 |
| 6004 | 20 | 42 | 12 | 9.95 | 5 |
| 6204 | 20 | 47 | 14 | 13.5 | 6.55 |
| 6304 | 20 | 52 | 15 | 16.8 | 7.8 |
| 6005 | 25 | 47 | 12 | 11.9 | 6.55 |
| 6205 | 25 | 52 | 15 | 14.8 | 7.8 |
| 6305 | 25 | 62 | 17 | 23.4 | 11.6 |
| 6006 | 30 | 55 | 13 | 13.8 | 8.3 |
| 6206 | 30 | 62 | 16 | 20.3 | 11.2 |
| 6306 | 30 | 72 | 19 | 29.6 | 16 |
| 6007 | 35 | 62 | 14 | 16.8 | 10.2 |
| 6207 | 35 | 72 | 17 | 27 | 15.3 |
| 6307 | 35 | 80 | 21 | 35.1 | 19 |
| 6008 | 40 | 68 | 15 | 17.8 | 11.6 |
| 6208 | 40 | 80 | 18 | 32.5 | 19 |
| 6308 | 40 | 90 | 23 | 42.3 | 24 |
| 6009 | 45 | 75 | 16 | 22.1 | 14.6 |
| 6209 | 45 | 85 | 19 | 35.1 | 21.6 |
| 6309 | 45 | 100 | 25 | 55.3 | 31.5 |
| 6010 | 50 | 80 | 16 | 22.9 | 16 |
| 6210 | 50 | 90 | 20 | 37.1 | 23.2 |
| 6310 | 50 | 110 | 27 | 65 | 38 |
<!-- /tabella -->

## Thin series 618 (68xx) and 619 (69xx)

<!-- tabella: cuscinetti-radiali-sfere.csv | designation=sigla; commercial=sigla_alternativa; d=d_mm; D=D_mm; B=B_mm | serie=618,619 & d_mm<=50 -->
| designation | commercial | d | D | B |
|---|---|---|---|---|
| 618/4 | 684 | 4 | 9 | 2.5 |
| 619/4 | 694 | 4 | 11 | 4 |
| 618/5 | 685 | 5 | 11 | 3 |
| 619/5 | 695 | 5 | 13 | 4 |
| 618/6 | 686 | 6 | 13 | 3.5 |
| 619/6 | 696 | 6 | 15 | 5 |
| 618/7 | 687 | 7 | 14 | 3.5 |
| 619/7 | 697 | 7 | 17 | 5 |
| 618/8 | 688 | 8 | 16 | 4 |
| 619/8 | 698 | 8 | 19 | 6 |
| 618/9 | 689 | 9 | 17 | 4 |
| 619/9 | 699 | 9 | 20 | 6 |
| 61800 | 6800 | 10 | 19 | 5 |
| 61900 | 6900 | 10 | 22 | 6 |
| 61801 | 6801 | 12 | 21 | 5 |
| 61901 | 6901 | 12 | 24 | 6 |
| 61802 | 6802 | 15 | 24 | 5 |
| 61902 | 6902 | 15 | 28 | 7 |
| 61803 | 6803 | 17 | 26 | 5 |
| 61903 | 6903 | 17 | 30 | 7 |
| 61804 | 6804 | 20 | 32 | 7 |
| 61904 | 6904 | 20 | 37 | 9 |
| 61805 | 6805 | 25 | 37 | 7 |
| 61905 | 6905 | 25 | 42 | 9 |
| 61806 | 6806 | 30 | 42 | 7 |
| 61906 | 6906 | 30 | 47 | 9 |
| 61807 | 6807 | 35 | 47 | 7 |
| 61907 | 6907 | 35 | 55 | 10 |
| 61808 | 6808 | 40 | 52 | 7 |
| 61908 | 6908 | 40 | 62 | 12 |
| 61809 | 6809 | 45 | 58 | 7 |
| 61909 | 6909 | 45 | 68 | 12 |
| 61810 | 6810 | 50 | 65 | 7 |
| 61910 | 6910 | 50 | 72 | 12 |
<!-- /tabella -->

Dimensions are the same for every manufacturer (ISO 15, check A). C and C0 are typical values (check C, source F15): for 70 designations out of 74 the difference from the catalogue of a major brand is below 5 % on C; cheap brands declare less. Where the value is missing, and for the final calculation, use the manufacturer's catalogue. Up to d 120 in the CSV.

## Life (ISO 281)

Direct calculation: `python manuale.py calc life name=6204 Fr=1000 Fa=300 n=1500`.

- L10 = (C / P)³ million revolutions; in hours L10h = 10⁶ / (60·n) · (C / P)³.
- Equivalent load: P = Fr if Fa/Fr ≤ e; otherwise P = 0.56·Fr + Y·Fa (normal clearance).

| f0·Fa/C0 | 0.172 | 0.345 | 0.689 | 1.03 | 1.38 | 2.07 | 3.45 | 5.17 | 6.89 |
|---|---|---|---|---|---|---|---|---|---|
| e | 0.19 | 0.22 | 0.26 | 0.28 | 0.30 | 0.34 | 0.38 | 0.42 | 0.44 |
| Y | 2.30 | 1.99 | 1.71 | 1.55 | 1.45 | 1.31 | 1.15 | 1.04 | 1.00 |

f0 is in the catalogue; for d 25–30 it is 12–15 (F03 pages 257 and 273).

- Static: s0 = C0 / P0, P0 = 0.6·Fr + 0.5·Fa, never less than Fr (ISO 76).
- Bearing still or nearly so, as in robot joints: the static check matters, not life.

Example 6204, Fr = 1000 N, 1500 rpm: L10h = 10⁶/(60·1500) · (13.5/1)³ = 27 300 h.

ISO 281:2007 is under revision: the draft ISO/DIS 281 exists.

## Recommended seats (SKF, F03 pages 148 and 151)

| Case | Shaft | Housing |
|---|---|---|
| rotating inner ring, light load P ≤ 0.05 C | js5 (d ≤ 17), j6 (17–100) | H7 |
| rotating inner ring, normal load | js5 (≤ 10), j5 (10–17), k5 (17–100) | H7 |
| rotating outer ring, normal load | g6 or h6 | N7 |
| rotating outer ring, light load | g6 or h6 | M7 |

Values in mm: `python manuale.py fit 20 k5`. In workshop practice k6 instead of k5 is common: it reduces the internal clearance more, consider C3.

## Shoulders and fillets (DIN 5418, F67 and F68)

`python manuale.py cad bearing-seat 6204` works everything out for a designation. rs min is the bearing chamfer, column `rs_min_mm` of the CSV.

<!-- tabella: spallamenti-cuscinetti.csv | chamfer rs min=rs_min_mm; fillet ra max=ra_max_mm; shoulder height h min=h_min_mm -->
| chamfer rs min | fillet ra max | shoulder height h min |
|---|---|---|
| 0.15 | 0.15 | 0.7 |
| 0.2 | 0.2 | 0.9 |
| 0.3 | 0.3 | 1.2 |
| 0.6 | 0.6 | 2.1 |
| 1 | 1 | 2.8 |
| 1.1 | 1 | 3.5 |
| 1.5 | 1.5 | 4.5 |
| 2 | 2 | 5.5 |
| 2.1 | 2 | 6 |
| 3 | 2.5 | 7 |
| 4 | 3 | 8.5 |
<!-- /tabella -->

- Shaft: shoulder Ø ≥ d + 2·h. Housing: shoulder bore Ø ≤ D − 2·h.
- h is for series 60, 62 and 63; for the thin series 618, 619 and 160 it can be 0.2–1.1 mm less. NTN values differ by 0.5 mm at most.
- The fillet of the part must be smaller than the bearing chamfer, otherwise the ring does not seat.
- A much higher shoulder touches cage and shields and leaves no grip for a puller.

## Common suffixes

2Z or ZZ metal shields; 2RS, 2RSH contact seals (lower speed limit); C3 larger clearance; no suffix, open.

Clamping on the shaft: [lock nuts](lock-nuts.md), [circlips](circlips.md).
