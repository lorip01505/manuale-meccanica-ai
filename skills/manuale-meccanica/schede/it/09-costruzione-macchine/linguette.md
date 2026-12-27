---
id: linguette
en: parallel-keys
titolo: Linguette a facce parallele e cave
sezione: 09 Costruzione di macchine
norme: [DIN 6885-1, UNI 6604]
parole: [linguetta, chiavetta, cava per linguetta, sede linguetta, albero, mozzo, t1, t2, P9, N9, JS9, key, keyway, shaft key]
dati: [linguette-din6885.csv]
verifica: A
fonti: [F15, F22, F24]
---
# Linguette a facce parallele

> In breve: `python manuale.py linguetta 25`. Il diametro decide b × h; la coppia decide la lunghezza.

## Dimensioni, mm

Albero «oltre – fino a». t1 cava nell'albero, t2 cava nel mozzo misurata dal foro. Quota pratica: albero d − t1, mozzo d + t2.

<!-- tabella: linguette-din6885.csv | oltre=d_oltre_mm; fino=d_fino_mm; b=b_mm; h=h_mm; t1 albero=t1_albero_mm; t2 mozzo=t2_mozzo_mm; L min=L_min_mm; L max=L_max_mm -->
| oltre | fino | b | h | t1 albero | t2 mozzo | L min | L max |
|---|---|---|---|---|---|---|---|
| 6 | 8 | 2 | 2 | 1.2 | 1 | 6 | 20 |
| 8 | 10 | 3 | 3 | 1.8 | 1.4 | 6 | 36 |
| 10 | 12 | 4 | 4 | 2.5 | 1.8 | 8 | 45 |
| 12 | 17 | 5 | 5 | 3 | 2.3 | 10 | 56 |
| 17 | 22 | 6 | 6 | 3.5 | 2.8 | 14 | 70 |
| 22 | 30 | 8 | 7 | 4 | 3.3 | 18 | 90 |
| 30 | 38 | 10 | 8 | 5 | 3.3 | 22 | 110 |
| 38 | 44 | 12 | 8 | 5 | 3.3 | 28 | 140 |
| 44 | 50 | 14 | 9 | 5.5 | 3.8 | 36 | 160 |
| 50 | 58 | 16 | 10 | 6 | 4.3 | 45 | 180 |
| 58 | 65 | 18 | 11 | 7 | 4.4 | 50 | 200 |
| 65 | 75 | 20 | 12 | 7.5 | 4.9 | 56 | 220 |
| 75 | 85 | 22 | 14 | 9 | 5.4 | 63 | 250 |
| 85 | 95 | 25 | 14 | 9 | 5.4 | 70 | 280 |
| 95 | 110 | 28 | 16 | 10 | 6.4 | 80 | 320 |
| 110 | 130 | 32 | 18 | 11 | 7.4 | 90 | 360 |
| 130 | 150 | 36 | 20 | 12 | 8.4 | 100 | 400 |
| 150 | 170 | 40 | 22 | 13 | 9.4 | – | – |
| 170 | 200 | 45 | 25 | 15 | 10.4 | – | – |
| 200 | 230 | 50 | 28 | 17 | 11.4 | – | – |
<!-- /tabella -->

Tolleranza su t1 e t2: +0,1 / 0 fino a b = 6; +0,2 / 0 fino a b = 32.

## Tolleranze sulla larghezza b della cava

| Montaggio | Albero | Mozzo |
|---|---|---|
| normale | N9 | JS9 |
| forzato, urti e inversioni | P9 | P9 |
| scorrevole lungo l'asse | H9 | D10 |

Linguetta: b in h9.

## Verifica

Calcolo diretto: `python manuale.py calcola linguetta d=25 T=50 L=32`.

- Forza periferica F = 2·T / d.
- Pressione sul mozzo, di solito la più severa: p = 2·T / (d · (h − t1) · Lu). Forma A (estremità tonde): Lu = L − b.
- Taglio: τ = 2·T / (d · b · Lu).
- Confronta p con lo snervamento del materiale più debole diviso per la sicurezza. Mozzi in alluminio o plastica cedono molto prima dell'acciaio.
- Lunghezza utile oltre 1,5·d non aiuta: il carico si concentra all'inizio.

Esempio: d = 25, T = 50 N·m, 8×7×32 forma A. Lu = 24; p = 2·50000 / (25·3·24) = 55,6 MPa; τ = 2·50000 / (25·8·24) = 20,8 MPa.
