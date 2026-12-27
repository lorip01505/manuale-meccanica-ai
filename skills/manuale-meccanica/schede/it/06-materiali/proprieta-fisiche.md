---
id: proprieta-fisiche
en: physical-properties
titolo: Proprietà fisiche: modulo E, densità, dilatazione, conducibilità
sezione: 06 Tecnologia dei materiali
norme: []
parole: [modulo elastico, Young, modulo di taglio, Poisson, densità, massa volumica, dilatazione termica, conducibilità, calore specifico, physical properties, modulo di Young, densità alluminio, densità acciaio, peso specifico, quanto pesa, peso, massa, si allunga con il calore, riscaldamento]
dati: [proprieta-fisiche.csv]
verifica: B
fonti: [F04, F08, F09, F15, F31, F32, F33]
---
# Proprietà fisiche

> In breve: per i calcoli usa acciaio E = 210 000 MPa, alluminio 70 000 MPa. Il modulo quasi non dipende dalla lega: cambiare acciaio non riduce la freccia.

## Tabella a temperatura ambiente

<!-- tabella: proprieta-fisiche.csv | Materiale=materiale; E MPa=E_MPa; G MPa=G_MPa; ν=nu; ρ kg/dm³=densita_kg_dm3; α 10⁻⁶/K=alfa_1e-6_K; λ W/(m·K)=conducibilita_W_mK; Nota=nota; Fonte=fonti -->
| Materiale | E MPa | G MPa | ν | ρ kg/dm³ | α 10⁻⁶/K | λ W/(m·K) | Nota | Fonte |
|---|---|---|---|---|---|---|---|---|
| acciaio al carbonio e legato | 210000 | 81000 | 0.30 | 7.85 | 12 | 45–50 | α 11–12 secondo la lega | F04 F15 |
| inox 1.4301, 1.4404 | 200000 | 77000 | 0.30 | 7.9 | 16 | 15–16 | α 16–17 secondo la fonte | F15 |
| ghisa grigia GJL-250 | 110000 | – | 0.26 | 7.2 | – | – | E da 103 000 a 118 000 secondo il carico | F32 |
| ghisa sferoidale GJS-500-7 | 169000 | – | – | 7.2 | – | – | – | F32 |
| alluminio 6060, 6082 | 70000 | 26400 | 0.33 | 2.7 | 23.4 | 170–220 | – | F08 F09 |
| alluminio 7075 | 72000 | 27100 | 0.33 | 2.8 | 23.4 | 130–160 | – | F08 |
| ottone CW614N | 97000 | – | – | 8.47 | 21.4 | 117 | – | F33 |
| POM-C | 2800 | – | – | 1.41 | 130 | 0.39 | – | F31 |
| PA66 | 3500 | – | – | 1.15 | 110 | – | – | F31 |
| PEEK | 4200 | – | – | 1.31 | 50 | – | – | F31 |
<!-- /tabella -->

## Formule

Calcolo diretto: `python manuale.py calcola dilatazione materiale=alluminio L=1000 dT=50`.

- Massa in kg: volume in dm³ × ρ; con volume in mm³: V · ρ · 10⁻⁶.
- Dilatazione: ΔL = α · L · ΔT. Barra di acciaio da 1000 mm, +50 °C: 12·10⁻⁶ · 1000 · 50 = 0,60 mm; alluminio 1,17 mm.
- G = E / (2 (1 + ν)).
- Tensione per dilatazione impedita: σ = E · α · ΔT.
