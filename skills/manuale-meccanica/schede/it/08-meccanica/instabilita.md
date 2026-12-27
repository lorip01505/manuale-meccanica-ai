---
id: instabilita
en: buckling
titolo: Carico di punta: Eulero e Johnson
sezione: 08 Meccanica
norme: []
parole: [carico di punta, instabilità, Eulero, snellezza, lunghezza libera di inflessione, asta compressa, colonna, Johnson, buckling, asta sottile]
dati: []
verifica: A
fonti: [F00]
---
# Carico di punta

> In breve: controlla la snellezza prima dello snervamento. Se λ supera il limite usa Eulero, altrimenti Johnson. Serve un coefficiente di sicurezza alto, almeno 3 (verifica C).

## Formule

Calcolo diretto: `python manuale.py calcola colonna sezione=tubo:30x2 L=1000 Re=235 F=5000`.

- Lunghezza libera L₀ = β·L; snellezza λ = L₀ / i_min, con i_min = √(I_min / A).
- Eulero: N_cr = π²·E·I_min / L₀², cioè σ_cr = π²·E / λ².
- Johnson, aste tozze: σ_cr = Re − (Re·λ / (2π))² / E.
- Passaggio tra le due: λ_lim = √(2·π²·E / Re).

| Vincoli | β teorico |
|---|---|
| incastro – libero | 2 |
| cerniera – cerniera | 1 |
| incastro – cerniera | 0,7 |
| incastro – incastro | 0,5 |

Nella pratica gli incastri cedono: usa 0,8 e 0,65 al posto di 0,7 e 0,5 (verifica C).

| Acciaio | λ_lim |
|---|---|
| Re 235 MPa | 133 |
| Re 355 MPa | 108 |
| Re 640 MPa | 80 |

## Limiti

- Sono carichi critici ideali: carico centrato, asta diritta. Con eccentricità la capacità cala molto.
- Strutture in acciaio civili: usa le curve di instabilità di EN 1993-1-1, non queste formule.
