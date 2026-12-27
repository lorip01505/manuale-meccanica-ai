---
id: spine
en: pins
titolo: Spine cilindriche ed elastiche
sezione: 09 Costruzione di macchine
norme: [ISO 8734, ISO 2338, ISO 8752, DIN 6325, DIN 1481]
parole: [spina, spina cilindrica, spina elastica, spina di centraggio, dowel, roll pin, taglio spina, foro spina, posizionamento, spring pin]
dati: [spine-elastiche-iso8752.csv]
verifica: A
fonti: [F13, F25, F46]
---
# Spine

> In breve: `python manuale.py spina 6`. Per posizionare due pezzi usa spine cilindriche temprate ISO 8734 in fori alesati H7. La spina elastica ISO 8752 vuole solo un foro H12 e fissa, ma centra peggio.

## Spine cilindriche

| Norma | Tipo | Tolleranza d |
|---|---|---|
| ISO 8734 (DIN 6325, UNI 6364) | temprata e rettificata | m6 |
| ISO 2338 (DIN 7, UNI 1707) | non temprata | m6 oppure h8 |

Diametri usuali ISO 8734: 1 – 1,5 – 2 – 2,5 – 3 – 4 – 5 – 6 – 8 – 10 – 12 – 16 – 20 mm.

Montaggio usuale (verifica C): foro H7 passante o con sfogo dell'aria; due spine il più lontane possibile; mai tre. Se il pezzo si smonta spesso, una delle due piastre con foro F7 o G7. Due spine precise richiedono fori lavorati insieme, oppure una spina tonda e una spianata.

## Spine elastiche ISO 8752 (serie pesante), mm

Foro = diametro nominale, tolleranza H12. Taglio minimo garantito su due sezioni, acciaio.

<!-- tabella: spine-elastiche-iso8752.csv | d nominale=d_nominale_mm; d1 min libero=d1_min_mm; d1 max libero=d1_max_mm; s=s_mm; taglio doppio kN=taglio_doppio_min_kN -->
| d nominale | d1 min libero | d1 max libero | s | taglio doppio kN |
|---|---|---|---|---|
| 1 | 1.2 | 1.3 | 0.2 | 0.7 |
| 1.5 | 1.7 | 1.8 | 0.3 | 1.58 |
| 2 | 2.3 | 2.4 | 0.4 | 2.82 |
| 2.5 | 2.8 | 2.9 | 0.5 | 4.38 |
| 3 | 3.3 | 3.5 | 0.6 | 6.32 |
| 3.5 | 3.8 | 4 | 0.75 | 9.06 |
| 4 | 4.4 | 4.6 | 0.8 | 11.24 |
| 5 | 5.4 | 5.6 | 1 | 17.54 |
| 6 | 6.4 | 6.7 | 1.2 | 26.04 |
| 8 | 8.5 | 8.8 | 1.5 | 42.76 |
| 10 | 10.5 | 10.8 | 2 | 70.16 |
| 12 | 12.5 | 12.8 | 2.5 | 104.1 |
| 14 | 14.5 | 14.8 | 3 | 144.7 |
| 16 | 16.5 | 16.8 | 3 | 171 |
| 20 | 20.5 | 20.9 | 4 | 280.6 |
<!-- /tabella -->

- Su una sola sezione di taglio il valore si dimezza. Con carichi dinamici applica una sicurezza.
- Orienta la fessura lungo la direzione del carico o come prescrive il produttore, non a caso.
