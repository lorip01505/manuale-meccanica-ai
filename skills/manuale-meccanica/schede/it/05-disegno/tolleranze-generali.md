---
id: tolleranze-generali
en: general-tolerances
titolo: Tolleranze generali (ISO 2768:2026, ex ISO 2768-1 e 2768-2)
sezione: 05 Disegno e tecniche di progettazione
norme: [ISO 2768, ISO 2768-1, ISO 2768-2, ISO 22081, ISO 13715]
parole: [tolleranze generali, quote senza tolleranza, 2768-m, 2768-mK, classe m, classe f, smussi, raggi, angoli, interassi, general tolerances]
dati: [tolleranze-generali-iso2768.csv]
verifica: A
fonti: [F01, F18, F37]
---
# Tolleranze generali

> In breve: la vecchia nota «ISO 2768-mK» cita norme **ritirate**. Dal novembre 2026 vale ISO 2768:2026 (classi f m c v, stessi valori) e copre solo grandezze lineari e angoli: **non** interassi, distanze, smussi e raggi.

## Che cosa è cambiato

| Norma | Stato | Conseguenza |
|---|---|---|
| ISO 2768-1:1989 | ritirata nel 2026 → ISO 2768:2026 | stessi valori f m c v per grandezze lineari e angoli |
| ISO 2768-2:1989 | ritirata nel 2021 → ISO 22081:2021 | classi H K L non più prescrivibili |

Secondo l'analisi della nuova edizione (F37): escluse le distanze, come gli interassi tra fori; tolti i valori per smussi e raggi esterni; campo esteso a qualsiasi materiale e processo.

## Che cosa scrivere su un disegno nuovo

1. Nota generale con l'anno: ISO 2768:2026, classe m (la forma esatta dell'indicazione va presa dal testo della norma).
2. Interassi e posizioni: tolleranza propria oppure tolleranza di posizione, vedi [tolleranze geometriche](tolleranze-geometriche.md).
3. Smussi e raggi: quota con tolleranza propria, oppure ISO 13715 per gli spigoli.
4. Forma e orientamento generali: ISO 22081:2021, con valori scelti dal progettista.

## Grandezze lineari, ± mm

<!-- tabella: tolleranze-generali-iso2768.csv | oltre=oltre_mm; fino=fino_mm; f=f; m=m; c=c; v=v | tipo~lineari -->
| oltre | fino | f | m | c | v |
|---|---|---|---|---|---|
| 0.5 | 3 | 0.05 | 0.1 | 0.2 | – |
| 3 | 6 | 0.05 | 0.1 | 0.3 | 0.5 |
| 6 | 30 | 0.1 | 0.2 | 0.5 | 1 |
| 30 | 120 | 0.15 | 0.3 | 0.8 | 1.5 |
| 120 | 400 | 0.2 | 0.5 | 1.2 | 2.5 |
| 400 | 1000 | 0.3 | 0.8 | 2 | 4 |
| 1000 | 2000 | 0.5 | 1.2 | 3 | 6 |
| 2000 | 4000 | – | 2 | 4 | 8 |
<!-- /tabella -->

Il primo intervallo parte da 0,5 mm compreso; sotto 0,5 mm la tolleranza va scritta accanto alla quota.

## Angoli, ± (lato più corto dell'angolo in mm)

<!-- tabella: tolleranze-generali-iso2768.csv | oltre=oltre_mm; fino=fino_mm; f=f; m=m; c=c; v=v | tipo~angoli -->
| oltre | fino | f | m | c | v |
|---|---|---|---|---|---|
| 0 | 10 | 1° | 1° | 1°30' | 3° |
| 10 | 50 | 0°30' | 0°30' | 1° | 2° |
| 50 | 120 | 0°20' | 0°20' | 0°30' | 1° |
| 120 | 400 | 0°10' | 0°10' | 0°15' | 0°30' |
| 400 | – | 0°5' | 0°5' | 0°10' | 0°20' |
<!-- /tabella -->

## Smussi e raggi esterni, ± mm: solo per leggere disegni con ISO 2768-1:1989

<!-- tabella: tolleranze-generali-iso2768.csv | oltre=oltre_mm; fino=fino_mm; f=f; m=m; c=c; v=v | tipo~smussi -->
| oltre | fino | f | m | c | v |
|---|---|---|---|---|---|
| 0.5 | 3 | 0.2 | 0.2 | 0.4 | 0.4 |
| 3 | 6 | 0.5 | 0.5 | 1 | 1 |
| 6 | – | 1 | 1 | 2 | 2 |
<!-- /tabella -->

## Classi H K L: solo per leggere disegni con ISO 2768-2:1989

Rettilineità e planarità, in mm:

| Classe | ≤10 | 10–30 | 30–100 | 100–300 | 300–1000 | 1000–3000 |
|---|---|---|---|---|---|---|
| H | 0,02 | 0,05 | 0,1 | 0,2 | 0,3 | 0,4 |
| K | 0,05 | 0,1 | 0,2 | 0,4 | 0,6 | 0,8 |
| L | 0,1 | 0,2 | 0,4 | 0,8 | 1,2 | 1,6 |

Perpendicolarità (lato corto) e simmetria, in mm:

| Classe | Perp. ≤100 | 100–300 | 300–1000 | 1000–3000 | Simm. ≤100 | 100–300 | 300–1000 | 1000–3000 |
|---|---|---|---|---|---|---|---|---|
| H | 0,2 | 0,3 | 0,4 | 0,5 | 0,5 | 0,5 | 0,5 | 0,5 |
| K | 0,4 | 0,6 | 0,8 | 1 | 0,6 | 0,6 | 0,8 | 1 |
| L | 0,6 | 1 | 1,5 | 2 | 0,6 | 1 | 1,5 | 2 |

Oscillazione circolare: H 0,1 – K 0,2 – L 0,5 mm.
