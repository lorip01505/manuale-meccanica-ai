---
id: freni-innesti
en: brakes-clutches
titolo: Freni e innesti ad attrito
sezione: 09 Costruzione di macchine
norme: []
parole: [freno, freni, frizione, innesto, freno a disco, freno a nastro, freno a tamburo, innesto a dischi, ferodo, coppia frenante, ruota libera, brake, clutch, tenere fermo senza corrente, freno di stazionamento, freno elettromagnetico, limitatore di coppia, sovraccarico, spina a rottura, spina di sicurezza, antiritorno, giunto di sicurezza]
dati: [materiali-freni.csv]
verifica: A/C
fonti: [F94, F00, F183]
---
# Freni e innesti ad attrito

> In breve: T = z·μ·F·rm. La coppia dipende da numero di superfici, attrito, forza e raggio medio, non dall'area: l'area serve per pressione e calore.

## Formule

Calcolo diretto: `python manuale.py calcola freno tipo=disco D=120 di=80 T=30 mu=0.35`.

| Tipo | Coppia |
|---|---|
| disco o dischi, usura uniforme (rodato) | T = z·μ·F·(D + d) / 4 |
| disco nuovo, pressione uniforme | T = z·μ·F·(D³ − d³) / (3·(D² − d²)) |
| cono, semiangolo α | T = μ·F·(D + d) / (4·sin α); α almeno 8°, di solito 10–15° |
| nastro, arco α in radianti | T1 / T2 = e^(μ·α); T = (T1 − T2)·D / 2 |
| ceppo corto su tamburo | T = μ·N·D / 2 |

- z numero di superfici a contatto: 2 per un disco stretto tra due pastiglie, 2·n per n dischi guarniti.
- Usa la formula dell'usura uniforme: è la più prudente e vale per tutta la vita del freno.
- Nastro: se il tamburo gira al contrario i rami si scambiano e la coppia crolla.

## Materiali d'attrito

<!-- tabella: materiali-freni.csv | guarnizione=guarnizione; μ a secco=mu_secco; μ in olio=mu_olio; p max MPa=p_max_MPa; T max °C=T_max_C -->
| guarnizione | μ a secco | μ in olio | p max MPa | T max °C |
|---|---|---|---|---|
| organica stampata | 0.33-0.6 | 0.06-0.12 | 0.7-1 | 260-400 |
| metallo sinterizzato | 0.29-0.33 | 0.06-0.08 | 2.1-3.4 | 300-550 |
| cermet | 0.32 | – | 1 | 400-800 |
| carta in olio | – | 0.09-0.15 | 2.8 | 150 |
| ghisa su acciaio | 0.15-0.2 | 0.05 | 0.8-1.7 | 300 |
| acciaio su acciaio temprati | 0.15-0.2 | 0.05-0.06 | 0.7-2.1 | 300 |
<!-- /tabella -->

Nel progetto usa il μ più basso del campo e tieni la pressione a metà del massimo.

## Energia e calore

- Energia per frenata: E = J·ω²/2, più il lavoro del carico durante l'arresto.
- Tempo di arresto: t = J·ω / (Tf − Tc) se il carico spinge, J·ω / (Tf + Tc) se frena.
- Aumento di temperatura per frenata: ΔT = E / (m·c), c = 480 J/(kg·K) acciaio, 540 ghisa.
- Innesto: l'energia dissipata nello slittamento è uguale a quella data al volano condotto.

Esempio: J = 0,5 kg·m² a 1500 giri/min, E = 0,5·157²/2 = 6162 J.

## Proteggere dal sovraccarico

| Dispositivo | Come lavora | Taratura |
|---|---|---|
| limitatore ad attrito | slitta e scalda: ferma subito il motore | 1,3 volte la coppia di lavoro con carico uniforme, 1,5 irregolare, 1,8 con urti |
| limitatore a sfere | scatta netto e si riarma, buona ripetibilità | come sopra |
| spina a rottura | si rompe e si cambia: economica | T = k·n·r·(π·d²/4)·τ_R |

- Nella spina: n spine a raggio r, k sezioni tagliate per spina, τ_R circa 0,6–0,8·Rm. Una spina Ø4 da 500 MPa a raggio 20, una sezione: circa 88 N·m.
- Mettilo sull'albero veloce, dove la coppia è piccola, ma controlla che protegga anche il lato lento.
- **Ruota libera**: trascina in un verso e gira a vuoto nell'altro. Avviatori, antiritorno dei nastri in salita, biciclette.

## Sicurezza

Un freno che tiene un carico sospeso o un asse verticale deve chiudersi da solo quando manca l'energia (molla che frena, comando che apre) e avere almeno 2 volte la coppia del carico; il valore esatto lo fissa la norma della macchina.
