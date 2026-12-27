---
id: filettature-gas
en: pipe-threads
titolo: Filettature gas: G cilindrica e R conica
sezione: 09 Costruzione di macchine
norme: [ISO 228-1, ISO 7-1]
parole: [filettatura gas, gas cilindrica, gas conica, BSP, BSPP, BSPT, G1/4, G1/2, R1/2, raccordo, tubo filettato, preforo gas, NPT, teflon, pipe thread, pollice, mezzo pollice, un quarto, idraulica, aria compressa]
dati: [filettature-gas.csv]
verifica: A
fonti: [F01, F55, F56]
---
# Filettature gas

> In breve: `python manuale.py filetto G1/2`. Il numero in pollici è il passaggio nominale del tubo, non il diametro del filetto: G1/2 misura 20,955 mm fuori.

## G cilindrica (ISO 228-1), mm

<!-- tabella: filettature-gas.csv | sigla=sigla; filetti/pollice=filetti_per_pollice; passo=P_mm; esterno d=d_mm; medio d2=d2_mm; nocciolo D1=D1_mm; preforo=preforo_G_mm; R: piano di calibro=R_lunghezza_calibro_mm; R: lunghezza utile=R_lunghezza_utile_mm -->
| sigla | filetti/pollice | passo | esterno d | medio d2 | nocciolo D1 | preforo | R: piano di calibro | R: lunghezza utile |
|---|---|---|---|---|---|---|---|---|
| G1/16 | 28 | 0.907 | 7.723 | 7.142 | 6.561 | 6.8 | 4.0 | 6.5 |
| G1/8 | 28 | 0.907 | 9.728 | 9.147 | 8.566 | 8.8 | 4.0 | 6.5 |
| G1/4 | 19 | 1.337 | 13.157 | 12.301 | 11.445 | 11.8 | 6.0 | 9.7 |
| G3/8 | 19 | 1.337 | 16.662 | 15.806 | 14.95 | 15.25 | 6.4 | 10.1 |
| G1/2 | 14 | 1.814 | 20.955 | 19.793 | 18.631 | 19 | 8.2 | 13.2 |
| G5/8 | 14 | 1.814 | 22.911 | 21.749 | 20.587 | 21 | – | – |
| G3/4 | 14 | 1.814 | 26.441 | 25.279 | 24.117 | 24.5 | 9.5 | 14.5 |
| G7/8 | 14 | 1.814 | 30.201 | 29.039 | 27.877 | 28.25 | – | – |
| G1 | 11 | 2.309 | 33.249 | 31.77 | 30.291 | 30.75 | 10.4 | 16.8 |
| G1 1/8 | 11 | 2.309 | 37.897 | 36.418 | 34.939 | 35.5 | – | – |
| G1 1/4 | 11 | 2.309 | 41.91 | 40.431 | 38.952 | 39.5 | 12.7 | 19.1 |
| G1 1/2 | 11 | 2.309 | 47.803 | 46.324 | 44.845 | 45.25 | 12.7 | 19.1 |
| G1 3/4 | 11 | 2.309 | 53.746 | 52.267 | 50.788 | 51 | – | – |
| G2 | 11 | 2.309 | 59.614 | 58.135 | 56.656 | 57 | 15.9 | 23.4 |
| G2 1/4 | 11 | 2.309 | 65.71 | 64.231 | 62.752 | – | – | – |
| G2 1/2 | 11 | 2.309 | 75.184 | 73.705 | 72.226 | – | 17.5 | 26.7 |
| G2 3/4 | 11 | 2.309 | 81.534 | 80.055 | 78.576 | – | – | – |
| G3 | 11 | 2.309 | 87.884 | 86.405 | 84.926 | – | 20.6 | 29.8 |
<!-- /tabella -->

Profilo Whitworth a 55°: altezza 0,640327·P. Tabella ricalcolata dal profilo; ogni preforo cade nella tolleranza del nocciolo.

## G o R

| Sigla | Forma | Dove sta la tenuta |
|---|---|---|
| G (BSPP) | cilindrica, vite e madrevite | rondella, O-ring o faccia: il filetto non tiene |
| R (BSPT) | vite conica 1:16 | sul filetto, con sigillante |
| Rp | madrevite cilindrica per R | sul filetto |
| Rc | madrevite conica per R | sul filetto |

- Una vite R entra in una madrevite G, ma ISO 228-1 non garantisce la tenuta.
- NPT americana: 60° invece di 55°. G1/2 e NPT 1/2 hanno entrambe 14 filetti per pollice e sembrano avvitarsi: perdono.
- Nella stampa 3D usa un inserto metallico o ripassa con il maschio.
