---
id: saldatura
en: welding
titolo: Saldatura: cordoni d'angolo, livelli di qualità, norme
sezione: 07 Tecnologia meccanica
norme: [EN 1993-1-8, ISO 2553, ISO 5817, ISO 13920, ISO 9606-1, ISO 15614-1, ISO 3834-2, ISO 4063, ISO 9692-1, EN 1011-2]
parole: [saldatura, cordone d'angolo, altezza di gola, lato cordone, MIG, TIG, livello B C D, simbolo saldatura, preriscaldo, carbonio equivalente, CEV, saldabilità, 135, 141, processi di saldatura, fvw, weld, fillet weld, throat, disegnare una saldatura, saldare lamiera sottile, saldare alluminio]
dati: []
verifica: A/C
fonti: [F01, F05, F42, F120]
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

## Processi (ISO 4063)

| N. | Processo | Spessori mm (verifica C) | Uso |
|---|---|---|---|
| 111 | elettrodo rivestito | 3–50 | cantiere, riparazioni |
| 135 | MAG, filo pieno | 0,8–30 | acciaio, produzione |
| 136 | MAG, filo animato | 3–50 | carpenteria pesante, in posizione |
| 131 | MIG | 2–30 | alluminio |
| 141 | TIG | 0,5–6 | inox, alluminio, tubi, prima passata |
| 121 | arco sommerso | 5–100 | giunti lunghi in piano |
| 21 | a punti | 0,5–3 per lamiera | lamiera sottile |
| 52 | laser | 0,2–15 | poca deformazione |
| 42 | attrito | – | tondi, materiali diversi |
| 91, 94 | brasatura, saldobrasatura | – | rame, metallo duro |

## Saldabilità dell'acciaio

- Carbonio equivalente (IIW): CEV = C + Mn/6 + (Cr + Mo + V)/5 + (Ni + Cu)/15.

| CEV | Preriscaldo indicativo (verifica C) |
|---|---|
| fino a 0,41 | non serve sotto 25–30 mm |
| 0,41–0,60 | 100–200 °C, elettrodi a basso idrogeno |
| oltre 0,60 | 200–350 °C e distensione: evita se puoi |

Esempio: C45 con 0,45 % C e 0,65 % Mn: CEV = 0,56: si salda solo con preriscaldo. 42CrMo4 e acciai cementati: non saldare dopo il trattamento.

- Apporto termico: Q = k·U·I / v (kJ/mm con v in mm/s diviso 1000), k = 1 arco sommerso, 0,8 MIG, MAG ed elettrodo, 0,6 TIG.
- Alluminio 6082 T6: vicino al cordone perde circa metà della resistenza.

## Progettare un pezzo saldato

- Prepara i lembi oltre 4–5 mm: V a 60° con spalla 1–2 mm e luce 2–3 mm (ISO 9692-1); da due lati (X) oltre 12–15 mm.
- Cordoni piccoli e simmetrici: il volume cresce col quadrato della gola, e con lui il ritiro (circa 1 mm di traverso per giunto a V su 10 mm).
- Lavora le sedi di precisione **dopo** la saldatura e la distensione (550–620 °C, 1 ora ogni 25 mm).
- Lascia spazio alla torcia: circa 45° e 60–80 mm liberi. Niente cordoni che si incrociano, niente cavità chiuse da zincare.

## Leggere il simbolo (ISO 2553)

- Freccia sul giunto; simbolo sulla linea continua = lato della freccia, sulla linea tratteggiata = lato opposto (sistema A).
- `a5 ▷ 3×50 (100)`: cordone d'angolo, gola 5, 3 tratti lunghi 50, distanti 100. Con z al posto di a la misura è il lato.
- Cerchio sul gomito = tutto intorno; bandierina = in cantiere; coda = processo e qualità, per esempio 135 e ISO 5817-C.

## Norme per argomento

| Argomento | Norma |
|---|---|
| simboli sul disegno | ISO 2553 |
| tolleranze generali di strutture saldate | ISO 13920 |
| qualifica dei saldatori, acciaio | ISO 9606-1 |
| qualifica del procedimento, acciaio | ISO 15614-1 |
| sistema qualità in saldatura | ISO 3834-2 |
