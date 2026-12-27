---
id: machined-details
it: particolari-lavorazione
title: Machined details: undercuts, centre holes, knurls, tapers, T-slots, edges
section: 05 Drawing and design
standards: [DIN 509, DIN 332-1, DIN 332-2, ISO 6411, ISO 13444, DIN 82, ISO 1119, ISO 3040, ISO 296, ISO 299, ISO 13715, DIN 250]
keywords: [undercut, relief groove, DIN 509, centre hole, center hole, DIN 332, knurling, knurl, taper, Morse taper, slope, T-slot, chamfer, fillet radius, edge, burr, ISO 13715, grinding relief, groove near the shoulder, break the edges, rough grip, hole in the shaft end]
data: [gole-scarico-din509.csv, fori-centro-din332.csv, fori-centro-filettati-din332.csv, coni-morse.csv, cave-t-iso299.csv]
check: A/B
sources: [F145, F146, F147, F148, F149]
---
# Machined details

> In short: every detail has a standard size and a designation: draw the size in CAD, write the code on the drawing. Ready dimensions: `python manuale.py cad undercut 40, centre-hole M8, knurl 30 RGE 1, t-slot M8, morse-taper 3`.

## Undercuts (DIN 509)

They are needed where grinding goes up to the shoulder and where a part must sit against it. Form E: on the cylinder only. Form F: on the shoulder too, the usual one for bearings.

<!-- tabella: gole-scarico-din509.csv | r x t1=sigla; width f=f_mm; height g=g_mm; t2 on the shoulder=t2_mm; above Ø=albero_oltre_mm; up to Ø=albero_fino_mm; load=carico; series=serie -->
| r x t1 | width f | height g | t2 on the shoulder | above Ø | up to Ø | load | series |
|---|---|---|---|---|---|---|---|
| 0.4x0.2 | 2 | 1.1 | 0.1 | 3 | 18 | normal | 1 |
| 0.8x0.3 | 2.5 | 2.3 | 0.2 | 18 | 80 | normal | 1 |
| 1.2x0.4 | 4 | 3.4 | 0.3 | 80 | – | normal | 1 |
| 1.2x0.2 | 2.5 | 2.0 | 0.1 | 18 | 50 | alternating | 1 |
| 1.6x0.3 | 4 | 3.1 | 0.2 | 50 | 80 | alternating | 1 |
| 2.5x0.4 | 5 | 4.8 | 0.3 | 80 | 125 | alternating | 1 |
| 4x0.5 | 7 | 6.4 | 0.3 | 125 | – | alternating | 1 |
| 0.2x0.1 | 1 | 0.9 | 0.1 | 1.6 | 3 | normal | 2 |
| 0.6x0.2 | 2 | 1.4 | 0.1 | 10 | 18 | normal | 2 |
| 0.6x0.3 | 2.5 | 2.1 | 0.2 | 18 | 80 | normal | 2 |
| 1x0.4 | 4 | 3.2 | 0.3 | 80 | – | normal | 2 |
| 1x0.2 | 2.5 | 1.8 | 0.1 | 18 | 50 | alternating | 2 |
<!-- /tabella -->

- Prefer series 1. With alternating load choose the large radius: the undercut is a notch too, see [fatigue](../08-mechanics/fatigue-notches.md).
- Designation: DIN 509 – F 0.8 × 0.3. The remaining shoulder must be enough for the bearing: check the shoulder diameter.
- Alternative without undercut: a fillet smaller than the chamfer of the mounted part.

## Centre holes (DIN 332)

To turn and grind between centres. A: plain. B: with a 120° protective chamfer, if the centre is needed again. R: arc-shaped. D: threaded, useful to pull a part onto the shaft end.

<!-- tabella: fori-centro-din332.csv | pilot d1=d1_mm; countersink d2=d2_mm; protection d3 (B)=d3_B_mm; min depth=t_min_mm -->
| pilot d1 | countersink d2 | protection d3 (B) | min depth |
|---|---|---|---|
| 1 | 2.12 | 3.15 | 1.9 |
| 1.6 | 3.35 | 5 | 2.9 |
| 2 | 4.25 | 6.3 | 3.7 |
| 2.5 | 5.3 | 8 | 4.6 |
| 3.15 | 6.7 | 10 | 5.9 |
| 4 | 8.5 | 12.5 | 7.4 |
| 5 | 10.6 | 16 | 9.2 |
| 6.3 | 13.2 | 18 | 11.5 |
<!-- /tabella -->

Threaded, form D (check B; M5, M6, M10 and M16 from two sources):

<!-- tabella: fori-centro-filettati-din332.csv | screw=vite; drill=preforo_mm; counterbore=d3_mm; countersink=d4_mm; thread=t1_filetto_mm; drill depth=t2_foro_mm; shaft above=albero_oltre_mm; shaft up to=albero_fino_mm -->
| screw | drill | counterbore | countersink | thread | drill depth | shaft above | shaft up to |
|---|---|---|---|---|---|---|---|
| M3 | 2.5 | 3.2 | 5.3 | 9 | 12 | 7 | 10 |
| M4 | 3.3 | 4.3 | 6.7 | 10 | 14 | 10 | 13 |
| M5 | 4.2 | 5.3 | 8.1 | 12.5 | 17 | 13 | 16 |
| M6 | 5 | 6.4 | 9.6 | 16 | 21 | 16 | 21 |
| M8 | 6.8 | 8.4 | 12.2 | 19 | 25 | 21 | 24 |
| M10 | 8.5 | 10.5 | 14.9 | 22 | 30 | 24 | 30 |
| M12 | 10.2 | 13 | 18.1 | 28 | 37 | 30 | 38 |
| M16 | 14 | 17 | 23 | 36 | 45 | 38 | 50 |
| M20 | 17.5 | 21 | 28.4 | 42 | 53 | 50 | 85 |
| M24 | 21 | 25 | 34.2 | 50 | 63 | 85 | 130 |
<!-- /tabella -->

On the drawing (ISO 6411) also say whether the hole stays: open symbol if it must stay, closed if it must go, plain line if it does not matter.

## Knurls (DIN 82, ISO 13444)

| Code | Pattern | Blank diameter, from finished Ø d and pitch t |
|---|---|---|
| RAA | parallel to the axis | d − 0.5·t |
| RBL, RBR | left-hand, right-hand helical | d − 0.5·t |
| RGE | 30° crossed, raised points | d − 0.67·t |
| RGV | 30° crossed, indented points | d − 0.33·t |
| RKE | 90° crossed, raised points | d − 0.67·t |
| RKV | 90° crossed, indented points | d − 0.33·t |

Pitches: 0.5 – 0.6 – 0.8 – 1.0 – 1.2 – 1.6 mm. Material rises because it is squeezed, not removed: in CAD the cylinder with a note is enough.

## Tapers

Taper C = (D − d)/L; half angle = arctan(C/2). The slope is (H − h)/L, on one side only.

| Taper | Half angle | Use |
|---|---|---|
| 7:24 | 8° 17′ 50″ | milling spindles: 30, 40, 45, 50 (Ø 31.75 – 44.45 – 57.15 – 69.85) |
| 1:5 | 5° 42′ 38″ | removable shaft ends, cone clutches |
| 1:10 | 2° 51′ 45″ | shaft ends with key, couplings |
| 1:12 | 2° 23′ 9″ | bearings with tapered bore and sleeves |
| 1:20 | 1° 25′ 56″ | metric tapers, similar to Morse |
| 1:50 | 0° 34′ 23″ | taper pins |

Self-holding below a half angle of about 3–5° (arctan μ); above it a drawbar is needed.

<!-- tabella: coni-morse.csv | taper=cono; taper 1 in=conicita_1_su; large Ø=D_mm; small Ø=d_mm; length=L_mm; drawbar=vite -->
| taper | taper 1 in | large Ø | small Ø | length | drawbar |
|---|---|---|---|---|---|
| MT0 | 19.212 | 9.045 | 6.401 | 50.8 | – |
| MT1 | 20.047 | 12.065 | 9.373 | 53.98 | M6 |
| MT2 | 20.02 | 17.78 | 14.529 | 65.09 | M10 |
| MT3 | 19.922 | 23.825 | 19.761 | 80.96 | M12 |
| MT4 | 19.254 | 31.267 | 25.908 | 103.19 | M16 |
| MT5 | 19.002 | 44.399 | 37.465 | 131.76 | M20 |
| MT6 | 19.18 | 63.348 | 53.746 | 184.15 | M24 |
<!-- /tabella -->

## T-slots (ISO 299)

<!-- tabella: cave-t-iso299.csv | slot a=a_mm; bolt=vite; head width from=b_min_mm; to=b_max_mm; head height from=c_min_mm; up to=c_max_mm; depth from=h_min_mm; max=h_max_mm -->
| slot a | bolt | head width from | to | head height from | up to | depth from | max |
|---|---|---|---|---|---|---|---|
| 5 | M4 | 10 | 11 | 3.5 | 4.5 | 8 | 10 |
| 6 | M5 | 11 | 12.5 | 5 | 6 | 11 | 13 |
| 8 | M6 | 14.5 | 16 | 7 | 8 | 15 | 18 |
| 10 | M8 | 16 | 18 | 7 | 8 | 17 | 21 |
| 12 | M10 | 19 | 21 | 8 | 9 | 20 | 25 |
| 14 | M12 | 23 | 25 | 9 | 11 | 23 | 28 |
| 18 | M16 | 30 | 32 | 12 | 14 | 30 | 36 |
| 22 | M20 | 37 | 40 | 16 | 18 | 38 | 45 |
| 28 | M24 | 46 | 50 | 20 | 22 | 48 | 56 |
| 36 | M30 | 56 | 60 | 25 | 28 | 61 | 71 |
| 42 | M36 | 68 | 72 | 32 | 35 | 74 | 85 |
| 48 | M42 | 80 | 85 | 36 | 40 | 84 | 95 |
| 54 | M48 | 90 | 95 | 40 | 44 | 94 | 106 |
<!-- /tabella -->

Width a: H8 if the slot aligns, H12 if it only clamps.

## Radii, chamfers and edges

- Preferred radii (DIN 250), mm: 0.2 0.3 0.4 0.5 0.6 0.8 1 1.2 1.6 2 2.5 3 4 5 6 8 10 12 16 20 25 32 40 50. For chamfers use the same numbers at 45°.
- When milling a pocket the corner radius is that of the cutter: choose R larger than the tool radius, for example R 3.2 with a Ø6 cutter.
- Undimensioned edges (ISO 13715): the sign − removes material, the sign + leaves burr or excess.

| Indication | External edge | Internal edge |
|---|---|---|
| −0.3 | no burr, broken up to 0.3 | undercut up to 0.3 |
| +0.3 | burr allowed up to 0.3 | fillet up to 0.3 |
| ±0.05 | sharp edge | sharp edge |

Typical general note near the title block: external edges −0.3, internal edges +0.3, ISO 13715.
