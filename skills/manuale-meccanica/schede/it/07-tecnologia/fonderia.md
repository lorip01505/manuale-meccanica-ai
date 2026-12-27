---
id: fonderia
en: casting
titolo: Fonderia: processi, ritiri, tolleranze dei getti
sezione: 07 Tecnologia meccanica
norme: [ISO 8062-3, ISO 8062-1, ISO 8062-4, EN 12680-1]
parole: [fonderia, getto, getti, colata, sabbia, pressofusione, microfusione, cera persa, conchiglia, ritiro, materozza, sovrametallo, angolo di sformo, DCTG, casting, colare, fusione in sabbia, pezzo fuso, risucchi nel getto]
dati: [tolleranze-getti-iso8062.csv, sovrametalli-getti-iso8062.csv]
verifica: A/C
fonti: [F116, F117, F00]
---
# Fonderia

> In breve: spessori uniformi, raccordi ampi, sformo su ogni faccia, e scrivi sul disegno ISO 8062-3 con il grado DCTG e il sovrametallo RMAG. Si lavora di macchina solo dove serve.

## Quale processo (verifica C)

| Processo | Parete min mm | DCTG | Ra µm | Sformo | Lotto |
|---|---|---|---|---|---|
| terra verde | 3–6 | 11–13 | 6–25 | 1–5° | 1–1000 |
| guscio (shell) | 3–5 | 8–10 | 6–12 | 1° | da 100 |
| microfusione (cera persa) | 0,5–2 | 4–6 | 1,6–3,2 | 0–1° | 10–5000 |
| conchiglia a gravità | 3–5 | 7–9 | 3–12 | 2–5° | da 500 |
| pressofusione | 0,6–2 | 5–7 | 0,8–3,2 | 0,5–2° | da 5000 |
| polistirene a perdere | 3–4 | 8–12 | 6–25 | 0° | da 500 |

Pressofusione solo per alluminio, zinco, magnesio; di norma non si salda e non si tempra, perché il gas intrappolato gonfia.

## Ritiro lineare per il modello (verifica C)

| Lega | % |
|---|---|
| ghisa grigia | 1,0 |
| ghisa sferoidale | 0,8 |
| acciaio | 2,0 |
| alluminio | 1,3 |
| bronzo | 1,5 |
| ottone | 1,6 |
| zama | 0,6 |

Quota del modello = quota del getto · (1 + ritiro/100). Getti con nervature o anime si ritirano meno.

## Tolleranze dimensionali ISO 8062-3, mm (ampiezza totale)

<!-- tabella: tolleranze-getti-iso8062.csv | oltre=oltre_mm; fino=fino_mm; DCTG 4=DCTG4; 5=DCTG5; 6=DCTG6; 7=DCTG7; 8=DCTG8; 9=DCTG9; 10=DCTG10; 11=DCTG11; 12=DCTG12 -->
| oltre | fino | DCTG 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 10 | 0.26 | 0.36 | 0.52 | 0.74 | 1 | 1.5 | 2 | 2.8 | 4.2 |
| 10 | 16 | 0.28 | 0.38 | 0.54 | 0.78 | 1.1 | 1.6 | 2.2 | 3 | 4.4 |
| 16 | 25 | 0.3 | 0.42 | 0.58 | 0.82 | 1.2 | 1.7 | 2.4 | 3.2 | 4.6 |
| 25 | 40 | 0.32 | 0.46 | 0.64 | 0.9 | 1.3 | 1.8 | 2.6 | 3.6 | 5 |
| 40 | 63 | 0.36 | 0.5 | 0.7 | 1 | 1.4 | 2 | 2.8 | 4 | 5.6 |
| 63 | 100 | 0.4 | 0.56 | 0.78 | 1.1 | 1.6 | 2.2 | 3.2 | 4.4 | 6 |
| 100 | 160 | 0.44 | 0.62 | 0.88 | 1.2 | 1.8 | 2.5 | 3.6 | 5 | 7 |
| 160 | 250 | 0.5 | 0.7 | 1 | 1.4 | 2 | 2.8 | 4 | 5.6 | 8 |
| 250 | 400 | 0.56 | 0.78 | 1.1 | 1.6 | 2.2 | 3.2 | 4.4 | 6.2 | 9 |
| 400 | 630 | 0.64 | 0.9 | 1.2 | 1.8 | 2.6 | 3.6 | 5 | 7 | 10 |
| 630 | 1000 | 0.72 | 1 | 1.4 | 2 | 2.8 | 4 | 6 | 8 | 11 |
<!-- /tabella -->

Si divide a metà: DCTG 10 su 50 mm = 2,8 mm, cioè ±1,4. Per gli spessori di parete usa un grado in più.

## Sovrametallo di lavorazione ISO 8062-3, mm per faccia

<!-- tabella: sovrametalli-getti-iso8062.csv | dim. massima oltre=oltre_mm; fino=fino_mm; A=RMAG_A; B=RMAG_B; C=RMAG_C; D=RMAG_D; E=RMAG_E; F=RMAG_F; G=RMAG_G; H=RMAG_H; J=RMAG_J; K=RMAG_K -->
| dim. massima oltre | fino | A | B | C | D | E | F | G | H | J | K |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 40 | 0.1 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.5 | 0.7 | 1 | 1.4 |
| 40 | 63 | 0.1 | 0.2 | 0.3 | 0.3 | 0.4 | 0.5 | 0.7 | 1 | 1.4 | 2 |
| 63 | 100 | 0.2 | 0.3 | 0.4 | 0.5 | 0.7 | 1 | 1.4 | 2 | 2.8 | 4 |
| 100 | 160 | 0.3 | 0.4 | 0.5 | 0.8 | 1.1 | 1.5 | 2.2 | 3 | 4 | 6 |
| 160 | 250 | 0.3 | 0.5 | 0.7 | 1 | 1.4 | 2 | 2.8 | 4 | 5.5 | 8 |
| 250 | 400 | 0.4 | 0.7 | 0.9 | 1.3 | 1.8 | 2.5 | 3.5 | 5 | 7 | 10 |
| 400 | 630 | 0.5 | 0.8 | 1.1 | 1.5 | 2.2 | 3 | 4 | 6 | 9 | 12 |
| 630 | 1000 | 0.6 | 0.9 | 1.2 | 1.8 | 2.5 | 3.5 | 5 | 7 | 10 | 14 |
<!-- /tabella -->

Grado tipico: F–H in sabbia, D–F in conchiglia, B–D in pressofusione, E in microfusione. Quota grezza di una faccia = finita + RMA + metà tolleranza; di un diametro esterno = finito + 2·RMA + metà tolleranza.

Sul disegno: `ISO 8062-3 – DCTG 10 – RMA 3 (RMAG H)`.

## Regole di progetto

- Tempo di solidificazione (Chvorinov): t = B·(V/A)². La materozza deve solidificare per ultima: modulo V/A almeno 1,2 volte quello del punto più grosso del getto.
- Niente masse isolate: le nervature sono 0,6–0,8 volte la parete e si incrociano a T, non a X.
- Raccordi interni uguali a circa 1/3–1/2 della somma degli spessori che si incontrano; passaggi di spessore graduali, pendenza 1:4.
- Fori: con anima da Ø8–10 in sabbia, Ø2–3 in pressofusione; più piccoli si forano di trapano.
- Metti le superfici importanti in basso o verticali: le inclusioni salgono.
- Prevedi 3 punti di appoggio grezzi e i riferimenti per la prima presa in macchina.

## Difetti

| Difetto | Causa | Rimedio |
|---|---|---|
| cavità di ritiro | massa isolata, materozza piccola | parete uniforme, raffreddatori |
| soffiature, porosità | gas, umidità | sfiati, degasaggio |
| cricca a caldo | spigolo, ritiro impedito | raccordi, anime cedevoli |
| mancato riempimento, ripresa fredda | parete sottile, metallo freddo | più spessore o più temperatura |

Confronto con gli altri processi: [scelta del processo](scelta-processo.md).
