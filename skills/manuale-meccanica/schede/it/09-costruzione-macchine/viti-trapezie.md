---
id: viti-trapezie
en: lead-screws
titolo: Viti trapezie (Tr) per movimento
sezione: 09 Costruzione di macchine
norme: [ISO 2901, ISO 2902, ISO 2903, ISO 2904]
parole: [vite trapezia, filettatura trapezia, Tr8x2, Tr16x4, T8, vite di manovra, vite senza fine lineare, chiocciola, rendimento vite, irreversibile, autobloccante, asse z, lead screw, trapezoidal thread, asse z che scende]
dati: [filettature-trapezie.csv]
verifica: A
fonti: [F01, F57, F58, F59]
---
# Viti trapezie

> In breve: `python manuale.py filetto Tr16x4` per le misure; `python manuale.py calcola vite-trapezia sigla=Tr16x4 F=1000` per coppia, rendimento e irreversibilità.

## Serie preferita ISO 2904, mm

<!-- tabella: filettature-trapezie.csv | sigla=sigla; medio d2=d2_mm; nocciolo vite d3=d3_mm; nocciolo madrevite D1=D1_mm; fondo madrevite D4=D4_mm; sezione nocciolo mm²=A3_mm2; nota=nota -->
| sigla | medio d2 | nocciolo vite d3 | nocciolo madrevite D1 | fondo madrevite D4 | sezione nocciolo mm² | nota |
|---|---|---|---|---|---|---|
| Tr8x1.5 | 7.25 | 6.2 | 6.5 | 8.3 | 30.2 | – |
| Tr8x2 | 7 | 5.5 | 6 | 8.5 | 23.8 | non in ISO 2904; passo delle viti T8 per stampanti 3D |
| Tr9x2 | 8 | 6.5 | 7 | 9.5 | 33.2 | – |
| Tr10x2 | 9 | 7.5 | 8 | 10.5 | 44.2 | – |
| Tr11x2 | 10 | 8.5 | 9 | 11.5 | 56.7 | – |
| Tr12x3 | 10.5 | 8.5 | 9 | 12.5 | 56.7 | – |
| Tr14x3 | 12.5 | 10.5 | 11 | 14.5 | 86.6 | – |
| Tr16x4 | 14 | 11.5 | 12 | 16.5 | 103.9 | – |
| Tr18x4 | 16 | 13.5 | 14 | 18.5 | 143.1 | – |
| Tr20x4 | 18 | 15.5 | 16 | 20.5 | 188.7 | – |
| Tr22x5 | 19.5 | 16.5 | 17 | 22.5 | 213.8 | – |
| Tr24x5 | 21.5 | 18.5 | 19 | 24.5 | 268.8 | – |
| Tr26x5 | 23.5 | 20.5 | 21 | 26.5 | 330.1 | – |
| Tr28x5 | 25.5 | 22.5 | 23 | 28.5 | 397.6 | – |
| Tr30x6 | 27 | 23 | 24 | 31 | 415.5 | – |
| Tr32x6 | 29 | 25 | 26 | 33 | 490.9 | – |
| Tr34x6 | 31 | 27 | 28 | 35 | 572.6 | – |
| Tr36x6 | 33 | 29 | 30 | 37 | 660.5 | – |
| Tr38x7 | 34.5 | 30 | 31 | 39 | 706.9 | – |
| Tr40x7 | 36.5 | 32 | 33 | 41 | 804.2 | – |
| Tr42x7 | 38.5 | 34 | 35 | 43 | 907.9 | – |
| Tr44x7 | 40.5 | 36 | 37 | 45 | 1017.9 | – |
| Tr46x8 | 42 | 37 | 38 | 47 | 1075.2 | – |
| Tr48x8 | 44 | 39 | 40 | 49 | 1194.6 | – |
| Tr50x8 | 46 | 41 | 42 | 51 | 1320.3 | – |
| Tr52x8 | 48 | 43 | 44 | 53 | 1452.2 | – |
| Tr55x9 | 50.5 | 45 | 46 | 56 | 1590.4 | – |
| Tr60x9 | 55.5 | 50 | 51 | 61 | 1963.5 | – |
<!-- /tabella -->

Angolo del profilo 30°. d2 = d − 0,5·P; d3 = d − P − 2·ac; D1 = d − P; D4 = d + 2·ac, con gioco ac 0,15 (P 1,5), 0,25 (P 2–5), 0,5 (P 6–12). Tolleranza usuale 7e vite, 7H madrevite.

La «T8» delle stampanti 3D è 8 mm con passo 2 e 1, 2 o 4 principi: corsa 2, 4 o 8 mm per giro. Passo e corsa non sono la stessa cosa.

## Formule

| Grandezza | Formula |
|---|---|
| angolo d'elica | φ = arctan(corsa / (π·d2)), corsa = P · numero di principi |
| angolo d'attrito | ρ' = arctan(μ / cos 15°) |
| coppia per salire | T = F·d2/2 · tan(φ + ρ') |
| coppia per scendere | T = F·d2/2 · tan(ρ' − φ) |
| rendimento | η = tan φ / tan(φ + ρ') |
| irreversibile se | ρ' > φ |

Esempio: Tr16×4, F = 1000 N, μ 0,15: φ = 5,2°, η = 36 %, coppia 1,75 N·m in salita e 0,44 in discesa. Con un principio solo è irreversibile; una T8 a 4 principi (φ = 20°) no: senza corrente l'asse scende.

## Attrito (valori tipici, verifica C)

| Madrevite su vite d'acciaio | μ a secco | μ ingrassata |
|---|---|---|
| acciaio | 0,15 | 0,10 |
| bronzo | 0,10 | 0,05 |
| tecnopolimeri per chiocciole | 0,05–0,30 | – |

## Limiti

- L'irreversibilità statica non basta come sicurezza: vibrazioni e grasso possono far scendere il carico. Se può ferire qualcuno serve un freno.
- Vite lunga e compressa: controlla il [carico di punta](../08-meccanica/instabilita.md) con il diametro d3.
- Pressione sui filetti e velocità: limiti dal catalogo della chiocciola.
- L'attrito del collare o dei cuscinetti si aggiunge alla coppia.
- Vite differenziale: due filetti con passi P1 e P2 nello stesso verso avanzano di P1 − P2 per giro. Con M10 (1,5) e M8 (1,25) sono 0,25 mm: regolazioni fini senza viti speciali.
