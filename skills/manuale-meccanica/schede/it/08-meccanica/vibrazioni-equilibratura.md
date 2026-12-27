---
id: vibrazioni-equilibratura
en: vibration-balancing
titolo: Vibrazioni, risonanza, isolamento ed equilibratura
sezione: 08 Meccanica
norme: [ISO 21940-11, ISO 20816-3]
parole: [vibrazione, vibrazioni, risonanza, frequenza propria, frequenza naturale, smorzamento, antivibranti, isolamento, velocità critica, equilibratura, squilibrio, grado G6.3, bilanciatura, trema, vibra troppo, frequenza di risonanza, risuona, il telaio vibra, Hz, piedini in gomma, ventola squilibrata]
dati: []
verifica: A/B
fonti: [F137, F138, F00]
---
# Vibrazioni ed equilibratura

> In breve: calcola la frequenza propria e tienila lontana da quella che eccita, sotto 0,7 o sopra 1,4 volte. Per isolare serve una frequenza propria almeno 3 volte più bassa.

## Frequenza propria

| Sistema | f in Hz |
|---|---|
| massa m su rigidezza k | √(k/m) / (2·π), con k in N/m |
| dalla freccia statica δ in mm | 15,76 / √δ |
| albero, prima velocità critica | n = 946 / √δ giri/min |
| disco J su albero di rigidezza torsionale kt | √(kt/J) / (2·π) |

Molle in parallelo: k = k₁ + k₂. In serie: 1/k = 1/k₁ + 1/k₂.

## Travi

Calcolo diretto: `python manuale.py calcola vibrazione schema=mensola sezione=tubo:30x2 L=400 massa=1.5 n=1400`.

Solo peso proprio: f = λ² / (2·π·L²) · √(E·I / (ρ·A)). Con una massa M: k nel punto della massa e M + c·m_trave (verifica A, ricalcolati).

| Schema | λ² dei primi tre modi | k | c |
|---|---|---|---|
| mensola, massa in punta | 3,516 – 22,03 – 61,70 | 3·E·I/L³ | 0,236 |
| appoggiata, massa in mezzo | 9,870 – 39,48 – 88,83 | 48·E·I/L³ | 0,486 |
| doppio incastro, massa in mezzo | 22,37 – 61,67 – 120,9 | 192·E·I/L³ | 0,371 |
| incastro e appoggio, massa in mezzo | 15,42 – 49,96 – 104,2 | 110·E·I/L³ | 0,445 |

A pari sezione conta il rapporto E/ρ: acciaio e alluminio danno quasi la stessa frequenza se la trave porta solo se stessa.

## Isolare

Forza trasmessa / forza che eccita = √((1 + (2·ζ·r)²) / ((1 − r²)² + (2·ζ·r)²)), con r = f_eccitante / f_propria.

| r | Effetto con ζ 0,05 |
|---|---|
| 0,5 | × 1,33 |
| 1 | × 10: risonanza |
| 1,41 | × 1: da qui in su si isola |
| 2 | × 0,34 |
| 3 | × 0,13 |
| 4 | × 0,072 |

- Regola pratica: r = 3–4 toglie circa il 90 %. Per una macchina a 1500 giri/min serve una freccia statica degli antivibranti di 3,6–6,4 mm.
- Più smorzamento abbassa la punta di risonanza ma peggiora l'isolamento sopra.

| Smorzamento ζ tipico (verifica C) |  |
|---|---|
| struttura saldata in acciaio | 0,001–0,02 |
| struttura imbullonata | 0,005–0,07 |
| compositi in fibra | 0,002–0,02 |
| supporti in gomma | 0,03–0,20 |

## Equilibratura di rotori rigidi (ISO 21940-11)

Calcolo diretto: `python manuale.py calcola equilibratura massa=5 n=3000 G=6.3 r=60 piani=2`.

Squilibrio residuo ammesso U = 9549·G·m / n, in g·mm con m in kg e n in giri/min.

| Grado | Rotori tipici (verifica B) |
|---|---|
| G 0,4 | mandrini di precisione, giroscopi |
| G 1 | azionamenti di rettificatrici |
| G 2,5 | turbine, azionamenti di macchine utensili |
| G 6,3 | ventilatori, pompe, macchine in genere |
| G 16 | alberi cardanici, frantoi |
| G 40 | ruote d'auto |

- Un piano di correzione basta per dischi stretti (larghezza sotto metà del diametro, bassa velocità); altrimenti due piani.
- Prima di equilibrare in macchina: gioco della chiavetta, eccentricità, sporco, viti di fissaggio diverse tra loro.

## Vibrazione ammessa di una macchina (ISO 20816-3)

Velocità efficace misurata sui supporti, mm/s: limite superiore delle zone A, B, C (verifica B).

| Macchina | Supporto rigido | Supporto flessibile |
|---|---|---|
| 15–300 kW | 1,4 / 2,8 / 4,5 | 2,3 / 4,5 / 7,1 |
| oltre 300 kW | 2,3 / 4,5 / 7,1 | 3,5 / 7,1 / 11 |

A: macchina nuova. B: va bene per anni. C: solo per poco tempo. Oltre: danno.

## Se una macchina vibra

| Frequenza rispetto ai giri | Causa probabile (verifica C) |
|---|---|
| 1 × | squilibrio, eccentricità |
| 2 × | disallineamento dei giunti, albero piegato |
| molte armoniche | giochi, viti lente |
| denti × giri | ingranaggi o cinghia dentata |
| passi al secondo | motore passo-passo: microstep, rampa diversa, smorzatore |
