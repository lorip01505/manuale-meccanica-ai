---
id: alberi
en: shafts
titolo: Alberi: coppia, dimensionamento, rigidezza, velocità critica
sezione: 09 Costruzione di macchine
norme: []
parole: [albero, coppia, potenza, giri, dimensionamento albero, torsione, flessotorsione, velocità critica, 9550, motore, shaft, torque, quanto si torce, rotazione torsionale]
dati: []
verifica: A
fonti: [F00, F189]
---
# Alberi

> In breve: T [N·m] = 9550 · P [kW] / n [giri/min]. Dimensiona a flessotorsione, poi controlla rigidezza e cuscinetti: spesso comandano loro.

## Formule

Calcolo diretto: `python manuale.py calcola albero P=0.75 n=1400 M=8 sigma=80`.

- Coppia: T = 9550 · P / n.
- Sola torsione: d ≥ ∛(16·T / (π·τ_amm)).
- Flessione M e torsione T: σ_id = 32 / (π·d³) · √(M² + 0,75·T²), quindi d ≥ ∛(32·√(M² + 0,75·T²) / (π·σ_amm)).
- Rotazione: φ = T·L / (G·J) in radianti, J = π·d⁴/32.
- Prima velocità critica: n_cr ≈ 946 / √f giri/min, f freccia statica in mm sotto le masse montate. Resta sotto 0,7·n_cr o sopra 1,4·n_cr (verifica C).
- Più masse sullo stesso albero: Dunkerley 1/n² = Σ 1/nᵢ², con nᵢ la critica di ogni massa da sola, dà un valore per difetto; Rayleigh n = 946·√(Σ m·f / Σ m·f²) per eccesso. La vera sta in mezzo.

T e M in N·mm con d in mm e tensioni in MPa.

## Attenzione

- Albero che ruota con carico fermo: la flessione è alternata, quindi serve la verifica a [fatica](../08-meccanica/resistenza.md) in ogni spallamento, gola e cava.
- σ_amm per un primo dimensionamento: snervamento diviso 3–5, perché gli intagli non sono ancora contati (verifica C).
- Cava per linguetta: togli t1 dalla sezione o usa un fattore d'intaglio.
- Collegati: [linguette](linguette.md), [cuscinetti](cuscinetti.md), [anelli elastici](anelli-elastici.md), [tolleranze](../05-disegno/tolleranze-iso286.md).

## Esempio

P = 0,75 kW, n = 1400: T = 9550·0,75/1400 = 5,12 N·m. Con M = 8 N·m e σ_amm = 80 MPa: √(8000² + 0,75·5120²) = 9147 N·mm, d ≥ ∛(32·9147/(π·80)) = 10,5 mm.
