---
id: stampa-3d
en: additive-manufacturing
titolo: Stampa 3D: regole di progetto per FDM, SLA, SLS, metallo
sezione: 07 Tecnologia meccanica
norme: [ISO/ASTM 52900, ISO/ASTM 52910, ISO/ASTM 52911-1, ISO/ASTM 52921]
parole: [stampa 3D, additiva, FDM, FFF, SLA, SLS, MJF, SLM, DMLS, sbalzo, ponte, gioco stampa 3D, orientamento di stampa, riempimento, supporti, additive manufacturing, stampare in 3D, polvere di nylon, PA12, pezzi mobili stampati insieme]
dati: []
verifica: C
fonti: [F119, F60, F61, F00]
---
# Stampa 3D

> In breve: orienta il pezzo in modo che il carico **non** stacchi gli strati, lascia 0,2–0,5 mm tra parti mobili, sbalzi fino a 45°, e fai sempre un provino prima di un accoppiamento.

## Limiti geometrici, mm

| Quota | FDM | SLA | SLS, MJF | metallo (SLM, DMLS) |
|---|---|---|---|---|
| parete sostenuta | 0,8 | 0,4 | 0,7 | 0,4 |
| parete libera | 0,8–1,2 | 0,6–1 | 0,7–1 | 0,5 |
| foro minimo | 2 | 0,5 | 1,5 | 1,5 |
| gioco tra parti mobili | 0,3–0,5 | 0,3–0,5 | 0,3–0,5 | 0,3–0,5 |
| sbalzo senza supporti | 45° | 19° dal piano | libero | 45° |
| ponte | 5–10 | 21 | libero | 2 |
| rilievo o incisione, larghezza × altezza | 0,6 × 2 | 0,1 × 0,3 | 1 × 1 | 0,1 × 0,3 |
| tolleranza | ±0,3 %, min ±0,3 | ±0,2 %, min ±0,13 | ±0,3 %, min ±0,3 | ±0,1 |

Una stampante FDM ben tarata (ugello 0,4) fa ±0,1–0,2 mm su pezzi piccoli.

## FDM: regole pratiche

- Parete = multiplo della larghezza di linea: con ugello 0,4 usa 0,8, 1,2, 1,6 mm. Per pezzi caricati 4–6 perimetri contano più del riempimento.
- Tra gli strati la resistenza è 40–70 % di quella nel piano: vedi [polimeri](../06-materiali/polimeri-stampa3d.md). Metti la trazione nel piano XY.
- Un foro verticale esce più piccolo di 0,1–0,3 mm: aggiungilo nel CAD o ripassalo con la punta. Foro orizzontale oltre 6 mm: forma a goccia.
- Accoppiamenti (gioco sul diametro): 0,1 a pressione, 0,2 fisso a mano, 0,3–0,4 scorrevole, 0,5 rotante libero. Provino con passi di 0,05.
- Smusso di 0,3–0,5 mm sullo spigolo del primo strato: elimina il «piede d'elefante».
- Viti: inserto a caldo, dado incassato, oppure vite passante. Un filetto stampato vale solo da M10 in su.
- Sede di cuscinetto: stampala +0,1–0,2 mm sul diametro e prova; il PLA cede a caldo e la sede si allarga.
- Pezzi vicino a un motore: PETG, ABS, ASA o PA, non PLA (cede oltre 55 °C).

## SLA, SLS, metallo

- SLA: fori di scarico da 3,5 mm nei volumi cavi; la resina invecchia al sole e si infragilisce.
- SLS e MJF: niente supporti; fori di uscita polvere da 3,5–5 mm; PA12 circa 48 MPa uguale quasi in tutte le direzioni.
- Metallo: distensione prima di staccare dal piatto; superficie Ra 6–15 µm; sedi e filetti si finiscono di macchina, lascia 0,5–1 mm.

## Quale scegliere

| Serve | Processo |
|---|---|
| prototipo economico, attrezzature, pezzi grandi | FDM |
| dettagli fini, superfici lisce, modelli per colata | SLA |
| pezzi funzionali, serie da 10 a 1000 | SLS, MJF |
| forme impossibili in metallo, canali interni | SLM, DMLS |

Per un pezzo da cui dipende la sicurezza non bastano i valori del filamento: servono prove sul pezzo stampato con la stessa macchina e gli stessi parametri.

Confronto con gli altri processi: [scelta del processo](scelta-processo.md). File da esportare: [CAD](../05-disegno/cad-fem.md).
