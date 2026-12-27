---
id: paraolio
en: shaft-seals
titolo: Paraolio e tenute per alberi
sezione: 09 Costruzione di macchine
norme: [ISO 6194-1, DIN 3760, DIN 3761-1, EN 12756]
parole: [paraolio, anello di tenuta, tenuta albero, corteco, simmerring, guarnizione, guarnizioni, V-ring, labbro, NBR, FKM, sede paraolio, oil seal, l'olio esce dall'albero, tenuta rotante, premistoppa, baderna, tenuta meccanica, tenuta frontale, pompa che perde, EN 12756]
dati: [paraolio.csv]
verifica: A/C
fonti: [F83, F84, F85, F181]
---
# Paraolio e tenute per alberi

> In breve: `python manuale.py paraolio 25` elenca le misure, `cad paraolio 25x40x7` dà sede e albero. Sede H8, albero h11, 45 HRC, Ra 0,2–0,5 µm rettificato senza eliche.

## Sede e albero

| Quota | Valore |
|---|---|
| foro della sede | d2 H8, Ra 1,6–3,2 µm |
| profondità | b + 1,2 mm fino a b = 10; b + 1,5 oltre |
| smusso della sede | 15–25°, lungo 0,7–1 mm (b fino a 10) o 1–1,3 mm |
| raccordo in fondo | 0,5 mm al massimo (b fino a 10), 0,75 oltre |
| albero | d1 h11, 45 HRC; oltre 4 m/s 55 HRC, oltre 10 m/s 60 HRC |
| rugosità dell'albero | Ra 0,2–0,5 µm, Rz 1,2–3 µm, rettifica in tuffo |

Smusso d'invito dell'albero, 15–30°: il diametro d'inizio è d1 meno questa quota.

| d1 mm | fino a 10 | 10–20 | 20–30 | 30–40 | 40–50 | 50–70 | 70–95 | 95–130 | 130–240 |
|---|---|---|---|---|---|---|---|---|---|
| d1 − d3 mm | 1,5 | 2 | 2,5 | 3 | 3,5 | 4 | 4,5 | 5,5 | 7 |

## Misure d2×b per ogni albero

<!-- tabella: paraolio.csv | albero mm=d1_mm; sede × larghezza mm=misure_d2xb | d1_mm<=60 -->
| albero mm | sede × larghezza mm |
|---|---|
| 6 | 15x4 16x5 16x7 22x7 |
| 7 | 22x7 |
| 8 | 14x4 16x5 16x7 18x5 20x8 22x7 |
| 9 | 22x7 |
| 10 | 16x4 18x6 19x7 20x5 22x6 22x7 24x7 26x7 |
| 11 | 17x4 26x7 |
| 12 | 19x5 20x5 22x4 22x5 22x6 22x7 24x7 25x5 25x7 26x7 28x7 30x7 32x7 |
| 13 | 26x7 30x8 |
| 14 | 21x4 22x4 22x7 24x7 25x5 28x7 30x7 35x7 |
| 15 | 21x4 24x5 24x7 25x5 26x6 26x7 28x7 30x7 30x10 32x7 32x9 35x7 40x10 42x7 |
| 16 | 24x4 24x5 24x7 26x7 28x7 30x7 32x7 35x7 |
| 17 | 25x4 26x6 28x5 28x6 28x7 29x5 30x7 32x7 35x7 37x7 40x7 40x10 47x7 |
| 18 | 24x4 28x7 30x7 32x7 35x7 35x10 47x10 |
| 19 | 27x6 30x7 32x7 35x7 |
| 20 | 28x6 30x5 30x7 30x8 32x7 34x7 35x6 35x7 35x10 36x7 37x7 37x8 40x7 42x7 47x7 47x10 52x7 52x8 52x10 |
| 21 | 30x6.5 |
| 22 | 28x4 32x7 35x5 35x7 37x7 38x8 40x7 40x10 47x7 52x10 |
| 23 | 40x10 |
| 24 | 32x7 35x7 37x7 40x7 47x7 |
| 25 | 32x6 33x6 35x6 35x7 37x5 37x7 38x7 38x8 40x5 40x7 40x8 40x10 42x7 42x10 44x7 45x7 45x10 47x7 47x8 47x10 50x10 52x7 52x8 52x10 62x7 62x10 |
| 26 | 34x4 37x7 38x5 38x7 47x7 |
| 27 | 37x7 |
| 28 | 38x7 40x7 42x7 42x8 45x7 47x7 47x10 52x7 52x10 |
| 30 | 40x7 42x6 42x7 42x8 43x8 45x7 45x8 46x7 47x7 47x8 47x9 47x10 48x8 48x10 50x7 50x8 50x10 52x7 52x8 52x10 55x7 55x10 62x7 62x10 72x8 72x10 80x10 |
| 31 | 47x7 |
| 32 | 42x7 45x7 47x7 47x10 50x8 50x10 52x7 54x8 62x10 |
| 33 | 45x7 |
| 34 | 52x8 62x10 |
| 35 | 42x4 45x7 47x7 47x8 50x7 50x8 50x10 52x6 52x7 52x8 52x9 52x10 55x7 55x8 55x10 56x10 56x12 58x10 60x10 62x7 62x8 62x10 62x12 65x10 65x12 68x10 72x7 72x10 72x12 80x10 80x12 80x13 |
| 36 | 47x7 50x7 52x7 54x7 |
| 38 | 50x7 52x7 52x8 52x9 54x6.5 55x7 55x8 62x7 62x10 72x10 |
| 40 | 50x8 52x5 52x7 52x8 55x6.5 55x7 55x8 55x10 56x8 58x10 60x10 62x6 62x7 62x8 62x10 62x12 65x10 68x7 68x8 68x10 72x7 72x10 80x7 80x10 85x10 90x8 90x10 90x12 |
| 42 | 55x7 55x8 56x7 60x7 60x10 62x7 62x8 62x10 65x10 72x8 72x10 |
| 44 | 60x10 62x10 65x10 |
| 45 | 52x4 55x7 58x7 60x7 60x8 60x10 62x7 62x8 62x10 65x8 65x10 68x10 70x10 72x8 72x10 72x12 75x8 75x10 80x10 85x10 90x10 |
| 46 | 65x10 |
| 48 | 62x8 65x10 68x10 70x10 72x7 72x8 72x10 72x12 80x10 90x13 |
| 49 | 68x12 |
| 50 | 62x7 65x7 65x8 65x10 68x8 68x9 68x10 70x8 70x10 72x6 72x7 72x8 72x10 72x12 75x10 80x8 80x10 85x10 90x8 90x10 |
| 52 | 62x8 68x8 72x8 75x12 85x10 |
| 55 | 68x8 70x8 70x10 72x8 72x10 75x8 75x10 75x12 80x8 80x10 85x8 85x10 90x8 90x10 100x10 100x12 |
| 56 | 72x8 |
| 57 | 80x12 |
| 58 | 72x8 80x8 80x10 |
| 60 | 72x8 75x8 78x10 80x7 80x8 80x10 82x9 85x8 85x10 90x8 90x10 95x10 100x10 110x12 110x13 |
<!-- /tabella -->

Ci sono solo misure trovate in almeno due cataloghi; quelle più comuni sono anche in ISO 6194-1. Fino a 100 mm: `tabella paraolio 80`.

## Materiale e velocità (verifica C)

| Gomma | T °C | v massima m/s | Uso |
|---|---|---|---|
| NBR | −30 / +100 | 12–14 | oli e grassi minerali |
| ACM | −20 / +150 | 18–20 | oli motore |
| VMQ | −50 / +150 | 30–35 | alte e basse temperature, non con oli EP |
| FKM | −20 / +200 | 30–35 | caldo, chimica, alta velocità |

- v = π·d1·n / 60 000. Pressione massima dei tipi normali 0,05 MPa.
- Tipo A senza labbro parapolvere, AS con labbro parapolvere (ingrassa lo spazio tra i due).
- Il labbro con la molla guarda il fluido da trattenere.

## Montaggio

1. Ingrassa labbro e albero; copri linguette, filetti e scanalati con nastro o un manicotto sottile.
2. Spingi con un tampone piano sul diametro esterno, mai a martellate su un lato.
3. Albero segnato: sposta il paraolio di 2 mm con un anello, oppure monta una bussola di riparazione.

## Altre tenute

- Fra parti ferme o in moto alternato: [O-ring](o-ring.md).
- V-ring: gira con l'albero e tocca una faccia; contro polvere e spruzzi, fino a circa 10 m/s.
- Labirinto: nessun contatto, giri senza limite; luce radiale 0,1–0,3 mm (verifica C).
- Oltre 0,05 MPa o senza perdite ammesse: paraolio per pressione, premistoppa o tenute meccaniche, qui sotto.

## Premistoppa a baderna (verifica C)

- Anelli di treccia schiacciati attorno all'albero: economico, si regola e si cambia senza smontare. Pompe lente, valvole, eliche.
- Albero da 20 a 100 mm: baderna da 8 o 10 mm, 12 per i più grandi; da 4 a 7 anelli, tagli sfalsati.
- Albero Ra ≤ 0,6 µm, durezza da 25 a 60 HRC. **Deve gocciolare**: circa 5 ml al minuto ogni 25 mm di diametro; se è asciutto brucia.

## Tenute meccaniche (EN 12756)

- Due anelli lappati, carbone contro carburo di silicio, premuti da una molla: perdita quasi nulla. Pompe, riduttori, macchine alimentari.
- Tipo semplice a soffietto di gomma (catalogo EagleBurgmann MG1): fino a 16 bar, 10 m/s, da −20 a 140 °C. Oltre: tenute bilanciate o doppie.

| Albero, mm | 20 | 25 | 30 | 40 | 50 |
|---|---|---|---|---|---|
| lunghezza montata L1k, mm | 37,5 | 40 | 42,5 | 45 | 47,5 |

Mai a secco nemmeno per pochi secondi; mani e facce pulite durante il montaggio.
