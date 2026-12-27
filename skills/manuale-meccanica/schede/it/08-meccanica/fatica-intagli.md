---
id: fatica-intagli
en: fatigue-notches
titolo: Fatica e intagli: Kt, limite del pezzo, Goodman, giunti saldati
sezione: 08 Meccanica
norme: [EN 1993-1-9, DIN 743-1]
parole: [fatica, intaglio, Kt, Kf, concentrazione delle tensioni, limite di fatica, Goodman, Wöhler, vita a fatica, spallamento, raccordo, sensibilità all'intaglio, Miner, categoria di dettaglio, cicli, quanti cicli regge, si è rotto dopo un po', fattore di intaglio, si rompe dopo tanti cicli, raccordo troppo piccolo, spigolo vivo, cricca]
dati: []
verifica: A/B/C
fonti: [F134, F135, F136, F00]
---
# Fatica e intagli

> In breve: sotto carico ripetuto si rompe a un terzo della resistenza statica, sempre da uno spigolo. Raccordi larghi, superfici lisce e saldature lontane dai punti sollecitati contano più di un acciaio migliore.

## Fattore di intaglio Kt

σ_max = Kt·σ_nominale. Calcolo diretto: `python manuale.py calcola intaglio tipo=spallamento D=30 d=25 r=1 carico=flessione Rm=700`.

Spallamento di un albero da D a d con raggio r, formule dei grafici di Peterson (verifica A: due fonti, scarto fino al 15 %):

| D/d | r/d | flessione | torsione | assiale |
|---|---|---|---|---|
| 1,2 | 0,02 | 2,59 | 2,20 | 2,60 |
| 1,2 | 0,05 | 1,96 | 1,56 | 2,02 |
| 1,2 | 0,10 | 1,67 | 1,36 | 1,69 |
| 1,2 | 0,20 | 1,46 | 1,21 | 1,46 |
| 1,5 | 0,05 | 2,17 | 1,76 | 2,26 |
| 1,5 | 0,10 | 1,74 | 1,41 | 1,86 |
| 1,5 | 0,20 | 1,47 | 1,24 | 1,55 |

| Altro intaglio | Kt, prima stima (verifica B) |
|---|---|
| foro in una piastra tirata, sezione netta | 2,72 (d/b 0,1) – 2,35 (d/b 0,3) – 2,16 (d/b 0,5) |
| cava per linguetta con fresa a candela | 2,14 flessione, 3,0 torsione |
| cava con fresa a disco | 1,7 flessione |
| gola per anello elastico | 5,0 flessione e trazione, 3,0 torsione |
| filetto di una vite (Kf), classi fino a 5.8 | 2,2 rullato, 2,8 tagliato |
| filetto di una vite (Kf), classi 6.6–10.9 | 3,0 rullato, 3,8 tagliato |

A fatica l'effetto è un po' minore: Kf = 1 + q·(Kt − 1). La sensibilità q per l'acciaio:

| Rm, MPa | r 0,5 mm | r 1 mm | r 2 mm | r 4 mm |
|---|---|---|---|---|
| 400 | 0,55 | 0,64 | 0,71 | 0,78 |
| 600 | 0,65 | 0,73 | 0,79 | 0,84 |
| 800 | 0,74 | 0,80 | 0,85 | 0,89 |
| 1000 | 0,80 | 0,85 | 0,89 | 0,92 |

Se non conosci q usa q = 1.

## Limite di fatica del pezzo

σ_D = σ_provino · ka · kb · kc · ke. Calcolo diretto: `python manuale.py calcola fatica Rm=700 Re=500 d=25 D=30 r=1 sa=80 sm=20`.

| Materiale | Provino a flessione alternata (verifica A) | Cicli |
|---|---|---|
| acciaio | 0,5·Rm, al massimo 700 MPa | 10⁶, poi vita infinita |
| ghisa | 0,4·Rm, al massimo 160 MPa | 10⁶ |
| leghe di alluminio | 0,4·Rm, al massimo 130 MPa | 5·10⁸, senza vero limite |
| leghe di rame | 0,4·Rm, al massimo 100 MPa | 5·10⁸ |

| Finitura ka, acciaio | Rm 400 | Rm 600 | Rm 800 | Rm 1000 |
|---|---|---|---|---|
| rettificata | 0,95 | 0,92 | 0,90 | 0,88 |
| lavorata | 0,92 | 0,83 | 0,77 | 0,72 |
| laminata a caldo | 0,78 | 0,58 | 0,48 | 0,40 |
| fucinata | 0,70 | 0,47 | 0,35 | 0,28 |

- Dimensione kb, albero rotante: 0,97 a Ø10, 0,90 a Ø20, 0,86 a Ø30, 0,82 a Ø50, 0,71 a Ø120.
- Carico kc: 1 flessione, 0,85 trazione, 0,59 torsione.
- Affidabilità ke: 0,897 (90 %), 0,868 (95 %), 0,814 (99 %), 0,753 (99,9 %).
- Corrosione, cromatura e zincatura abbassano ancora il limite; pallinatura, rullatura, nitrurazione e cementazione lo alzano.

## Verifica

- Ampiezza σa = (σmax − σmin)/2, media σm = (σmax + σmin)/2.
- Goodman: 1/n = Kf·σa/σ_D + Kf·σm/Rm. Sicurezza n 1,5–2 con dati stimati (verifica C).
- Albero che gira con carico fermo: la flessione è tutta alternata (σm = 0), la torsione costante è media.
- Vita finita dell'acciaio: retta in scala logaritmica tra 0,9·Rm a 10³ cicli e σ_D a 10⁶.
- Carichi diversi (Miner): Σ nᵢ/Nᵢ ≤ 1; per prudenza 0,3–0,5 se i carichi alti sono rari ma presenti (verifica C).

## Giunti saldati

Qui il tipo di acciaio **non conta**: conta il dettaglio. EN 1993-1-9 dà la categoria FAT, cioè l'escursione Δσ = σmax − σmin ammessa per 2·10⁶ cicli (verifica B).

| Dettaglio | FAT, MPa |
|---|---|
| lamiera laminata, spigoli curati | 160 |
| bordo tagliato a ossitaglio automatico | 140 |
| testa a testa trasversale, dal molato al non controllato | 112–63 |
| pezzo con foro | 90 |
| giunto a croce o a T, rottura dal piede del cordone | 80–40 |
| attacco longitudinale | 80–56 |
| vite in trazione | 50 |
| cordone d'angolo che porta il carico, rottura dalla radice | 36 |

- N = 2·10⁶·(FAT/Δσ)³. Ad ampiezza costante sotto 0,737·FAT la vita è illimitata.
- Dividi FAT per un coefficiente parziale 1,0–1,35 secondo le conseguenze della rottura.

## Rimedi, dal più utile

1. Raccordo più grande, almeno r = 0,1·d; se il cuscinetto non lo permette, gola di scarico o anello distanziale.
2. Gradini piccoli: D/d fino a 1,2–1,4.
3. Cava, foro o saldatura spostati dove il momento è basso.
4. Superficie rettificata, rullata o pallinata.
5. Viti ben serrate: il precarico toglie l'ampiezza, vedi [serraggio](../09-costruzione-macchine/serraggio-viti.md).

## Esempio

Albero Ø25 lavorato, Rm 700, spallamento a Ø30 con r 1: limite del pezzo 199 MPa, Kt 2,09, Kf 1,83. Con σa 80 e σm 20 MPa la sicurezza è 1,27; con r 2,5 Kt scende a 1,67.

Sono stime per progettare: la verifica finale di un pezzo critico chiede prove o curve del materiale.
