---
id: assonometrie-sviluppi
en: axonometry-developments
titolo: Assonometrie e sviluppi piani di cilindri e coni
sezione: 05 Disegno e tecniche di progettazione
norme: [ISO 5456-3, ISO 5456-2]
parole: [assonometria, isometrica, dimetrica, cavaliera, vista 3D, disegno in prospettiva, sviluppo di un cono, sviluppo di un cilindro, tronco di cono, virola, tramoggia, gomito a spicchi, intersezione]
dati: []
verifica: A/B
fonti: [F154, F00]
---
# Assonometrie e sviluppi

> In breve: l'assonometria mostra la forma, non serve per le quote di costruzione. Lo sviluppo si calcola sempre sulla **fibra media** della lamiera: diametro esterno meno lo spessore.

## Assonometrie (ISO 5456-3)

| Tipo | Assi rispetto all'orizzontale | Scale sugli assi | Quando |
|---|---|---|---|
| isometrica | 30° – 30° – verticale | 1 : 1 : 1 (vere 0,816) | tre facce ugualmente importanti |
| dimetrica | 7° – 42° – verticale | 1 : 0,5 : 1 | una faccia più importante |
| cavaliera | 0° – 45° – verticale | 1 : 1 : 1 | faccia frontale in vera forma, schizzi |
| cavaliera ridotta (cabinet) | 0° – 45° – verticale | 1 : 0,5 : 1 | come sopra, meno deformata |
| planometrica | pianta in vera forma ruotata | 1 : 1 : 1 | edifici, impianti |

- Disegnata con scale 1 : 1 : 1 l'isometrica viene 1,22 volte più grande del vero.
- Un cerchio di diametro D in isometrica è un'ellisse di assi 1,22·D e 0,71·D.
- Nel CAD: una vista isometrica piccola in un angolo della tavola basta, senza quote.

## Sviluppi

Calcolo diretto: `python manuale.py calcola sviluppo tipo=tronco D=200 d=100 h=150 s=2`; tipi: cilindro, cono, tronco.

Con D e d diametri medi, cioè esterni meno lo spessore s:

| Solido | Sviluppo |
|---|---|
| cilindro, altezza h | rettangolo π·D × h |
| cilindro tagliato obliquo, angolo α | altezza lungo il giro h₀ + (D/2)·tan α·(1 − cos θ), con θ da 0 a 360° |
| cono, altezza h | settore di raggio R = √(h² + (D/2)²), angolo 180·D/R in gradi |
| tronco di cono | generatrice g = √(h² + ((D − d)/2)²); R = g·D/(D − d); r = R − g; angolo 180·D/R |
| gomito a n spicchi, angolo totale φ | taglio di ogni faccia φ/(2·(n − 1)); i due spicchi estremi sono metà degli altri |
| raccordo da quadro a tondo | triangoli tra gli spigoli e i punti del cerchio, uno per volta |

- Aggiungi il lembo per saldare o aggraffare e controlla che il pezzo stia nella lamiera.
- Lamiera piegata con raggi piccoli: lo sviluppo si fa con il fattore K, vedi [lamiera](../07-tecnologia/lamiera.md).
- Raggio minimo di calandratura circa 50 volte lo spessore senza invito, meno con bordi già piegati (verifica C).

## Intersezioni

- Due cilindri con assi che si incontrano: se i diametri sono uguali la curva appare come due rette a 45°; altrimenti è una curva che entra nel cilindro grande.
- Profondità della sella per un tubo r su un tubo R: R − √(R² − r²). Con r 20 e R 50 fa 4,2 mm.
- Sul disegno un'intersezione piccola si può semplificare con una retta o un arco.

## Esempio

Tronco esterno Ø200 e Ø100, alto 150, lamiera 2 mm: diametri medi 198 e 98, settore R 313,1 e r 155,0 mm, angolo 113,8°.
