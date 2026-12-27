---
id: attriti-rendimenti
en: friction-efficiency
titolo: Attrito radente e volvente, avvolgimento, rendimenti
sezione: 08 Meccanica
norme: []
parole: [attrito, coefficiente d'attrito, attrito statico, attrito dinamico, attrito volvente, rendimento, rendimento della trasmissione, irreversibilità, angolo d'attrito, cuneo, attrito dei cavi, ruote, quanto attrito, quanto si perde, perdite di una trasmissione, scivola, carrello su ruote]
dati: [attrito.csv]
verifica: B/C
fonti: [F93, F140, F00]
---
# Attriti e rendimenti

> In breve: i coefficienti d'attrito cambiano anche del 50 % con finitura, sporco e olio. Usa il valore **basso** quando l'attrito serve (freni, viti, morse) e quello **alto** quando è un nemico (motori, guide).

## Attrito radente

<!-- tabella: attrito.csv | coppia=coppia; statico secco=statico_secco; dinamico secco=dinamico_secco; statico lubrificato=statico_lubrificato; dinamico lubrificato=dinamico_lubrificato -->
| coppia | statico secco | dinamico secco | statico lubrificato | dinamico lubrificato |
|---|---|---|---|---|
| acciaio su acciaio | 0.5-0.8 | 0.42-0.57 | 0.11-0.23 | 0.03-0.19 |
| acciaio su ghisa | 0.4 | 0.23 | 0.18 | 0.13-0.18 |
| acciaio su bronzo | 0.35-0.5 | 0.22-0.35 | 0.16 | 0.05-0.15 |
| acciaio su alluminio | 0.61 | 0.47 | – | – |
| acciaio su ottone | 0.51 | 0.44 | – | – |
| ghisa su ghisa | 1.1 | 0.15 | – | 0.07 |
| acciaio su metallo bianco | 0.42 | 0.34 | 0.11-0.17 | 0.06-0.14 |
| acciaio su PTFE | 0.04-0.2 | 0.04-0.1 | 0.04 | 0.04 |
| acciaio su PA o POM | 0.3-0.4 | 0.3 | 0.15 | 0.15 |
| ferodo su ghisa | 0.4 | 0.3 | – | – |
| gomma su asfalto asciutto | 0.5-0.9 | 0.4-0.8 | – | – |
| gomma su asfalto bagnato | – | 0.25-0.75 | – | – |
| cuoio su ghisa | 0.4-0.6 | 0.56 | – | 0.13-0.36 |
| legno su legno | 0.25-0.6 | 0.3-0.5 | – | 0.07-0.16 |
| acciaio su ghiaccio | 0.03 | 0.02 | – | – |
<!-- /tabella -->

- Forza: F = μ·N. Un corpo appoggiato sta fermo su un piano inclinato finché tan α ≤ μ: μ si misura così.
- Irreversibile (non torna indietro da solo): cuneo o vite con angolo minore dell'angolo d'attrito ρ = arctan μ. Le vibrazioni abbassano μ: tieni margine.
- Cuneo di angolo α con attrito su due facce: per spingere F = Q·tan(α + 2·ρ), resta fermo se α < 2·ρ.
- Il blocco che scorre su una guida si impunta se la forza sta oltre L/(2·μ) dall'asse della guida, con L lunghezza guidata.

## Avvolgimento: funi, cinghie, cabestano

T₁/T₂ = e^(μ·α), con α arco in radianti. Un giro con μ 0,3 moltiplica per 6,6; due giri per 43. Con la gola a V usa μ / sin(φ/2).

Un cavo in guaina perde allo stesso modo: con 180° di curva totale e μ 0,1 arriva il 73 % della forza.

## Attrito volvente

Forza per far rotolare una ruota: F = N·f / r, con f braccio in mm e r raggio in mm (verifica C).

| Contatto | f, mm |
|---|---|
| acciaio su acciaio (ruota su rotaia) | 0,5 |
| poliuretano su acciaio | 0,75–3,1 |
| gomma dura su acciaio | 7 |
| gomma dura su cemento | 10–20 |

- Cuscinetti volventi: coppia di attrito T = 0,5·μ·F·d, con μ circa 0,0015 per le sfere e 0,002–0,005 per i rulli; le guarnizioni striscianti spesso contano di più.

## Rendimenti

Valori per ogni stadio (verifica C). In serie si moltiplicano: η = η₁·η₂·η₃.

| Organo | η |
|---|---|
| coppia di cuscinetti volventi | 0,98–0,995 |
| cuscinetti radenti | 0,94–0,99 |
| ruote dentate cilindriche, uno stadio | 0,96–0,99 |
| vite senza fine | 0,40–0,90 |
| cinghie | 0,81–0,98 |
| catena a rulli | 0,90–0,99 |
| vite trapezia – vite a ricircolo | 0,30–0,60 – 0,90–0,95 |

- Potenza dal motore: P_motore = P_utile / η. A freddo e a basso carico il rendimento scende.
- Un organo con rendimento diretto sotto 0,5 è irreversibile: il carico non fa girare il motore.

## Esempio

Motore, cinghia 0,96, riduttore a due stadi 0,97², due coppie di cuscinetti 0,99²: η = 0,96·0,941·0,980 = 0,885. Per 100 W utili servono 113 W.
