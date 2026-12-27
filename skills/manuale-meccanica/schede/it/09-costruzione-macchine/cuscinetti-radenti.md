---
id: cuscinetti-radenti
en: plain-bearings
titolo: Boccole e cuscinetti radenti
sezione: 09 Costruzione di macchine
norme: [ISO 3547-1, ISO 2795, ISO 4379, ISO 7902-1]
parole: [boccola, boccole, bronzina, cuscinetto radente, pv, p·v, bronzo sinterizzato, PTFE, autolubrificante, lubrificazione idrodinamica, bushing, plain bearing, boccola autolubrificante, perno che oscilla, senza olio]
dati: [boccole-iso3547.csv]
verifica: A/C
fonti: [F90, F00]
---
# Boccole e cuscinetti radenti

> In breve: calcola p = F/(d·L), v e il prodotto p·v; tutti e tre devono stare sotto il limite del materiale. Sede H7, albero f7 o h6.

## Verifica p, v, p·v

Calcolo diretto: `python manuale.py calcola boccola d=20 L=20 F=2000 n=100 materiale=ptfe`.

- p = F / (d·L); v = π·d·n / 60 000 (m/s); moto oscillante: v = d·θ·f / 3 438 000, con θ angolo tra i due estremi in gradi e f cicli completi al minuto.

| Materiale (verifica C) | p dinamica MPa | v m/s | p·v MPa·m/s | T °C |
|---|---|---|---|---|
| bronzo sinterizzato con olio | 10 | 5 | 1,6 | −10 / +90 |
| acciaio–bronzo–PTFE, a secco | 140 | 2,5 | 1,8 | −200 / +280 |
| acciaio–bronzo–POM, ingrassato all'inizio | 140 | 2,5 | 2,8 | −40 / +130 |
| bronzo CuSn12 colato, ingrassato | 25 | 0,5 | 2,8 | fino a 250 |
| bronzo avvolto CuSn8 con tasche | 40 | 2,5 | 2,8 | −100 / +200 |

La durata cala in proporzione a p·v: resta a metà del limite se la boccola deve durare.

## Boccole avvolte ISO 3547, mm

<!-- tabella: boccole-iso3547.csv | d albero=d_mm; D sede=D_mm; spessore=s_mm; flangia Ø=D_flangia_mm; lunghezze=lunghezze_mm -->
| d albero | D sede | spessore | flangia Ø | lunghezze |
|---|---|---|---|---|
| 3 | 4.5 | 0.75 | – | 3 5 6 |
| 4 | 5.5 | 0.75 | – | 3 4 6 10 |
| 5 | 7 | 1 | – | 5 8 10 |
| 6 | 8 | 1 | 12 | 6 8 10 |
| 8 | 10 | 1 | 15 | 6 8 10 12 |
| 10 | 12 | 1 | 18 | 8 10 12 15 20 |
| 12 | 14 | 1 | 20 | 8 10 12 15 20 25 |
| 14 | 16 | 1 | 22 | 10 12 15 20 25 |
| 15 | 17 | 1 | 23 | 10 12 15 20 25 |
| 16 | 18 | 1 | 24 | 10 12 15 20 25 |
| 17 | 19 | 1 | – | 20 |
| 18 | 20 | 1 | 26 | 15 20 25 |
| 20 | 23 | 1.5 | 30 | 10 15 20 25 30 |
| 22 | 25 | 1.5 | – | 15 20 25 30 |
| 24 | 27 | 1.5 | – | 15 20 30 |
| 25 | 28 | 1.5 | 35 | 10 12 15 20 25 30 40 50 |
| 28 | 32 | 2 | – | 20 25 30 |
| 30 | 34 | 2 | 42 | 15 20 25 30 40 |
| 32 | 36 | 2 | – | 20 30 40 |
| 35 | 39 | 2 | 47 | 20 30 40 50 |
| 37 | 40 | 1.5 | – | 20 |
| 40 | 44 | 2 | 53 | 20 30 40 50 |
| 45 | 50 | 2.5 | – | 20 30 40 50 |
| 50 | 55 | 2.5 | – | 20 30 40 60 |
| 55 | 60 | 2.5 | – | 30 40 60 |
| 60 | 65 | 2.5 | – | 20 30 40 60 70 |
| 65 | 70 | 2.5 | – | 30 50 70 |
| 70 | 75 | 2.5 | – | 40 50 70 |
| 75 | 80 | 2.5 | – | 60 80 |
| 80 | 85 | 2.5 | – | 40 60 100 |
<!-- /tabella -->

- Sede H7, albero f7 (h6 fino a 4 mm): dopo il montaggio resta il gioco giusto. Non alesare le boccole con PTFE.
- Lunghezza utile L = 0,5–1,5·d: più lunga si carica sugli spigoli.
- Albero almeno 200 HB e Ra 0,4 µm; estremità smussata 5 mm × 15–20°.

Quote per il CAD: `python manuale.py cad boccola 20`.

## Lubrificazione idrodinamica, stima

- Numero di Sommerfeld S = (μ·N / p)·(r / c)², con μ in Pa·s, N in giri/s, p in Pa, c gioco radiale. Buon funzionamento con S 0,1–1 (verifica C).
- Gioco relativo ψ = 2·c / d: 0,001–0,002; p media 1–3 MPa per macchine utensili, fino a 10–15 per bielle con metallo bianco.
- Velocità bassa, avviamenti frequenti, oscillazione: il velo d'olio non si forma; usa la verifica p·v.

## Quando boccola e quando cuscinetto a sfere

| Boccola | Cuscinetto volvente |
|---|---|
| urti, oscillazione, polvere, poco spazio radiale | attrito basso, giri alti, posizione precisa |
| attrito 0,05–0,2 | attrito 0,001–0,003 |
