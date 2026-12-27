---
id: alluminio
en: aluminium
titolo: Leghe di alluminio per estrusi e barre
sezione: 06 Tecnologia dei materiali
norme: [EN 755-2, EN 573-3, EN 515]
parole: [alluminio, 6060, 6063, 6082, 6061, 7075, ergal, 2024, avional, 2011, 5083, 5754, anticorodal, T6, T66, estruso, profilo, aluminium]
dati: [materiali-metallici.csv]
verifica: A/B
fonti: [F08, F09, F10]
---
# Leghe di alluminio

> In breve: il valore dipende da lega, stato **e** spessore. Il profilo 6060-T6 (150 MPa) non è il 6082-T6 (250–260 MPa): non scambiarli.

## Proprietà minime (EN 755-2, estrusi)

Spessore di parete per i profili, diametro per le barre.

<!-- tabella: materiali-metallici.csv | lega=materiale; stato=stato; oltre mm=oltre_mm; fino mm=fino_mm; Rm MPa min=Rm_min_MPa; Rp0,2 min=Re_min_MPa; A % min=A_min_pct; HB=HB; ver.=verifica | norma=EN 755-2 -->
| lega | stato | oltre mm | fino mm | Rm MPa min | Rp0,2 min | A % min | HB | ver. |
|---|---|---|---|---|---|---|---|---|
| EN AW-6060 | T6 profilo | 0 | 5 | 190 | 150 | 8 | 60 | A |
| EN AW-6060 | T6 profilo | 5 | 25 | 170 | 140 | 8 | 60 | A |
| EN AW-6060 | T66 profilo | 0 | 5 | 215 | 160 | 8 | 75 | A |
| EN AW-6060 | T66 profilo | 5 | 25 | 195 | 150 | 8 | 75 | A |
| EN AW-6063 | T6 profilo | 0 | 10 | 215 | 170 | 8 | 75 | B |
| EN AW-6063 | T6 profilo | 10 | 25 | 195 | 160 | 8 | 75 | B |
| EN AW-6082 | T6 profilo | 0 | 5 | 290 | 250 | 8 | – | B |
| EN AW-6082 | T6 profilo | 5 | 25 | 310 | 260 | 10 | – | B |
| EN AW-6082 | T6 barra tonda | 0 | 20 | 295 | 250 | 8 | 95 | B |
| EN AW-6082 | T6 barra tonda | 20 | 150 | 310 | 260 | 8 | 95 | B |
| EN AW-6082 | T6 barra tonda | 150 | 200 | 280 | 240 | 6 | 95 | B |
| EN AW-6082 | T6 barra tonda | 200 | 250 | 270 | 200 | 6 | 95 | B |
| EN AW-6061 | T6 profilo | 0 | 5 | 260 | 240 | 9 | 95 | A |
| EN AW-6061 | T6 profilo | 5 | 25 | 260 | 240 | 10 | 95 | A |
| EN AW-7075 | T6 profilo | 0 | 25 | 530 | 460 | 6 | 150 | A |
| EN AW-7075 | T6 profilo | 25 | 60 | 540 | 470 | 6 | 150 | A |
| EN AW-7075 | T6 barra tonda | 0 | 25 | 540 | 480 | 7 | 150 | B |
| EN AW-7075 | T6 barra tonda | 25 | 100 | 560 | 500 | 7 | 150 | B |
| EN AW-7075 | T6 barra tonda | 100 | 150 | 530 | 470 | 6 | 150 | B |
| EN AW-7075 | T6 barra tonda | 150 | 200 | 470 | 400 | 5 | 150 | B |
| EN AW-2024 | T3 barra tonda | 0 | 50 | 450 | 310 | 8 | 120 | B |
| EN AW-2024 | T3 barra tonda | 50 | 100 | 440 | 300 | 8 | 120 | B |
| EN AW-2024 | T3 barra tonda | 100 | 200 | 420 | 280 | 8 | 120 | B |
| EN AW-2011 | T6 barra tonda | 0 | 75 | 310 | 230 | 8 | 110 | B |
| EN AW-2011 | T6 barra tonda | 75 | 200 | 295 | 195 | 6 | 110 | B |
| EN AW-5083 | O/H111 barra tonda | 0 | 200 | 270 | 110 | 12 | 70 | B |
| EN AW-5754 | O/H111 barra tonda | 0 | 150 | 180 | 80 | 17 | 45 | B |
<!-- /tabella -->

## Stati metallurgici

| Stato | Significato |
|---|---|
| F | grezzo di fabbricazione, nessun limite garantito |
| O | ricotto |
| H111 | leggermente incrudito |
| T4 | solubilizzato e invecchiato naturalmente |
| T5 | raffreddato dalla pressa e invecchiato artificialmente |
| T6 | solubilizzato e invecchiato artificialmente |
| T66 | come T6 con caratteristiche garantite più alte |

## Regole pratiche (verifica C)

- Rigidezza: E circa 70 000 MPa, un terzo dell'acciaio. A pari sezione la freccia triplica.
- La saldatura fa perdere la tempra T6 nella zona termica: non usare i valori della tabella vicino al cordone.
- 2024 e 7075 non sono leghe da saldatura a fusione; 5083, 5754, 6060 e 6082 sì.
- Filetti nell'alluminio: vedi impegno minimo in [filettature](../09-costruzione-macchine/filettature-metriche.md).

## Nomi commerciali

Anticorodal: famiglia 6060/6082. Ergal: 7075. Avional: 2024/2017. Peraluman: 5754/5083. Il nome commerciale non basta su un disegno: scrivi EN AW-xxxx e lo stato.
