---
id: saldatura
en: welding
titolo: Saldatura: cordoni d'angolo, livelli di qualità, norme
sezione: 07 Tecnologia meccanica
norme: [EN 1993-1-8, ISO 2553, ISO 5817, ISO 13920, ISO 9606-1, ISO 15614-1, ISO 3834-2]
parole: [saldatura, cordone d'angolo, altezza di gola, lato cordone, MIG, TIG, livello B C D, simbolo saldatura, fvw, weld, fillet weld, throat]
dati: []
verifica: A
fonti: [F01, F05, F42]
---
# Saldatura

> In breve: a = altezza di gola, z = lato del cordone, a = 0,707 · z. Un «cordone da 5» senza a o z davanti è ambiguo: chiedi quale dei due.

## Cordone d'angolo, metodo semplificato (EN 1993-1-8)

Calcolo diretto: `python manuale.py calcola saldatura a=4 acciaio=S355 F=50000`.

Verifica per unità di lunghezza: F_Ed ≤ f_vw,d · a, con f_vw,d = f_u / (√3 · β_w · γ_M2) e γ_M2 = 1,25.

| Acciaio base | f_u MPa | β_w | f_vw,d MPa | con a = 3 | con a = 5 |
|---|---|---|---|---|---|
| S235 | 360 | 0,80 | 208 | 624 N/mm | 1039 N/mm |
| S275 | 410 | 0,85 | 223 | 668 N/mm | 1114 N/mm |
| S355 | 470 | 0,90 | 241 | 724 N/mm | 1206 N/mm |

- f_u è il minimo di prodotto (EN 10025-2); F_Ed è la risultante di tutte le forze sul cordone, in N/mm.
- Gola minima 3 mm; lunghezza efficace minima il maggiore tra 30 mm e 6a.
- Vale per carichi statici. A fatica servono le categorie di dettaglio di EN 1993-1-9, non presenti qui.
- EN 1993-1-8 ha una seconda generazione: verifica quale edizione richiede il progetto.

## Livelli di qualità delle imperfezioni (ISO 5817)

| Livello | Severità | Uso indicativo (verifica C) |
|---|---|---|
| B | elevata | carichi dinamici, componenti critici |
| C | intermedia | carpenteria strutturale corrente |
| D | moderata | elementi secondari |

## Norme per argomento

| Argomento | Norma |
|---|---|
| simboli sul disegno | ISO 2553 |
| tolleranze generali di strutture saldate | ISO 13920 |
| qualifica dei saldatori, acciaio | ISO 9606-1 |
| qualifica del procedimento, acciaio | ISO 15614-1 |
| sistema qualità in saldatura | ISO 3834-2 |
