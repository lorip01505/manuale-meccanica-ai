---
id: fori-lamature
en: holes-for-screws
titolo: Fori passanti, lamature e svasature per viti
sezione: 09 Costruzione di macchine
norme: [ISO 273, DIN 974-1, DIN 74]
parole: [foro passante, foro libero, lamatura, svasatura, allargatura, foro per vite, gioco foro vite, clearance hole, counterbore, countersink]
dati: [filettature-metriche.csv, viti-iso4762.csv, viti-iso10642.csv]
verifica: A
fonti: [F15, F16, F19, F36]
---
# Fori passanti, lamature e svasature

> In breve: foro passante serie **media** se non c'è un motivo diverso (M8 → 9 mm). Lamatura per TCEI M8: Ø15 × 8,6.

## Fori passanti ISO 273, mm

<!-- tabella: filettature-metriche.csv | d=sigla; fine (H12)=foro_fine_mm; medio (H13)=foro_medio_mm; largo (H14)=foro_largo_mm | serie=grosso & d_mm<=36 -->
| d | fine (H12) | medio (H13) | largo (H14) |
|---|---|---|---|
| M1.6 | 1.7 | 1.8 | 2 |
| M2 | 2.2 | 2.4 | 2.6 |
| M2.5 | 2.7 | 2.9 | 3.1 |
| M3 | 3.2 | 3.4 | 3.6 |
| M4 | 4.3 | 4.5 | 4.8 |
| M5 | 5.3 | 5.5 | 5.8 |
| M6 | 6.4 | 6.6 | 7 |
| M8 | 8.4 | 9 | 10 |
| M10 | 10.5 | 11 | 12 |
| M12 | 13 | 13.5 | 14.5 |
| M14 | 15 | 15.5 | 16.5 |
| M16 | 17 | 17.5 | 18.5 |
| M18 | 19 | 20 | 21 |
| M20 | 21 | 22 | 24 |
| M22 | 23 | 24 | 26 |
| M24 | 25 | 26 | 28 |
| M27 | 28 | 30 | 32 |
| M30 | 31 | 33 | 35 |
| M33 | 34 | 36 | 38 |
| M36 | 37 | 39 | 42 |
<!-- /tabella -->

## Lamature per ISO 4762, mm

Profondità tale da lasciare la testa sotto il filo del pezzo, senza rosetta (DIN 974-1).

<!-- tabella: viti-iso4762.csv | d=d; Ø lamatura=lamatura_d_mm; profondità=lamatura_t_mm | lamatura_d_mm>=1 -->
| d | Ø lamatura | profondità |
|---|---|---|
| M3 | 6.5 | 3.4 |
| M4 | 8 | 4.4 |
| M5 | 10 | 5.4 |
| M6 | 11 | 6.4 |
| M8 | 15 | 8.6 |
| M10 | 18 | 10.6 |
| M12 | 20 | 12.6 |
| M14 | 24 | 14.6 |
| M16 | 26 | 16.6 |
| M18 | 30 | 18.6 |
| M20 | 33 | 20.6 |
| M22 | 36 | 22.8 |
| M24 | 40 | 24.8 |
<!-- /tabella -->

- M3: le fonti danno 6,5 (DIN 974-1) oppure 6,0 (vecchio DIN 74): qui 6,5. M2 e M2,5: fonti discordi, nessun valore; parti da dk max + 0,8 mm.
- Con rosetta sotto testa: diametro maggiore della rosetta e profondità aumentata del suo spessore.

## Svasature 90° per ISO 10642, mm

<!-- tabella: viti-iso10642.csv | d=d; Ø svasatura=svasatura_d_mm; testa dk teorico=dk_teorico_max_mm -->
| d | Ø svasatura | testa dk teorico |
|---|---|---|
| M3 | 6.94 | 6.72 |
| M4 | 9.18 | 8.96 |
| M5 | 11.47 | 11.2 |
| M6 | 13.71 | 13.44 |
| M8 | 18.25 | 17.92 |
| M10 | 22.73 | 22.4 |
| M12 | 27.21 | 26.88 |
| M16 | 33.99 | 33.6 |
| M20 | 40.71 | 40.32 |
<!-- /tabella -->

Diametro della svasatura dal DIN 74 forma F. Spessore minimo della lamiera: maggiore dell'altezza della testa k.

## Stampa 3D

I fori verticali stampati escono più piccoli del modello: usa la serie larga o correggi con un provino.
