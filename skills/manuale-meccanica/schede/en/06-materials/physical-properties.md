---
id: physical-properties
it: proprieta-fisiche
title: Physical properties: Young's modulus, density, expansion, conductivity
section: 06 Materials
standards: []
keywords: [Young's modulus, elastic modulus, shear modulus, Poisson, density, mass, thermal expansion, expansion coefficient, conductivity, density of steel, density of aluminium, weight, how much it weighs, grows when heated, heating]
data: [proprieta-fisiche.csv]
check: B
sources: [F04, F08, F09, F15, F31, F32, F33]
---
# Physical properties

> In short: for calculations use steel E = 210 000 MPa, aluminium 70 000 MPa. The modulus hardly depends on the alloy: changing steel does not reduce the deflection.

## Table at room temperature

<!-- tabella: proprieta-fisiche.csv | Material=materiale_en; E MPa=E_MPa; G MPa=G_MPa; ν=nu; ρ kg/dm³=densita_kg_dm3; α 10⁻⁶/K=alfa_1e-6_K; λ W/(m·K)=conducibilita_W_mK; Note=nota; Source=fonti -->
| Material | E MPa | G MPa | ν | ρ kg/dm³ | α 10⁻⁶/K | λ W/(m·K) | Note | Source |
|---|---|---|---|---|---|---|---|---|
| carbon and alloy steel | 210000 | 81000 | 0.30 | 7.85 | 12 | 45–50 | α 11–12 depending on the alloy | F04 F15 |
| stainless 1.4301, 1.4404 | 200000 | 77000 | 0.30 | 7.9 | 16 | 15–16 | α 16–17 depending on the source | F15 |
| grey cast iron GJL-250 | 110000 | – | 0.26 | 7.2 | – | – | E from 103 000 to 118 000 depending on load | F32 |
| ductile iron GJS-500-7 | 169000 | – | – | 7.2 | – | – | – | F32 |
| aluminium 6060, 6082 | 70000 | 26400 | 0.33 | 2.7 | 23.4 | 170–220 | – | F08 F09 |
| aluminium 7075 | 72000 | 27100 | 0.33 | 2.8 | 23.4 | 130–160 | – | F08 |
| brass CW614N | 97000 | – | – | 8.47 | 21.4 | 117 | – | F33 |
| POM-C | 2800 | – | – | 1.41 | 130 | 0.39 | – | F31 |
| PA66 | 3500 | – | – | 1.15 | 110 | – | – | F31 |
| PEEK | 4200 | – | – | 1.31 | 50 | – | – | F31 |
<!-- /tabella -->

## Formulas

Direct calculation: `python manuale.py calc expansion material=aluminium L=1000 dT=50`.

- Mass in kg: volume in dm³ × ρ; with volume in mm³: V · ρ · 10⁻⁶.
- Expansion: ΔL = α · L · ΔT. Steel bar of 1000 mm, +50 °C: 12·10⁻⁶ · 1000 · 50 = 0.60 mm; aluminium 1.17 mm.
- G = E / (2 (1 + ν)).
- Stress from prevented expansion: σ = E · α · ΔT.
