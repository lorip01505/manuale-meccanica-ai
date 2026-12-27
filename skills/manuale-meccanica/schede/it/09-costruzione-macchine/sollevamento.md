---
id: sollevamento
en: lifting
titolo: Funi, catene, golfari e sollevamento
sezione: 09 Costruzione di macchine
norme: [DIN 580, EN 12385-4, EN 13414-1, EN 818-4, ISO 16625, EN 13155]
parole: [fune, funi, golfare, golfari, sollevamento, imbracatura, braca, tirante, catena grado 80, WLL, portata, coefficiente di utilizzazione, tamburo, puleggia per fune, gancio, wire rope, eyebolt, angolo delle braghe, gru, sollevare, braca a due bracci, grillo, lunghezza della braca, argano, paranco, gruppo del meccanismo, potenza di un argano, carrucola]
dati: [golfari-din580.csv]
verifica: A/C
fonti: [F86, F100, F101, F00, F191]
---
# Funi, golfari e sollevamento

> In breve: si solleva solo con accessori marcati CE e con il WLL inciso. Coefficienti minimi: funi 5, catene 4, tessili 7. Con due bracci a 45° il tirante porta 1,4 volte un braccio, non 2.

## Golfari maschi DIN 580, acciaio C15E

<!-- tabella: golfari-din580.csv | filetto=filetto; collare Ø d2=d2_mm; anello Ø d3=d3_mm; foro Ø d4=d4_mm; h=h_mm; gambo l=l_mm; in asse kg=WLL_assiale_kg; a 45° kg=WLL_45_kg; a 90° kg=WLL_90_kg -->
| filetto | collare Ø d2 | anello Ø d3 | foro Ø d4 | h | gambo l | in asse kg | a 45° kg | a 90° kg |
|---|---|---|---|---|---|---|---|---|
| M8 | 20 | 36 | 20 | 36 | 13 | 140 | 100 | 70 |
| M10 | 25 | 45 | 25 | 45 | 17 | 230 | 170 | 115 |
| M12 | 30 | 54 | 30 | 53 | 20.5 | 340 | 240 | 170 |
| M16 | 35 | 63 | 35 | 62 | 27 | 700 | 500 | 350 |
| M20 | 40 | 72 | 40 | 71 | 30 | 1200 | 860 | 600 |
| M24 | 50 | 90 | 50 | 90 | 36 | 1800 | 1290 | 900 |
| M30 | 65 | 108 | 60 | 109 | 45 | 3200 | 2300 | 1600 |
| M36 | 75 | 126 | 70 | 128 | 54 | 4600 | 3300 | 2300 |
<!-- /tabella -->

- Portata per golfare. Quella a 45° vale per ognuno di due golfari con tirante a due bracci. Il tiro deve stare nel piano dell'anello, mai di traverso.
- Il collare appoggia tutto su una faccia piana; il filetto avvitato per l'intero gambo. In alluminio serve più filetto: `python manuale.py calcola impegno vite=M10 Rm=215`.

Quote per il CAD: `python manuale.py cad golfare M10`.

## Funi di acciaio

Calcolo diretto: `python manuale.py calcola fune d=10 bracci=2 alfa=45`.

Rottura minima F = K·d²·R / 1000 (kN), classi 6×19 e 6×36: K = 0,330 con anima tessile, 0,356 con anima metallica.

| d mm | 6 | 8 | 10 | 12 | 16 | 20 |
|---|---|---|---|---|---|---|
| anima tessile, grado 1770, kN | 21,0 | 37,4 | 58,4 | 84,1 | 150 | 234 |
| anima metallica, grado 1770, kN | 22,7 | 40,3 | 63,0 | 90,7 | 161 | 252 |

- Tamburo e pulegge: diametro da 11 a 28 volte la fune secondo il gruppo del meccanismo, vedi la tabella dell'argano; gola con raggio 0,53–0,55·d (verifica C).
- Sul tamburo restano sempre almeno 2 spire morte.
- Scarta la fune con un trefolo rotto, schiacciamenti, cappi, corrosione, oppure diametro calato del 7–10 %.

## Tiranti a più bracci

| Bracci | 0–45° dalla verticale | 45–60° |
|---|---|---|
| 1 | 1 | – |
| 2 | 1,4 | 1 |
| 3 o 4 | 2,1 | 1,5 |

Fattore da moltiplicare per il WLL di un braccio. Oltre 60° è vietato. Con 4 bracci si contano solo 3 perché il carico non si divide mai in modo uguale.

| Catena grado 8 (EN 818-4), Ø mm | 6 | 8 | 10 | 13 | 16 | 20 |
|---|---|---|---|---|---|---|
| 1 braccio, t | 1,12 | 2,0 | 3,15 | 5,3 | 8,0 | 12,5 |
| 2 bracci 0–45°, t | 1,6 | 2,8 | 4,25 | 7,5 | 11,2 | 17,0 |

## Argano: fune, tamburo, motore

Gruppo del meccanismo da M1 (uso raro) a M8 (continuo e pesante), una fune su uno strato:

| Gruppo | M1 | M2 | M3 | M4 | M5 | M6 | M7 | M8 |
|---|---|---|---|---|---|---|---|---|
| rottura / tiro, almeno | 3,15 | 3,35 | 3,55 | 4 | 4,5 | 5,6 | 7,1 | 9 |
| tamburo Ø / fune Ø, almeno | 11,2 | 12,5 | 14 | 16 | 18 | 20 | 22,4 | 25 |
| puleggia Ø / fune Ø, almeno | 12,5 | 14 | 16 | 18 | 20 | 22,4 | 25 | 28 |

- Valori di ISO 16625:2013, da usare per la prima scelta: l'edizione **2025** chiede anche la verifica a fatica della fune. Per i tiranti e gli accessori vale invece il coefficiente 5 qui sotto.
- Potenza = peso · velocità / rendimento: 1000 kg a 0,1 m/s con η 0,8 → 1,2 kW. Sempre con freno a mancanza di corrente.
- Paranco con n tratti: tiro F = Q/(n·η), ma la fune corre n volte di più. La fune non deve arrivare al tamburo con più di 4° di deviazione.

## Coefficienti di utilizzazione

| Elemento | Minimo |
|---|---|
| funi metalliche e terminali | 5 |
| catene | 4 |
| funi e brache tessili | 7 |
| altri componenti metallici | 4 |

Dalla direttiva macchine 2006/42/CE, allegato I, punto 4.1.2.5; il regolamento (UE) 2023/1230 la sostituisce dal 20 gennaio 2027. Sollevare persone richiede regole diverse e coefficienti doppi.

Un punto di sollevamento progettato da te (staffa, orecchia saldata) va calcolato, provato e documentato: questo manuale serve per il predimensionamento, non per autorizzare il tiro.
