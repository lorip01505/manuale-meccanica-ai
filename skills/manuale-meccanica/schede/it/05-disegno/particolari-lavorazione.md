---
id: particolari-lavorazione
en: machined-details
titolo: Particolari di lavorazione: gole di scarico, fori da centro, zigrinature, coni, cave a T, spigoli
sezione: 05 Disegno e tecniche di progettazione
norme: [DIN 509, DIN 332-1, DIN 332-2, ISO 6411, ISO 13444, DIN 82, ISO 1119, ISO 3040, ISO 296, ISO 299, ISO 13715, DIN 250]
parole: [gola di scarico, DIN 509, foro da centro, DIN 332, zigrinatura, godronatura, conicità, cono Morse, inclinazione, cava a T, smusso, raggio di raccordo, spigolo, bava, ISO 13715, scarico per la mola, gola vicino allo spallamento, rompere gli spigoli, impugnatura ruvida, foro in testa all'albero]
dati: [gole-scarico-din509.csv, fori-centro-din332.csv, fori-centro-filettati-din332.csv, coni-morse.csv, cave-t-iso299.csv]
verifica: A/B
fonti: [F145, F146, F147, F148, F149]
---
# Particolari di lavorazione

> In breve: ogni dettaglio ha una misura unificata e una designazione: nel CAD disegna la misura, sulla tavola scrivi la sigla. Quote pronte: `python manuale.py cad gola-scarico 40, foro-centro M8, zigrinatura 30 RGE 1, cava-t M8, cono-morse 3`.

## Gole di scarico (DIN 509)

Servono dove si rettifica fino allo spallamento e dove un pezzo deve appoggiare contro la spalla. Forma E: solo sul cilindro. Forma F: anche sulla spalla, è la più usata per i cuscinetti.

<!-- tabella: gole-scarico-din509.csv | r x t1=sigla; larghezza f=f_mm; altezza g=g_mm; t2 sulla spalla=t2_mm; oltre Ø=albero_oltre_mm; fino Ø=albero_fino_mm; carico=carico; serie=serie -->
| r x t1 | larghezza f | altezza g | t2 sulla spalla | oltre Ø | fino Ø | carico | serie |
|---|---|---|---|---|---|---|---|
| 0.4x0.2 | 2 | 1.1 | 0.1 | 3 | 18 | normale | 1 |
| 0.8x0.3 | 2.5 | 2.3 | 0.2 | 18 | 80 | normale | 1 |
| 1.2x0.4 | 4 | 3.4 | 0.3 | 80 | – | normale | 1 |
| 1.2x0.2 | 2.5 | 2.0 | 0.1 | 18 | 50 | alternato | 1 |
| 1.6x0.3 | 4 | 3.1 | 0.2 | 50 | 80 | alternato | 1 |
| 2.5x0.4 | 5 | 4.8 | 0.3 | 80 | 125 | alternato | 1 |
| 4x0.5 | 7 | 6.4 | 0.3 | 125 | – | alternato | 1 |
| 0.2x0.1 | 1 | 0.9 | 0.1 | 1.6 | 3 | normale | 2 |
| 0.6x0.2 | 2 | 1.4 | 0.1 | 10 | 18 | normale | 2 |
| 0.6x0.3 | 2.5 | 2.1 | 0.2 | 18 | 80 | normale | 2 |
| 1x0.4 | 4 | 3.2 | 0.3 | 80 | – | normale | 2 |
| 1x0.2 | 2.5 | 1.8 | 0.1 | 18 | 50 | alternato | 2 |
<!-- /tabella -->

- Preferisci la serie 1. Con carico alternato scegli il raggio grande: la gola è anche un intaglio, vedi [fatica](../08-meccanica/fatica-intagli.md).
- Designazione: DIN 509 – F 0,8 × 0,3. La spalla che resta deve bastare al cuscinetto: controlla il diametro di spallamento.
- Alternativa senza gola: raccordo più piccolo dello smusso del pezzo montato.

## Fori da centro (DIN 332)

Per tornire e rettificare tra le punte. A: semplice. B: con smusso di protezione a 120°, se il centro serve ancora dopo. R: ad arco. D: filettato, utile per tirare un pezzo in testa all'albero.

<!-- tabella: fori-centro-din332.csv | punta d1=d1_mm; svasatura d2=d2_mm; protezione d3 (B)=d3_B_mm; profondità min=t_min_mm -->
| punta d1 | svasatura d2 | protezione d3 (B) | profondità min |
|---|---|---|---|
| 1 | 2.12 | 3.15 | 1.9 |
| 1.6 | 3.35 | 5 | 2.9 |
| 2 | 4.25 | 6.3 | 3.7 |
| 2.5 | 5.3 | 8 | 4.6 |
| 3.15 | 6.7 | 10 | 5.9 |
| 4 | 8.5 | 12.5 | 7.4 |
| 5 | 10.6 | 16 | 9.2 |
| 6.3 | 13.2 | 18 | 11.5 |
<!-- /tabella -->

Filettati, forma D (verifica B; M5, M6, M10 e M16 su due fonti):

<!-- tabella: fori-centro-filettati-din332.csv | vite=vite; preforo=preforo_mm; lamatura=d3_mm; svasatura=d4_mm; filetto=t1_filetto_mm; preforo profondo=t2_foro_mm; albero oltre=albero_oltre_mm; albero fino=albero_fino_mm -->
| vite | preforo | lamatura | svasatura | filetto | preforo profondo | albero oltre | albero fino |
|---|---|---|---|---|---|---|---|
| M3 | 2.5 | 3.2 | 5.3 | 9 | 12 | 7 | 10 |
| M4 | 3.3 | 4.3 | 6.7 | 10 | 14 | 10 | 13 |
| M5 | 4.2 | 5.3 | 8.1 | 12.5 | 17 | 13 | 16 |
| M6 | 5 | 6.4 | 9.6 | 16 | 21 | 16 | 21 |
| M8 | 6.8 | 8.4 | 12.2 | 19 | 25 | 21 | 24 |
| M10 | 8.5 | 10.5 | 14.9 | 22 | 30 | 24 | 30 |
| M12 | 10.2 | 13 | 18.1 | 28 | 37 | 30 | 38 |
| M16 | 14 | 17 | 23 | 36 | 45 | 38 | 50 |
| M20 | 17.5 | 21 | 28.4 | 42 | 53 | 50 | 85 |
| M24 | 21 | 25 | 34.2 | 50 | 63 | 85 | 130 |
<!-- /tabella -->

Sul disegno (ISO 6411) dì anche se il foro resta: simbolo aperto se deve restare, chiuso se va tolto, linea semplice se è indifferente.

## Zigrinature (DIN 82, ISO 13444)

| Sigla | Disegno | Diametro prima, da Ø finito d e passo t |
|---|---|---|
| RAA | parallela all'asse | d − 0,5·t |
| RBL, RBR | elicoidale sinistra, destra | d − 0,5·t |
| RGE | incrociata a 30°, punte rialzate | d − 0,67·t |
| RGV | incrociata a 30°, punte incavate | d − 0,33·t |
| RKE | incrociata a 90°, punte rialzate | d − 0,67·t |
| RKV | incrociata a 90°, punte incavate | d − 0,33·t |

Passi: 0,5 – 0,6 – 0,8 – 1,0 – 1,2 – 1,6 mm. Il materiale sale perché viene schiacciato, non tolto: nel CAD basta il cilindro con la nota.

## Conicità e coni

Conicità C = (D − d)/L; semiangolo = arctan(C/2). L'inclinazione è (H − h)/L, su un lato solo.

| Conicità | Semiangolo | Uso |
|---|---|---|
| 7:24 | 8° 17′ 50″ | attacchi di fresatrici: 30, 40, 45, 50 (Ø 31,75 – 44,45 – 57,15 – 69,85) |
| 1:5 | 5° 42′ 38″ | estremità d'albero smontabili, innesti a cono |
| 1:10 | 2° 51′ 45″ | estremità d'albero con linguetta, giunti |
| 1:12 | 2° 23′ 9″ | cuscinetti con foro conico e bussole |
| 1:20 | 1° 25′ 56″ | coni metrici, simile al Morse |
| 1:50 | 0° 34′ 23″ | spine coniche |

Autobloccanti sotto un semiangolo di circa 3–5° (arctan μ); sopra serve un tirante.

<!-- tabella: coni-morse.csv | cono=cono; conicità 1 su=conicita_1_su; Ø grande=D_mm; Ø piccolo=d_mm; lunghezza=L_mm; tirante=vite -->
| cono | conicità 1 su | Ø grande | Ø piccolo | lunghezza | tirante |
|---|---|---|---|---|---|
| MT0 | 19.212 | 9.045 | 6.401 | 50.8 | – |
| MT1 | 20.047 | 12.065 | 9.373 | 53.98 | M6 |
| MT2 | 20.02 | 17.78 | 14.529 | 65.09 | M10 |
| MT3 | 19.922 | 23.825 | 19.761 | 80.96 | M12 |
| MT4 | 19.254 | 31.267 | 25.908 | 103.19 | M16 |
| MT5 | 19.002 | 44.399 | 37.465 | 131.76 | M20 |
| MT6 | 19.18 | 63.348 | 53.746 | 184.15 | M24 |
<!-- /tabella -->

## Cave a T (ISO 299)

<!-- tabella: cave-t-iso299.csv | cava a=a_mm; vite=vite; testa larga da=b_min_mm; a=b_max_mm; testa alta da=c_min_mm; fino a=c_max_mm; profondità da=h_min_mm; fino=h_max_mm -->
| cava a | vite | testa larga da | a | testa alta da | fino a | profondità da | fino |
|---|---|---|---|---|---|---|---|
| 5 | M4 | 10 | 11 | 3.5 | 4.5 | 8 | 10 |
| 6 | M5 | 11 | 12.5 | 5 | 6 | 11 | 13 |
| 8 | M6 | 14.5 | 16 | 7 | 8 | 15 | 18 |
| 10 | M8 | 16 | 18 | 7 | 8 | 17 | 21 |
| 12 | M10 | 19 | 21 | 8 | 9 | 20 | 25 |
| 14 | M12 | 23 | 25 | 9 | 11 | 23 | 28 |
| 18 | M16 | 30 | 32 | 12 | 14 | 30 | 36 |
| 22 | M20 | 37 | 40 | 16 | 18 | 38 | 45 |
| 28 | M24 | 46 | 50 | 20 | 22 | 48 | 56 |
| 36 | M30 | 56 | 60 | 25 | 28 | 61 | 71 |
| 42 | M36 | 68 | 72 | 32 | 35 | 74 | 85 |
| 48 | M42 | 80 | 85 | 36 | 40 | 84 | 95 |
| 54 | M48 | 90 | 95 | 40 | 44 | 94 | 106 |
<!-- /tabella -->

Larghezza a: H8 se la cava allinea, H12 se serve solo a bloccare.

## Raggi, smussi e spigoli

- Raggi preferiti (DIN 250), mm: 0,2 0,3 0,4 0,5 0,6 0,8 1 1,2 1,6 2 2,5 3 4 5 6 8 10 12 16 20 25 32 40 50. Per gli smussi usa gli stessi numeri a 45°.
- Fresando una tasca il raggio d'angolo è quello della fresa: scegli R maggiore del raggio dell'utensile, per esempio R 3,2 con fresa Ø6.
- Spigoli non quotati (ISO 13715): il segno − toglie materiale, il segno + lascia bava o eccesso.

| Indicazione | Spigolo esterno | Spigolo interno |
|---|---|---|
| −0,3 | senza bava, smussato fino a 0,3 | gola fino a 0,3 |
| +0,3 | bava ammessa fino a 0,3 | raccordo fino a 0,3 |
| ±0,05 | spigolo vivo | spigolo vivo |

Nota generale tipica vicino al cartiglio: spigoli esterni −0,3, interni +0,3, ISO 13715.
