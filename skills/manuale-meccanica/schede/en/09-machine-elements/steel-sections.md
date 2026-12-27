---
id: steel-sections
it: profilati
title: Steel sections IPE, HEA, HEB
section: 09 Machine elements
standards: [EN 10365, EN 10034]
keywords: [steel section, I beam, H beam, IPE, HEA, HEB, second moment of area, section modulus, weight per metre, beam properties, steel structure]
data: [profilati-ipe-hea-heb.csv]
check: A
sources: [F14, F15, F23]
---
# Steel sections IPE, HEA, HEB

> In short: `python manuale.py section IPE200`. y is the strong axis (bending in the plane of the web). HEA200 is 190 mm high, not 200.

Properties recalculated from the dimensions with root fillets and compared with published tables: maximum difference 0.05 % for IPE, 0.35 % for HEA and HEB (rounding).

## IPE

<!-- tabella: profilati-ipe-hea-heb.csv | section=sigla; h=h_mm; b=b_mm; tw=tw_mm; tf=tf_mm; r=r_mm; kg/m=massa_kg_m; A cm²=A_cm2; Iy cm⁴=Iy_cm4; Wy cm³=Wy_cm3; Iz cm⁴=Iz_cm4; Wz cm³=Wz_cm3 | sigla~^IPE -->
| section | h | b | tw | tf | r | kg/m | A cm² | Iy cm⁴ | Wy cm³ | Iz cm⁴ | Wz cm³ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| IPE80 | 80 | 46 | 3.8 | 5.2 | 5 | 6 | 7.6 | 80.1 | 20 | 8.5 | 3.7 |
| IPE100 | 100 | 55 | 4.1 | 5.7 | 7 | 8.1 | 10.3 | 171 | 34.2 | 15.9 | 5.8 |
| IPE120 | 120 | 64 | 4.4 | 6.3 | 7 | 10.4 | 13.2 | 317.8 | 53 | 27.7 | 8.6 |
| IPE140 | 140 | 73 | 4.7 | 6.9 | 7 | 12.9 | 16.4 | 541.2 | 77.3 | 44.9 | 12.3 |
| IPE160 | 160 | 82 | 5 | 7.4 | 9 | 15.8 | 20.1 | 869.3 | 108.7 | 68.3 | 16.7 |
| IPE180 | 180 | 91 | 5.3 | 8 | 9 | 18.8 | 23.9 | 1317 | 146.3 | 100.9 | 22.2 |
| IPE200 | 200 | 100 | 5.6 | 8.5 | 12 | 22.4 | 28.5 | 1943 | 194.3 | 142.4 | 28.5 |
| IPE220 | 220 | 110 | 5.9 | 9.2 | 12 | 26.2 | 33.4 | 2772 | 252 | 204.9 | 37.3 |
| IPE240 | 240 | 120 | 6.2 | 9.8 | 15 | 30.7 | 39.1 | 3892 | 324.3 | 283.6 | 47.3 |
| IPE270 | 270 | 135 | 6.6 | 10.2 | 15 | 36.1 | 45.9 | 5790 | 428.9 | 419.9 | 62.2 |
| IPE300 | 300 | 150 | 7.1 | 10.7 | 15 | 42.2 | 53.8 | 8356 | 557.1 | 603.8 | 80.5 |
| IPE330 | 330 | 160 | 7.5 | 11.5 | 18 | 49.1 | 62.6 | 11767 | 713.1 | 788.1 | 98.5 |
| IPE360 | 360 | 170 | 8 | 12.7 | 18 | 57.1 | 72.7 | 16266 | 903.6 | 1043 | 122.8 |
| IPE400 | 400 | 180 | 8.6 | 13.5 | 21 | 66.3 | 84.5 | 23128 | 1156 | 1318 | 146.4 |
| IPE450 | 450 | 190 | 9.4 | 14.6 | 21 | 77.6 | 98.8 | 33743 | 1500 | 1676 | 176.4 |
| IPE500 | 500 | 200 | 10.2 | 16 | 21 | 90.7 | 115.5 | 48199 | 1928 | 2142 | 214.2 |
| IPE550 | 550 | 210 | 11.1 | 17.2 | 24 | 105.5 | 134.4 | 67117 | 2441 | 2668 | 254.1 |
| IPE600 | 600 | 220 | 12 | 19 | 24 | 122.4 | 156 | 92083 | 3069 | 3387 | 307.9 |
<!-- /tabella -->

## HEA

<!-- tabella: profilati-ipe-hea-heb.csv | section=sigla; h=h_mm; b=b_mm; tw=tw_mm; tf=tf_mm; r=r_mm; kg/m=massa_kg_m; A cm²=A_cm2; Iy cm⁴=Iy_cm4; Wy cm³=Wy_cm3; Iz cm⁴=Iz_cm4; Wz cm³=Wz_cm3 | sigla~^HEA & h_mm<=300 -->
| section | h | b | tw | tf | r | kg/m | A cm² | Iy cm⁴ | Wy cm³ | Iz cm⁴ | Wz cm³ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| HEA100 | 96 | 100 | 5 | 8 | 12 | 16.7 | 21.2 | 349.2 | 72.8 | 133.8 | 26.8 |
| HEA120 | 114 | 120 | 5 | 8 | 12 | 19.9 | 25.3 | 606.2 | 106.3 | 230.9 | 38.5 |
| HEA140 | 133 | 140 | 5.5 | 8.5 | 12 | 24.7 | 31.4 | 1033 | 155.4 | 389.3 | 55.6 |
| HEA160 | 152 | 160 | 6 | 9 | 15 | 30.4 | 38.8 | 1673 | 220.1 | 615.6 | 76.9 |
| HEA180 | 171 | 180 | 6 | 9.5 | 15 | 35.5 | 45.3 | 2510 | 293.6 | 924.6 | 102.7 |
| HEA200 | 190 | 200 | 6.5 | 10 | 18 | 42.3 | 53.8 | 3692 | 388.6 | 1336 | 133.6 |
| HEA220 | 210 | 220 | 7 | 11 | 18 | 50.5 | 64.3 | 5410 | 515.2 | 1955 | 177.7 |
| HEA240 | 230 | 240 | 7.5 | 12 | 21 | 60.3 | 76.8 | 7763 | 675.1 | 2769 | 230.7 |
| HEA260 | 250 | 260 | 7.5 | 12.5 | 24 | 68.2 | 86.8 | 10455 | 836.4 | 3668 | 282.1 |
| HEA280 | 270 | 280 | 8 | 13 | 24 | 76.4 | 97.3 | 13673 | 1013 | 4763 | 340.2 |
| HEA300 | 290 | 300 | 8.5 | 14 | 27 | 88.3 | 112.5 | 18263 | 1260 | 6310 | 420.6 |
<!-- /tabella -->

## HEB

<!-- tabella: profilati-ipe-hea-heb.csv | section=sigla; h=h_mm; b=b_mm; tw=tw_mm; tf=tf_mm; r=r_mm; kg/m=massa_kg_m; A cm²=A_cm2; Iy cm⁴=Iy_cm4; Wy cm³=Wy_cm3; Iz cm⁴=Iz_cm4; Wz cm³=Wz_cm3 | sigla~^HEB & h_mm<=300 -->
| section | h | b | tw | tf | r | kg/m | A cm² | Iy cm⁴ | Wy cm³ | Iz cm⁴ | Wz cm³ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| HEB100 | 100 | 100 | 6 | 10 | 12 | 20.4 | 26 | 449.5 | 89.9 | 167.3 | 33.5 |
| HEB120 | 120 | 120 | 6.5 | 11 | 12 | 26.7 | 34 | 864.4 | 144.1 | 317.5 | 52.9 |
| HEB140 | 140 | 140 | 7 | 12 | 12 | 33.7 | 43 | 1509 | 215.6 | 549.7 | 78.5 |
| HEB160 | 160 | 160 | 8 | 13 | 15 | 42.6 | 54.3 | 2492 | 311.5 | 889.2 | 111.2 |
| HEB180 | 180 | 180 | 8.5 | 14 | 15 | 51.2 | 65.3 | 3831 | 425.7 | 1363 | 151.4 |
| HEB200 | 200 | 200 | 9 | 15 | 18 | 61.3 | 78.1 | 5696 | 569.6 | 2003 | 200.3 |
| HEB220 | 220 | 220 | 9.5 | 16 | 18 | 71.5 | 91 | 8091 | 735.5 | 2843 | 258.5 |
| HEB240 | 240 | 240 | 10 | 17 | 21 | 83.2 | 106 | 11259 | 938.3 | 3923 | 326.9 |
| HEB260 | 260 | 260 | 10 | 17.5 | 24 | 93 | 118.4 | 14919 | 1148 | 5135 | 395 |
| HEB280 | 280 | 280 | 10.5 | 18 | 24 | 103.1 | 131.4 | 19270 | 1376 | 6595 | 471 |
| HEB300 | 300 | 300 | 11 | 19 | 27 | 117 | 149.1 | 25166 | 1678 | 8563 | 570.9 |
<!-- /tabella -->

HEA and HEB up to 600 in the CSV. UPN, UPE, angles and hollow sections: [channels-angles](channels-angles.md). Any section: [section properties](../08-mechanics/section-properties.md).
