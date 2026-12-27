---
id: ghiere
en: lock-nuts
titolo: Ghiere KM e rosette di sicurezza MB per cuscinetti
sezione: 09 Costruzione di macchine
norme: [ISO 2982-2, DIN 981, DIN 5406]
parole: [ghiera, ghiera KM, rosetta di sicurezza, rosetta MB, dado per albero, bloccare un cuscinetto, DIN 981, M20x1, precarico cuscinetti, chiave a settore, dado a intagli]
dati: [ghiere-km.csv]
verifica: A
fonti: [F151, F00]
---
# Ghiere e rosette di sicurezza

> In breve: la ghiera KM blocca un cuscinetto su un albero filettato a passo fine; la rosetta MB, con una linguetta in una cava dell'albero, le impedisce di svitarsi. Il numero è quello del foro: KM4 per Ø20.

## Misure, mm

Quote pronte per l'albero: `python manuale.py cad ghiera KM4`.

<!-- tabella: ghiere-km.csv | ghiera=sigla; filetto=filetto; esterno=D_mm; larga=B_mm; appoggio=appoggio_mm; rosetta=rosetta; linguetta=linguetta_mm; M=M_mm; spessore=rosetta_spessore_mm -->
| ghiera | filetto | esterno | larga | appoggio | rosetta | linguetta | M | spessore |
|---|---|---|---|---|---|---|---|---|
| KM0 | M10x0.75 | 18 | 4 | 13.5 | MB0 | 3 | 8.5 | 1 |
| KM1 | M12x1 | 22 | 4 | 17 | MB1 | 3 | 10.5 | 1 |
| KM2 | M15x1 | 25 | 5 | 21 | MB2 | 4 | 13.5 | 1 |
| KM3 | M17x1 | 28 | 5 | 24 | MB3 | 4 | 15.5 | 1 |
| KM4 | M20x1 | 32 | 6 | 26 | MB4 | 4 | 18.5 | 1 |
| KM5 | M25x1.5 | 38 | 7 | 32 | MB5 | 5 | 23 | 1.25 |
| KM6 | M30x1.5 | 45 | 7 | 38 | MB6 | 5 | 27.5 | 1.25 |
| KM7 | M35x1.5 | 52 | 8 | 44 | MB7 | 6 | 32.5 | 1.25 |
| KM8 | M40x1.5 | 58 | 9 | 50 | MB8 | 6 | 37.5 | 1.25 |
| KM9 | M45x1.5 | 65 | 10 | 56 | MB9 | 6 | 42.5 | 1.25 |
| KM10 | M50x1.5 | 70 | 11 | 61 | MB10 | 6 | 47.5 | 1.25 |
| KM11 | M55x2 | 75 | 11 | 67 | MB11 | 8 | 52.5 | 1.25 |
| KM12 | M60x2 | 80 | 11 | 73 | MB12 | 8 | 57.5 | 1.5 |
| KM13 | M65x2 | 85 | 12 | 79 | MB13 | 8 | 62.5 | 1.5 |
| KM14 | M70x2 | 92 | 12 | 85 | MB14 | 8 | 66.5 | 1.5 |
| KM15 | M75x2 | 98 | 13 | 90 | MB15 | 8 | 71.5 | 1.5 |
| KM16 | M80x2 | 105 | 15 | 95 | MB16 | 10 | 76.5 | 1.75 |
| KM17 | M85x2 | 110 | 16 | 102 | MB17 | 10 | 81.5 | 1.75 |
| KM18 | M90x2 | 120 | 16 | 108 | MB18 | 10 | 86.5 | 1.75 |
| KM19 | M95x2 | 125 | 17 | 113 | MB19 | 10 | 91.5 | 1.75 |
| KM20 | M100x2 | 130 | 18 | 120 | MB20 | 12 | 96.5 | 1.75 |
<!-- /tabella -->

M è la distanza dalla linguetta al lato opposto del foro della rosetta: la cava dell'albero è profonda almeno d − M + 0,5 e larga come la linguetta, tolleranza H11.

## Montaggio

- Il filetto deve entrare di 1–2 passi sotto il cuscinetto, altrimenti la ghiera stringe la spalla dell'albero e non l'anello.
- Filetto fine 6g sull'albero, faccia della ghiera perpendicolare: una ghiera storta inclina l'anello.
- Si serra con la chiave a settore; poi si piega nella tacca più vicina **una** linguetta della rosetta. Se non coincide, stringi ancora un poco, mai allentare.
- Cuscinetti obliqui o conici: la ghiera regola il precarico. Gira l'albero mentre stringi e controlla la coppia di rotolamento.
- Per alta precisione usa ghiere rettificate con grani radiali: la rosetta indebolisce l'albero con la cava, che è un [intaglio](../08-meccanica/fatica-intagli.md).

## Alternative

| Soluzione | Quando |
|---|---|
| anello elastico | carichi assiali bassi, nessun precarico: [anelli elastici](anelli-elastici.md) |
| rosetta e vite in testa all'albero | cuscinetto in punta, albero con foro da centro filettato |
| distanziale tra i cuscinetti | una sola ghiera blocca tutto il pacco |
| dado autobloccante a passo fine | poche smontature, nessuna cava |
