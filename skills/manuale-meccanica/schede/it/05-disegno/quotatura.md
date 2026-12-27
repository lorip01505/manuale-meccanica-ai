---
id: quotatura
en: dimensioning
titolo: Quotatura: regole, simboli, sistemi di quote
sezione: 05 Disegno e tecniche di progettazione
norme: [ISO 129-1, ISO 14405-1, ISO 3098-1, ISO 128-2]
parole: [quotatura, quote, quotare, linea di misura, simboli di quotatura, quota ausiliaria, quota funzionale, quote in serie, quote in parallelo, altezza dei caratteri, come si quota, lamatura simbolo, messa in tavola, due quote di fila, dallo stesso spigolo, freccia di quota, quota doppia]
dati: []
verifica: B/C
fonti: [F149, F00]
---
# Quotatura

> In breve: ogni quota una sola volta, nella vista dove la forma si capisce meglio, partendo dalle superfici che funzionano (appoggi, sedi, centraggi). Una catena di quote non si chiude mai.

## Regole

1. Prima le quote **funzionali** (accoppiamenti, interassi, appoggi), poi quelle per costruire, poi quelle per controllare.
2. Unità mm senza scriverla; un'altra unità va indicata. Gli angoli in gradi.
3. La linea di misura sta fuori dal pezzo quando si può, la quota sopra la linea, leggibile dal basso o da destra.
4. Mai usare come linea di misura un asse o uno spigolo; mai quotare spigoli nascosti.
5. Quota ausiliaria tra parentesi, senza tolleranza: (35). Quota teorica esatta in un riquadro, per le [tolleranze geometriche](tolleranze-geometriche.md).
6. Elementi uguali: numero × quota, per esempio 4 × Ø5,5.
7. Una quota non in scala va sottolineata.
8. Fori: diametro, profondità e posizione dalla superficie di riferimento o dal centro, non dallo spigolo grezzo.

## Simboli

| Simbolo | Significato | Esempio |
|---|---|---|
| Ø | diametro | Ø20 H7 |
| R | raggio | R5 |
| SØ, SR | sfera: diametro, raggio | SØ30 |
| □ | quadrato | □12 |
| ⌒ | lunghezza di un arco | ⌒40 |
| t= | spessore di un pezzo piatto | t=2 |
| ↧ | profondità | Ø6 ↧12 |
| ⌴ | lamatura cilindrica | ⌴Ø10 ↧5,5 |
| ⌵ | svasatura | ⌵Ø12 × 90° |
| 2 × 45° | smusso a 45°; altri angoli si quotano a parte | 1 × 45° |
| ▷ | conicità, con il rapporto | ▷ 1:10 |
| M | filetto metrico, profondità utile e del preforo | M6 × 12 / 16 |

## Sistemi

| Sistema | Come | Quando |
|---|---|---|
| in serie | una quota dopo l'altra | solo se conta ogni distanza singola: gli errori si sommano |
| in parallelo | tutte dalla stessa superficie | caso normale per sedi e fori lavorati in un piazzamento |
| sovrapposte, da un'origine | una linea sola con zero e frecce | molti fori in poco spazio |
| a coordinate | tabella con X, Y, Ø | piastre forate e CNC |

Catena chiusa: se A + B = C, quota due e lascia la terza tra parentesi. Quanto si accumula: [catena di tolleranze](catena-tolleranze.md).

## Tolleranza accanto alla quota

| Forma | Esempio |
|---|---|
| classe ISO 286 | Ø20 H7 |
| scostamenti | 20 +0,1 / −0,05 |
| simmetrica | 20 ± 0,1 |
| limiti | 20,1 – 19,95 |
| accoppiamento nel complessivo | Ø20 H7/g6 |
| nessuna: vale la nota generale | [tolleranze generali](tolleranze-generali.md) |

Quota con la tolleranza più larga che funziona ancora: passare da ± 0,1 a ± 0,02 costa circa il doppio, a ± 0,005 da 4 a 8 volte (verifica C).

## Caratteri e linee

| Foglio | Linea grossa / fine | Altezza dei caratteri (ISO 3098) |
|---|---|---|
| A4, A3, A2 | 0,5 / 0,25 mm (oppure 0,35 / 0,18) | 3,5 mm (minimo 2,5) |
| A1, A0 | 0,7 / 0,35 mm | 5 mm |

Serie delle linee: 0,13 0,18 0,25 0,35 0,5 0,7 1 1,4 2; dei caratteri: 1,8 2,5 3,5 5 7 10 14 20.

## Controllo prima di consegnare

- Si può costruire il pezzo solo con il disegno, senza calcolare nulla?
- Ogni quota è misurabile con uno strumento vero?
- Ci sono materiale, trattamento, rugosità generale, tolleranze generali con l'anno, stato degli [spigoli](particolari-lavorazione.md), scala, simbolo del primo diedro, massa?
- Nel CAD le quote dello schizzo sono le stesse della tavola: se cambi il modello cambia il disegno.
