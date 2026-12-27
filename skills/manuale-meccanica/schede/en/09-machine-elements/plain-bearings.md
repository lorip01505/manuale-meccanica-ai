---
id: plain-bearings
it: cuscinetti-radenti
title: Bushings and plain bearings
section: 09 Machine elements
standards: [ISO 3547-1, ISO 2795, ISO 4379, ISO 7902-1]
keywords: [bushing, plain bearing, sleeve bearing, journal bearing, pv, sintered bronze, PTFE, self-lubricating, hydrodynamic, wrapped bushing, boccola, self-lubricating bushing, oscillating pin, without oil]
data: [boccole-iso3547.csv]
check: A/C
sources: [F90, F00]
---
# Bushings and plain bearings

> In short: calculate p = F/(d·L), v and the product p·v; all three must stay below the limit of the material. Housing H7, shaft f7 or h6.

## Check p, v, p·v

Direct calculation: `python manuale.py calc bushing d=20 L=20 F=2000 n=100 material=ptfe`.

- p = F / (d·L); v = π·d·n / 60 000 (m/s); oscillating motion: v = d·θ·f / 3 438 000, with θ the angle between the two ends in degrees and f complete cycles per minute.

| Material (check C) | dynamic p MPa | v m/s | p·v MPa·m/s | T °C |
|---|---|---|---|---|
| oil-filled sintered bronze | 10 | 5 | 1.6 | −10 / +90 |
| steel–bronze–PTFE, dry | 140 | 2.5 | 1.8 | −200 / +280 |
| steel–bronze–POM, greased at start | 140 | 2.5 | 2.8 | −40 / +130 |
| cast bronze CuSn12, greased | 25 | 0.5 | 2.8 | up to 250 |
| wrapped bronze CuSn8 with pockets | 40 | 2.5 | 2.8 | −100 / +200 |

Life drops in proportion to p·v: stay at half the limit if the bushing has to last.

## Wrapped bushings ISO 3547, mm

<!-- tabella: boccole-iso3547.csv | d shaft=d_mm; D housing=D_mm; wall=s_mm; flange Ø=D_flangia_mm; lengths=lunghezze_mm -->
| d shaft | D housing | wall | flange Ø | lengths |
|---|---|---|---|---|
| 3 | 4.5 | 0.75 | – | 3 5 6 |
| 4 | 5.5 | 0.75 | – | 3 4 6 10 |
| 5 | 7 | 1 | – | 5 8 10 |
| 6 | 8 | 1 | 12 | 6 8 10 |
| 8 | 10 | 1 | 15 | 6 8 10 12 |
| 10 | 12 | 1 | 18 | 8 10 12 15 20 |
| 12 | 14 | 1 | 20 | 8 10 12 15 20 25 |
| 14 | 16 | 1 | 22 | 10 12 15 20 25 |
| 15 | 17 | 1 | 23 | 10 12 15 20 25 |
| 16 | 18 | 1 | 24 | 10 12 15 20 25 |
| 17 | 19 | 1 | – | 20 |
| 18 | 20 | 1 | 26 | 15 20 25 |
| 20 | 23 | 1.5 | 30 | 10 15 20 25 30 |
| 22 | 25 | 1.5 | – | 15 20 25 30 |
| 24 | 27 | 1.5 | – | 15 20 30 |
| 25 | 28 | 1.5 | 35 | 10 12 15 20 25 30 40 50 |
| 28 | 32 | 2 | – | 20 25 30 |
| 30 | 34 | 2 | 42 | 15 20 25 30 40 |
| 32 | 36 | 2 | – | 20 30 40 |
| 35 | 39 | 2 | 47 | 20 30 40 50 |
| 37 | 40 | 1.5 | – | 20 |
| 40 | 44 | 2 | 53 | 20 30 40 50 |
| 45 | 50 | 2.5 | – | 20 30 40 50 |
| 50 | 55 | 2.5 | – | 20 30 40 60 |
| 55 | 60 | 2.5 | – | 30 40 60 |
| 60 | 65 | 2.5 | – | 20 30 40 60 70 |
| 65 | 70 | 2.5 | – | 30 50 70 |
| 70 | 75 | 2.5 | – | 40 50 70 |
| 75 | 80 | 2.5 | – | 60 80 |
| 80 | 85 | 2.5 | – | 40 60 100 |
<!-- /tabella -->

- Housing H7, shaft f7 (h6 up to 4 mm): after fitting the clearance is right. Do not ream PTFE bushings.
- Useful length L = 0.5–1.5·d: longer bushings load the edges.
- Shaft at least 200 HB and Ra 0.4 µm; end chamfered 5 mm × 15–20°.

Sizes for CAD: `python manuale.py cad bushing 20`.

## Hydrodynamic lubrication, estimate

- Sommerfeld number S = (μ·N / p)·(r / c)², with μ in Pa·s, N in rev/s, p in Pa, c radial clearance. Good running with S 0.1–1 (check C).
- Relative clearance ψ = 2·c / d: 0.001–0.002; mean p 1–3 MPa for machine tools, up to 10–15 for rods with white metal.
- Low speed, frequent starts, oscillation: no oil film forms; use the p·v check.

## When a bushing and when a ball bearing

| Bushing | Rolling bearing |
|---|---|
| shocks, oscillation, dust, little radial space | low friction, high speed, accurate position |
| friction 0.05–0.2 | friction 0.001–0.003 |
