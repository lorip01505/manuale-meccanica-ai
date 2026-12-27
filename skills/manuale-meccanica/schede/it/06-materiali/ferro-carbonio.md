---
id: ferro-carbonio
en: iron-carbon
titolo: Diagramma ferro-carbonio e strutture dell'acciaio
sezione: 06 Tecnologia dei materiali
norme: [EN 10020, ISO 4948-1, EN 10027-1, EN 10027-2]
parole: [diagramma ferro carbonio, ferrite, austenite, perlite, cementite, martensite, bainite, eutettoide, eutettico, ledeburite, Ac1, Ac3, siderurgia, altoforno, iron carbon diagram, quando si forma la martensite, raffreddamento veloce, curve TTT, curve CCT, curve di Bain, velocità critica di raffreddamento, diagramma di stato, diagramma rame zinco, eutettico alluminio silicio, tempra bainitica]
dati: []
verifica: A
fonti: [F127, F00, F178, F188]
---
# Diagramma ferro-carbonio

> In breve: sotto 727 °C l'acciaio è ferrite + perlite; sopra Ac3 diventa austenite, che scioglie il carbonio. Raffreddando piano si torna indietro, raffreddando in fretta si ottiene martensite, dura e fragile.

## Punti da ricordare

| Punto | % C | °C |
|---|---|---|
| fusione del ferro | 0 | 1538 |
| trasformazione A4 (δ → γ) | 0 | 1394 |
| trasformazione A3 (γ → α) | 0 | 912 |
| punto di Curie A2 | 0 | 770 |
| eutettoide: austenite → perlite | 0,77 | 727 |
| massimo carbonio nella ferrite | 0,022 | 727 |
| massimo carbonio nell'austenite | 2,11 | 1147 |
| eutettico: liquido → ledeburite | 4,3 | 1147 |
| peritettico | 0,17 | 1495 |
| cementite Fe₃C | 6,67 | – |

Acciai fino a 2,11 % C, ghise oltre. Sotto 0,77 % ipoeutettoidi (ferrite + perlite), sopra ipereutettoidi (perlite + cementite). Secondo la fonte 0,77 diventa 0,76–0,80 e 2,11 diventa 2,06–2,14.

## Regola della leva

Quota di perlite in un acciaio ipoeutettoide: P = (C − 0,022) / (0,77 − 0,022).

| Acciaio | % C | perlite |
|---|---|---|
| S235 | 0,15 | 17 % |
| C25 | 0,25 | 30 % |
| C45 | 0,45 | 57 % |
| C60 | 0,60 | 77 % |

## Strutture e proprietà

| Struttura | Durezza (verifica C) | Che cos'è |
|---|---|---|
| ferrite | 80–100 HB | ferro α quasi puro: tenera, duttile, magnetica |
| perlite | 180–280 HB | lamelle di ferrite e cementite |
| cementite | 800–1100 HV | Fe₃C: durissima, fragile |
| austenite | 150–200 HB | ferro γ: tenace, non magnetica; stabile a freddo solo con Ni o Mn |
| bainite | 30–55 HRC | raffreddamento intermedio: buon compromesso |
| martensite | fino a 65 HRC, secondo il carbonio | tempra: carbonio intrappolato, fragile finché non si rinviene |

Durezza massima della martensite, stima: HRC ≈ 20 + 60·√C, con C in % fino a 0,6: C45 → 60 HRC, 0,2 % → 47 HRC.

## Temperature critiche di un acciaio (Andrews)

- Ac1 = 723 − 10,7·Mn − 16,9·Ni + 29,1·Si + 16,9·Cr
- Ac3 = 910 − 203·√C − 15,2·Ni + 44,7·Si + 104·V + 31,5·Mo − 30·Mn − 11·Cr
- Ms = 539 − 423·C − 30,4·Mn − 17,7·Ni − 12,1·Cr − 7,5·Mo

Percentuali in peso, risultato in °C, errore ±15–20 °C; acciai fino a 0,6 % C. Esempio, C45 con 0,45 C, 0,65 Mn, 0,25 Si: Ac1 723, Ac3 765, Ms 329 °C.

## Curve TTT e CCT

- **TTT** (curve di Bain): raffreddi di colpo fino a una temperatura e aspetti; dicono quando la trasformazione comincia e finisce. **CCT**: raffreddamento continuo, quello vero di una tempra.
- Il «naso» è il punto più rapido: per l'acciaio eutettoide circa 1–2 s a 550–565 °C. Si tempra se il raffreddamento passa a sinistra del naso.
- Raffreddamento critico per tutta martensite (verifica C): C45 circa 100 °C/s, quindi acqua e sezioni sottili; 42CrMo4 circa 15–20 °C/s, basta l'olio.
- Cr, Mo, Mn e Ni spostano il naso a destra: più tempo, quindi più profondità di tempra.
- Bainitica: sosta in bagno di sale sopra Ms, meno deformazioni. Martensitica a gradini: sosta breve appena sopra Ms, poi aria e rinvenimento.

## Altri diagrammi utili

| Lega | Punto importante | Che cosa comporta |
|---|---|---|
| Al-Si | eutettico 12,6 % Si, 577 °C | leghe da getto fluide, che riempiono pareti sottili |
| Al-Cu | si scioglie fino a 5,65 % Cu a 548 °C, quasi nulla a freddo | tempra e invecchiamento: serie 2xxx |
| Cu-Zn | fase α fino a circa 35–39 % Zn | sotto: si imbutisce; sopra compare β: si stampa a caldo e si tornisce |
| Cu-Sn | α fino a 15,8 % Sn, nei getti molto meno | grani duri nel bronzo da boccole |
| Sn-Pb | eutettico 61,9 % Sn, 183 °C | lega per saldatura dolce, fonde tutta insieme |
| Cu-Ni | solubilità completa | nessun eutettico: sempre una sola fase |

## Che cosa fanno gli elementi

| Elemento | Effetto |
|---|---|
| C | durezza e resistenza su, saldabilità e duttilità giù |
| Mn, Cr, Ni, Mo | temprabilità: tempra anche in sezioni grandi e in olio |
| Cr oltre 10,5 % | inossidabile |
| Ni | tenacità al freddo; con oltre l'8 % rende austenitico l'inox al 18 % di Cr |
| Mo | resistenza a caldo, contro la fragilità di rinvenimento e la corrosione da cloruri |
| V, Nb, Ti | grano fine, carburi duri |
| Si | elasticità (molle), disossida |
| S, Pb | truciolabilità; peggiora fatica e saldatura |
| P | fragilità a freddo: tenuto sotto 0,035 % |

## Come nasce un acciaio

1. Altoforno: minerale + coke → ghisa liquida (4–4,5 % C); oppure forno elettrico: rottame, senza ghisa.
2. Convertitore a ossigeno: toglie il carbonio in eccesso.
3. Metallurgia in siviera: disossida, lega, degasa.
4. Colata continua: billette, blumi, bramme; poi laminazione.
