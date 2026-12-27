---
id: property-classes
it: classi-viti
title: Property classes of screws, shear and tension check
section: 09 Machine elements
standards: [ISO 898-1, ISO 898-2, ISO 3506-1, EN 1993-1-8]
keywords: [property class, strength class, 8.8, 10.9, 12.9, A2-70, A4-80, bolt yield strength, bolt shear, bolt tension, proof load, stainless screws]
data: [classi-viti-iso898.csv, filettature-metriche.csv]
check: A
sources: [F12, F15, F42]
---
# Property classes of screws

> In short: 8.8 → Rm = 8 · 100 = 800 MPa, yield = 0.8 · 800 = 640 MPa. Above M16 class 8.8 is 830 / 660.

## Minimum values

<!-- tabella: classi-viti-iso898.csv | class=classe; range=campo; Rm MPa=Rm_min_MPa; Re or Rp0.2 MPa=Re_min_MPa; proof stress Sp=Sp_MPa; A %=A_min_pct; HV min=HV_min; HV max=HV_max; check=verifica -->
| class | range | Rm MPa | Re or Rp0.2 MPa | proof stress Sp | A % | HV min | HV max | check |
|---|---|---|---|---|---|---|---|---|
| 4.6 | all | 400 | 240 | 225 | 22 | 120 | 220 | A |
| 4.8 | all | 420 | 340 | 310 | – | 130 | 220 | A |
| 5.6 | all | 500 | 300 | 280 | 20 | 155 | 220 | A |
| 5.8 | all | 520 | 420 | 380 | – | 160 | 220 | A |
| 6.8 | all | 600 | 480 | 440 | – | 190 | 250 | A |
| 8.8 | d<=16 | 800 | 640 | 580 | 12 | 250 | 320 | A |
| 8.8 | d>16 | 830 | 660 | 600 | 12 | 255 | 335 | A |
| 9.8 | d<=16 | 900 | 720 | 650 | 10 | 290 | 360 | A |
| 10.9 | all | 1040 | 940 | 830 | 9 | 320 | 380 | A |
| 12.9 | all | 1220 | 1100 | 970 | 8 | 385 | 435 | A |
| A2-70 | stainless ISO 3506-1 | 700 | 450 | – | – | – | – | B |
| A4-80 | stainless ISO 3506-1 | 800 | 600 | – | – | – | – | B |
<!-- /tabella -->

## Check to EN 1993-1-8 (steel structures, γ_M2 = 1.25)

- Shear, per plane: F_v,Rd = α_v · Rm · A / γ_M2. α_v = 0.6 for 4.6, 5.6, 8.8; 0.5 for 4.8, 5.8, 6.8, 10.9. A = As if the plane cuts the thread.
- Tension: F_t,Rd = 0.9 · Rm · As / γ_M2; for countersunk heads 0.63 instead of 0.9.
- Combined: F_v,Ed / F_v,Rd + F_t,Ed / (1.4 · F_t,Rd) ≤ 1.

Example M8 8.8, shear on the thread: 0.6 · 800 · 36.6 / 1.25 = 14.1 kN; tension 0.9 · 800 · 36.6 / 1.25 = 21.1 kN.

## Practical rules (check C)

- In a machine the screw must be preloaded and shear is carried by friction, pins or spigots, not by the shank.
- Electroplated 12.9: risk of hydrogen embrittlement; use phosphated, black oxide or zinc flake.
- Stainless on stainless seizes: lubricate.
