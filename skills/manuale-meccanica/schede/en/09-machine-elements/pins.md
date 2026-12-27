---
id: pins
it: spine
title: Dowel pins and spring pins
section: 09 Machine elements
standards: [ISO 8734, ISO 2338, ISO 8752, DIN 6325, DIN 1481]
keywords: [pin, dowel pin, parallel pin, spring pin, roll pin, locating pin, pin hole tolerance, pin shear, positioning]
data: [spine-elastiche-iso8752.csv]
check: A
sources: [F13, F25, F46]
---
# Pins

> In short: `python manuale.py pin 6`. To locate two parts use hardened ISO 8734 dowel pins in reamed H7 holes. The ISO 8752 spring pin only needs an H12 hole and holds, but locates less precisely.

## Dowel pins

| Standard | Type | Tolerance d |
|---|---|---|
| ISO 8734 (DIN 6325, UNI 6364) | hardened and ground | m6 |
| ISO 2338 (DIN 7, UNI 1707) | not hardened | m6 or h8 |

Usual ISO 8734 diameters: 1 – 1.5 – 2 – 2.5 – 3 – 4 – 5 – 6 – 8 – 10 – 12 – 16 – 20 mm.

Usual mounting (check C): H7 hole, through or vented; two pins as far apart as possible; never three. If the part is often removed, one of the two plates with F7 or G7 holes. Two precise pins need holes machined together, or one round and one relieved pin.

## Spring pins ISO 8752 (heavy duty), mm

Hole = nominal diameter, tolerance H12. Guaranteed minimum shear on two planes, steel.

<!-- tabella: spine-elastiche-iso8752.csv | nominal d=d_nominale_mm; free d1 min=d1_min_mm; free d1 max=d1_max_mm; s=s_mm; double shear kN=taglio_doppio_min_kN -->
| nominal d | free d1 min | free d1 max | s | double shear kN |
|---|---|---|---|---|
| 1 | 1.2 | 1.3 | 0.2 | 0.7 |
| 1.5 | 1.7 | 1.8 | 0.3 | 1.58 |
| 2 | 2.3 | 2.4 | 0.4 | 2.82 |
| 2.5 | 2.8 | 2.9 | 0.5 | 4.38 |
| 3 | 3.3 | 3.5 | 0.6 | 6.32 |
| 3.5 | 3.8 | 4 | 0.75 | 9.06 |
| 4 | 4.4 | 4.6 | 0.8 | 11.24 |
| 5 | 5.4 | 5.6 | 1 | 17.54 |
| 6 | 6.4 | 6.7 | 1.2 | 26.04 |
| 8 | 8.5 | 8.8 | 1.5 | 42.76 |
| 10 | 10.5 | 10.8 | 2 | 70.16 |
| 12 | 12.5 | 12.8 | 2.5 | 104.1 |
| 14 | 14.5 | 14.8 | 3 | 144.7 |
| 16 | 16.5 | 16.8 | 3 | 171 |
| 20 | 20.5 | 20.9 | 4 | 280.6 |
<!-- /tabella -->

- On a single shear plane the value halves. With dynamic loads apply a safety factor.
- Orient the slot along the load direction or as the manufacturer prescribes, not at random.
