---
id: organi-manovra
en: operating-elements
titolo: Organi di manovra: pomelli, sfere, viti zigrinate, volantini
sezione: 09 Costruzione di macchine
norme: [DIN 319, DIN 6336, DIN 464, DIN 950]
parole: [pomello, pomello a stella, manopola, sfera, impugnatura, volantino, vite zigrinata, vite a mano, serrare senza chiave, stringere a mano, DIN 319, DIN 6336, DIN 464, DIN 950, manovella, leva, senso di rotazione]
dati: [organi-manovra.csv]
verifica: B
fonti: [F165, F171, F00]
---
# Organi di manovra

> In breve: pomello a stella per serrare spesso a mano, vite zigrinata per regolare, volantino per girare a lungo. La coppia della mano è forza per raggio: per stringere di più serve un diametro più grande.

## Quale scegliere

| Serve | Organo | Nota |
|---|---|---|
| bloccare e sbloccare spesso | pomello a stella Ø40–63 | le punte aiutano con mani unte |
| regolare fine, poca forza | vite zigrinata | passo fine = regolazione più dolce |
| spostare una slitta, molti giri | volantino con impugnatura | coppia = forza · raggio: 50 N su Ø160 fanno 4 N·m |
| comando rapido a due posizioni | leva con sfera | coppia = forza · lunghezza |

Forze che una persona può esercitare: [ergonomia](../05-disegno/ergonomia.md).

## Sfere DIN 319, forma C, mm

<!-- tabella: organi-manovra.csv | Ø=D_mm; filetto=attacco; altezza=altezza_mm; piede Ø=mozzo_mm; filetto profondo min=filetto_min_mm | norma=DIN 319 -->
| Ø | filetto | altezza | piede Ø | filetto profondo min |
|---|---|---|---|---|
| 16 | M4 | 15 | 8 | 7 |
| 20 | M5 | 18 | 12 | 9 |
| 25 | M6 | 22.5 | 15 | 11 |
| 32 | M8 | 29 | 18 | 14.5 |
| 40 | M10 | 37 | 22 | 18 |
| 50 | M12 | 46 | 28 | 21 |
<!-- /tabella -->

## Pomelli a stella DIN 6336, mm

<!-- tabella: organi-manovra.csv | Ø=D_mm; filetto=attacco; altezza=altezza_mm; mozzo Ø=mozzo_mm; filetto profondo min=filetto_min_mm | norma=DIN 6336 -->
| Ø | filetto | altezza | mozzo Ø | filetto profondo min |
|---|---|---|---|---|
| 32 | M6 | 20 | 12 | 12 |
| 40 | M8 | 25 | 14 | 15 |
| 50 | M10 | 32 | 18 | 18 |
| 63 | M12 | 40 | 20 | 22 |
| 80 | M16 | 50 | 25 | 28 |
<!-- /tabella -->

## Viti zigrinate alte DIN 464, mm

<!-- tabella: organi-manovra.csv | testa Ø=D_mm; filetto=attacco; altezza totale=altezza_mm; collare Ø=mozzo_mm; testa alta=testa_alta_mm | norma=DIN 464 -->
| testa Ø | filetto | altezza totale | collare Ø | testa alta |
|---|---|---|---|---|
| 12 | M3 | 7.5 | 6 | 2.5 |
| 16 | M4 | 9.5 | 8 | 3.5 |
| 20 | M5 | 11.5 | 10 | 4 |
| 24 | M6 | 15 | 12 | 5 |
| 30 | M8 | 18 | 16 | 6 |
| 36 | M10 | 23 | 20 | 8 |
<!-- /tabella -->

Il tipo basso è DIN 653, il dado zigrinato DIN 466: stessa testa.

## Volantini DIN 950, mm

<!-- tabella: organi-manovra.csv | Ø=D_mm; attacco=attacco; mozzo lungo=altezza_mm; mozzo Ø=mozzo_mm | norma=DIN 950 -->
| Ø | attacco | mozzo lungo | mozzo Ø |
|---|---|---|---|
| 80 | foro H7 10 o 12 | 16 | 24 |
| 100 | foro H7 10 o 12 | 17 | 26 |
| 125 | foro H7 12 o 14 | 18 | 28 |
| 160 | foro H7 14 o 16 | 20 | 33 |
| 200 | foro H7 18 o 20 | 24 | 38 |
| 250 | foro H7 22 o 26 | 28 | 45 |
<!-- /tabella -->

## Regole di progetto

- Girando in senso orario il pezzo va a destra, si allontana o sale; le valvole invece si **chiudono**.
- Attorno a un pomello lascia posto alle dita: almeno 25 mm liberi.
- Una vite stretta a mano non è un collegamento di sicurezza: con le vibrazioni si allenta.
- Pomello stampato in 3D: annega un dado esagonale in una sede più larga della chiave di 0,2–0,3 mm.
- La vite deve arrivare alla profondità minima di filetto della tabella, altrimenti la bussola si strappa.
