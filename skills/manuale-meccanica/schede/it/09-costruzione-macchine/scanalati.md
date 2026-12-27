---
id: scanalati
en: splines
titolo: Profili scanalati e altri collegamenti albero-mozzo
sezione: 09 Costruzione di macchine
norme: [ISO 14, ISO 4156-1, DIN 5480-1, ISO 3912]
parole: [scanalato, albero scanalato, profilo scanalato, millerighe, DIN 5480, ISO 14, calettatore, collegamento albero mozzo, linguetta a disco, spline, la linguetta non basta, albero che scorre e trasmette coppia, Hirth, dentatura Hirth, dentatura frontale, giunto a denti frontali]
dati: [scanalati-iso14.csv]
verifica: A/C
fonti: [F80, F00, F183]
---
# Profili scanalati

> In breve: servono quando una linguetta non basta o il mozzo deve scorrere sotto carico. Sigla ISO 14: numero di denti × d × D, per esempio 6×23×26.

## Fianchi paralleli ISO 14, mm

d interno (il centraggio), D esterno, B larghezza del dente. Serie leggera per mozzi fissi, media per mozzi scorrevoli o coppie più alte.

<!-- tabella: scanalati-iso14.csv | N×d×D=sigla; serie=serie; d=d_mm; D=D_mm; B=B_mm -->
| N×d×D | serie | d | D | B |
|---|---|---|---|---|
| 6x23x26 | leggera | 23 | 26 | 6 |
| 6x26x30 | leggera | 26 | 30 | 6 |
| 6x28x32 | leggera | 28 | 32 | 7 |
| 8x32x36 | leggera | 32 | 36 | 6 |
| 8x36x40 | leggera | 36 | 40 | 7 |
| 8x42x46 | leggera | 42 | 46 | 8 |
| 8x46x50 | leggera | 46 | 50 | 9 |
| 8x52x58 | leggera | 52 | 58 | 10 |
| 8x56x62 | leggera | 56 | 62 | 10 |
| 8x62x68 | leggera | 62 | 68 | 12 |
| 10x72x78 | leggera | 72 | 78 | 12 |
| 10x82x88 | leggera | 82 | 88 | 12 |
| 10x92x98 | leggera | 92 | 98 | 14 |
| 10x102x108 | leggera | 102 | 108 | 16 |
| 10x112x120 | leggera | 112 | 120 | 18 |
| 6x11x14 | media | 11 | 14 | 3 |
| 6x13x16 | media | 13 | 16 | 3.5 |
| 6x16x20 | media | 16 | 20 | 4 |
| 6x18x22 | media | 18 | 22 | 5 |
| 6x21x25 | media | 21 | 25 | 5 |
| 6x23x28 | media | 23 | 28 | 6 |
| 6x26x32 | media | 26 | 32 | 6 |
| 6x28x34 | media | 28 | 34 | 7 |
| 8x32x38 | media | 32 | 38 | 6 |
| 8x36x42 | media | 36 | 42 | 7 |
| 8x42x48 | media | 42 | 48 | 8 |
| 8x46x54 | media | 46 | 54 | 9 |
| 8x52x60 | media | 52 | 60 | 10 |
| 8x56x65 | media | 56 | 65 | 10 |
| 8x62x72 | media | 62 | 72 | 12 |
| 10x72x82 | media | 72 | 82 | 12 |
| 10x82x92 | media | 82 | 92 | 12 |
| 10x92x102 | media | 92 | 102 | 14 |
| 10x102x112 | media | 102 | 112 | 16 |
| 10x112x125 | media | 112 | 125 | 18 |
<!-- /tabella -->

| Montaggio | albero B | albero D | albero d |
|---|---|---|---|
| scorrevole | d10 | a11 | f7 |
| libero di precisione | f9 | a11 | g7 |
| fisso | h10 | a11 | h7 |

Mozzo: B H9 (H11 se temprato dopo la brocciatura), D H10, d H7.

Quote per il CAD: `python manuale.py cad scanalato 6x23x26`.

## Verifica della pressione

- p = 2000·T / (k·N·h·L·dm), con h = (D − d)/2, dm = (D + d)/2, k = 0,75 perché i denti non lavorano tutti allo stesso modo.
- Esempio: 6×23×26, L = 30, T = 100 N·m: h = 1,5, dm = 24,5, p = 200 000 / (0,75·6·1,5·30·24,5) = 40,3 MPa.

| Condizione (verifica C) | p ammissibile, fianchi non temprati MPa | temprati MPa |
|---|---|---|
| mozzo fisso | 60–100 | 100–140 |
| scorre senza carico | 20–30 | 30–60 |
| scorre sotto carico | non usare | 5–15 |

## Evolvente DIN 5480 e ISO 4156

- Fianchi a evolvente, angolo di pressione 30°, moduli da 0,5 a 10 mm: si centrano da soli, si fanno a creatore come gli ingranaggi.
- Sigla DIN 5480: W (albero) o N (mozzo), diametro di riferimento × modulo × denti, per esempio W 30×2×14. Le quote complete non sono in questo manuale.

## Dentature Hirth

- Due facce con denti radiali a 60°: si centrano e si mettono in fase da sole; ripetono la posizione entro 1–2 secondi d'arco (dati Voith). Da 24 a 144 denti.
- La coppia le apre: spinta assiale = 0,58·forza tangenziale sul diametro medio. La vite centrale deve premere da 1,8 a 3 volte tanto.
- Usi: tavole girevoli, alberi in più pezzi, polsi e giunti di robot smontabili.

## Quale collegamento scegliere

| Collegamento | Coppia | Gioco | Smontaggio | Nota |
|---|---|---|---|---|
| linguetta | media | sì | facile | intaglio sull'albero, vedi [linguette](linguette.md) |
| linguetta a disco (ISO 3912) | piccola | sì | facile | cava profonda: solo a fine albero |
| scanalato | alta | piccolo | facile | può scorrere |
| forzamento | alta | no | difficile | [forzamenti](forzamenti.md) |
| calettatore a cono | alta | no | facile | coppia dal catalogo; albero h8, mozzo H8, Ra 3,2 |
| spina trasversale | piccola | no | medio | la spina può fare da fusibile |
| morsetto con vite | piccola | no | facile | robot e motori piccoli: T = μ·Fv·d·π/2 circa |
