---
id: statica
en: statics
titolo: Statica: equilibrio, vincoli, baricentri, macchine semplici
sezione: 08 Meccanica
norme: []
parole: [statica, equilibrio, vincoli, reazioni vincolari, cerniera, carrello, incastro, baricentro, leva, carrucola, paranco, piano inclinato, ribaltamento, momento statico, quanto pesa sul giunto, tenere fermo il braccio, coppia da fermo, si ribalta, quanto tira ogni vite, lavori virtuali, ginocchiera, pinza a ginocchiera, vantaggio meccanico]
dati: []
verifica: A
fonti: [F00]
---
# Statica

> In breve: isola il corpo, disegna tutte le forze e le reazioni, poi scrivi tre equazioni nel piano: somma delle forze in x, in y e dei momenti uguale a zero.

## Vincoli

| Vincolo | Reazioni nel piano | Che cosa blocca |
|---|---|---|
| carrello, appoggio semplice, rullo | 1, perpendicolare al piano di appoggio | una traslazione |
| cerniera, perno | 2 | le traslazioni |
| biella, asta incernierata ai capi | 1, lungo l'asta | la distanza tra due punti |
| incastro | 3, due forze e un momento | tutto |
| pattino, guida | 2, una forza e un momento | la traslazione normale e la rotazione |

- Reazioni = 3: isostatica, bastano le equazioni di equilibrio. Reazioni > 3: iperstatica, serve la deformazione. Reazioni < 3: il corpo si muove.
- Nello spazio le equazioni sono 6: tre forze e tre momenti.
- Un corpo soggetto a due sole forze le ha uguali, opposte e sulla stessa retta; con tre forze non parallele le tre rette passano per un punto.

## Reazioni delle travi più comuni

| Schema | Primo appoggio A | Secondo appoggio B |
|---|---|---|
| F a distanza a da A, luce L | F·(L − a) / L | F·a / L |
| carico uniforme q | q·L / 2 | q·L / 2 |
| F su uno sbalzo c oltre B | −F·c / L (tira verso il basso) | F·(L + c) / L |
| mensola incastrata in A, F a distanza a | F e momento F·a | – |

Due supporti vicini con carico a sbalzo sono il caso tipico dell'albero con puleggia: la reazione del supporto B supera il carico.

## Baricentri

| Figura | Distanza dalla base |
|---|---|
| triangolo, altezza h | h / 3 |
| semicerchio, raggio r | 4·r / (3·π) = 0,424·r |
| arco di semicirconferenza | 2·r / π = 0,637·r |
| trapezio, base a, lato superiore b | h·(a + 2·b) / (3·(a + b)) |
| cono, piramide | h / 4 |
| semisfera piena | 3·r / 8 |

Figura composta: x = Σ(Aᵢ·xᵢ) / ΣAᵢ; i fori si sottraggono. Per i pesi usa le masse al posto delle aree.

## Macchine semplici

| Macchina | Forza P per il carico Q, senza attrito |
|---|---|
| leva, bracci p e q | Q·q / p |
| carrucola fissa / mobile | Q / 0,5·Q |
| paranco con n tratti di fune sul carico | Q / n; vera: Q / (n·η), η 0,9–0,95 per puleggia su bronzo, 0,98 su rotolamento (verifica C) |
| piano inclinato di angolo α | Q·sin α; con attrito Q·(sin α + μ·cos α) |
| verricello, tamburo r, manovella R | Q·r / R |
| ginocchiera, angolo α dalla linea dei perni | 2·Q·tan α |

- Cuneo e vite: vedi [viti trapezie](../09-costruzione-macchine/viti-trapezie.md) e [attriti](attriti-rendimenti.md).

## Lavori virtuali

In una macchina senza attriti il lavoro che entra è uguale a quello che esce: F1·s1 = F2·s2, coppia · angolo compresi. Basta guardare quanto si spostano i due punti.

- Vite: F = 2·π·T·η/passo. Paranco a n tratti: F = Q/(n·η).
- Ginocchiera, due bielle uguali inclinate di α rispetto alla linea di tiro: F = P/(2·tan α). A 5° la spinta si moltiplica per 5,7, a 1° per 29: per questo le pinze a leva bloccano.

## Ribaltamento e giunti di un robot

- Ribaltamento: momento stabilizzante / momento ribaltante attorno allo spigolo, almeno 1,5 (verifica C). Per una base imbullonata è la trazione sulle viti a decidere.
- Coppia statica su un giunto: Σ(mᵢ·g·xᵢ), con xᵢ distanza **orizzontale** dall'asse del giunto. Conta tutto ciò che sta dopo il giunto: bracci, motori, pinza, carico.
- Esempio: braccio 0,8 kg a 120 mm, motore 0,3 kg a 240 mm, carico 0,5 kg a 350 mm: (0,8·0,12 + 0,3·0,24 + 0,5·0,35)·9,81 = 3,36 N·m.
- Per la parte dinamica: [dinamica](dinamica.md).
