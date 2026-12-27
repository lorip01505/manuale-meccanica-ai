---
id: cuscinetti-rulli
en: roller-thrust-bearings
titolo: Cuscinetti obliqui, a rulli, conici, assiali, a rullini
sezione: 09 Costruzione di macchine
norme: [ISO 15, ISO 355, ISO 104, ISO 281, ISO 76, ISO 3245]
parole: [cuscinetto a rulli, rulli conici, rulli cilindrici, contatto obliquo, obliquo a sfere, cuscinetto assiale, reggispinta, rullini, astuccio a rullini, orientabile, 30206, NU206, 7206, 51106, HK1612, montaggio a O, montaggio a X, precarico, spinta assiale e radiale insieme, carico pesante, cuscinetti in coppia]
dati: [cuscinetti-altri.csv]
verifica: A/C
fonti: [F67, F81, F82]
---
# Cuscinetti obliqui, a rulli, conici, assiali

> In breve: `python manuale.py cuscinetto 30206`. Sfere obliqui e rulli conici portano carico radiale e assiale insieme, i cilindrici NU e i rullini solo radiale, gli assiali solo assiale.

I cuscinetti rigidi a sfere sono nella scheda [cuscinetti](cuscinetti.md).

## Quale tipo

| Tipo | Sigle | Radiale | Assiale | Errore di allineamento |
|---|---|---|---|---|
| obliquo a sfere 40° | 72..B, 73..B | buono | buono, un verso | 2' |
| obliquo a due corone | 32.., 33.. | buono | buono, due versi | 2' |
| orientabile a sfere | 12.., 13.., 22.. | medio | piccolo | 1,5–3° |
| rulli cilindrici NU | NU2.., NU3.., NU22.. | molto buono | nessuno: lascia dilatare l'albero | 3–4' |
| rulli conici | 302.., 303.., 320..X, 322.., 323.. | molto buono | molto buono, un verso | 2–4' |
| orientabile a rulli | 222.. | altissimo | medio, due versi | 1–2° |
| assiale a sfere | 511.., 512.., 513.. | nessuno | buono, un verso | 0 |
| rullini | HK, NA49, AXK | buono in poco spazio (AXK: solo assiale) | nessuno (HK, NA49) | 1–2' |

## Misure fino a d 40, mm

B è la larghezza totale: per i conici è T, per gli assiali è l'altezza H. C e C0 sono valori tipici, i più bassi tra i cataloghi confrontati (verifica C). Gli altri diametri: `cuscinetto <sigla>` oppure `tabella cuscinetti-rulli 30`.

<!-- tabella: cuscinetti-altri.csv | sigla=sigla; d=d_mm; D=D_mm; B=B_mm; C kN=C_kN; C0 kN=C0_kN; e=e; Y=Y2; Y0=Y0 | d_mm<=40 & tipo=obliquo a sfere 40°,rulli conici -->
| sigla | d | D | B | C kN | C0 kN | e | Y | Y0 |
|---|---|---|---|---|---|---|---|---|
| 7200B | 10 | 30 | 9 | 5.5 | 2.5 | 1.14 | 0.57 | 0.26 |
| 7201B | 12 | 32 | 10 | 7.7 | 3.6 | 1.14 | 0.57 | 0.26 |
| 7202B | 15 | 35 | 11 | 7.4 | 3.9 | 1.14 | 0.57 | 0.26 |
| 7203B | 17 | 40 | 12 | 11 | 6.1 | 1.14 | 0.57 | 0.26 |
| 7204B | 20 | 47 | 14 | 14 | 7.7 | 1.14 | 0.57 | 0.26 |
| 7205B | 25 | 52 | 15 | 15 | 9.4 | 1.14 | 0.57 | 0.26 |
| 7206B | 30 | 62 | 16 | 20 | 13 | 1.14 | 0.57 | 0.26 |
| 7207B | 35 | 72 | 17 | 28 | 18 | 1.14 | 0.57 | 0.26 |
| 7208B | 40 | 80 | 18 | 32 | 23 | 1.14 | 0.57 | 0.26 |
| 7300B | 10 | 35 | 11 | 10 | 4.6 | 1.14 | 0.57 | 0.26 |
| 7301B | 12 | 37 | 12 | 11 | 4.9 | 1.14 | 0.57 | 0.26 |
| 7302B | 15 | 42 | 13 | 12 | 6.5 | 1.14 | 0.57 | 0.26 |
| 7303B | 17 | 47 | 14 | 14 | 8 | 1.14 | 0.57 | 0.26 |
| 7304B | 20 | 52 | 15 | 17 | 9.6 | 1.14 | 0.57 | 0.26 |
| 7305B | 25 | 62 | 17 | 24 | 14 | 1.14 | 0.57 | 0.26 |
| 7306B | 30 | 72 | 19 | 29 | 19 | 1.14 | 0.57 | 0.26 |
| 7307B | 35 | 80 | 21 | 36 | 24 | 1.14 | 0.57 | 0.26 |
| 7308B | 40 | 90 | 23 | 44 | 30 | 1.14 | 0.57 | 0.26 |
| 30203 | 17 | 40 | 13.25 | 18 | 19 | 0.35 | 1.74 | 0.96 |
| 30204 | 20 | 47 | 15.25 | 25 | 26 | 0.35 | 1.74 | 0.96 |
| 30205 | 25 | 52 | 16.25 | 30 | 32 | 0.37 | 1.6 | 0.88 |
| 30206 | 30 | 62 | 17.25 | 40 | 45 | 0.37 | 1.6 | 0.88 |
| 30207 | 35 | 72 | 18.25 | 50 | 54 | 0.37 | 1.6 | 0.88 |
| 30208 | 40 | 80 | 19.75 | 57 | 62 | 0.37 | 1.6 | 0.88 |
| 30302 | 15 | 42 | 14.25 | 21 | 19 | 0.29 | 2.11 | 1.16 |
| 30303 | 17 | 47 | 15.25 | 26 | 24 | 0.29 | 2.11 | 1.16 |
| 30304 | 20 | 52 | 16.25 | 32 | 32 | 0.3 | 2 | 1.1 |
| 30305 | 25 | 62 | 18.25 | 43 | 43 | 0.3 | 2 | 1.1 |
| 30306 | 30 | 72 | 20.75 | 52 | 51 | 0.31 | 1.9 | 1.05 |
| 30307 | 35 | 80 | 22.75 | 71 | 72 | 0.31 | 1.9 | 1.05 |
| 30308 | 40 | 90 | 25.25 | 83 | 91 | 0.35 | 1.74 | 0.96 |
| 32004X | 20 | 42 | 15 | 26 | 27 | 0.37 | 1.6 | 0.88 |
| 32005X | 25 | 47 | 15 | 26 | 33 | 0.43 | 1.39 | 0.77 |
| 32006X | 30 | 55 | 17 | 34 | 45 | 0.43 | 1.39 | 0.77 |
| 32007X | 35 | 62 | 18 | 35 | 52 | 0.45 | 1.32 | 0.73 |
| 32008X | 40 | 68 | 19 | 48 | 65 | 0.38 | 1.58 | 0.87 |
| 32206 | 30 | 62 | 21.25 | 49 | 61 | 0.37 | 1.6 | 0.88 |
| 32207 | 35 | 72 | 24.25 | 66 | 77 | 0.37 | 1.6 | 0.88 |
| 32208 | 40 | 80 | 24.75 | 66 | 79 | 0.37 | 1.6 | 0.88 |
| 32304 | 20 | 52 | 22.25 | 42 | 47 | 0.3 | 2 | 1.1 |
| 32305 | 25 | 62 | 25.25 | 58 | 60 | 0.3 | 2 | 1.1 |
| 32306 | 30 | 72 | 28.75 | 75 | 82 | 0.31 | 1.9 | 1.05 |
| 32307 | 35 | 80 | 32.75 | 95 | 100 | 0.31 | 1.9 | 1.05 |
| 32308 | 40 | 90 | 35.25 | 100 | 120 | 0.35 | 1.74 | 0.96 |
<!-- /tabella -->

<!-- tabella: cuscinetti-altri.csv | sigla=sigla; d=d_mm; D=D_mm; B=B_mm; C kN=C_kN; C0 kN=C0_kN | d_mm<=40 & tipo=rulli cilindrici,assiale a sfere,obliquo a due corone -->
| sigla | d | D | B | C kN | C0 kN |
|---|---|---|---|---|---|
| 3200 | 10 | 30 | 14.3 | 7.1 | 3.9 |
| 3201 | 12 | 32 | 15.9 | 10 | 5.8 |
| 3202 | 15 | 35 | 15.9 | 11 | 7 |
| 3203 | 17 | 40 | 17.5 | 14 | 9 |
| 3204 | 20 | 47 | 20.6 | 19 | 12 |
| 3205 | 25 | 52 | 20.6 | 21 | 14 |
| 3206 | 30 | 62 | 23.8 | 29 | 21 |
| 3207 | 35 | 72 | 27 | 39 | 28 |
| 3208 | 40 | 80 | 30.2 | 44 | 33 |
| 3302 | 15 | 42 | 19 | 17 | 10 |
| 3303 | 17 | 47 | 22.2 | 21 | 12 |
| 3304 | 20 | 52 | 22.2 | 24 | 15 |
| 3305 | 25 | 62 | 25.4 | 32 | 20 |
| 3306 | 30 | 72 | 30.2 | 40 | 28 |
| 3307 | 35 | 80 | 34.9 | 51 | 36 |
| 3308 | 40 | 90 | 36.5 | 56 | 41 |
| NU204 | 20 | 47 | 14 | 27 | 24 |
| NU205 | 25 | 52 | 15 | 29 | 27 |
| NU206 | 30 | 62 | 16 | 39 | 37 |
| NU207 | 35 | 72 | 17 | 1.7 | 50 |
| NU208 | 40 | 80 | 18 | 48 | 43 |
| NU304 | 20 | 52 | 15 | 31 | 26 |
| NU305 | 25 | 62 | 17 | 41 | 37 |
| NU306 | 30 | 72 | 19 | 51 | 48 |
| NU307 | 35 | 80 | 21 | 66 | 65 |
| NU308 | 40 | 90 | 23 | 65 | 57 |
| NU2204 | 20 | 47 | 18 | 32 | 31 |
| NU2205 | 25 | 52 | 18 | 34 | 34 |
| NU2206 | 30 | 62 | 20 | 49 | 50 |
| NU2207 | 35 | 72 | 23 | 2.9 | 65 |
| NU2208 | 40 | 80 | 23 | 64 | 62 |
| 51104 | 20 | 35 | 10 | 14 | 24 |
| 51105 | 25 | 42 | 11 | 15 | 30 |
| 51106 | 30 | 47 | 11 | 18 | 39 |
| 51107 | 35 | 52 | 12 | 19 | 44 |
| 51108 | 40 | 60 | 13 | 26 | 62 |
| 51200 | 10 | 26 | 11 | 12 | 17 |
| 51201 | 12 | 28 | 11 | 13 | 19 |
| 51202 | 15 | 32 | 12 | 16 | 24 |
| 51203 | 17 | 35 | 12 | 17 | 27 |
| 51204 | 20 | 40 | 14 | 22 | 37 |
| 51205 | 25 | 47 | 15 | 27 | 50 |
| 51206 | 30 | 52 | 16 | 28 | 54 |
| 51207 | 35 | 62 | 18 | 38 | 78 |
| 51208 | 40 | 68 | 19 | 46 | 98 |
| 51305 | 25 | 52 | 18 | 35 | 61 |
| 51306 | 30 | 60 | 21 | 42 | 78 |
| 51307 | 35 | 68 | 24 | 55 | 100 |
| 51308 | 40 | 78 | 26 | 68 | 130 |
<!-- /tabella -->

## Carico equivalente e durata

Calcolo diretto: `python manuale.py calcola durata sigla=30206 Fr=3000 Fa=1500 n=1000`.

- L10 = (C/P)^p milioni di giri: p = 3 per le sfere, p = 10/3 per i rulli.

| Tipo | Fa/Fr ≤ e | Fa/Fr > e | P0 statico |
|---|---|---|---|
| obliquo 40° | P = Fr | P = 0,35·Fr + 0,57·Fa; e = 1,14 | 0,5·Fr + 0,26·Fa |
| due corone 30° | P = Fr + 0,78·Fa | P = 0,63·Fr + 1,24·Fa; e = 0,80 | Fr + 0,66·Fa |
| rulli conici | P = Fr | P = 0,4·Fr + Y·Fa | 0,5·Fr + Y0·Fa |
| orientabile a sfere | P = Fr + Y1·Fa | P = 0,65·Fr + Y2·Fa | Fr + Y0·Fa |
| orientabile a rulli | P = Fr + Y1·Fa | P = 0,67·Fr + Y2·Fa | Fr + Y0·Fa |
| assiale a sfere | – | P = Fa | Fa |

P0 non è mai minore di Fr. Un obliquo o un conico caricato solo in radiale genera da sé una spinta assiale: Fr/(2·Y) per i conici, 1,14·Fr per gli obliqui a 40°. Per questo si montano in coppia, e la spinta di uno va aggiunta all'altro.

## Montaggio in coppia

| Disposizione | Effetto |
|---|---|
| a O (dorso contro dorso, DB) | rigida ai momenti: mozzi, bracci, giunti di robot; la dilatazione dell'albero allenta |
| a X (faccia contro faccia, DF) | tollera disallineamento; la dilatazione dell'albero stringe |
| in tandem (DT) | carico assiale diviso, un solo verso |

- Su due appoggi: uno bloccato in assiale, l'altro libero (NU, oppure un cuscinetto a sfere con anello esterno scorrevole).
- Precarico leggero: 1–2 % di C; più precarico dà rigidezza ma toglie durata (verifica C).
- Accoppiamenti a rulli con anello interno rotante e carico normale: albero k5 fino a 40 mm, m5 fino a 100, m6 fino a 140; sede H7. Rullini HK: sede N7, albero h6 temprato.

Quote per il CAD: `python manuale.py cad sede-cuscinetto 30206`.

Precarico e bloccaggio: [ghiere](ghiere.md).
