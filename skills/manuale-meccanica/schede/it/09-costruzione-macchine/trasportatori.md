---
id: trasportatori
en: conveyors
titolo: Trasportatori: nastri, coclee, rulliere
sezione: 09 Costruzione di macchine
norme: [ISO 5048, ISO 7119]
parole: [nastro trasportatore, trasportatore, portata di un nastro, potenza di un nastro, coclea, vite trasportatrice, rulliera, rulli, trasporto di materiale, materiale sfuso, pendenza del nastro, tonnellate all'ora, belt conveyor, screw conveyor]
dati: [nastri-trasportatori.csv]
verifica: B/C
fonti: [F169, F00]
---
# Trasportatori

> In breve: portata = sezione · velocità · densità; la potenza va soprattutto nel sollevare e negli attriti. Nastro fino a 15–20° di pendenza, coclea per polveri e grani su pochi metri, rulli per colli rigidi.

## Nastro: portata

Calcolo diretto: `python manuale.py calcola nastro B=650 v=1.5 densita=1.6 L=30 H=4`

Portata massima in m³/h a 1 m/s, materiale con angolo di 20° sul nastro in moto:

| Larghezza del nastro, mm | 500 | 650 | 800 | 1000 | 1200 |
|---|---|---|---|---|---|
| rulli a 20° | 67 | 123 | 193 | 315 | 464 |
| rulli a 30° | 80 | 146 | 230 | 374 | 551 |
| rulli a 35° | 85 | 156 | 244 | 400 | 587 |
| parti in moto, kg/m, circa | 29 | 40 | 49 | 59 | 70 |

- Q (t/h) = 3600 · sezione in m² · v · densità in t/m³. Carica al 70–80 % del massimo: i bordi restano puliti.
- Nastro piano: sezione = (0,9·B − 0,05)²·tan 20°/6, con B in metri: circa il 40 % di quella a 35°.

## Nastro: potenza (ISO 5048)

Tiro al tamburo F = C·f·L·g·(m_mobili + m_carico) + m_carico·g·H; potenza P = F·v.

- m_carico = Q/(3,6·v) in kg/m; f = 0,02 normale, fino a 0,03 con polvere e freddo.

| Lunghezza L, m | 10 | 20 | 50 | 80 | 100 | 200 | 500 |
|---|---|---|---|---|---|---|---|
| C | 4,5 | 3,2 | 2,1 | 1,92 | 1,78 | 1,45 | 1,20 |

- Esempio: B 650, 1,5 m/s, 1,6 t/m³, L 30 m, H 4 m → 381 t/h, tiro 4,5 kN, 6,8 kW al tamburo.
- Il tamburo trascina per attrito: T1/T2 = e^(μ·α), vedi [attriti](../08-meccanica/attriti-rendimenti.md). Se slitta, più arco o tamburo gommato, non solo più tensione.
- Nastro in salita: antiritorno sul riduttore, altrimenti fermandosi scarica tutto indietro.

## Pendenza massima (verifica C)

| Materiale | Pendenza |
|---|---|
| ghiaia lavata | 12–15° |
| sabbia asciutta, grano | 15° |
| carbone, minerale misto | 18° |
| sabbia umida, ghiaia e sabbia | 18–20° |
| cemento, argilla fine | 20–22° |
| trucioli di legno | 23–25° |

## Coclea (ISO 7119)

Calcolo diretto: `python manuale.py calcola coclea D=250 n=60 densita=0.75 L=8`

- Portata m³/h = 60·φ·(π/4)·D²·S·n, con D e passo S in metri, n in giri/min.
- Riempimento φ: 0,45 farina e cereali, 0,30 sale, sabbia, carbone, 0,15 cenere, ghiaia, minerali. In salita cala di circa il 2 % per grado.
- Potenza kW = Q·(λ·L + H)/367 + D·L/20, con Q in t/h, L e H in metri, λ da 2 a 4.
- Passo S = 0,6–1 volta il diametro. Per piccole coclee stampate in 3D raddoppia la potenza calcolata: gli attriti pesano di più.

## Rulliere

- Sempre almeno **tre rulli** sotto ogni collo: passo ≤ lunghezza del collo / 3.
- Larghezza: collo più 50 mm.
- A gravità, pendenza indicativa: fondo in metallo 2 %, legno 4 %, cartone 8 %; poi si prova.

## Sicurezza

Dove il nastro entra sul tamburo o sui rulli una mano viene trascinata: serve un riparo. Fune di emergenza lungo i nastri accessibili. Vedi [sicurezza](../02-sicurezza/macchine-e-robot.md).
