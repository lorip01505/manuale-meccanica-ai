---
id: durezza
en: hardness
titolo: Durezza degli acciai: HV, HB, HRC e resistenza
sezione: 06 Tecnologia dei materiali
norme: [ISO 18265, ISO 6506-1, ISO 6507-1, ISO 6508-1]
parole: [durezza, HRC, HB, HBW, HV, HRB, Rockwell, Brinell, Vickers, conversione durezza, tempra, resistenza da durezza, hardness conversion, tensile strength from hardness]
dati: [durezza-acciai.csv]
verifica: A
fonti: [F01, F62, F63, F64]
---
# Durezza degli acciai

> In breve: `python manuale.py durezza 45 HRC` converte tra HV, HB, HRB, HRC e resistenza. A memoria: Rm ≈ 3,2·HV ≈ 3,4·HB in MPa.

## Conversione (ISO 18265:2013, acciai al carbonio e debolmente legati)

<!-- tabella: durezza-acciai.csv | HV=HV; HB=HB; HRB=HRB; HRC=HRC; Rm MPa=Rm_MPa -->
| HV | HB | HRB | HRC | Rm MPa |
|---|---|---|---|---|
| 80 | 76 | – | – | 255 |
| 90 | 85.5 | 48 | – | 285 |
| 100 | 95 | 56.2 | – | 320 |
| 110 | 105 | 62.3 | – | 350 |
| 120 | 114 | 66.7 | – | 385 |
| 130 | 124 | 71.2 | – | 415 |
| 140 | 133 | 75 | – | 450 |
| 150 | 143 | 78.7 | – | 480 |
| 160 | 152 | 81.7 | – | 510 |
| 170 | 162 | 85 | – | 545 |
| 180 | 171 | 87.1 | – | 575 |
| 190 | 181 | 89.5 | – | 610 |
| 200 | 190 | 91.5 | – | 640 |
| 210 | 199 | 93.5 | – | 675 |
| 220 | 209 | 95 | – | 705 |
| 230 | 219 | 96.7 | – | 740 |
| 240 | 228 | 98.1 | 20.3 | 770 |
| 250 | 238 | 99.5 | 22.2 | 800 |
| 260 | 247 | – | 24 | 835 |
| 280 | 266 | – | 27.1 | 900 |
| 300 | 285 | – | 29.8 | 965 |
| 320 | 304 | – | 32.2 | 1030 |
| 340 | 323 | – | 34.4 | 1095 |
| 360 | 342 | – | 36.6 | 1155 |
| 380 | 361 | – | 38.8 | 1220 |
| 400 | 380 | – | 40.8 | 1290 |
| 420 | 399 | – | 42.7 | 1350 |
| 440 | 418 | – | 44.5 | 1420 |
| 460 | 437 | – | 46.1 | 1485 |
| 480 | 456 | – | 47.7 | 1555 |
| 500 | 475 | – | 49.1 | 1630 |
| 520 | 494 | – | 50.5 | 1700 |
| 540 | 513 | – | 51.7 | 1775 |
| 560 | 532 | – | 53 | 1845 |
| 580 | 551 | – | 54.1 | 1920 |
| 600 | 570 | – | 55.2 | 1995 |
| 620 | 589 | – | 56.3 | 2070 |
| 640 | 608 | – | 57.3 | 2145 |
| 660 | – | – | 58.3 | – |
| 680 | – | – | 59.2 | – |
| 700 | – | – | 60.1 | – |
| 720 | – | – | 61 | – |
| 740 | – | – | 61.8 | – |
| 760 | – | – | 62.5 | – |
| 780 | – | – | 63.3 | – |
| 800 | – | – | 64 | – |
| 840 | – | – | 65.3 | – |
| 880 | – | – | 66.4 | – |
| 940 | – | – | 68 | – |
<!-- /tabella -->

## Limiti

- Valori indicativi: la conversione non sostituisce la prova. Quella verso Rm è la meno affidabile.
- Non vale per inox austenitici, acciai rapidi, ghise, alluminio e strati cementati: hanno tabelle diverse.
- HRC ha senso circa da 20 a 68; sotto usa HRB, HB o HV. Rm non è tabellata oltre 650 HV.
- Uno strato indurito sottile sotto il penetratore dà una lettura più bassa: usa carichi piccoli in HV.

## Dove si incontra

| Pezzo | Durezza usuale |
|---|---|
| vite 8.8 fino a M16 | 250–320 HV |
| vite 12.9 | 385–435 HV |
| anelli di cuscinetti | 58–65 HRC (verifica C) |
| spine ISO 8734 temprate | 550–650 HV (verifica C) |
| acciaio C45 normalizzato | circa 170–210 HB (verifica C) |

Valori delle viti dalla scheda [classi delle viti](../09-costruzione-macchine/classi-viti.md).
