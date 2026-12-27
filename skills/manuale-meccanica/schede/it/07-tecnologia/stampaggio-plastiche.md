---
id: stampaggio-plastiche
en: injection-moulding
titolo: Stampaggio a iniezione delle materie plastiche
sezione: 07 Tecnologia meccanica
norme: [ISO 20457, ISO 294-4, ISO 1043-1, ISO 11469]
parole: [stampaggio a iniezione, stampo, materie plastiche, ritiro, nervatura, boss, colonnetta, spessore di parete, sformo, risucchio, forza di chiusura, snap fit, injection moulding, sformo della plastica, angolo di sformo, pezzo in plastica, risucchi, iniezione, parete della plastica, termoformatura, soffiaggio, stampaggio rotazionale, stampaggio a compressione, estrusione di plastica, bottiglia, vaschetta]
dati: [stampaggio-plastiche.csv]
verifica: C
fonti: [F118, F00, F179]
---
# Stampaggio a iniezione

> In breve: parete uniforme di 2–3 mm, nervature al 50–60 % della parete, sformo almeno 0,5–1°, spigoli raccordati. Quasi ogni difetto nasce da uno spessore che cambia.

## Dati per polimero

Calcolo diretto: `python manuale.py calcola stampaggio materiale=ABS s=2.5 L=100 A=80`.

<!-- tabella: stampaggio-plastiche.csv | polimero=polimero; ritiro min %=ritiro_min_pct; max %=ritiro_max_pct; parete min mm=parete_min_mm; max mm=parete_max_mm; fuso °C=T_fuso_C; stampo °C=T_stampo_C; estrazione °C=T_estrazione_C -->
| polimero | ritiro min % | max % | parete min mm | max mm | fuso °C | stampo °C | estrazione °C |
|---|---|---|---|---|---|---|---|
| ABS | 0.4 | 0.7 | 1.1 | 3.6 | 230 | 60 | 90 |
| PC | 0.5 | 0.7 | 1 | 3.8 | 300 | 100 | 125 |
| PP | 1 | 2.5 | 0.6 | 3.8 | 230 | 40 | 90 |
| PE-HD | 1.5 | 4 | 0.8 | 5 | 220 | 30 | 90 |
| PA6 | 0.7 | 1.5 | 0.8 | 2.9 | 250 | 80 | 140 |
| PA66-GF30 | 0.3 | 0.8 | 0.8 | 2.9 | 280 | 80 | 165 |
| POM | 1.8 | 2.5 | 0.8 | 3 | 205 | 100 | 140 |
| PMMA | 0.2 | 0.6 | – | – | 240 | 75 | 94 |
| PS | 0.3 | 0.6 | 0.9 | 3.8 | 220 | 40 | 80 |
| PBT | 1.5 | 2.2 | 0.6 | 3.2 | 255 | 80 | 140 |
| TPU | 0.6 | 1.8 | – | – | 205 | 40 | 68 |
<!-- /tabella -->

- Amorfi (ABS, PC, PMMA, PS): ritiro piccolo e uniforme, buoni per tolleranze strette. Semicristallini (POM, PA, PP, PE, PBT): ritiro grande e diverso lungo e di traverso al flusso.
- PA assorbe umidità: cresce dello 0,2–0,6 % e perde rigidezza.
- Tempo di raffreddamento: t = s²/(π²·a)·ln(4/π·(Tf − Ts)/(Te − Ts)): cresce col **quadrato** della parete.
- Forza di chiusura: 3–5 kN per cm² di area proiettata, più per pareti sottili.

## Regole di progetto

| Elemento | Regola (T = parete) |
|---|---|
| parete | uguale ovunque; variazioni al massimo 15 % (amorfi 25 %), con rampa lunga 3·T |
| nervatura | base 0,5–0,6·T, altezza fino a 3·T, distanza almeno 2·T, sformo 0,5–1° |
| colonnetta per vite | foro 0,8·d vite, esterno 2–2,5·d, staccata dalla parete con nervature |
| sformo | 0,5° per 25 mm di profondità come minimo, 1–2° normale; +1° ogni 0,02 mm di profondità della goffratura |
| raccordo interno | 0,5·T; esterno = interno + T |
| fori ciechi | profondità fino a 2·d (sotto 5 mm) o 3·d |
| sottosquadri | evitali: ognuno chiede un carrello |

## Agganci a scatto (snap fit)

Mensola a sezione costante: freccia ammessa y = 0,67·ε·L²/t; forza P = b·t²·E·ε / (6·L), con ε deformazione ammessa.

| Polimero (verifica C) | ε una volta | ε ripetuta |
|---|---|---|
| ABS | 7 % | 4 % |
| PC | 4 % | 2,4 % |
| PA66 a umidità ambiente | 6 % | 4 % |
| POM | 6 % | 3 % |
| PP | 8 % | 5 % |

Esempio: ABS, L = 15, t = 2, ε = 4 %: y = 0,67·0,04·225/2 = 3,0 mm. Raccordo alla radice almeno 0,5·t. In stampa 3D FDM usa metà di questi valori e stampa la linguetta sdraiata.

## Difetti

| Difetto | Rimedio |
|---|---|
| risucchio, vuoti | nervature più sottili, più pressione di mantenimento |
| deformazione | parete e raffreddamento uniformi, meno fibra orientata |
| linee di giunzione | sposta il punto di iniezione, più temperatura |
| bave | più forza di chiusura, meno pressione |
| bruciature | sfiati 0,01–0,03 mm, iniezione più lenta |

Tolleranze: ISO 20457 al posto di DIN 16742; in pratica ±0,1 mm su 25 mm per amorfi, ±0,2 per semicristallini.

## Altri processi per la plastica (verifica C)

| Processo | Parete mm | Sformo | Tolleranza | Quando |
|---|---|---|---|---|
| termoformatura | 0,8–12 | 1,5–3°; stampo maschio 4–5° | ±0,8 mm fino a 300 mm | vaschette, carter grandi, da 100 pezzi |
| soffiaggio | 0,3–3 | – | ±1 % | bottiglie, serbatoi, da 10000 pezzi |
| rotazionale | 2–12 | 1–2° | ±2–3 % | serbatoi grandi, piccola serie |
| compressione, termoindurenti | 1,5–10 | 0,1–1° | ±0,2–0,5 mm | isolatori, manici |
| estrusione di profili | – | – | ±0,3 mm su 3; ±3 mm su 400 | tubi, guarnizioni, canaline |

- Termoformatura: profondità fino alla larghezza, oltre si assottiglia negli angoli. Soffiaggio: il pezzo al massimo 3 volte il tubo di partenza.
- Pochi pezzi: [stampa 3D](stampa-3d.md) o fresatura da lastra.
