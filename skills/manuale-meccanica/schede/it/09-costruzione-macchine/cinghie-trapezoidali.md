---
id: cinghie-trapezoidali
en: v-belts
titolo: Cinghie trapezoidali e poly-V: sezioni, pulegge, scelta
sezione: 09 Costruzione di macchine
norme: [ISO 4183, ISO 4184, DIN 2211, DIN 2215, DIN 7753-1, ISO 5292, ISO 9982]
parole: [cinghia trapezoidale, cinghie trapezoidali, SPZ, SPA, SPB, SPC, poly-V, puleggia a gola, gola, numero di cinghie, arco di avvolgimento, tensionamento, v-belt, cinghia a V, numero di gole, la cinghia slitta]
dati: [cinghie-trapezoidali.csv]
verifica: A/C
fonti: [F73, F74, F75, F76]
---
# Cinghie trapezoidali

> In breve: scegli il profilo da potenza e giri, tieni la puleggia piccola sopra il minimo, conta le cinghie con z = P·c2 / (PN·c1·c3).

## Sezioni e gole, mm

<!-- tabella: cinghie-trapezoidali.csv | profilo=profilo; largh. b=b_mm; alt. h=h_mm; bd=bd_mm; dd min=dd_min_mm; t gola=t_gola_mm; e=e_mm; f=f_mm; angolo fino a dd=angolo_piccolo; dd=dd_limite_mm; angolo oltre=angolo_grande -->
| profilo | largh. b | alt. h | bd | dd min | t gola | e | f | angolo fino a dd | dd | angolo oltre |
|---|---|---|---|---|---|---|---|---|---|---|
| Z | 10 | 6 | 8.5 | 50 | 11 | 12 | 8 | 34 | 80 | 38 |
| A | 13 | 8 | 11 | 71 | 14 | 15 | 10 | 34 | 118 | 38 |
| B | 17 | 11 | 14 | 112 | 18 | 19 | 12.5 | 34 | 190 | 38 |
| C | 22 | 14 | 19 | 180 | 24 | 25.5 | 17 | 34 | 315 | 38 |
| D | 32 | 19 | 27 | 355 | 28 | 37 | 24 | 36 | 500 | 38 |
| SPZ | 9.7 | 8 | 8.5 | 63 | 11 | 12 | 8 | 34 | 80 | 38 |
| SPA | 12.7 | 10 | 11 | 90 | 14 | 15 | 10 | 34 | 118 | 38 |
| SPB | 16.3 | 13 | 14 | 140 | 18 | 19 | 12.5 | 34 | 190 | 38 |
| SPC | 22 | 18 | 19 | 224 | 24 | 25.5 | 17 | 34 | 315 | 38 |
<!-- /tabella -->

- dd è il diametro primitivo; l'esterno è dd + 2·c, con c = 2 (Z, SPZ), 2,8 (A, SPA), 3,5 (B, SPB), 4,8 (C, SPC).
- e distanza tra le gole, f distanza dal bordo; larghezza della puleggia (z − 1)·e + 2·f.
- Diametri di serie: 63, 71, 80, 90, 100, 112, 125, 140, 160, 180, 200, 224, 250, 280, 315, 355, 400, 450, 500 mm.
- La cinghia deve toccare i fianchi, mai il fondo della gola.

Quote per il CAD: `python manuale.py cad puleggia-v SPA 100 2`.

## Scelta e numero di cinghie

Calcolo diretto: `python manuale.py calcola cinghia-trapezoidale profilo=SPA d1=100 d2=200 n=1450 P=5.5 C=400`.

| Grandezza | Formula |
|---|---|
| rapporto | i = dd2 / dd1 |
| velocità | v = π·dd1·n1 / 60 000 (m/s); strette fino a 42, classiche fino a 30 |
| lunghezza primitiva | Ld = 2·C + π·(dd1 + dd2)/2 + (dd2 − dd1)² / (4·C) |
| interasse | 0,7·(dd1 + dd2) < C < 2·(dd1 + dd2) |
| arco sulla piccola | β = 180° − 2·asin((dd2 − dd1) / (2·C)) |
| fattore d'arco | c1 = 1,25·(1 − 5^(−β/180°)): 1 a 180°, 0,95 a 160°, 0,82 a 120° |
| numero di cinghie | z = P·c2 / (PN·c1·c3) |

| Macchina condotta (verifica C) | c2 |
|---|---|
| ventilatori, pompe centrifughe, nastri leggeri | 1–1,2 |
| macchine utensili, compressori a vite, alberi di trasmissione | 1,1–1,4 |
| compressori a pistoni, presse, nastri pesanti | 1,2–1,6 |
| frantoi, mulini, avviamenti a pieno carico | 1,3–1,8 |

PN del calcolatore: formula di ISO 5292 adattata alle tabelle Optibelt e ridotta del 10 %. Sull'esempio pubblicato di DIN 7753-2 (SPZ, 140 mm, 2940 giri/min, i = 4) dà 6,9 kW contro 7,02. Per l'ordine usa le tabelle del costruttore scelto.

## Montaggio e tensione

- Forza periferica F = 1000·P / v (N). Tensione statica per cinghia, stima: T = 500·(2,5 − c1)·P·c2 / (c1·z·v) + m·v².
- Carico sull'albero circa 2·T·z·sin(β/2): verifica cuscinetti e albero con questo valore.
- Prevedi una corsa di regolazione: +3 % di Ld per tendere, −1,5 % per infilare la cinghia (verifica C).
- Più cinghie: sempre un gruppo dello stesso lotto, mai una nuova con le vecchie. Rendimento 94–97 %.

## Poly-V (ISO 9982)

| Profilo | passo e mm | altezza circa mm | puleggia min mm |
|---|---|---|---|
| PH | 1,60 | 2,5 | 13 |
| PJ | 2,34 | 3,3 | 20 |
| PK | 3,56 | 4,6 | 45 |
| PL | 4,70 | 7,0 | 75 |
| PM | 9,40 | 13,0 | 180 |

Angolo della gola 40°. Adatte a pulegge piccole, alte velocità e rapporti fino a 10 circa.

Cinghie piane e confronto con le altre: [scelta della trasmissione](scelta-trasmissione.md).
