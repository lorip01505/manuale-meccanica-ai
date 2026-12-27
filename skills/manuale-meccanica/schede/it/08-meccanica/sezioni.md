---
id: sezioni
en: section-properties
titolo: Caratteristiche geometriche delle sezioni
sezione: 08 Meccanica
norme: []
parole: [momento d'inerzia, modulo di resistenza, W, sezione rettangolare, tubo, sezione circolare, torsione, raggio d'inerzia, Huygens, section modulus, second moment of area, tubo quadro, rigidezza di un tubo]
dati: []
verifica: A
fonti: [F00]
---
# Caratteristiche geometriche delle sezioni

> In breve: flessione σ = M / W, torsione τ = T / Wt. A pari peso conta la distanza dall'asse: un tubo batte il pieno.

## Flessione

Calcolo diretto: `python manuale.py calcola sezione sezione=scatolare:40x20x2`.

| Sezione | Area | I (asse baricentrico orizzontale) | W |
|---|---|---|---|
| rettangolo b × h (h verticale) | b·h | b·h³ / 12 | b·h² / 6 |
| rettangolo cavo B × H esterno, b × h interno | B·H − b·h | (B·H³ − b·h³) / 12 | 2·I / H |
| cerchio d | π·d² / 4 | π·d⁴ / 64 | π·d³ / 32 |
| tubo D, d | π·(D² − d²) / 4 | π·(D⁴ − d⁴) / 64 | 2·I / D |
| tubo sottile, diametro medio Dm, spessore s | π·Dm·s | π·Dm³·s / 8 | π·Dm²·s / 4 |

- Trasporto (Huygens): I = I₀ + A·e², con e distanza tra gli assi paralleli.
- Raggio d'inerzia: i = √(I / A).

## Torsione

| Sezione | Wt (τ = T / Wt) | J (φ = T·L / (G·J)) |
|---|---|---|
| cerchio d | π·d³ / 16 | π·d⁴ / 32 |
| tubo D, d | π·(D⁴ − d⁴) / (16·D) | π·(D⁴ − d⁴) / 32 |
| rettangolo pieno, lati b ≥ h | α·b·h² | β·b·h³ |
| tubolare chiuso sottile | 2·Am·s | 4·Am²·s / p |

Am = area racchiusa dalla linea media, p = suo perimetro, s = spessore costante.

| b/h | 1 | 1,5 | 2 | 3 | 4 | 6 | 10 |
|---|---|---|---|---|---|---|---|
| α | 0,208 | 0,231 | 0,246 | 0,267 | 0,282 | 0,298 | 0,312 |
| β | 0,141 | 0,196 | 0,229 | 0,263 | 0,281 | 0,298 | 0,312 |

Coefficienti ricalcolati con la serie di Saint-Venant. Un tubolare **aperto** (tagliato) perde quasi tutta la rigidezza torsionale.
