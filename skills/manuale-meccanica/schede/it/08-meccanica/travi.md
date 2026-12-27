---
id: travi
en: beams
titolo: Travi inflesse: momenti massimi e frecce
sezione: 08 Meccanica
norme: []
parole: [trave, freccia, flessione, momento flettente, mensola, appoggiata, incastro, carico distribuito, carico concentrato, beam, deflection, sbalzo, quanto si abbassa, quanto si piega, flettere]
dati: []
verifica: A
fonti: [F00]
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

## Esempio

Mensola IPE100, L = 500 mm, P = 1000 N. I = 171·10⁴ mm⁴, W = 34,2·10³ mm³, E = 210 000 MPa.
M = 500 000 N·mm; σ = 14,6 MPa; freccia = 1000·500³ / (3·210000·171·10⁴) = 0,116 mm.

## Limiti di validità

- Travi snelle, L/h oltre 10; per travi tozze aggiungi la freccia per taglio.
- Incastro reale: cede sempre un po', quindi la freccia vera è maggiore. Per giunti di robot la cedevolezza dei cuscinetti spesso domina.
- Più carichi: somma gli effetti (materiale elastico, piccoli spostamenti).
- Freccia ammissibile: dipende dalla funzione; riferimenti correnti L/300–L/500 per strutture, molto meno per macchine (verifica C).

Vedi [sezioni](sezioni.md), [resistenza](resistenza.md), [profilati](../09-costruzione-macchine/profilati.md).
