---
id: o-rings
it: o-ring
title: O-rings: grooves, squeeze, sizes
section: 09 Machine elements
standards: [ISO 3601-1, ISO 3601-2, ISO 3601-3]
keywords: [o-ring, seal, o-ring groove, gland, groove depth, squeeze, cross section, static seal, dynamic seal, extrusion gap, back-up ring, AS568, face seal, piston, rod, leak, oil, gasket]
data: [o-ring-cave.csv, o-ring-as568.csv]
check: A
sources: [F01, F19, F52, F53, F54]
---
# O-rings

> In short: `python manuale.py oring 20x2.5` prints groove and bottom diameters. With these grooves the cross section is squeezed by 16–30 % when static and 11–19 % when dynamic; fill the groove to 85 % at most.

## Grooves, mm

<!-- tabella: o-ring-cave.csv | cross section d2=d2_mm; static radial, depth=t_statica_mm; dynamic radial, depth=t_dinamica_mm; radial, width=b1_radiale_mm; axial, depth=h_assiale_mm; axial, width=b4_assiale_mm; max radius=r_max_mm -->
| cross section d2 | static radial, depth | dynamic radial, depth | radial, width | axial, depth | axial, width | max radius |
|---|---|---|---|---|---|---|
| 1 | 0.7 | – | 1.4 | 0.7 | 1.4 | 0.2 |
| 1.5 | 1.1 | 1.25 | 2 | 1.1 | 2.1 | 0.3 |
| 1.78 | 1.3 | 1.45 | 2.4 | 1.3 | 2.6 | 0.3 |
| 2 | 1.5 | 1.65 | 2.7 | 1.5 | 2.8 | 0.3 |
| 2.5 | 1.9 | 2.15 | 3.3 | 1.9 | 3.4 | 0.3 |
| 2.62 | 2 | 2.25 | 3.6 | 2 | 3.8 | 0.3 |
| 3 | 2.3 | 2.6 | 4 | 2.3 | 4 | 0.6 |
| 3.53 | 2.7 | 3.1 | 4.8 | 2.7 | 5 | 0.6 |
| 4 | 3.1 | 3.5 | 5.2 | 3.1 | 5.3 | 0.6 |
| 5 | 4 | 4.4 | 6.6 | 4 | 6.7 | 0.6 |
| 5.33 | 4.3 | 4.7 | 7.1 | 4.3 | 7.3 | 0.6 |
| 5.7 | 4.6 | 5 | 7.2 | 4.6 | 7.4 | 0.6 |
| 6 | 4.9 | 5.3 | 7.4 | 4.9 | 7.6 | 0.6 |
| 6.99 | 5.8 | 6.1 | 9.5 | 5.8 | 9.7 | 1 |
| 8 | 6.7 | 7.1 | 9.8 | 6.7 | 10 | 1 |
<!-- /tabella -->

- Depth measured from the sealed surface: it includes the gap between the parts. Trelleborg values (F52); ERIKS (F53) differs by 0.15 mm at most.
- Width +0.25 / 0. With a back-up ring add its thickness.
- ISO 3601-2 has a new 2025 edition, not compared here.

## Diameters

- Seal on a piston (groove in the inner part): groove bottom 2–5 % larger than d1. When static, manufacturers allow up to 6–8 %.
- Seal on a rod (groove in the bore): outside diameter of the O-ring, d1 + 2·d2, equal to or up to 3 % larger than the groove bottom.
- Axial with internal pressure: outside of the O-ring against the outer groove diameter. With external pressure or vacuum: d1 against the inner diameter.

## Squeeze and gap

| Use | Permitted squeeze of the cross section |
|---|---|
| dynamic radial | 6–27 % |
| static radial | 10–35 % |
| static axial | 13–36 % |

Maximum radial gap between the parts with 70 Shore A rubber, mm:

| Pressure | d2 up to 2 | 2–3 | 3–5 | 5–7 |
|---|---|---|---|---|
| 3.5 MPa | 0.08 | 0.09 | 0.10 | 0.13 |
| 7 MPa | 0.05 | 0.07 | 0.08 | 0.09 |
| 10.5 MPa | 0.03 | 0.04 | 0.05 | 0.07 |

Recommended fit H8/f7. Above 5 MPa (d1 over 50 mm) or 10 MPa (d1 under 50 mm) a back-up ring is needed.

## Surfaces and assembly

- Static: Ra 1.6 µm. Dynamic: sliding surface Ra 0.4, groove Ra 1.6.
- Lead-in chamfer 15–20° without sharp edges, at least 2.5 mm long for d2 1.78; 3 for 2.62; 3.5 for 3.53; 4.5 for 5.33; 5 for 6.99.
- Holes crossing the seal path: chamfer them, otherwise they cut the O-ring during assembly.

## AS568 numbers

The first digit tells the cross section: 0xx = 1.78 (from 004), 1xx = 2.62, 2xx = 3.53, 3xx = 5.33, 4xx = 6.99 mm. `python manuale.py oring 214` gives size and groove; the 349 numbers are in `dati/o-ring-as568.csv`.

Which rubber: [rubber](../06-materials/rubber-wood-glass.md).
