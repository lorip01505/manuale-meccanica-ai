---
id: altri-metalli
en: other-metals
titolo: Ghise, rame e leghe, titanio, magnesio, zinco, antifrizione
sezione: 06 Tecnologia dei materiali
norme: [EN 1561, EN 1563, EN 1564, EN 1982, EN 12163, EN 12164, EN 13601, EN 12844, ISO 4381]
parole: [ghisa, ghisa grigia, ghisa sferoidale, GJL-250, GJS-500-7, G25, ottone, OT58, CW614N, bronzo, CuSn12, rame, titanio, Ti6Al4V, magnesio, zama, metallo bianco, antifrizione, cast iron, brass]
dati: [materiali-metallici.csv]
verifica: B/C
fonti: [F32, F33, F122, F123, F124]
---
# Ghise, rame, titanio, magnesio, zinco

> In breve: la ghisa grigia (GJL) è fragile e lavora bene solo a compressione; se servono allungamento e trazione usa la sferoidale (GJS). Bronzo dove si striscia, titanio dove il peso conta più del costo.

## Ghise

<!-- tabella: materiali-metallici.csv | materiale=materiale; tipo=numero; Rm MPa min=Rm_min_MPa; max=Rm_max_MPa; Rp0,2 min=Re_min_MPa; A % min=A_min_pct; HB=HB; E MPa=E_MPa; ρ kg/dm³=densita_kg_dm3 | norma=EN 1561,EN 1563 -->
| materiale | tipo | Rm MPa min | max | Rp0,2 min | A % min | HB | E MPa | ρ kg/dm³ |
|---|---|---|---|---|---|---|---|---|
| EN-GJL-200 | ghisa grigia | 200 | 300 | – | – | 150-230 | 88000-113000 | 7.15 |
| EN-GJL-250 | ghisa grigia | 250 | 350 | – | – | 180-250 | 103000-118000 | 7.2 |
| EN-GJS-400-15 | ghisa sferoidale | 400 | – | 250 | 15 | 135-180 | 169000 | 7.1 |
| EN-GJS-500-7 | ghisa sferoidale | 500 | – | 320 | 7 | 150-220 | 169000 | 7.2 |
| EN-GJS-700-2 | ghisa sferoidale | 700 | – | 420 | 2 | 225-305 | 176000 | 7.2 |
| EN-GJL-150 | ghisa grigia | 150 | 250 | – | – | 125-205 | 78000-103000 | 7.1 |
| EN-GJL-300 | ghisa grigia | 300 | 400 | – | – | 200-275 | 108000-137000 | 7.25 |
| EN-GJL-350 | ghisa grigia | 350 | 450 | – | – | 210-280 | 123000-143000 | 7.3 |
| EN-GJS-400-18 | ghisa sferoidale | 400 | – | 250 | 18 | 130-175 | 169000 | 7.1 |
| EN-GJS-600-3 | ghisa sferoidale | 600 | – | 370 | 3 | 190-270 | 174000 | 7.2 |
| EN-GJS-800-2 | ghisa sferoidale | 800 | – | 480 | 2 | 245-335 | 176000 | 7.2 |
<!-- /tabella -->

- Rm è misurato su provette colate a parte: nelle pareti spesse del getto è più basso.
- GJL-250: resistenza a compressione circa 840 MPa, oltre tre volte quella a trazione (F32).
- La ghisa grigia smorza le vibrazioni 5–10 volte più dell'acciaio: per questo se ne fanno i basamenti.
- Ghisa ADI (EN 1564): sferoidale con tempra isotermica, da 800 a 1400 MPa: ingranaggi e supporti.

## Rame e sue leghe

<!-- tabella: materiali-metallici.csv | materiale=materiale; tipo=numero; stato=stato; Rm MPa min=Rm_min_MPa; max=Rm_max_MPa; Rp0,2 min=Re_min_MPa; A % min=A_min_pct; HB=HB; E MPa=E_MPa; ver.=verifica | norma=EN 12164,EN 1982,EN 12163,EN 13601 -->
| materiale | tipo | stato | Rm MPa min | max | Rp0,2 min | A % min | HB | E MPa | ver. |
|---|---|---|---|---|---|---|---|---|---|
| CW614N (CuZn39Pb3) | ottone OT58 | R430 | 430 | – | 220 | 10 | – | 97000 | B |
| CW614N (CuZn39Pb3) | ottone OT58 | R500 | 500 | – | 350 | 5 | – | 97000 | B |
| CC483K (CuSn12-C) | bronzo allo stagno | colata centrifuga | 280 | – | 150 | 5 | 90 | 95000 | B |
| CC493K (CuSn7Zn4Pb7-C) | bronzo al piombo | colata centrifuga | 260 | – | 120 | 12 | 70 | 95000 | B |
| CW307G (CuAl10Ni5Fe4) | bronzo all'alluminio | barra | 640 | 740 | 270 | 10 | 170-190 | 120000 | C |
| CW453K (CuSn8) | bronzo allo stagno | R450 | 450 | – | 300 | – | – | 115000 | C |
| CW004A (Cu-ETP) | rame | R250 | 250 | 300 | 200 | 8 | 65-95 | 130000 | C |
<!-- /tabella -->

- CW614N: contiene piombo (2,5–3,5 %), ottimo per torneria; verifica i limiti di legge per acqua potabile.
- CuSn12 per ruote di viti senza fine e boccole caricate; CuSn7Zn4Pb7 per boccole normali; bronzo all'alluminio per acqua di mare e carichi alti (lubrifica bene: tende a grippare).
- Rame Cu-ETP: conducibilità 58 MS/m, per barre e contatti; si lavora male, usa CuTeP per torneria.

## Titanio, magnesio, zinco

<!-- tabella: materiali-metallici.csv | materiale=materiale; norma=norma; stato=stato; Rm MPa min=Rm_min_MPa; Rp0,2 min=Re_min_MPa; A % min=A_min_pct; E MPa=E_MPa; ρ kg/dm³=densita_kg_dm3; ver.=verifica | norma=ASTM B348,ASTM B94,ASTM B90,EN 12844 -->
| materiale | norma | stato | Rm MPa min | Rp0,2 min | A % min | E MPa | ρ kg/dm³ | ver. |
|---|---|---|---|---|---|---|---|---|
| Titanio Grade 2 | ASTM B348 | ricotto | 345 | 275 | 20 | 105000 | 4.51 | B |
| Titanio Grade 5 (Ti6Al4V) | ASTM B348 | ricotto | 895 | 828 | 10 | 114000 | 4.43 | B |
| Magnesio AZ91D | ASTM B94 | pressofuso | 230 | 160 | 3 | 45000 | 1.81 | C |
| Magnesio AZ31B | ASTM B90 | lamiera | 290 | 200 | 15 | 45000 | 1.77 | C |
| Zama ZP3 | EN 12844 | pressofuso | 280 | 200 | 10 | 85000 | 6.7 | C |
| Zama ZP5 | EN 12844 | pressofuso | 330 | 250 | 5 | 85000 | 6.7 | C |
<!-- /tabella -->

- Titanio: forte quanto un acciaio bonificato con il 57 % del peso, ma E è la metà: più freccia. Grippa contro se stesso: filetti lubrificati o rivestiti.
- Magnesio: il metallo strutturale più leggero. I trucioli fini **bruciano**: niente acqua sul fuoco, solo sabbia o estinguente D.
- Zama: pezzi pressofusi piccoli e precisi; cede nel tempo sotto carico oltre 80–100 °C.

## Metalli antifrizione

| Lega (verifica C) | HB | p MPa | Uso |
|---|---|---|---|
| metallo bianco allo stagno SnSb8Cu4, SnSb11Cu6 | 23–28 | 7–12 | cuscinetti idrodinamici di turbine e motori: ingloba le particelle, protegge l'albero |
| metallo bianco al piombo PbSb15SnAs | 18–22 | 5–8 | carichi e velocità medie |
| bronzo al piombo CuPb10Sn10 | 65–70 | 20–25 | carichi alti, albero temprato |
| alluminio-stagno AlSn20 | 35–40 | 25–30 | cuscinetti di banco e biella |

Boccole pronte e limiti di p·v: [cuscinetti-radenti](../09-costruzione-macchine/cuscinetti-radenti.md).
