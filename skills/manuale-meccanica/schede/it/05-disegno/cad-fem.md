---
id: cad-fem
en: cad-fea
titolo: CAD e analisi FEM: modello, file di scambio, controlli
sezione: 05 Disegno e tecniche di progettazione
norme: [ISO 10303-242, ISO 16792]
parole: [CAD, modello 3D, STEP, STL, DXF, formato di scambio, esportare, FEM, elementi finiti, simulazione, mesh, convergenza, singolarità, parametrico, MBD, quale file mando]
dati: []
verifica: B/C
fonti: [F155, F00]
---
# CAD e analisi FEM

> In breve: modella dalle superfici che funzionano, con quote che hanno un nome. Manda STEP per lavorare, STL o 3MF per stampare, DXF per tagliare. Un FEM non controllato a mano vale meno di una formula.

## Modello che si può cambiare

1. Origine e piani di riferimento sulle superfici funzionali: asse del cuscinetto, faccia di appoggio, centro della simmetria.
2. Misure importanti come parametri con un nome; le altre legate a quelle con formule.
3. Prima la forma grande, poi i fori, poi raccordi e smussi per ultimi: sono i primi a rompersi quando cambi qualcosa.
4. Modella al valore nominale; le tolleranze vanno sul disegno o come PMI sul modello (ISO 16792).
5. Pezzi commerciali: usa il modello del produttore, ma controlla due quote: gli errori ci sono.
6. Nell'assieme controlla interferenze, corse estreme, accesso della chiave, ordine di montaggio, massa.

## File di scambio

| Formato | Contiene | Uso |
|---|---|---|
| STEP AP242 (ISO 10303-242), AP214 | solidi esatti, assiemi, colori; AP242 anche tolleranze | officina, altri CAD: prima scelta |
| Parasolid, ACIS | solidi esatti | tra CAD con lo stesso nucleo |
| IGES | superfici, vecchio | solo se richiesto |
| STL | triangoli, senza unità né colore | stampa 3D: scrivi sempre «mm» |
| 3MF | triangoli con unità, materiali, impostazioni | stampa 3D: meglio di STL |
| DXF | linee in piano | taglio laser, getto d'acqua, lamiera: scala 1:1, un solo contorno chiuso |
| PDF | la tavola | fa fede per tolleranze, materiale, trattamenti |

- STL: scostamento 0,01–0,05 mm e angolo 5°; più fine pesa e non migliora la stampa.
- Dopo l'esportazione riapri il file e misura una quota nota: un errore di pollici si vede subito (25,4 volte).

## FEM: come farlo bene

1. Prima la stima a mano: ordine di grandezza di tensione e freccia.
2. Togli i dettagli lontani dalla zona critica (piccoli fori, smussi, scritte); lascia i raccordi dove misuri la tensione.
3. Vincoli reali: una faccia bloccata del tutto è più rigida del vero. Un bullone tiene in un'area, non su tutta la piastra.
4. Elementi del secondo ordine, almeno 2–3 nello spessore inflesso; gusci per lamiere, travi per telai.
5. Convergenza: dimezza gli elementi nella zona critica finché la tensione cambia meno del 5 %.

## Controlli del risultato

| Controllo | Che cosa scopre |
|---|---|
| somma delle reazioni = carichi applicati | carico mancante, unità sbagliata |
| forma deformata plausibile | vincoli sbagliati |
| freccia vicina alla stima a mano, entro il 20–30 % | materiale o sezione errati |
| tensione che cresce sempre raffinando | singolarità: spigolo vivo rientrante, carico su un punto. Non è una tensione vera |
| salti di colore tra elementi vicini | mesh troppo grossa |

- Il valore massimo va letto in un raccordo modellato, non in uno spigolo: in alternativa usa la tensione nominale e il fattore Kt, vedi [intagli](../08-meccanica/fatica-intagli.md).
- Analisi lineare valida se le tensioni restano sotto lo snervamento, gli spostamenti sono piccoli e i contatti non si aprono.
- Pezzi stampati in 3D: il materiale non è isotropo; dividi la resistenza tra gli strati per 2 o fai una prova.
