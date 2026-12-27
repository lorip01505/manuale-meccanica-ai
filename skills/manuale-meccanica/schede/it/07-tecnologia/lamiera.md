---
id: lamiera
en: sheet-metal
titolo: Lamiera: piega, tranciatura, imbutitura
sezione: 07 Tecnologia meccanica
norme: [DIN 6935, ISO 7438, EN 10131, EN 10051, ISO 2768-1]
parole: [lamiera, piegatura, piega, raggio di piega, sviluppo, fattore K, lembo minimo, pressopiegatura, tranciatura, punzonatura, imbutitura, forza di piega, sheet metal, bend, piegare, pressa piegatrice, forza per piegare, crepa sulla piega, foro vicino alla piega, ritorno elastico, calandratura, calandra, curvare una lamiera, tornitura in lastra, piegare un cilindro]
dati: []
verifica: B/C
fonti: [F113, F114, F00, F187]
---
# Lamiera

> In breve: raggio interno circa uguale allo spessore, lembo almeno 0,7 volte la cava V, fori ad almeno 2,5·s + r dalla piega. Lo sviluppo si calcola con il fattore K, poi si corregge con una prova.

## Sviluppo

Calcolo diretto: `python manuale.py calcola piega s=2 r=2 a=50 b=30 L=500`.

| Grandezza | Formula |
|---|---|
| fattore K (DIN 6935) | K = 0,325 + 0,25·log₁₀(r/s), al massimo 0,5 |
| sviluppo dell'arco | BA = π·α/180·(r + K·s) |
| deduzione, α fino a 90° | BD = 2·(r + s)·tan(α/2) − BA |
| lunghezza piana | lati esterni sommati − BD |

α è l'angolo di cui si piega la lamiera (90° per una squadretta). Esempio: s = 2, r = 2, lati 50 e 30: K = 0,325, BA = 4,16, BD = 3,84, sviluppo 76,16 mm.

SolidWorks usa lo stesso K. Il valore vero dipende da cava, coltello e lotto: chiedi al piegatore la sua tabella.

## Cava, lembo e forza, piega in aria a 90°

| s mm | cava V mm | lembo minimo esterno mm | acciaio S235 kN/m | inox 304 kN/m | alluminio 5754 kN/m |
|---|---|---|---|---|---|
| 0,8 | 6 | 4,2 | 68 | 106 | 38 |
| 1 | 8 | 5,6 | 80 | 124 | 44 |
| 1,5 | 12 | 8,4 | 120 | 186 | 67 |
| 2 | 16 | 11,2 | 160 | 248 | 89 |
| 3 | 24 | 16,8 | 240 | 373 | 133 |
| 4 | 30 | 21,0 | 341 | 530 | 189 |
| 5 | 40 | 28,0 | 399 | 621 | 222 |
| 6 | 50 | 35,0 | 460 | 716 | 256 |
| 8 | 63 | 44,1 | 649 | 1010 | 361 |

- Forza: F = (1 + 4·s/V)·Rm·s²·L / V. Il raggio interno lo fa la cava: circa 0,16·V per acciaio, 0,22·V per inox, 0,14·V per alluminio 5754.
- Ritorno elastico: 1–2° acciaio dolce, 2–4° inox, 2–5° alluminio duro: si piega di più.

## Raggio di piega minimo (verifica C)

| Materiale della lamiera | raggio interno minimo |
|---|---|
| acciaio dolce DC01, S235 | 0,5–1·s |
| S355 | 1,5–2·s |
| inox 304 | 1–1,5·s |
| alluminio 5754 H22 | 1–1,5·s |
| alluminio 6082 T6 | 2–4·s: si crepa, piega allo stato T4 |

Piega di traverso alla direzione di laminazione: nel verso della laminazione il raggio va aumentato di circa la metà.

## Regole di disegno

- Bordo di un foro ad almeno 2,5·s + r dalla linea di piega: più vicino si ovalizza.
- Scarico agli spigoli: larghezza almeno s, profondità r + s.
- Un solo raggio e un solo spessore per tutto il pezzo: niente cambi di utensile.
- Filetti in lamiera sottile: inserti a ribadire o fori estrusi, vedi [perni-rivetti-incollaggi](../09-costruzione-macchine/perni-rivetti-incollaggi.md).
- Tolleranze realistiche: ±0,2 mm su una piega, ±0,5 mm fra più pieghe, ±1° (verifica C).

## Tranciatura e punzonatura

Calcolo diretto: `python manuale.py calcola tranciatura s=2 L=100 Rm=450`.

- Forza F = L·s·τ, con L perimetro e τ circa 0,8·Rm. Prendi una pressa con il 30 % in più.
- Gioco per lato: 5 % dello spessore per alluminio, 7 % acciaio dolce, 10 % inox (verifica C).
- Quote: per il foro comanda il punzone, per il pezzo tranciato comanda la matrice.
- Foro minimo 1–1,2·s; distanza tra fori e dal bordo almeno 2·s.

## Imbutitura

Calcolo diretto: `python manuale.py calcola imbutitura d=50 h=40 s=1`.

- Disco di partenza per un bicchiere: D₀ = √(d² + 4·d·h), più 3–5 % di rifilatura.
- Rapporto β = D₀/d: al massimo 1,8–2,0 alla prima passata, 1,2–1,3 alle successive (con ricottura si riparte da 1,5–1,6).
- Raggio della matrice 6–10·s, del punzone 4–6·s, gioco 1,1–1,25·s.
- Grinze: più premilamiera. Strappo sul fondo: meno premilamiera, raggi più grandi, più lubrificante.

Coni, cilindri e gomiti: [sviluppi](../05-disegno/assonometrie-sviluppi.md). Altri processi: [scelta del processo](scelta-processo.md).

## Ritorno elastico e calandratura

- Raggio prima e dopo: Ri/Rf = 4·x³ − 3·x + 1, con x = Ri·Re/(E·s).
- S235 spessore 2, piegato a raggio 50: x = 0,028, torna a 54,6. Con raggi piccoli non si vede, con raggi grandi comanda lui.
- Calandra a tre rulli: i due bordi restano piatti per circa metà della distanza tra i rulli inferiori. Piega prima i bordi o tagliali dopo.
- Cilindro: sviluppo = π·(diametro interno + s).
- Tornitura in lastra: pezzi rotondi in piccola serie, da un disco grande fino a circa 1,7 volte il pezzo.
