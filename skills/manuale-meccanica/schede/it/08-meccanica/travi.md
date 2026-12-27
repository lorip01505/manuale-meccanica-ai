---
id: travi
en: beams
titolo: Travi inflesse: momenti massimi e frecce
sezione: 08 Meccanica
norme: []
parole: [trave, trave continua, più appoggi, freccia, flessione, momento flettente, mensola, appoggiata, incastro, carico distribuito, carico concentrato, beam, deflection, sbalzo, quanto si abbassa, quanto si piega, flettere, Castigliano, energia di deformazione, mensola a L, freccia di un telaio, braccio a L]
dati: []
verifica: A
fonti: [F00, F190]
---
# Travi inflesse

> In breve: σ = M / W, freccia ∝ L³ / (E·I) con carico concentrato. Unità coerenti: N, mm, MPa.

P carico concentrato in N, q carico distribuito in N/mm, L luce in mm, E in MPa, I in mm⁴. Tutte le formule sono state ricontrollate risolvendo numericamente l'equazione della linea elastica.

## Formule

Calcolo diretto: `python manuale.py calcola trave schema=mensola-punta F=1000 L=500 sezione=IPE100`.

| Schema | M massimo | Dove | Freccia massima | Dove |
|---|---|---|---|---|
| mensola, P all'estremità | P·L | incastro | P·L³ / (3·E·I) | estremità |
| mensola, q uniforme | q·L² / 2 | incastro | q·L⁴ / (8·E·I) | estremità |
| appoggiata, P in mezzeria | P·L / 4 | mezzeria | P·L³ / (48·E·I) | mezzeria |
| appoggiata, q uniforme | q·L² / 8 | mezzeria | 5·q·L⁴ / (384·E·I) | mezzeria |
| appoggiata, P a distanze a e b dagli appoggi | P·a·b / L | sotto il carico | P·b·(L² − b²)^1,5 / (9·√3·E·I·L), con b ≤ a | a √((L² − b²)/3) dall'appoggio lontano dal carico |
| doppio incastro, P in mezzeria | P·L / 8 | incastri e mezzeria | P·L³ / (192·E·I) | mezzeria |
| doppio incastro, q uniforme | q·L² / 12 | incastri | q·L⁴ / (384·E·I) | mezzeria |
| incastro–appoggio, P in mezzeria | 3·P·L / 16 | incastro | P·L³ / (107,3·E·I) | 0,553·L dall'incastro |
| incastro–appoggio, q uniforme | q·L² / 8 | incastro | q·L⁴ / (184,6·E·I) | 0,578·L dall'incastro |
| mensola, coppia C in punta | C | tutta | C·L² / (2·E·I) | estremità |
| appoggiata, coppia C a un appoggio | C | appoggio | C·L² / (15,6·E·I) | 0,423·L da quell'appoggio |
| appoggiata con sbalzo c, P in punta | P·c | appoggio | P·c²·(L + c) / (3·E·I) | punta |

## Travi continue, campate uguali L e carico q ovunque

| Campate | M sugli appoggi interni / (q·L²) | M in campata / (q·L²) | Reazioni / (q·L) |
|---|---|---|---|
| 2 | −0,125 | 0,070 | 0,375 – 1,25 – 0,375 |
| 3 | −0,100 | 0,080 – 0,025 – 0,080 | 0,4 – 1,1 – 1,1 – 0,4 |
| 4 | −0,107 – −0,071 – −0,107 | 0,077 – 0,036 – 0,036 – 0,077 | 0,393 – 1,143 – 0,929 – 1,143 – 0,393 |

L'appoggio vicino all'estremità prende sempre più della sua campata. Freccia massima con 3 campate: 0,0069·q·L⁴/(E·I), circa metà della trave appoggiata. Un appoggio che cede cambia tutto: verifica anche il caso senza. Per altri schemi: equazione dei tre momenti, oppure una trave alla volta con i momenti agli estremi.

## Energia di deformazione e Castigliano

Per telai a L e bracci di robot, dove le formule pronte non bastano: lo spostamento sotto una forza è la derivata dell'energia, f = ∂U/∂F.

- Energia: N²·L/(2·E·A) per trazione, ∫M²/(2·E·I) per flessione, T²·L/(2·G·J) per torsione.

| Mensola a L: colonna lunga H, braccio lungo a, forza F in punta | Freccia sotto la forza |
|---|---|
| forza nel piano della L | F·a³/(3·E·I) + F·a²·H/(E·I) |
| forza perpendicolare al piano | F·(a³ + H³)/(3·E·I) + F·a²·H/(G·J) |

Il secondo termine pesa spesso più del primo: irrigidire solo il braccio serve a poco.

## Esempio

Mensola IPE100, L = 500 mm, P = 1000 N. I = 171·10⁴ mm⁴, W = 34,2·10³ mm³, E = 210 000 MPa.
M = 500 000 N·mm; σ = 14,6 MPa; freccia = 1000·500³ / (3·210000·171·10⁴) = 0,116 mm.

## Limiti di validità

- Travi snelle, L/h oltre 10; per travi tozze aggiungi la freccia per taglio.
- Incastro reale: cede sempre un po', quindi la freccia vera è maggiore. Per giunti di robot la cedevolezza dei cuscinetti spesso domina.
- Più carichi: somma gli effetti (materiale elastico, piccoli spostamenti).
- Freccia ammissibile: dipende dalla funzione; riferimenti correnti L/300–L/500 per strutture, molto meno per macchine (verifica C).

Vedi [sezioni](sezioni.md), [resistenza](resistenza.md), [statica](statica.md), [vibrazioni](vibrazioni-equilibratura.md), [profilati](../09-costruzione-macchine/profilati.md).
