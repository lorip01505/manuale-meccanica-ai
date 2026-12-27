---
id: travature
en: trusses
titolo: Travature reticolari piane: sforzi nelle aste
sezione: 08 Meccanica
norme: []
parole: [travatura reticolare, travatura, reticolare, aste, nodi, tirante, puntone, capriata, traliccio, metodo dei nodi, metodo di Ritter, isostatica, iperstatica, struttura a triangoli, ponte a triangoli, telaio di aste, aste incernierate]
dati: []
verifica: A
fonti: [F00]
---
# Travature reticolari

> In breve: triangoli di aste incernierate, con i carichi **solo nei nodi**: ogni asta è tirata o compressa, mai inflessa. Le compresse vanno verificate al carico di punta.

## Calcolo diretto

`python manuale.py calcola travatura nodi=A:0x0/B:2000x0/C:1000x1500 aste=AB/BC/CA supporti=A:xy/B:y carichi=C:0x-5000 sezione=tubo:30x2 Re=235`

- Coordinate in mm, forze in N, y verso l'alto. Separatore «/», perché «;» in PowerShell chiude il comando.
- Appoggi: `A:xy` cerniera, `B:y` carrello. Con la sezione calcola anche la sicurezza dell'asta più critica e lo spostamento.
- Funziona anche per travature iperstatiche, con aste tutte della stessa sezione.

## È una struttura o un meccanismo?

Con n nodi, a aste e r reazioni:

| Conteggio | Significato |
|---|---|
| a + r < 2·n | labile: si muove |
| a + r = 2·n | isostatica, se i triangoli sono completi |
| a + r > 2·n | iperstatica |

Il conteggio non basta: un quadrilatero senza diagonale è labile anche se altrove c'è un'asta in più. Il calcolo se ne accorge e avvisa.

## A mano

- Nodi: equilibrio di ogni nodo, partendo da uno con due sole aste incognite.
- Ritter: taglia tre aste e scrivi il momento attorno all'incrocio di due di esse: resta solo la terza.
- Aste scariche: due aste non allineate in un nodo senza carico; la terza asta di un nodo dove le altre due sono allineate e non c'è carico.
- Correnti di una trave reticolare alta h: N = M / h; diagonali: N = V / sin α.

## Progetto (guida, verifica C)

- Altezza 1/8–1/12 della luce, diagonali tra 35° e 55°.
- Diagonali tirate lunghe e montanti compressi corti: conviene sempre comprimere le aste corte.
- Gli assi delle aste devono incontrarsi in un punto: un'eccentricità e aggiunge un momento N·e.
- Nodi saldati o imbullonati non sono cerniere perfette: con aste snelle (lunghezza oltre 15 altezze) la flessione secondaria si trascura.
- Compressione: [carico di punta](instabilita.md) con β = 1; fuori dal piano la lunghezza libera può essere più lunga. Sezioni: [sezioni](sezioni.md), [profilati](../09-costruzione-macchine/profilati-u-l.md).

## Esempio

Capriata di luce 2 m alta 1,5 m con 5 kN in cima: puntoni −3005 N, catena +1667 N, reazioni 2500 N. Con tubo 30×2 il puntone lungo 1803 mm ha sicurezza 3,7 al carico di punta.
