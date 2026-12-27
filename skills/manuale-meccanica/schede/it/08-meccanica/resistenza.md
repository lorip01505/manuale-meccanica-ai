---
id: resistenza
en: strength
titolo: Verifica di resistenza statica e a fatica
sezione: 08 Meccanica
norme: []
parole: [von Mises, tensione ideale, Tresca, coefficiente di sicurezza, fatica, Goodman, intaglio, tensione ammissibile, taglio, torsione, flessione, stress, fatigue, tensioni combinate, taglio e flessione insieme, si rompe, cerchio di Mohr, tensioni principali, flessione deviata, presso-flessione, flesso-torsione, nocciolo d'inerzia, carico eccentrico, sollecitazioni composte]
dati: []
verifica: A/C
fonti: [F00, F144, F190]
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

## Casi particolari

| Caso | Formula |
|---|---|
| tensioni principali | σ₁,₂ = (σx + σy)/2 ± √(((σx − σy)/2)² + τ²) |
| taglio massimo nel piano | τ_max = (σ₁ − σ₂)/2 |
| deformazione (Hooke) | ε = σ/E; contrazione laterale ν·ε; G = E/(2·(1 + ν)) |
| barra bloccata che si scalda di ΔT | σ = E·α·ΔT: acciaio 2,5 MPa per °C |
| torsione di un tubo chiuso sottile | τ = T/(2·Am·s), con Am area racchiusa |
| taglio in un piolo o rivetto | τ = F/(n·A), con n sezioni di taglio |
| schiacciamento di un foro | p = F/(d·s) |
| urto | moltiplica la tensione statica per 1 + √(1 + 2·h/δ), vedi [dinamica](dinamica.md) |

Trave curva (ganci, staffe strette), sezione b × h con raggio interno ri ed esterno re = ri + h: l'asse neutro si sposta verso l'interno, rn = h / ln(re/ri). Tensione all'interno σ = M·(rn − ri) / (b·h·e·ri), con e = ri + h/2 − rn. Con ri = h/2 vale 1,52 volte M/W; con ri = 2·h solo 1,15 volte.

## Cerchio di Mohr

Calcolo diretto: `python manuale.py calcola tensioni sx=80 sy=20 txy=40 Re=235`

- Centro (σx + σy)/2, raggio √(((σx − σy)/2)² + τ²). Gli estremi sull'asse sono le tensioni principali, il punto più alto è il taglio massimo.
- Gli angoli sul cerchio sono il **doppio** di quelli sul pezzo: tan 2θ = 2·τ/(σx − σy).
- Esempio 80, 20, 40: centro 50, raggio 50, quindi 100 e 0 MPa, a 26,6° dall'asse x.
- Torsione pura: σ₁ = τ e σ₂ = −τ a 45°. Per questo la ghisa torta si rompe a elica, l'acciaio dolce in piano.

## Sollecitazioni composte

| Caso | Formula |
|---|---|
| trazione o compressione con flessione | σ = N/A ± M/W |
| flessione in due piani (deviata), allo spigolo | σ = My/Wy + Mz/Wz |
| flessione e torsione su un tondo | σ_id = √(M² + 0,75·T²) / W |
| tiro fuori asse di e | σ = F/A + F·e/W |
| compressione che non deve aprire il giunto | e ≤ h/6 (rettangolo), e ≤ d/8 (tondo): nocciolo d'inerzia |

Somma le tensioni solo nello stesso punto e con il loro segno; poi applica von Mises.

## Fatica e altri danni

- Carico ripetuto più di qualche migliaio di volte: [fatica e intagli](fatica-intagli.md), con il calcolo `calcola fatica`.
- Aste compresse: [carico di punta](instabilita.md). Contatti su punti o linee: [contatto di Hertz](contatto-hertz.md). Lamiere piane in pressione: [piastre](piastre-gusci.md).
- A freddo gli acciai comuni diventano fragili: sotto 0 °C controlla la resilienza, vedi [prove meccaniche](../06-materiali/prove-meccaniche.md).
- A caldo lo snervamento cala: per l'acciaio per caldaie P265GH da 265 MPa a freddo a 205 a 200 °C, 173 a 300 °C e 150 a 400 °C (EN 10028-2, verifica A); oltre, comincia lo scorrimento viscoso.
