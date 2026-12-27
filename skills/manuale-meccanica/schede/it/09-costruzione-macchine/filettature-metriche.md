---
id: filettature-metriche
en: metric-threads
titolo: Filettature metriche ISO: passi, preforo, sezione resistente, impegno
sezione: 09 Costruzione di macchine
norme: [ISO 68-1, ISO 261, ISO 262, ISO 724, ISO 965-1, ISO 273]
parole: [filettatura, filetto, passo, passo grosso, passo fine, preforo, maschiatura, maschio, sezione resistente, As, M3, M8, 6H, 6g, impegno filetto, profondità del filetto, foro filettato, foro cieco, thread, tap drill, punta da trapano, filettare, profondità minima, quanto avvitare, profondità preforo, DIN 76]
dati: [filettature-metriche.csv, fori-ciechi-din76.csv]
verifica: A
fonti: [F13, F15, F16, F19, F69, F70]
---
# Filettature metriche ISO

> In breve: preforo per maschiatura = d − P (M8 → 6,8). `python manuale.py vite M8` stampa passo, preforo, fori passanti, teste e coppia.

## Passo grosso

<!-- tabella: filettature-metriche.csv | d=sigla; P=P_mm; d2=d2_mm; d3=d3_mm; D1=D1_mm; As mm²=As_mm2; preforo=preforo_mm | serie=grosso & d_mm<=36 -->
| d | P | d2 | d3 | D1 | As mm² | preforo |
|---|---|---|---|---|---|---|
| M1.6 | 0.35 | 1.373 | 1.171 | 1.221 | 1.27 | 1.25 |
| M2 | 0.4 | 1.74 | 1.509 | 1.567 | 2.07 | 1.6 |
| M2.5 | 0.45 | 2.208 | 1.948 | 2.013 | 3.39 | 2.05 |
| M3 | 0.5 | 2.675 | 2.387 | 2.459 | 5.03 | 2.5 |
| M4 | 0.7 | 3.545 | 3.141 | 3.242 | 8.78 | 3.3 |
| M5 | 0.8 | 4.48 | 4.019 | 4.134 | 14.18 | 4.2 |
| M6 | 1 | 5.35 | 4.773 | 4.917 | 20.1 | 5 |
| M8 | 1.25 | 7.188 | 6.466 | 6.647 | 36.6 | 6.8 |
| M10 | 1.5 | 9.026 | 8.16 | 8.376 | 58 | 8.5 |
| M12 | 1.75 | 10.863 | 9.853 | 10.106 | 84.3 | 10.2 |
| M14 | 2 | 12.701 | 11.546 | 11.835 | 115.4 | 12 |
| M16 | 2 | 14.701 | 13.546 | 13.835 | 156.7 | 14 |
| M18 | 2.5 | 16.376 | 14.933 | 15.294 | 192.5 | 15.5 |
| M20 | 2.5 | 18.376 | 16.933 | 17.294 | 244.8 | 17.5 |
| M22 | 2.5 | 20.376 | 18.933 | 19.294 | 303.4 | 19.5 |
| M24 | 3 | 22.051 | 20.319 | 20.752 | 352.5 | 21 |
| M27 | 3 | 25.051 | 23.319 | 23.752 | 459.4 | 24 |
| M30 | 3.5 | 27.727 | 25.706 | 26.211 | 560.6 | 26.5 |
| M33 | 3.5 | 30.727 | 28.706 | 29.211 | 693.6 | 29.5 |
| M36 | 4 | 33.402 | 31.093 | 31.67 | 816.7 | 32 |
<!-- /tabella -->

## Passo fine

<!-- tabella: filettature-metriche.csv | d × P=sigla; d2=d2_mm; d3=d3_mm; As mm²=As_mm2; preforo=preforo_mm | serie=fine & d_mm<=36 -->
| d × P | d2 | d3 | As mm² | preforo |
|---|---|---|---|---|
| M8x1 | 7.35 | 6.773 | 39.2 | 7 |
| M10x1.25 | 9.188 | 8.466 | 61.2 | 8.8 |
| M10x1 | 9.35 | 8.773 | 64.5 | 9 |
| M12x1.5 | 11.026 | 10.16 | 88.1 | 10.5 |
| M12x1.25 | 11.188 | 10.466 | 92.1 | 10.8 |
| M14x1.5 | 13.026 | 12.16 | 124.5 | 12.5 |
| M16x1.5 | 15.026 | 14.16 | 167.2 | 14.5 |
| M18x2 | 16.701 | 15.546 | 204.2 | 16 |
| M18x1.5 | 17.026 | 16.16 | 216.2 | 16.5 |
| M20x2 | 18.701 | 17.546 | 258 | 18 |
| M20x1.5 | 19.026 | 18.16 | 271.5 | 18.5 |
| M22x2 | 20.701 | 19.546 | 318.1 | 20 |
| M22x1.5 | 21.026 | 20.16 | 333.1 | 20.5 |
| M24x2 | 22.701 | 21.546 | 384.4 | 22 |
| M27x2 | 25.701 | 24.546 | 495.7 | 25 |
| M30x2 | 28.701 | 27.546 | 621.2 | 28 |
| M33x2 | 31.701 | 30.546 | 760.8 | 31 |
| M36x3 | 34.051 | 32.319 | 864.9 | 33 |
<!-- /tabella -->

Fino a M48 in `dati/filettature-metriche.csv`.

## Formule

- d2 = d − 0,6495·P; d3 = d − 1,2269·P (nocciolo vite); D1 = d − 1,0825·P (nocciolo madrevite).
- Sezione resistente As = π/4 · ((d2 + d3) / 2)². Trazione: σ = F / As.
- Tolleranza usuale: 6g vite, 6H madrevite. Su un disegno: `M8 – 6H`, passo fine `M8×1 – 6H`.

## Foro cieco filettato (DIN 76-1, F69 e F70)

Il maschio non filetta fino in fondo: profondità del preforo ≥ filetto utile + e1. Smusso di imbocco a 120°, diametro da 1 a 1,05·d. Tutto insieme: `python manuale.py cad foro-filettato M5 alluminio`.

<!-- tabella: fori-ciechi-din76.csv | passo P=P_mm; e1=e1_mm | P_mm<=3 -->
| passo P | e1 |
|---|---|
| 0.35 | 2.1 |
| 0.4 | 2.3 |
| 0.45 | 2.6 |
| 0.5 | 2.8 |
| 0.6 | 3.4 |
| 0.7 | 3.8 |
| 0.75 | 4 |
| 0.8 | 4.2 |
| 1 | 5.1 |
| 1.25 | 6.2 |
| 1.5 | 7.3 |
| 1.75 | 8.3 |
| 2 | 9.3 |
| 2.5 | 11.2 |
| 3 | 13.1 |
<!-- /tabella -->

## Lunghezza di impegno minima (guida, verifica C, F15)

| Materiale della madrevite | Impegno |
|---|---|
| acciaio S355, C45 | 0,8–1 d |
| 42CrMo4 bonificato | 0,8 d |
| ghisa sferoidale GJS-500 | 1–1,25 d |
| ghisa grigia GJL-250 | 1,25–1,5 d |
| alluminio 7075-T6 | 1,25–1,5 d |
| alluminio 6082-T6, ottone | 1,5–2 d |
| alluminio da getto | 2–2,5 d |

Con viti 10.9 e 12.9 stai sul valore alto. Se lo spazio non basta usa un [inserto filettato](inserti-filettati.md). Stima dal materiale: `python manuale.py calcola impegno vite=M6 classe=8.8 Rm=290`.

ISO 965-1 ha una nuova edizione del 2026, non confrontata qui: riguarda le tolleranze, non i diametri nominali della tabella.
