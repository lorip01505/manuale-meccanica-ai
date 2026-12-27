---
id: molle-altre
en: other-springs
titolo: Molle di trazione, di torsione, a tazza, a gas
sezione: 09 Costruzione di macchine
norme: [EN 13906-2, EN 13906-3, EN 16983, EN 16984]
parole: [balestra, barra di torsione, lamina elastica, flessura, molla di trazione, molla a tazza, molle a tazza, molla di torsione, molla a gas, Belleville, DIN 2093, occhiello, forza iniziale, pacco di molle, disc spring, molla che tira, molla che gira, poca corsa e tanta forza]
dati: [molle-tazza-en16983.csv]
verifica: A/C
fonti: [F44, F77, F00, F159]
---
# Molle di trazione, di torsione, a tazza

> In breve: trazione per tirare (il punto debole sono gli occhielli), torsione per far ruotare, tazza per forze grandi in poca corsa. Le molle di compressione sono nella scheda [molle](molle.md).

d filo, D diametro medio, n spire utili, w = D/d.

## Molla di trazione (EN 13906-2)

Calcolo diretto: `python manuale.py calcola molla-trazione d=1.5 D=12 n=20 F=40 F0=8 Rm=1900`.

| Grandezza | Formula |
|---|---|
| rigidezza | R = G·d⁴ / (8·D³·n), G = 81 500 MPa |
| forza | F = F0 + R·s |
| tensione | τ = 8·F·D / (π·d³) ≤ 0,45·Rm |
| corpo a spire serrate | Lk = (n + 1)·d |
| occhiello tedesco intero, ognuno | circa 0,8·Di |
| forza iniziale possibile (verifica C) | τ0 = 8·F0·D/(π·d³) tra 0,05·Rm e 0,1·Rm |

- Prima di F0 la molla non si allunga: serve per non avere gioco.
- Carico ciclico: l'occhiello si rompe per primo. Usa occhielli rientrati, tappi filettati, oppure una molla di compressione con tiranti.

## Molla di torsione (EN 13906-3)

Calcolo diretto: `python manuale.py calcola molla-torsione d=2 D=16 n=6 T=0.6`.

| Grandezza | Formula |
|---|---|
| rotazione in gradi | α = 3667·M·D·n / (E·d⁴), M in N·mm, E = 206 000 MPa |
| tensione | σ = 32·M / (π·d³) ≤ 0,7·Rm |
| a fatica | σq = q·σ, q = (w + 0,07) / (w − 0,75) |
| diametro sotto carico | Dα = D·n / (n + α/360) |

Caricala sempre nel verso che chiude le spire. Il diametro interno cala: il perno di guida deve essere più piccolo di Dα − d.

## Molla a tazza (EN 16983, EN 16984)

Calcolo diretto: `python manuale.py calcola molla-tazza D=50 di=25.4 serie=A F=15000`.

- Serie A rigida (De/t circa 18), B media (28), C morbida (40). Corsa utile fino a 0,75·h0.
- In parallelo (stesso verso) si sommano le forze: n·F. In serie (verso alternato) si sommano le corse: i·s. Attrito: aggiungi 2–3 % di forza per ogni superficie tra molle in parallelo.
- Pila al massimo lunga 3·De, guidata su perno o foro temprati; precarico almeno 0,15·h0, altrimenti si crepa.

<!-- tabella: molle-tazza-en16983.csv | serie=serie; De=De_mm; Di=Di_mm; t=t_mm; l0=l0_mm; h0=h0_mm; F a 0,75·h0 N=F_075_N | De_mm<=50 -->
| serie | De | Di | t | l0 | h0 | F a 0,75·h0 N |
|---|---|---|---|---|---|---|
| A | 8 | 4.2 | 0.4 | 0.6 | 0.2 | 210 |
| B | 8 | 4.2 | 0.3 | 0.55 | 0.25 | 118 |
| C | 8 | 4.2 | 0.2 | 0.45 | 0.25 | 39 |
| A | 10 | 5.2 | 0.5 | 0.75 | 0.25 | 325 |
| B | 10 | 5.2 | 0.4 | 0.7 | 0.3 | 209 |
| C | 10 | 5.2 | 0.25 | 0.55 | 0.3 | 58 |
| A | 12.5 | 6.2 | 0.7 | 1 | 0.3 | 660 |
| B | 12.5 | 6.2 | 0.5 | 0.85 | 0.35 | 293 |
| C | 12.5 | 6.2 | 0.35 | 0.8 | 0.45 | 151 |
| A | 14 | 7.2 | 0.8 | 1.1 | 0.3 | 797 |
| B | 14 | 7.2 | 0.5 | 0.9 | 0.4 | 279 |
| C | 14 | 7.2 | 0.35 | 0.8 | 0.45 | 123 |
| A | 16 | 8.2 | 0.9 | 1.25 | 0.35 | 1013 |
| B | 16 | 8.2 | 0.6 | 1.05 | 0.45 | 410 |
| C | 16 | 8.2 | 0.4 | 0.9 | 0.5 | 154 |
| B | 18 | 9.2 | 0.7 | 1.2 | 0.5 | 566 |
| C | 18 | 9.2 | 0.45 | 1.05 | 0.6 | 214 |
| C | 18 | 9.2 | 1 | 1.4 | 0.4 | 1254 |
| A | 20 | 10.2 | 1.1 | 1.55 | 0.45 | 1521 |
| B | 20 | 10.2 | 0.8 | 1.35 | 0.55 | 748 |
| C | 20 | 10.2 | 0.5 | 1.15 | 0.65 | 254 |
| A | 22.5 | 11.2 | 1.25 | 1.75 | 0.5 | 1929 |
| B | 22.5 | 11.2 | 0.8 | 1.45 | 0.65 | 707 |
| C | 22.5 | 11.2 | 0.6 | 1.4 | 0.8 | 425 |
| A | 25 | 12.2 | 1.5 | 2.05 | 0.55 | 2926 |
| B | 25 | 12.2 | 0.9 | 1.6 | 0.7 | 862 |
| C | 25 | 12.2 | 0.7 | 1.6 | 0.9 | 600 |
| A | 28 | 14.2 | 1.5 | 2.15 | 0.65 | 2841 |
| B | 28 | 14.2 | 1 | 1.8 | 0.8 | 1107 |
| C | 28 | 14.2 | 0.8 | 1.8 | 1 | 801 |
| A | 31.5 | 16.3 | 1.75 | 2.45 | 0.7 | 3871 |
| B | 31.5 | 16.3 | 1.25 | 2.15 | 0.9 | 1913 |
| C | 31.5 | 16.3 | 0.8 | 1.85 | 1.05 | 687 |
| A | 35.5 | 18.3 | 2 | 2.8 | 0.8 | 5187 |
| B | 35.5 | 18.3 | 1.25 | 2.25 | 1 | 1699 |
| C | 35.5 | 18.3 | 0.9 | 2.05 | 1.15 | 832 |
| A | 40 | 20.4 | 2.25 | 3.15 | 0.9 | 6500 |
| B | 40 | 20.4 | 1.5 | 2.65 | 1.15 | 2621 |
| C | 40 | 20.4 | 1 | 2.3 | 1.3 | 1017 |
| A | 45 | 22.4 | 2.5 | 3.5 | 1 | 7716 |
| B | 45 | 22.4 | 1.75 | 3.05 | 1.3 | 3646 |
| C | 45 | 22.4 | 1.25 | 2.85 | 1.6 | 1891 |
| A | 50 | 25.4 | 3 | 4.1 | 1.1 | 11976 |
| B | 50 | 25.4 | 2 | 3.4 | 1.4 | 4762 |
| C | 50 | 25.4 | 1.25 | 2.85 | 1.6 | 1550 |
<!-- /tabella -->

Misure in mm; oltre 50 mm: `python manuale.py tabella molle-tazza 80`. Tutte le forze sono state ricalcolate con la formula di EN 16984 (E = 206 000 MPa, ν = 0,3): scarto massimo 3 %.

## Balestra e barra di torsione

| Molla | Tensione | Freccia o rotazione |
|---|---|---|
| balestra a sbalzo, n foglie larghe b e spesse t, lunghezza L | σ = 6·F·L / (n·b·t²) | f = 6·F·L³ / (E·n·b·t³) |
| balestra doppia, luce L, carico F in mezzo | σ = 1,5·F·L / (n·b·t²) | f = 3·F·L³ / (8·E·n·b·t³) |
| barra di torsione Ø d, lunghezza L | τ = 16·T / (π·d³) | φ = 32·T·L / (π·G·d⁴) |
| lamina singola incastrata (flessura) | σ = 6·F·L / (b·t²) | f = 4·F·L³ / (E·b·t³) |

- La balestra a foglie scalate lavora tutta alla stessa tensione: per questo cede 1,5 volte più di una lamina uguale a spessore costante.
- Tensioni statiche ammesse per 51CrV4 bonificato: circa 0,6·Rm a flessione; torsione 400–700 MPa (verifica C). La barra va rettificata o pallinata e raccordata alle estremità.
- L'attrito tra le foglie smorza ma consuma: con poche foglie paraboliche è minore.

## Molla a gas (verifica C)

- La forza è quasi costante: F2 / F1 = 1,2–1,5 tra estesa e compressa; cala o cresce di circa 0,35 % per °C.
- Sportello orizzontale: F1 = 1,1·m·g·Lb / (n·Lm), con Lb distanza orizzontale del baricentro dalla cerniera, Lm braccio della molla rispetto alla cerniera, n molle.
- Montala con lo stelo in basso; non saldarla, non forarla.
