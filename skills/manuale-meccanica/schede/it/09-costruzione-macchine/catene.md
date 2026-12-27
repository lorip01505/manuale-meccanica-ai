---
id: catene
en: roller-chains
titolo: Catene a rulli ISO 606: misure, pignoni, scelta
sezione: 09 Costruzione di macchine
norme: [ISO 606, ISO 10823, DIN 8187-1, DIN 8188-1]
parole: [catena a rulli, catena, pignone, corona, passo della catena, 08B, 10B, ANSI 40, maglie, interasse, trasmissione a catena, roller chain, sprocket, la catena fa rumore, catena lenta, denti del pignone, tendicatena, catena silenziosa, catena dentata, catena morse]
dati: [catene-iso606.csv]
verifica: A/C
fonti: [F71, F72, F184]
---
# Catene a rulli

> In breve: `python manuale.py catena 08B 17`. Primitivo d = p / sin(180°/z); numero di maglie sempre pari; almeno 17 denti sul pignone veloce.

## Misure e carico di rottura

Serie B europea, serie A americana (ANSI). p passo, b1 larghezza interna, pt distanza tra le file, Fu rottura minima.

<!-- tabella: catene-iso606.csv | catena=sigla; ANSI=ansi; p mm=p_mm; b1 mm=b1_min_mm; rullo mm=d1_max_mm; perno mm=d2_perno_mm; piastra mm=h2_max_mm; pt mm=pt_mm; Fu 1 fila kN=Fu_semplice_kN; Fu 2 file kN=Fu_doppia_kN; kg/m=massa_kg_m -->
| catena | ANSI | p mm | b1 mm | rullo mm | perno mm | piastra mm | pt mm | Fu 1 fila kN | Fu 2 file kN | kg/m |
|---|---|---|---|---|---|---|---|---|---|---|
| 05B | – | 8 | 3 | 5 | 2.31 | 7.11 | 5.64 | 4.4 | 7.8 | 0.18 |
| 06B | – | 9.525 | 5.72 | 6.35 | 3.28 | 8.26 | 10.24 | 8.9 | 16.9 | 0.39 |
| 08B | – | 12.7 | 7.75 | 8.51 | 4.45 | 11.81 | 13.92 | 17.8 | 31.1 | 0.7 |
| 10B | – | 15.875 | 9.65 | 10.16 | 5.08 | 14.73 | 16.59 | 22.2 | 44.5 | 0.96 |
| 12B | – | 19.05 | 11.68 | 12.07 | 5.72 | 16.13 | 19.46 | 28.9 | 57.8 | 1.22 |
| 16B | – | 25.4 | 17.02 | 15.88 | 8.28 | 21.08 | 31.88 | 60 | 106 | 2.8 |
| 20B | – | 31.75 | 19.56 | 19.05 | 10.19 | 26.42 | 36.45 | 95 | 170 | 3.85 |
| 24B | – | 38.1 | 25.4 | 25.4 | 14.63 | 33.4 | 48.36 | 160 | 280 | 7.45 |
| 28B | – | 44.45 | 30.99 | 27.94 | 15.9 | 37.08 | 59.56 | 200 | 360 | 9.35 |
| 32B | – | 50.8 | 30.99 | 29.21 | 17.81 | 42.29 | 58.55 | 250 | 450 | 10.1 |
| 40B | – | 63.5 | 39.3 | 39.37 | 22.89 | 52.96 | 72.29 | 355 | 630 | 16.5 |
| 08A | 40 | 12.7 | 7.85 | 7.92 | 3.97 | 12.07 | 14.38 | 13.9 | 27.8 | 0.6 |
| 10A | 50 | 15.875 | 9.4 | 10.16 | 5.08 | 15.09 | 18.11 | 21.8 | 43.6 | 1 |
| 12A | 60 | 19.05 | 12.57 | 11.91 | 5.94 | 18.1 | 22.78 | 31.3 | 62.6 | 1.47 |
| 16A | 80 | 25.4 | 15.75 | 15.88 | 7.94 | 24.13 | 29.29 | 55.6 | 111.2 | 2.8 |
| 20A | 100 | 31.75 | 18.9 | 19.05 | 9.54 | 30.17 | 35.76 | 87 | 174 | 4.2 |
| 24A | 120 | 38.1 | 25.23 | 22.23 | 11.11 | 36.2 | 45.44 | 125 | 250 | 5.7 |
| 28A | 140 | 44.45 | 25.23 | 25.4 | 12.71 | 42.23 | 48.87 | 170 | 340 | 7.8 |
| 32A | 160 | 50.8 | 31.55 | 28.58 | 14.29 | 48.26 | 58.55 | 223 | 446 | 10.4 |
| 36A | 180 | 57.15 | 35.48 | 35.71 | 17.46 | 54.3 | 65.84 | 281 | 562 | 13.94 |
| 40A | 200 | 63.5 | 37.85 | 39.67 | 19.85 | 60.33 | 71.55 | 347 | 694 | 17.3 |
| 48A | 240 | 76.2 | 47.35 | 47.62 | 23.8 | 72.39 | 87.8 | 500 | 1000 | 25 |
<!-- /tabella -->

## Pignone

| Quota | Formula |
|---|---|
| primitivo | d = p / sin(180°/z) |
| esterno | da da d + p·(1 − 1,6/z) − d1 a d + 1,25·p − d1 |
| fondo | df = d − d1 |
| larghezza del dente, una fila | 0,93·b1 fino a p = 12,7; 0,95·b1 oltre |
| mozzo sotto la catena, massimo | p / tan(180°/z) − 1,04·h2 − 0,76 |

Quote per il CAD: `python manuale.py cad pignone 08B 17`.

## Dimensionamento

Calcolo diretto: `python manuale.py calcola catena sigla=08B z1=19 z2=38 C=500 n=700 P=2.2`.

- Velocità v = z1·p·n1 / 60 000 (m/s); tiro F = 1000·P / v (N).
- Maglie X = 2·C/p + (z1 + z2)/2 + p·(z2 − z1)² / (4·π²·C): arrotonda al numero **pari** superiore e ricalcola C.
- Interasse consigliato 30–50 passi, regolabile di circa 1,5 passi; oppure un tenditore sul ramo lento.
- Sicurezza a rottura almeno 7; per i carichi sospesi vedi [sollevamento](sollevamento.md).
- Fattore d'urto (verifica C): 1 moto regolare, 1,4 urti moderati, 1,8 urti forti.
- Potenza stimata dal calcolatore: resistenza a fatica delle piastre e urto dei rulli, formule pubblicate per le catene ANSI, 15 000 ore, lubrificazione corretta.

## Regole pratiche (verifica C)

- Pignone motore con denti dispari (17, 19, 21, 23, 25) e maglie pari: l'usura si distribuisce.
- Ruota condotta: al massimo 114 denti. Allungamento ammesso per usura 2 %, oppure 200/z2 % se è meno.
- Avvolgimento sul pignone: 120° o più, almeno 6 denti in presa.
- Ramo teso in alto negli azionamenti orizzontali. Rendimento circa 98 %.
- Lubrificazione: a mano sotto 0,5 m/s, a goccia fino a 1,5, a bagno fino a 8, a circolazione oltre.

## Catene silenziose

Piastre dentate che ingranano come una ruota: fino a 30–50 m/s, rendimento fino a 0,99, pignone da almeno 17–21 denti. Poco rumore, ma più larghe e più care di una catena a rulli. Usi: distribuzione dei motori, mandrini.
