---
id: press-fits
it: forzamenti
title: Press fits: pressure, torque, shrink fitting
section: 09 Machine elements
standards: [DIN 7190-1, ISO 286-1]
keywords: [press fit, interference fit, shrink fit, force fit, contact pressure, Lamé, hub, transmitted torque, H7/s6, H7/p6, hub slipping, without a key, heat the hub, torque capacity, hold by interference, gear shrunk on a shaft]
data: [iso286-gradi-it.csv, iso286-scostamenti-alberi.csv]
check: A
sources: [F00, F65, F66]
---
# Press fits

> In short: `python manuale.py calc press-fit d=50 D=100 L=50 fit=H7/s6`. Torque is calculated with the **minimum** interference, hub stress with the **maximum**.

## Formulas (Lamé, elastic parts)

- Pressure: p = (i/d) / [ (1/E_h)·((D² + d²)/(D² − d²) + ν_h) + (1/E_s)·((d² + di²)/(d² − di²) − ν_s) ].
- Transmitted torque: T = μ·p·π·d²·L / 2. Axial force: F = μ·p·π·d·L.
- Hoop stress at the hub bore: σ = p·(D² + d²)/(D² − d²).
- d joint diameter, D hub outside diameter, di shaft bore (0 if solid), L length, i diametral interference.

## Effective interference

Pressing flattens the peaks: subtract about 0.8·(Rz shaft + Rz hub) from the measured interference. With Rz 4 µm on both parts it is 6.4 µm: on a minimum interference of 18 µm that is one third.

Example: Ø50 H7/s6, D = 100, L = 50, solid shaft, steel, μ 0.12. Interference 18–59 µm, effective 11.6–52.6. Pressure 18.3–82.8 MPa, guaranteed torque 430 N·m.

## Shrink fitting

- Temperature rise: ΔT = (i_max + assembly clearance) / (α·d). Usual clearance 0.001·d.
- Same example: (59 + 50) µm on Ø50 with α 12·10⁻⁶ needs about 182 °C more.
- Stay below the tempering temperature of the hub.

## Indicative values (check C)

| Assembly, steel on steel | μ |
|---|---|
| pressed, lubricated | 0.07–0.08 |
| shrunk, degreased surfaces | 0.12–0.15 |

- p6 and r6 hold little under serious loads: add a key or move to s6 or beyond.
- Cast iron or aluminium hubs: check σ against tensile or yield strength, which are reached early.
- In plastic the interference relaxes with time: do not rely on it for torque.
