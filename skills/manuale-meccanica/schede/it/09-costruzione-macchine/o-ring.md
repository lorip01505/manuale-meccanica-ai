---
id: o-ring
en: o-rings
titolo: O-ring: cave, schiacciamento, misure
sezione: 09 Costruzione di macchine
norme: [ISO 3601-1, ISO 3601-2, ISO 3601-3]
parole: [o-ring, oring, guarnizione, guarnizione toroidale, cava o-ring, sede o-ring, corda, schiacciamento, tenuta, tenuta statica, tenuta dinamica, estrusione, AS568, o-ring groove, seal, olio, pistone, stelo, perdita, trafilamento, tenuta assiale, flangia]
dati: [o-ring-cave.csv, o-ring-as568.csv]
verifica: A
fonti: [F01, F19, F52, F53, F54]
---
# O-ring

> In breve: `python manuale.py oring 20x2.5` stampa cava e diametri di fondo. Con queste cave la corda è schiacciata del 16–30 % in statica e dell'11–19 % in dinamica; la cava va riempita al massimo all'85 %.

## Cave, mm

<!-- tabella: o-ring-cave.csv | corda d2=d2_mm; radiale statica, prof.=t_statica_mm; radiale dinamica, prof.=t_dinamica_mm; radiale, largh.=b1_radiale_mm; assiale, prof.=h_assiale_mm; assiale, largh.=b4_assiale_mm; raggio max=r_max_mm -->
| corda d2 | radiale statica, prof. | radiale dinamica, prof. | radiale, largh. | assiale, prof. | assiale, largh. | raggio max |
|---|---|---|---|---|---|---|
| 1 | 0.7 | – | 1.4 | 0.7 | 1.4 | 0.2 |
| 1.5 | 1.1 | 1.25 | 2 | 1.1 | 2.1 | 0.3 |
| 1.78 | 1.3 | 1.45 | 2.4 | 1.3 | 2.6 | 0.3 |
| 2 | 1.5 | 1.65 | 2.7 | 1.5 | 2.8 | 0.3 |
| 2.5 | 1.9 | 2.15 | 3.3 | 1.9 | 3.4 | 0.3 |
| 2.62 | 2 | 2.25 | 3.6 | 2 | 3.8 | 0.3 |
| 3 | 2.3 | 2.6 | 4 | 2.3 | 4 | 0.6 |
| 3.53 | 2.7 | 3.1 | 4.8 | 2.7 | 5 | 0.6 |
| 4 | 3.1 | 3.5 | 5.2 | 3.1 | 5.3 | 0.6 |
| 5 | 4 | 4.4 | 6.6 | 4 | 6.7 | 0.6 |
| 5.33 | 4.3 | 4.7 | 7.1 | 4.3 | 7.3 | 0.6 |
| 5.7 | 4.6 | 5 | 7.2 | 4.6 | 7.4 | 0.6 |
| 6 | 4.9 | 5.3 | 7.4 | 4.9 | 7.6 | 0.6 |
| 6.99 | 5.8 | 6.1 | 9.5 | 5.8 | 9.7 | 1 |
| 8 | 6.7 | 7.1 | 9.8 | 6.7 | 10 | 1 |
<!-- /tabella -->

- Profondità misurata dalla superficie di tenuta: comprende il gioco tra i pezzi. Valori Trelleborg (F52); ERIKS (F53) scosta al massimo 0,15 mm.
- Larghezza +0,25 / 0. Con un anello antiestrusione aggiungi il suo spessore.
- ISO 3601-2 ha una nuova edizione del 2025, non confrontata qui.

## Diametri

- Tenuta su pistone (cava nel pezzo interno): fondo cava 2–5 % più grande di d1. In statica i costruttori ammettono fino al 6–8 %.
- Tenuta su stelo (cava nel foro): esterno dell'O-ring, d1 + 2·d2, uguale o fino al 3 % più grande del fondo cava.
- Assiale con pressione interna: esterno dell'O-ring appoggiato al diametro esterno della cava. Con pressione esterna o vuoto: d1 appoggiato al diametro interno.

## Schiacciamento e gioco

| Uso | Schiacciamento della corda ammesso |
|---|---|
| radiale dinamica | 6–27 % |
| radiale statica | 10–35 % |
| assiale statica | 13–36 % |

Gioco radiale massimo tra i pezzi con gomma 70 Shore A, mm:

| Pressione | d2 fino a 2 | 2–3 | 3–5 | 5–7 |
|---|---|---|---|---|
| 3,5 MPa | 0,08 | 0,09 | 0,10 | 0,13 |
| 7 MPa | 0,05 | 0,07 | 0,08 | 0,09 |
| 10,5 MPa | 0,03 | 0,04 | 0,05 | 0,07 |

Accoppiamento consigliato H8/f7. Oltre 5 MPa (d1 sopra 50 mm) o 10 MPa (d1 sotto 50 mm) serve l'anello antiestrusione.

## Superfici e montaggio

- Statica: Ra 1,6 µm. Dinamica: superficie di scorrimento Ra 0,4, cava Ra 1,6.
- Smusso di invito 15–20° senza spigoli, lungo almeno 2,5 mm per d2 1,78; 3 per 2,62; 3,5 per 3,53; 4,5 per 5,33; 5 per 6,99.
- Fori che incrociano la tenuta: smussali, altrimenti tagliano l'O-ring al montaggio.

## Sigle AS568

La prima cifra dice la corda: 0xx = 1,78 (da 004), 1xx = 2,62, 2xx = 3,53, 3xx = 5,33, 4xx = 6,99 mm. `python manuale.py oring 214` dà misura e cava; le 349 sigle sono in `dati/o-ring-as568.csv`.

Quale gomma: [gomme](../06-materiali/gomme-legno-vetro.md).
