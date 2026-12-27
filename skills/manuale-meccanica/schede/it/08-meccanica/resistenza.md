---
id: resistenza
en: strength
titolo: Verifica di resistenza statica e a fatica
sezione: 08 Meccanica
norme: []
parole: [von Mises, tensione ideale, Tresca, coefficiente di sicurezza, fatica, Goodman, intaglio, tensione ammissibile, taglio, torsione, flessione, stress, fatigue, tensioni combinate, taglio e flessione insieme, si rompe]
dati: []
verifica: A/C
fonti: [F00]
---
# Verifica di resistenza

> In breve: somma le tensioni nello **stesso punto**, calcola la tensione ideale, confrontala con lo snervamento (materiale duttile) o con la rottura (materiale fragile).

## Tensioni semplici

| Sollecitazione | Formula |
|---|---|
| trazione, compressione | σ = F / A |
| flessione | σ = M / W |
| torsione | τ = T / Wt |
| taglio, massimo su rettangolo | τ = 1,5·V / A |
| taglio, massimo su cerchio | τ = 4/3 · V / A |
| pressione di contatto su perno | p = F / (d·s) |
| recipiente sottile, circonferenziale | σ = p·D / (2·s) |

W e Wt: [sezioni](sezioni.md).

## Tensione ideale

- Von Mises, σ e τ nello stesso punto: σ_id = √(σ² + 3·τ²).
- Von Mises, stato piano: σ_id = √(σx² + σy² − σx·σy + 3·τ²).
- Tresca: σ_id = √(σ² + 4·τ²), più prudente.
- Sicurezza statica: n = Re / σ_id per materiali duttili, n = Rm / σ_max per fragili (ghisa grigia).

## Coefficiente di sicurezza (guida, verifica C)

| Caso | n |
|---|---|
| carichi noti, materiale certificato, duttile | 1,5–2 |
| carichi incerti o urti moderati | 2–3 |
| materiale fragile o stampa 3D | 3–4 e prove |
| sollevamento e sicurezza delle persone | lo fissa la norma di prodotto |

## Fatica, stima preliminare per acciaio (verifica C)

- Limite a flessione alternata su provino: circa 0,5·Rm fino a Rm 1400 MPa; per il pezzo reale moltiplicare per finitura, dimensione, affidabilità.
- Con intaglio: moltiplica la tensione nominale per il fattore di concentrazione.
- Goodman: σ_a / σ_D + σ_m / Rm ≤ 1 / n, con σ_a ampiezza e σ_m media.
- L'alluminio non ha un vero limite di fatica: serve la curva S–N a un numero di cicli dichiarato.
- Queste stime orientano il progetto: la verifica finale richiede dati del materiale e del dettaglio.
