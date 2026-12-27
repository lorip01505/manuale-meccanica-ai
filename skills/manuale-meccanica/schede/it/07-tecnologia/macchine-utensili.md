---
id: macchine-utensili
en: machine-tools
titolo: Macchine utensili, precisione, cicli di lavoro, tempi e costi
sezione: 07 Tecnologia meccanica
norme: [ISO 230-1, ISO 230-2, ISO 286-1, ISO 21920-1]
parole: [tornio, fresatrice, centro di lavoro, alesatrice, dentatrice, creatore, brocciatrice, stozzatrice, limatrice, ciclo di lavorazione, cartellino, tempo ciclo, costo pezzo, lotto economico, alta velocità, machine tool, attacco mandrino, ISO 40, BT40, HSK, potenza del tornio, fissaggio del pezzo, tenere fermo il pezzo, morsa, autocentrante, tenere una barra tonda sulla fresa, testa a dividere, divisore, apparecchio divisore, sega a nastro, segatura, tagliare una barra, troncare, denti della sega, velocità della sega, sicurezza in officina, potenza tipica]
dati: []
verifica: C
fonti: [F41, F00, F173, F174]
---
# Macchine utensili e cicli di lavoro

> In breve: ogni processo ha un grado IT e una rugosità che fa senza fatica. Chiedi solo la precisione che serve: ogni grado IT in meno costa circa il 50–60 % in più.

## Che cosa fa ogni macchina

| Lavorazione | Gradi IT | Ra µm | Nota |
|---|---|---|---|
| tornitura | 7–11 | 0,8–6,3 | finitura con f 0,05–0,1 e raggio 0,8 |
| fresatura | 8–11 | 0,8–6,3 | planarità circa 0,02 mm su 100 |
| foratura | 11–13 | 3,2–12,5 | posizione ±0,1–0,2 senza guida |
| alesatura con alesatore | 6–8 | 0,4–1,6 | non corregge la posizione |
| barenatura, alesatrice | 6–8 | 0,4–1,6 | corregge la posizione |
| brocciatura | 7–8 | 0,8–3,2 | cave e scanalati in un solo passaggio, grandi serie |
| stozzatura, limatura, piallatura | 8–11 | 1,6–6,3 | cave interne, pezzi singoli |
| rettifica | 5–7 | 0,1–1,6 | anche su temprato |
| lappatura, levigatura | 3–6 | 0,025–0,4 |  |
| elettroerosione | 5–8 | 0,2–6,3 |  |
| dentatura a creatore | ISO 1328-1 classe 7–10 | 1,6–3,2 | z minimo 17 senza correzione |
| dentatura con coltello (Fellows) | ISO 1328-1 classe 6–9 | 1,6–3,2 | dentature interne e contro spallamento |
| rettifica dei denti | ISO 1328-1 classe 3–6 | 0,2–0,8 | dopo la cementazione |

## Ordine di un ciclo

1. Grezzo: barra, lamiera, getto; lascia 2–3 mm di sovrametallo per faccia (barra trafilata 1–2).
2. Prima presa: lavora per prime le superfici di riferimento.
3. Sgrossa tutto, poi finisci: la sgrossatura libera tensioni e il pezzo si muove.
4. Fai nella **stessa presa** le superfici che devono essere coassiali o perpendicolari.
5. Trattamento termico, poi rettifica: lascia 0,3–0,5 mm sul diametro.
6. Filetti piccoli, sbavatura, controllo, protezione.

Un cartellino di lavorazione elenca per ogni fase: macchina, attrezzatura, utensile, parametri, controllo, tempo.

## Tempi e costi

- Tempo per pezzo = attrezzaggio/lotto + tempi attivi (L/Vf) + tempi passivi (carico, cambi utensile, misure).
- Costo per pezzo = materiale + tempo · tariffa oraria + utensili + attrezzaggio/lotto.
- Esempio: attrezzaggio 1 h, lotto 10, ciclo 12 min, tariffa 50 €/h, materiale 8 €: 8 + (0,1 + 0,2)·50 = 23 €. Con lotto 100: 8 + (0,01 + 0,2)·50 = 18,5 €.
- Lotto economico: Q = √(2·D·S / H), D domanda annua, S costo di attrezzaggio, H costo di magazzino per pezzo e anno.

## Lavorazione ad alta velocità

- Passate radiali piccole (5–15 % del diametro), profonde, con Vc 3–5 volte quella normale: il calore esce col truciolo.
- Percorsi senza spigoli e utensile corto bilanciato (ISO 21940-11, G 2,5 oltre 15 000 giri/min).
- Serve una macchina rigida con controllo veloce: su una macchina leggera vale il principio (poco radiale), non la velocità.

## Testa a dividere

Calcolo diretto: `python manuale.py calcola divisore divisioni=17`

- Rapporto usuale 40:1: giri di manovella = 40/z, oppure angolo/9.
- Dischi Brown & Sharpe, cerchi da 15 a 20; 21, 23, 27, 29, 31, 33; 37, 39, 41, 43, 47, 49 fori.
- 17 denti: 2 giri e 6 fori sul cerchio da 17. 28 denti: 1 giro e 9 fori sul cerchio da 21.
- Se nessun cerchio va bene (per esempio 127) serve la divisione differenziale o un quarto asse CNC.

## Tagliare barre e tubi: segatura

Sempre almeno **tre denti** nel pezzo, altrimenti si rompono. Lama a nastro, denti per pollice (verifica C):

| Pieno Ø 25 | Pieno Ø 50 | Pieno Ø 100 | Pieno Ø 200 | Tubo, parete 2–3 | parete 5 | parete 10 |
|---|---|---|---|---|---|---|
| 10/14 | 6/10 | 3/4 | 2/3 | 10/14 | 6/10 | 4/6 |

Velocità con lama bimetallica e refrigerante, m/min, pezzo di circa 100 mm:

| S235 | C45, 42CrMo4 | 1.4301 | 1.4404 | acciaio per utensili | ghisa | alluminio | ottone | titanio |
|---|---|---|---|---|---|---|---|---|
| 75–80 | 70 | 35 | 25 | 25–45 | 30–70 | oltre 85 | 60–90 | 20–25 |

- A secco togli il 30–50 %; pezzo da 6 mm +15 %, da 200 mm −12 %. Trucioli blu = troppo veloce; polvere = avanzamento basso.
- Lamiera e profili sottili: cesoia o taglio laser, vedi [lamiera](lamiera.md).

## Sicurezza al banco

- Occhiali sempre; niente guanti, maniche larghe o capelli sciolti vicino a un mandrino che gira.
- Togli la chiave dal mandrino prima di avviare. Misura e pulisci solo a macchina ferma; i trucioli con il gancio, mai con le mani.

## Attrezzature

- 6 gradi di libertà, 6 appoggi (3-2-1): tre punti sulla faccia grande, due sul lato, uno in testa.
- La forza di taglio deve spingere contro gli appoggi fissi, non contro i morsetti.
- Pezzo sottile: ganasce tenere tornite o piano a depressione; stringe poco e uniforme.
