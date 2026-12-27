---
id: taglio
en: cutting-parameters
titolo: Parametri di taglio: velocità, avanzamenti, potenza
sezione: 07 Tecnologia meccanica
norme: [ISO 3002-1, ISO 3685, ISO 513]
parole: [velocità di taglio, avanzamento, giri mandrino, parametri di taglio, tornitura, fresatura, potenza di taglio, forza specifica, kc, avanzamento per dente, tempo macchina, rugosità teorica, durata dell'utensile, cutting speed, feed, a quanti giri, quanto materiale tolgo]
dati: [taglio-velocita.csv, taglio-kc.csv]
verifica: B/C
fonti: [F104, F105, F106, F00]
---
# Parametri di taglio

> In breve: n = 1000·Vc / (π·D); avanzamento = f·n al tornio e al trapano, fz·z·n in fresatura. I valori di tabella sono punti di partenza: comincia dal basso e ascolta la macchina.

## Velocità e avanzamenti di partenza

Vc in m/min, f in mm/giro, fz in mm/dente. HM metallo duro rivestito, HSS acciaio rapido.

<!-- tabella: taglio-velocita.csv | ISO=gruppo_ISO; materiale=materiale; tornio Vc HM=Vc_tornitura_HM; tornio f=f_tornitura; fresa Vc HM=Vc_fresatura_HM; fz Ø6=fz_D6; fz Ø10=fz_D10; fz Ø16=fz_D16; fresa Vc HSS=Vc_fresatura_HSS; punta Vc HM=Vc_foratura_HM; punta HM f Ø10=f_foratura_HM_D10; punta Vc HSS=Vc_foratura_HSS; maschio HSS-E=Vc_maschiatura_HSSE -->
| ISO | materiale | tornio Vc HM | tornio f | fresa Vc HM | fz Ø6 | fz Ø10 | fz Ø16 | fresa Vc HSS | punta Vc HM | punta HM f Ø10 | punta Vc HSS | maschio HSS-E |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P | acciaio a basso carbonio (S235, C15) | 180-300 | 0.15-0.35 | 150-220 | 0.03-0.05 | 0.04-0.07 | 0.06-0.1 | 25-35 | 80-120 | 0.15-0.25 | 20-30 | 10-40 |
| P | acciaio legato o bonificato fino a 330 HB (C45, 42CrMo4) | 120-220 | 0.15-0.3 | 100-160 | 0.025-0.04 | 0.035-0.06 | 0.05-0.08 | 15-25 | 60-100 | 0.12-0.2 | 12-20 | 5-30 |
| M | inox austenitico (304, 316) | 120-200 | 0.1-0.3 | 70-120 | 0.02-0.04 | 0.03-0.05 | 0.04-0.07 | 10-18 | 40-70 | 0.08-0.15 | 8-15 | 5-15 |
| K | ghisa grigia | 150-280 | 0.15-0.4 | 120-200 | 0.03-0.05 | 0.05-0.08 | 0.07-0.11 | 15-25 | 80-120 | 0.15-0.3 | 15-25 | 8-30 |
| N | alluminio da lavorazione (6082) | 300-1000 | 0.1-0.3 | 300-800 | 0.03-0.06 | 0.05-0.1 | 0.08-0.14 | 80-200 | 150-300 | 0.15-0.3 | 50-100 | 15-50 |
| N | ottone OT58 | 250-500 | – | 90-200 | – | – | – | – | 160-180 | – | 40-60 | 10-50 |
| N | POM e tecnopolimeri | 150-500 | – | 130-300 | – | – | – | – | – | – | 20-40 | – |
| S | titanio Ti6Al4V | 40-80 | 0.1-0.2 | 40-70 | 0.02-0.04 | 0.03-0.05 | 0.04-0.07 | 8-15 | 25-45 | 0.08-0.12 | 8-12 | 1-15 |
| S | leghe di nichel (Inconel 718) | 25-50 | 0.1-0.2 | 20-40 | 0.015-0.03 | 0.02-0.04 | 0.03-0.05 | 4-8 | – | – | – | – |
| H | acciaio temprato 45-55 HRC | 100-200 | 0.05-0.15 | 50-100 | 0.015-0.03 | 0.02-0.04 | 0.03-0.05 | – | – | – | – | – |
<!-- /tabella -->

Per l'acciaio temprato in tornitura il valore è con CBN. Il catalogo dell'utensile che hai vale più di questa tabella.

- Macchine leggere (fresatrici da banco, router): riduci ap e ae, non fz: un truciolo troppo sottile striscia e scalda.
- Se ae è meno di metà della fresa, il truciolo si assottiglia: puoi aumentare fz di 1/√(4·(ae/D)·(1 − ae/D)).

## Formule

Calcolo diretto: `python manuale.py calcola taglio op=tornitura materiale=C45 D=50 Vc=180 f=0.25 ap=2 r=0.8 L=100`.

| Grandezza | Tornitura | Fresatura | Foratura |
|---|---|---|---|
| avanzamento mm/min | f·n | fz·z·n | f·n |
| volume di truciolo cm³/min | Vc·ap·f | ap·ae·Vf / 1000 | Vc·D·f / 4 |
| spessore del truciolo mm | f | 2·fz·ae / (D·φ), φ = acos(1 − 2·ae/D) | f/2·sin(punta/2) |
| potenza al tagliente kW | kc·ap·f·Vc / 60 000 | kc·ap·ae·Vf / (60·10⁶) | kc·f·Vc·D / 240 000 |

- kc = kc1.1 · h^(−mc) (Kienzle), h spessore del truciolo in mm. Potenza al motore: dividi per il rendimento, 0,7–0,85.
- Rugosità teorica al tornio: Rt = f² / (8·r), Ra circa Rt/4. Con f = 0,25 e r = 0,8: Rt 9,8 µm, Ra 2,4 µm.
- Tempo di lavoro: t = L / Vf, con L corsa più extracorse di entrata e uscita.

## Forza specifica di taglio

<!-- tabella: taglio-kc.csv | materiale=materiale; ISO=gruppo_ISO; kc1.1 MPa=kc11_MPa; mc=mc -->
| materiale | ISO | kc1.1 MPa | mc |
|---|---|---|---|
| S235 | P | 1780 | 0.17 |
| E295 | P | 1990 | 0.26 |
| C45 | P | 2220 | 0.14 |
| C60 | P | 2130 | 0.18 |
| 16MnCr5 | P | 2100 | 0.26 |
| 34CrMo4 | P | 2240 | 0.21 |
| 42CrMo4 | P | 2500 | 0.26 |
| 1.4301 | M | 2350 | 0.21 |
| GJL-250 | K | 1160 | 0.26 |
| GJS-500 | K | 1400 | 0.28 |
| AlMgSi | N | 800 | 0.25 |
| CuZn39Pb3 | N | 780 | 0.18 |
| Ti6Al4V | S | 1500 | 0.25 |
| Inconel 718 | S | 2800 | 0.25 |
| acciaio temprato 50 HRC | H | 3000 | 0.25 |
<!-- /tabella -->

Costanti ricavate da prove: tra una fonte e l'altra cambiano anche del 25 %. Usa sempre kc1.1 e mc della stessa fonte.

## Durata dell'utensile

- Taylor: Vc·Tⁿ = C, con n 0,08–0,2 per HSS, 0,2–0,5 per metallo duro, 0,5–0,7 per ceramica (verifica C).
- Con n = 0,25, il 20 % di velocità in più dimezza la durata: (1/1,2)⁴ = 0,48.
- Durata più economica: T = (1/n − 1)·(tc + Cu/Cm), con tc tempo di cambio, Cu costo del tagliente, Cm costo macchina al minuto.

## Se qualcosa non va

| Sintomo | Prima mossa |
|---|---|
| vibrazione, rumore | sporgenza più corta, meno giri o più avanzamento, meno ae |
| tagliente di riporto (alluminio, inox) | più velocità, lubrorefrigerante, utensile lucidato |
| usura rapida sul fianco | meno velocità |
| scheggiatura | meno avanzamento, presa più rigida, qualità più tenace |
| truciolo lungo | più avanzamento, rompitruciolo |
| incrudimento dell'inox | non fermarti nel taglio, ap oltre 0,3 mm |
