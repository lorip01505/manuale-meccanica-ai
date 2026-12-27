---
id: serraggio-viti
en: bolt-tightening
titolo: Serraggio delle viti: coppia e precarico
sezione: 09 Costruzione di macchine
norme: [VDI 2230, ISO 898-1, ISO 16047]
parole: [coppia di serraggio, precarico, serrare, chiave dinamometrica, attrito, svitamento, frenafiletti, grower, coppia M8, tightening torque, preload, stringere una vite, quanto stringere, avvitare, si allenta con le vibrazioni]
dati: [coppie-serraggio.csv]
verifica: A
fonti: [F11, F15, F45]
---
# Serraggio delle viti

> In breve: la coppia dipende dall'attrito più che dalla vite. M8 8.8: 24,6 N·m con μ 0,12, ma 18,5 con μ 0,08. Comando: `python manuale.py vite M8 8.8 --mu 0.12`.

## Coppie massime con attrito 0,12

F precarico in kN, M coppia in N·m; 90 % di Rp0,2, passo grosso, testa esagonale o cilindrica, foro medio ISO 273.

<!-- tabella: coppie-serraggio.csv | d=d; F 8.8=F_8.8_kN; M 8.8=M_8.8_Nm; F 10.9=F_10.9_kN; M 10.9=M_10.9_Nm; F 12.9=F_12.9_kN; M 12.9=M_12.9_Nm | mu=0.12 -->
| d | F 8.8 | M 8.8 | F 10.9 | M 10.9 | F 12.9 | M 12.9 |
|---|---|---|---|---|---|---|
| M3 | 2.55 | 1.29 | 3.74 | 1.89 | 4.38 | 2.21 |
| M4 | 4.42 | 2.96 | 6.49 | 4.35 | 7.6 | 5.09 |
| M5 | 7.2 | 5.84 | 10.6 | 8.58 | 12.4 | 10 |
| M6 | 10.2 | 10.1 | 15 | 14.9 | 17.5 | 17.4 |
| M8 | 18.6 | 24.6 | 27.4 | 36.1 | 32 | 42.2 |
| M10 | 29.6 | 48.5 | 43.5 | 71.2 | 50.9 | 83.3 |
| M12 | 43.1 | 83.6 | 63.3 | 123 | 74.1 | 144 |
| M14 | 59.1 | 134 | 86.9 | 196 | 102 | 230 |
| M16 | 81 | 206 | 119 | 302 | 139 | 354 |
| M18 | 102 | 296 | 145 | 421 | 170 | 493 |
| M20 | 130 | 416 | 186 | 592 | 217 | 693 |
| M22 | 163 | 567 | 232 | 808 | 271 | 945 |
| M24 | 188 | 715 | 268 | 1020 | 313 | 1190 |
| M27 | 246 | 1050 | 351 | 1500 | 411 | 1750 |
| M30 | 300 | 1430 | 427 | 2030 | 500 | 2380 |
| M33 | 373 | 1930 | 531 | 2750 | 621 | 3220 |
| M36 | 438 | 2480 | 624 | 3540 | 730 | 4140 |
<!-- /tabella -->

Altri attriti (0,08 – 0,20) in `dati/coppie-serraggio.csv`. Valori ricalcolati e confrontati con Würth (F11): 284 su 288 entro il 2 %.

## Attrito da usare (valori tipici, verifica C)

| Superficie | μ |
|---|---|
| grasso o pasta al MoS₂ | 0,08 |
| zinco lamellare con lubrificante | 0,10 |
| oliata, fosfatata e oliata | 0,12 |
| zincata a secco | 0,14 |
| brunita o grezza a secco | 0,16 |
| inox a secco (grippa) | 0,20 |

Se non conosci l'attrito usa la coppia calcolata con il μ **più basso** possibile: così la vite non si snerva. Il precarico minimo garantito va calcolato con il μ più alto.

## Formule (VDI 2230)

- M = F · (0,16·P + 0,58·d2·μ + D_Km/2 · μ), D_Km = (dw + foro) / 2.
- F_max = 0,9 · Rp0,2 · As / √(1 + 3·k²), k = 1,5 · (d2/ds) · (P/(π·d2) + 1,155·μ), ds = (d2 + d3)/2.
- Dispersione del precarico con chiave dinamometrica: rapporto massimo/minimo circa 1,4–1,7 (verifica C).

## Quando la tabella non vale

- Madrevite in alluminio, plastica o inserto: comanda il filetto debole. Verifica l'[impegno](filettature-metriche.md) e riduci.
- Sottotesta su alluminio, plastica o asole: controlla la pressione p = F / A_appoggio, aggiungi una rosetta larga.
- Testa svasata o bombata, viti con intaglio o Torx piccolo: la testa cede prima.
- Classi basse e inox: usa la classe giusta nel comando, per esempio `vite M6 A2-70 --mu 0.2`.

## Contro lo svitamento

La rosetta elastica spaccata (grower, DIN 127) a vite serrata è piatta e non blocca nulla: lo scrive la NASA (F45). Funzionano precarico adeguato, vite lunga (serraggio ≥ 3–5 d), frenafiletti, dadi autobloccanti, rosette a cuneo.
