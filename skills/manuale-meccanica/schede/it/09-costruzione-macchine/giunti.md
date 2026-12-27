---
id: giunti
en: couplings
titolo: Giunti: tipi, disallineamenti, scelta
sezione: 09 Costruzione di macchine
norme: [DIN 740-2]
parole: [giunto, giunti, giunto elastico, giunto rigido, giunto cardanico, Oldham, giunto a soffietto, disallineamento, calettatore, coupling, giunto per motore passo-passo, giunto a stella, collegare motore e vite, alberi non allineati]
dati: [giunti-elastomero.csv]
verifica: B/C
fonti: [F91, F96]
---
# Giunti

> In breve: coppia nominale del giunto ≥ coppia richiesta × fattore di servizio; poi controlla foro, giri e disallineamento. Un giunto elastico corregge errori di montaggio, non un cattivo allineamento.

## Quale tipo

Valori tipici (verifica C).

| Tipo | Disassamento mm | Angolo | Gioco | Uso |
|---|---|---|---|---|
| rigido (manicotto, flange) | 0 | 0° | nullo | alberi perfettamente allineati |
| a denti con elastomero | 0,2–0,4 | 1° | piccolo; nullo se precaricato | motori, pompe, uso generale |
| a soffietto | 0,1–0,3 | 1–2° | nullo | encoder, viti a ricircolo, robot |
| a lamelle | 0–0,3 | 0,25–0,5° per pacco | nullo | servo, alta velocità |
| Oldham | 1–3 | 0,5–1° | piccolo | disassamento grande, bassa velocità |
| a denti (ingranaggio) | 0,1–0,3 per semigiunto | 1,5° per semigiunto | medio | coppie alte |
| cardanico | – | 15–30° | piccolo | alberi inclinati |

## Scelta della coppia

- T = 9550·P / n (N·m, kW, giri/min). Coppia di scelta T·SB, da confrontare con la nominale TKN; il picco non deve superare TKmax (di solito 2·TKN).

| Carico (verifica C) | SB |
|---|---|
| uniforme: ventilatori, pompe centrifughe | 1–1,25 |
| urti moderati: macchine utensili, nastri | 1,5–2 |
| urti forti: compressori a pistoni, frantoi | 2,5–3 |

Con motore a combustione aggiungi 0,5–1.

## Giunto a denti con elastomero: taglie

Valori KTR ROTEX (verifica B); altri costruttori usano taglie uguali, ma controlla il loro catalogo.

<!-- tabella: giunti-elastomero.csv | taglia=taglia; TKN 92 ShA N·m=T_92ShA_Nm; TKN 98 ShA N·m=T_98ShA_Nm; foro max mm=foro_max_acciaio_mm; esterno mm=D_est_mm; lunghezza mm=L_tot_mm; distanza mozzi mm=gioco_E_mm -->
| taglia | TKN 92 ShA N·m | TKN 98 ShA N·m | foro max mm | esterno mm | lunghezza mm | distanza mozzi mm |
|---|---|---|---|---|---|---|
| 14 | 7.5 | 12.5 | 16 | 30 | 35 | 13 |
| 19 | 10 | 17 | 25 | 40 | 66 | 16 |
| 24 | 35 | 60 | 35 | 55 | 78 | 18 |
| 28 | 95 | 160 | 40 | 65 | 90 | 20 |
| 38 | 190 | 325 | 48 | 80 | 114 | 24 |
| 42 | 265 | 450 | 55 | 95 | 126 | 26 |
| 48 | 310 | 525 | 62 | 105 | 140 | 28 |
| 55 | 410 | 685 | 74 | 120 | 160 | 30 |
| 65 | 625 | 940 | 80 | 135 | 185 | 35 |
| 75 | 1280 | 1920 | 95 | 160 | 210 | 40 |
<!-- /tabella -->

Foro massimo per mozzi in acciaio; con mozzi in alluminio è minore.

## Giunto cardanico

- Con angolo β un solo giunto dà una velocità in uscita irregolare: da ω1·cos β a ω1 / cos β, due volte per giro. Esempio: β = 20° → da 0,94 a 1,064 volte ω1.
- Due giunti danno moto uniforme se gli angoli sono uguali e le forcelle dell'albero intermedio sono nello stesso piano.

## Giunto a flange con viti

- Coppia per attrito: T = μ·Fv·z·Dv / 2, con Fv precarico della vite, z viti, Dv diametro dei fori, μ 0,12–0,15 a secco. Il precarico viene da `python manuale.py vite M8 8.8`.
- Le viti non devono lavorare a taglio: se serve, aggiungi spine o un centraggio.
