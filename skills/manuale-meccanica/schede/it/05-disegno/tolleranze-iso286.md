---
id: tolleranze-iso286
en: iso286-fits
titolo: Tolleranze dimensionali e accoppiamenti ISO 286
sezione: 05 Disegno e tecniche di progettazione
norme: [ISO 286-1, ISO 286-2]
parole: [tolleranza, accoppiamento, foro base, albero base, H7, g6, h6, k6, p6, gioco, interferenza, grado IT, scostamento, fits and tolerances, albero k6, foro H7, quanto gioco, H7/g6, H7/h6, quale accoppiamento scelgo]
dati: [iso286-gradi-it.csv, iso286-scostamenti-alberi.csv, iso286-j.csv]
verifica: A
fonti: [F15, F17, F18, F35]
---
# Tolleranze dimensionali e accoppiamenti ISO 286

> In breve: esegui `python manuale.py tolleranza 25 H7/g6`. Maiuscola = foro, minuscola = albero, numero = grado IT. Valori validi oltre 0 e fino a 500 mm.

## Come si legge

- Intervalli «oltre – fino a»: 30 mm sta nella riga 18–30, non in 30–50.
- H: il foro parte da zero e va in più (`H7` = 0 / +IT7). h: l'albero parte da zero e va in meno.
- js / JS: simmetrica, ± IT/2.
- Fori K, M, N fino a IT8 e P–ZC fino a IT7: ES = −ei + Δ, con Δ = IT(n) − IT(n−1). Non basta specchiare l'albero.
- Posizioni nel manuale: c d e f g h js j k m n p r s t u v x y z za zb zc. Le posizioni a, b, cd, ef, fg non ci sono.

## Gradi di tolleranza IT in µm

<!-- tabella: iso286-gradi-it.csv | oltre=oltre_mm; fino=fino_mm; IT5=IT5; IT6=IT6; IT7=IT7; IT8=IT8; IT9=IT9; IT10=IT10; IT11=IT11; IT12=IT12; IT13=IT13; IT14=IT14 -->
| oltre | fino | IT5 | IT6 | IT7 | IT8 | IT9 | IT10 | IT11 | IT12 | IT13 | IT14 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 3 | 4 | 6 | 10 | 14 | 25 | 40 | 60 | 100 | 140 | 250 |
| 3 | 6 | 5 | 8 | 12 | 18 | 30 | 48 | 75 | 120 | 180 | 300 |
| 6 | 10 | 6 | 9 | 15 | 22 | 36 | 58 | 90 | 150 | 220 | 360 |
| 10 | 18 | 8 | 11 | 18 | 27 | 43 | 70 | 110 | 180 | 270 | 430 |
| 18 | 30 | 9 | 13 | 21 | 33 | 52 | 84 | 130 | 210 | 330 | 520 |
| 30 | 50 | 11 | 16 | 25 | 39 | 62 | 100 | 160 | 250 | 390 | 620 |
| 50 | 80 | 13 | 19 | 30 | 46 | 74 | 120 | 190 | 300 | 460 | 740 |
| 80 | 120 | 15 | 22 | 35 | 54 | 87 | 140 | 220 | 350 | 540 | 870 |
| 120 | 180 | 18 | 25 | 40 | 63 | 100 | 160 | 250 | 400 | 630 | 1000 |
| 180 | 250 | 20 | 29 | 46 | 72 | 115 | 185 | 290 | 460 | 720 | 1150 |
| 250 | 315 | 23 | 32 | 52 | 81 | 130 | 210 | 320 | 520 | 810 | 1300 |
| 315 | 400 | 25 | 36 | 57 | 89 | 140 | 230 | 360 | 570 | 890 | 1400 |
| 400 | 500 | 27 | 40 | 63 | 97 | 155 | 250 | 400 | 630 | 970 | 1550 |
<!-- /tabella -->

Gradi da IT01 a IT18 in `dati/iso286-gradi-it.csv`.

## Fori: scostamenti superiore / inferiore in µm

<!-- iso286: H6 H7 H8 H9 H11 G7 F8 JS7 K7 M7 N7 N9 P7 P9 | 250 -->
| oltre–fino mm | H6 | H7 | H8 | H9 | H11 | G7 | F8 | JS7 | K7 | M7 | N7 | N9 | P7 | P9 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0–3 | +6 / 0 | +10 / 0 | +14 / 0 | +25 / 0 | +60 / 0 | +12 / +2 | +20 / +6 | +5 / -5 | 0 / -10 | -2 / -12 | -4 / -14 | -4 / -29 | -6 / -16 | -6 / -31 |
| 3–6 | +8 / 0 | +12 / 0 | +18 / 0 | +30 / 0 | +75 / 0 | +16 / +4 | +28 / +10 | +6 / -6 | +3 / -9 | 0 / -12 | -4 / -16 | 0 / -30 | -8 / -20 | -12 / -42 |
| 6–10 | +9 / 0 | +15 / 0 | +22 / 0 | +36 / 0 | +90 / 0 | +20 / +5 | +35 / +13 | +7.5 / -7.5 | +5 / -10 | 0 / -15 | -4 / -19 | 0 / -36 | -9 / -24 | -15 / -51 |
| 10–18 | +11 / 0 | +18 / 0 | +27 / 0 | +43 / 0 | +110 / 0 | +24 / +6 | +43 / +16 | +9 / -9 | +6 / -12 | 0 / -18 | -5 / -23 | 0 / -43 | -11 / -29 | -18 / -61 |
| 18–30 | +13 / 0 | +21 / 0 | +33 / 0 | +52 / 0 | +130 / 0 | +28 / +7 | +53 / +20 | +10.5 / -10.5 | +6 / -15 | 0 / -21 | -7 / -28 | 0 / -52 | -14 / -35 | -22 / -74 |
| 30–50 | +16 / 0 | +25 / 0 | +39 / 0 | +62 / 0 | +160 / 0 | +34 / +9 | +64 / +25 | +12.5 / -12.5 | +7 / -18 | 0 / -25 | -8 / -33 | 0 / -62 | -17 / -42 | -26 / -88 |
| 50–80 | +19 / 0 | +30 / 0 | +46 / 0 | +74 / 0 | +190 / 0 | +40 / +10 | +76 / +30 | +15 / -15 | +9 / -21 | 0 / -30 | -9 / -39 | 0 / -74 | -21 / -51 | -32 / -106 |
| 80–120 | +22 / 0 | +35 / 0 | +54 / 0 | +87 / 0 | +220 / 0 | +47 / +12 | +90 / +36 | +17.5 / -17.5 | +10 / -25 | 0 / -35 | -10 / -45 | 0 / -87 | -24 / -59 | -37 / -124 |
| 120–180 | +25 / 0 | +40 / 0 | +63 / 0 | +100 / 0 | +250 / 0 | +54 / +14 | +106 / +43 | +20 / -20 | +12 / -28 | 0 / -40 | -12 / -52 | 0 / -100 | -28 / -68 | -43 / -143 |
| 180–250 | +29 / 0 | +46 / 0 | +72 / 0 | +115 / 0 | +290 / 0 | +61 / +15 | +122 / +50 | +23 / -23 | +13 / -33 | 0 / -46 | -14 / -60 | 0 / -115 | -33 / -79 | -50 / -165 |
<!-- /iso286 -->

## Alberi: scostamenti superiore / inferiore in µm

<!-- iso286: d9 e8 f7 g6 h6 h7 h9 h11 js6 k6 m6 n6 p6 | 250 -->
| oltre–fino mm | d9 | e8 | f7 | g6 | h6 | h7 | h9 | h11 | js6 | k6 | m6 | n6 | p6 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0–3 | -20 / -45 | -14 / -28 | -6 / -16 | -2 / -8 | 0 / -6 | 0 / -10 | 0 / -25 | 0 / -60 | +3 / -3 | +6 / 0 | +8 / +2 | +10 / +4 | +12 / +6 |
| 3–6 | -30 / -60 | -20 / -38 | -10 / -22 | -4 / -12 | 0 / -8 | 0 / -12 | 0 / -30 | 0 / -75 | +4 / -4 | +9 / +1 | +12 / +4 | +16 / +8 | +20 / +12 |
| 6–10 | -40 / -76 | -25 / -47 | -13 / -28 | -5 / -14 | 0 / -9 | 0 / -15 | 0 / -36 | 0 / -90 | +4.5 / -4.5 | +10 / +1 | +15 / +6 | +19 / +10 | +24 / +15 |
| 10–18 | -50 / -93 | -32 / -59 | -16 / -34 | -6 / -17 | 0 / -11 | 0 / -18 | 0 / -43 | 0 / -110 | +5.5 / -5.5 | +12 / +1 | +18 / +7 | +23 / +12 | +29 / +18 |
| 18–30 | -65 / -117 | -40 / -73 | -20 / -41 | -7 / -20 | 0 / -13 | 0 / -21 | 0 / -52 | 0 / -130 | +6.5 / -6.5 | +15 / +2 | +21 / +8 | +28 / +15 | +35 / +22 |
| 30–50 | -80 / -142 | -50 / -89 | -25 / -50 | -9 / -25 | 0 / -16 | 0 / -25 | 0 / -62 | 0 / -160 | +8 / -8 | +18 / +2 | +25 / +9 | +33 / +17 | +42 / +26 |
| 50–80 | -100 / -174 | -60 / -106 | -30 / -60 | -10 / -29 | 0 / -19 | 0 / -30 | 0 / -74 | 0 / -190 | +9.5 / -9.5 | +21 / +2 | +30 / +11 | +39 / +20 | +51 / +32 |
| 80–120 | -120 / -207 | -72 / -126 | -36 / -71 | -12 / -34 | 0 / -22 | 0 / -35 | 0 / -87 | 0 / -220 | +11 / -11 | +25 / +3 | +35 / +13 | +45 / +23 | +59 / +37 |
| 120–180 | -145 / -245 | -85 / -148 | -43 / -83 | -14 / -39 | 0 / -25 | 0 / -40 | 0 / -100 | 0 / -250 | +12.5 / -12.5 | +28 / +3 | +40 / +15 | +52 / +27 | +68 / +43 |
| 180–250 | -170 / -285 | -100 / -172 | -50 / -96 | -15 / -44 | 0 / -29 | 0 / -46 | 0 / -115 | 0 / -290 | +14.5 / -14.5 | +33 / +4 | +46 / +17 | +60 / +31 | +79 / +50 |
<!-- /iso286 -->

## Alberi con forte interferenza in µm

<!-- iso286: r6 s6 u6 | 200 -->
| oltre–fino mm | r6 | s6 | u6 |
|---|---|---|---|
| 0–3 | +16 / +10 | +20 / +14 | +24 / +18 |
| 3–6 | +23 / +15 | +27 / +19 | +31 / +23 |
| 6–10 | +28 / +19 | +32 / +23 | +37 / +28 |
| 10–18 | +34 / +23 | +39 / +28 | +44 / +33 |
| 18–24 | +41 / +28 | +48 / +35 | +54 / +41 |
| 24–30 | +41 / +28 | +48 / +35 | +61 / +48 |
| 30–40 | +50 / +34 | +59 / +43 | +76 / +60 |
| 40–50 | +50 / +34 | +59 / +43 | +86 / +70 |
| 50–65 | +60 / +41 | +72 / +53 | +106 / +87 |
| 65–80 | +62 / +43 | +78 / +59 | +121 / +102 |
| 80–100 | +73 / +51 | +93 / +71 | +146 / +124 |
| 100–120 | +76 / +54 | +101 / +79 | +166 / +144 |
| 120–140 | +88 / +63 | +117 / +92 | +195 / +170 |
| 140–160 | +90 / +65 | +125 / +100 | +215 / +190 |
| 160–180 | +93 / +68 | +133 / +108 | +235 / +210 |
| 180–200 | +106 / +77 | +151 / +122 | +265 / +236 |
<!-- /iso286 -->

## Accoppiamenti consigliati (guida di pratica corrente, verifica C)

| Accoppiamento | Comportamento | Uso tipico |
|---|---|---|
| H11/c11, H9/d9 | molto libero | organi grossolani, verniciati, sporchi |
| H8/e8, H8/f7 | rotante lubrificato | boccole, perni in rotazione |
| H7/g6 | scorrevole preciso | perni e guide con moto lento |
| H7/h6 | scorrevole a mano | centraggi smontabili |
| H7/js6, H7/k6 | incerto, montaggio con mazzuolo | pulegge, ingranaggi con linguetta |
| H7/m6, H7/n6 | incerto bloccato, pressa leggera | spine, boccole, centraggi fissi |
| H7/p6 | interferenza leggera | boccole piantate |
| H7/r6, H7/s6 | interferenza media e forte | calettamenti; verifica tensioni e coppia |

Sedi dei cuscinetti: non usare questa tabella ma [cuscinetti](../09-costruzione-macchine/cuscinetti.md). Pezzi stampati in 3D: la precisione della stampante è peggiore di IT11, quindi H7 richiede ripresa a utensile.
