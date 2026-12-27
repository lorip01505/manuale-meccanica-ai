---
id: geometria-utile
en: useful-geometry
titolo: Geometria utile: archi, poligoni, fori in cerchio, tangenti, aree e volumi
sezione: 05 Disegno e tecniche di progettazione
norme: []
parole: [arco, corda, freccia di un arco, raggio dati corda e freccia, poligono regolare, esagono, spigoli e chiave, fori su un cerchio, fori equidistanti, coordinate dei fori, tangente, raccordo tra due rette, area, volume, tronco di cono, calotta, teorema dei coseni, Guldino, peso di un tondo, bolt circle]
dati: []
verifica: A
fonti: [F170, F00]
---
# Geometria utile

> In breve: due dati bastano per un arco; sei fori su un cerchio distano tra loro quanto il raggio; la tangente è perpendicolare al raggio. Le coordinate falle calcolare: a mente si sbaglia.

## Archi

Calcolo diretto: `python manuale.py calcola arco corda=100 freccia=10`

| Noti | Formula |
|---|---|
| corda c e freccia f | R = c² / (8·f) + f / 2 |
| raggio e corda | f = R − √(R² − c²/4) |
| raggio e freccia | c = 2·√(f·(2·R − f)) |
| angolo al centro θ | sin(θ/2) = c / (2·R); arco = 0,01745·R·θ° |
| area del segmento, θ in radianti | R²·(θ − sin θ) / 2 |

Esempio: corda 100 e freccia 10 danno R = 130, θ = 45,24°, arco lungo 102,6.

## Poligoni regolari

Calcolo diretto: `python manuale.py calcola poligono lati=6 chiave=13`

| Lati | spigoli / chiave | lato / chiave | area / chiave² |
|---|---|---|---|
| 3 | 2,0000 | 1,7321 | 1,2990 |
| 4 | 1,4142 | 1,0000 | 1,0000 |
| 5 | 1,2361 | 0,7265 | 0,9082 |
| 6 | 1,1547 | 0,5774 | 0,8660 |
| 8 | 1,0824 | 0,4142 | 0,8284 |
| 12 | 1,0353 | 0,2679 | 0,8038 |

- Chiave = cerchio inscritto; con lati pari è la distanza tra due facce opposte.
- Un esagono di chiave 13 ha spigoli 15,01: attorno a un dado da avvitare serve lo spazio della bussola, non dello spigolo.

## Fori su un cerchio

Calcolo diretto, con le coordinate: `python manuale.py calcola fori-cerchio D=80 fori=6 foro=9`

| Fori n | 3 | 4 | 5 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|---|
| interasse tra vicini / D | 0,8660 | 0,7071 | 0,5878 | 0,5000 | 0,3827 | 0,3090 | 0,2588 |

- Interasse = D·sin(180°/n); coordinate x = D/2·cos α, y = D/2·sin α, con α = α₀ + 360°·k/n.
- Per misurare un cerchio di fori pari: calibro tra i bordi esterni di due fori opposti, meno un diametro di foro.
- Nel CAD usa la ripetizione circolare con il numero di fori come parametro: le coordinate servono per controllare o per la macchina.

## Tangenti e raccordi

| Caso | Formula |
|---|---|
| tangente da un punto a distanza a dal centro | √(a² − R²) |
| tangente esterna a due cerchi, interasse C | √(C² − (R1 − R2)²) |
| tangente incrociata | √(C² − (R1 + R2)²) |
| raccordo r tra due rette ad angolo α | tangenza a r / tan(α/2) dallo spigolo, centro a r / sin(α/2) |
| pendenza 1:k | angolo = arctan(1/k) |
| conicità 1:k sul diametro | semiangolo = arctan(1/(2·k)) |

Esempio: raccordo 5 su uno spigolo a 90°: tangenza a 5, centro a 7,07 dallo spigolo.

## Triangoli

- Coseni: c² = a² + b² − 2·a·b·cos γ. Seni: a / sin α = b / sin β = c / sin γ.
- Area = a·b·sin γ / 2, oppure √(p·(p − a)·(p − b)·(p − c)) con p metà perimetro.

## Aree e volumi

| Figura | Formula |
|---|---|
| cerchio, corona | 0,7854·d²; 0,7854·(D² − d²) |
| ellisse, semiassi a e b | π·a·b |
| cono; tronco di cono | 0,2618·d²·h; 0,2618·h·(D² + D·d + d²) |
| sfera; calotta alta h | 0,5236·d³; π·h²·(R − h/3) |
| anello tondo (toro), raggio medio R, filo d | 4,935·R·d² |

- Solido di rotazione (Guldino): volume = area della sezione · 2·π · distanza del baricentro dall'asse.
- Massa in kg = volume in mm³ · densità in kg/dm³ / 10⁶. Tondo di acciaio: 0,006165·d² kg al metro; d 20 → 2,47 kg/m.
