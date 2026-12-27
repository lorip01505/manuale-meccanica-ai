# INDICE del manuale di meccanica

File generato da `python manuale.py indicizza`: non modificarlo a mano.
Leggi questo indice, poi apri **una sola** scheda. Verifica: A due fonti o calcolo confrontato, B una fonte affidabile, C valore tipico.

## Comandi diretti (più veloci della lettura)

| Mi serve | Comando |
|---|---|
| qualsiasi argomento | `python manuale.py cerca "parole"` |
| scostamenti e giochi ISO 286 | `python manuale.py tolleranza 25 H7/g6` |
| tutto su una vite, coppia compresa | `python manuale.py vite M8 10.9 --mu 0.12` |
| filetto gas o trapezio | `python manuale.py filetto G1/2` |
| cuscinetto | `python manuale.py cuscinetto 6204` |
| linguetta e cava | `python manuale.py linguetta 25` |
| anello elastico e gola | `python manuale.py anello albero 20` |
| spina rettificata o elastica | `python manuale.py spina 6` |
| cinghia dentata, puleggia da 20 denti | `python manuale.py cinghia GT2 20` |
| catena a rulli e pignone da 17 denti | `python manuale.py catena 08B 17` |
| cinghia trapezoidale e puleggia | `python manuale.py cinghia SPA 100` |
| O-ring e cava | `python manuale.py oring 20x2.5` |
| paraolio: misure per un albero o sede | `python manuale.py paraolio 25x40x7` |
| inserto a caldo | `python manuale.py inserto M3` |
| motore passo-passo NEMA | `python manuale.py motore 17` |
| flangia robot ISO 9409-1 | `python manuale.py flangia 50` |
| durezza e resistenza | `python manuale.py durezza 45 HRC` |
| profilato IPE, HE, U, L | `python manuale.py profilo UPN100` |
| materiale | `python manuale.py materiale S355` |
| una riga di qualsiasi tabella dati | `python manuale.py tabella tubi DN50` |
| norma vigente o ritirata, equivalenze UNI/DIN/ISO | `python manuale.py norma 2768` |
| calcolo: 46 tipi, l'elenco è senza parametri | `python manuale.py calcola` |
| controllare una risposta o un testo | `python manuale.py verifica risposta.md` |
| leggere una scheda o un suo paragrafo | `python manuale.py leggi cuscinetti durata` |

## Schede per argomento

| Argomento (parole chiave) | Scheda | Ver. |
|---|---|---|
| **00 Norme** | | |
| Equivalenze UNI – DIN – ISO per viteria e organi unificati (equivalenza, corrispondenza, conversione norme, UNI, DIN, ISO, brugola) | `schede/it/00-norme/equivalenze-uni-din-iso.md` | A |
| Norme cambiate dopo il manuale Hoepli 2ª edizione (marzo 2016) (novità, norme aggiornate, Hoepli, 2016, sostituita, superata, nuova edizione) | `schede/it/00-norme/novita-dopo-2016.md` | A |
| Stato delle norme ISO citate nelle schede (stato, vigente, ritirata, elenco norme, controllo norme, registro) | `schede/it/00-norme/stato-norme-citate.md` | A |
| Come controllare e citare una norma (norma vigente, norma ritirata, norma inesistente, edizione, UNI EN ISO, verificare un testo, stato norma) | `schede/it/00-norme/usare-le-norme.md` | A |
| **02 Antinfortunistica** | | |
| Sicurezza di macchine e robot: regole in vigore (grado IP, IP54, IP65, IP67, protezione da polvere e acqua, sicurezza, marcatura CE) | `schede/it/02-sicurezza/macchine-e-robot.md` | A |
| **05 Disegno e tecniche di progettazione** | | |
| Assonometrie e sviluppi piani di cilindri e coni (assonometria, isometrica, dimetrica, cavaliera, vista 3D, disegno in prospettiva, sviluppo di un cono) | `schede/it/05-disegno/assonometrie-sviluppi.md` | A/B |
| CAD e analisi FEM: modello, file di scambio, controlli (CAD, modello 3D, STEP, STL, DXF, formato di scambio, esportare) | `schede/it/05-disegno/cad-fem.md` | B/C |
| Catena di tolleranze: gioco minimo e massimo di un montaggio (catena di tolleranze, somma delle tolleranze, gioco di montaggio, quota di chiusura, caso peggiore, metodo statistico, RSS) | `schede/it/05-disegno/catena-tolleranze.md` | A |
| Disegno tecnico: formati, scale, linee, proiezioni (disegno, formato foglio, A3, A4, scala, linee, tratto) | `schede/it/05-disegno/disegno-tecnico.md` | B |
| Ergonomia: misure del corpo, forze, altezze di lavoro, spazi minimi (ergonomia, antropometria, misure del corpo, percentile, P5, P95, altezza del piano di lavoro) | `schede/it/05-disegno/ergonomia.md` | A/B |
| Geometria utile: archi, poligoni, fori in cerchio, tangenti, aree e volumi (arco, corda, freccia di un arco, raggio dati corda e freccia, poligono regolare, esagono, spigoli e chiave) | `schede/it/05-disegno/geometria-utile.md` | A |
| Metodi di progettazione: requisiti, scelta, FMEA, DFMA, numeri normali, costi, tempi (metodo di progettazione, progettazione, requisiti, lista dei requisiti, matrice morfologica, matrice decisionale, FMEA) | `schede/it/05-disegno/metodi-progettazione.md` | B/C |
| Particolari di lavorazione: gole di scarico, fori da centro, zigrinature, coni, cave a T, spigoli (gola di scarico, DIN 509, foro da centro, DIN 332, zigrinatura, godronatura, conicità) | `schede/it/05-disegno/particolari-lavorazione.md` | A/B |
| Quotatura: regole, simboli, sistemi di quote (quotatura, quote, quotare, linea di misura, simboli di quotatura, quota ausiliaria, quota funzionale) | `schede/it/05-disegno/quotatura.md` | B/C |
| Rugosità superficiale: Ra, Rz, gradi N e lavorazioni (rugosità, finitura superficiale, Ra, Rz, N6, N7, N8) | `schede/it/05-disegno/rugosita.md` | A |
| Tolleranze generali (ISO 2768:2026, ex ISO 2768-1 e 2768-2) (tolleranze generali, quote senza tolleranza, 2768-m, 2768-mK, classe m, classe f, smussi) | `schede/it/05-disegno/tolleranze-generali.md` | A |
| Tolleranze geometriche GPS: simboli e riferimenti (tolleranze geometriche, planarità, perpendicolarità, posizione, coassialità, parallelismo, cilindricità) | `schede/it/05-disegno/tolleranze-geometriche.md` | B |
| Tolleranze dimensionali e accoppiamenti ISO 286 (tolleranza, accoppiamento, foro base, albero base, H7, g6, h6) | `schede/it/05-disegno/tolleranze-iso286.md` | A |
| Viste, sezioni e rappresentazioni convenzionali (viste, sezione, sezioni, tratteggio, primo diedro, vista ausiliaria, particolare ingrandito) | `schede/it/05-disegno/viste-sezioni.md` | B |
| **06 Tecnologia dei materiali** | | |
| Acciai da cementazione, molle, cuscinetti, utensili (acciaio da cementazione, 16MnCr5, 18NiCrMo5, 20MnCr5, acciaio per molle, 51CrV4, C75S) | `schede/it/06-materiali/acciai-speciali.md` | B/C |
| Acciai da costruzione, da bonifica e inossidabili (acciaio, S235, S275, S355, C45, 42CrMo4, 39NiCrMo3) | `schede/it/06-materiali/acciai.md` | A/B |
| Leghe di alluminio per estrusi e barre (alluminio, 6060, 6063, 6082, 6061, 7075, ergal) | `schede/it/06-materiali/alluminio.md` | A/B |
| Ghise, rame e leghe, titanio, magnesio, zinco, antifrizione (ghisa, ghisa grigia, ghisa sferoidale, GJL-250, GJS-500-7, G25, ottone) | `schede/it/06-materiali/altri-metalli.md` | B/C |
| Corrosione, accoppiamenti galvanici, usura, lubrificanti (corrosione, corrosione galvanica, serie galvanica, ruggine, pitting, corrosione interstiziale, tensocorrosione) | `schede/it/06-materiali/corrosione-usura.md` | B/C |
| Durezza degli acciai: HV, HB, HRC e resistenza (durezza, HRC, HB, HBW, HV, HRB, Rockwell) | `schede/it/06-materiali/durezza.md` | A |
| Diagramma ferro-carbonio e strutture dell'acciaio (diagramma ferro carbonio, ferrite, austenite, perlite, cementite, martensite, bainite) | `schede/it/06-materiali/ferro-carbonio.md` | A |
| Gomme, legno, vetro e altri materiali non metallici (gomma, elastomeri, NBR, EPDM, FKM, Viton, silicone) | `schede/it/06-materiali/gomme-legno-vetro.md` | B/C |
| Metrologia: strumenti, incertezza, controllo delle tolleranze (metrologia, calibro, micrometro, comparatore, blocchetti, blocchetti pianparalleli, calibro passa non passa) | `schede/it/06-materiali/metrologia.md` | A/C |
| Tecnopolimeri e materiali per stampa 3D FDM (plastica, polimero, POM, delrin, nylon, PA6, PA66) | `schede/it/06-materiali/polimeri-stampa3d.md` | C |
| Proprietà fisiche: modulo E, densità, dilatazione, conducibilità (modulo elastico, Young, modulo di taglio, Poisson, densità, massa volumica, dilatazione termica) | `schede/it/06-materiali/proprieta-fisiche.md` | B |
| Prove meccaniche e controlli non distruttivi (prova di trazione, snervamento, Rp0.2, allungamento, provetta, resilienza, Charpy) | `schede/it/06-materiali/prove-meccaniche.md` | A/B |
| Scegliere il materiale: indici di leggerezza, costo, materiale per ogni pezzo (quale materiale, scelta del materiale, materiale per un albero, materiale per una staffa, materiale leggero, acciaio o alluminio, rigidezza specifica) | `schede/it/06-materiali/scelta-materiale.md` | C |
| Sinterizzati, ceramici tecnici, compositi (sinterizzato, metallurgia delle polveri, bronzo sinterizzato, MIM, ceramica, allumina, zirconia) | `schede/it/06-materiali/sinterizzati-compositi.md` | C |
| Rivestimenti e protezione delle superfici (zincatura, zincatura a caldo, zincatura elettrolitica, anodizzazione, anodica, ossidazione dura, nichelatura) | `schede/it/06-materiali/trattamenti-superficiali.md` | A/C |
| Trattamenti termici: tempra, bonifica, cementazione, nitrurazione (trattamento termico, tempra, rinvenimento, bonifica, ricottura, normalizzazione, distensione) | `schede/it/06-materiali/trattamenti-termici.md` | B/C |
| **07 Tecnologia meccanica** | | |
| Controllo numerico: assi, codici G e M, esempio (CNC, controllo numerico, G-code, codice G, codici M, assi, zero pezzo) | `schede/it/07-tecnologia/controllo-numerico.md` | A/B |
| Controllo qualità: Cpk, carte di controllo, campionamento AQL, certificati (qualità, controllo qualità, Cpk, Cp, capacità di processo, carta di controllo, carta X R) | `schede/it/07-tecnologia/controllo-qualita.md` | A/B |
| Fucinatura, laminazione, estrusione, trafilatura (fucinatura, stampaggio a caldo, laminazione, estrusione, trafilatura, deformazione plastica, ricristallizzazione) | `schede/it/07-tecnologia/deformazione-plastica.md` | C |
| Fonderia: processi, ritiri, tolleranze dei getti (fonderia, getto, getti, colata, sabbia, pressofusione, microfusione) | `schede/it/07-tecnologia/fonderia.md` | A/C |
| Foratura, alesatura, maschiatura, filettatura (foratura, punta elicoidale, trapano, alesatura, alesatore, sovrametallo, maschiatura) | `schede/it/07-tecnologia/foratura-filettatura.md` | A/C |
| Lamiera: piega, tranciatura, imbutitura (lamiera, piegatura, piega, raggio di piega, sviluppo, fattore K, lembo minimo) | `schede/it/07-tecnologia/lamiera.md` | B/C |
| Laser, elettroerosione, getto d'acqua, ultrasuoni (taglio laser, laser, elettroerosione, EDM, erosione a filo, elettroerosione a tuffo, getto d'acqua) | `schede/it/07-tecnologia/lavorazioni-non-convenzionali.md` | C |
| Macchine utensili, precisione, cicli di lavoro, tempi e costi (tornio, fresatrice, centro di lavoro, alesatrice, dentatrice, creatore, brocciatrice) | `schede/it/07-tecnologia/macchine-utensili.md` | C |
| Rettifica e finiture: lappatura, levigatura, pallinatura (rettifica, mola, sigla della mola, sovrametallo di rettifica, lappatura, levigatura, superfinitura) | `schede/it/07-tecnologia/rettifica-finitura.md` | B/C |
| Saldatura: cordoni d'angolo, livelli di qualità, norme (saldatura, cordone d'angolo, altezza di gola, lato cordone, MIG, TIG, livello B C D) | `schede/it/07-tecnologia/saldatura.md` | A/C |
| Quale processo di fabbricazione scegliere (quale processo, scelta del processo, come lo faccio, confronto lavorazioni, quantità, lotto, tolleranza ottenibile) | `schede/it/07-tecnologia/scelta-processo.md` | C |
| Stampa 3D: regole di progetto per FDM, SLA, SLS, metallo (stampa 3D, additiva, FDM, FFF, SLA, SLS, MJF) | `schede/it/07-tecnologia/stampa-3d.md` | C |
| Stampaggio a iniezione delle materie plastiche (stampaggio a iniezione, stampo, materie plastiche, ritiro, nervatura, boss, colonnetta) | `schede/it/07-tecnologia/stampaggio-plastiche.md` | C |
| Parametri di taglio: velocità, avanzamenti, potenza (velocità di taglio, avanzamento, giri mandrino, parametri di taglio, tornitura, fresatura, potenza di taglio) | `schede/it/07-tecnologia/taglio.md` | B/C |
| Utensili da taglio: materiali, inserti ISO 1832, angoli (utensile, inserto, CNMG 120408, metallo duro, HSS, widia, rivestimento) | `schede/it/07-tecnologia/utensili.md` | A/C |
| **08 Meccanica** | | |
| Attrito radente e volvente, avvolgimento, rendimenti (attrito, coefficiente d'attrito, attrito statico, attrito dinamico, attrito volvente, rendimento, rendimento della trasmissione) | `schede/it/08-meccanica/attriti-rendimenti.md` | B/C |
| Cinematica: moti, leggi di moto degli assi, meccanismi, braccio a due aste (cinematica, velocità, accelerazione, moto rotatorio, velocità angolare, profilo trapezio, legge di moto) | `schede/it/08-meccanica/cinematica.md` | A |
| Pressione di contatto di Hertz: sfere, cilindri, piani (Hertz, pressione di contatto, contatto, pressione hertziana, sfera su piano, rullo su piano, impronta) | `schede/it/08-meccanica/contatto-hertz.md` | A/B |
| Dinamica: inerzia, energia, urti, scelta del motore (dinamica, momento d'inerzia di massa, inerzia, Huygens-Steiner, inerzia ridotta, coppia di accelerazione, energia cinetica) | `schede/it/08-meccanica/dinamica.md` | A/B |
| Fatica e intagli: Kt, limite del pezzo, Goodman, giunti saldati (fatica, intaglio, Kt, Kf, concentrazione delle tensioni, limite di fatica, Goodman) | `schede/it/08-meccanica/fatica-intagli.md` | A/B/C |
| Carico di punta: Eulero e Johnson (carico di punta, instabilità, Eulero, snellezza, lunghezza libera di inflessione, asta compressa, colonna) | `schede/it/08-meccanica/instabilita.md` | A |
| Piastre e gusci: tensione e freccia sotto pressione (piastra, piastre, lamiera piana, coperchio, pressione uniforme, piastra circolare, piastra rettangolare) | `schede/it/08-meccanica/piastre-gusci.md` | A/B |
| Verifica di resistenza statica e a fatica (von Mises, tensione ideale, Tresca, coefficiente di sicurezza, fatica, Goodman, intaglio) | `schede/it/08-meccanica/resistenza.md` | A/C |
| Caratteristiche geometriche delle sezioni (momento d'inerzia, modulo di resistenza, W, sezione rettangolare, tubo, sezione circolare, torsione) | `schede/it/08-meccanica/sezioni.md` | A |
| Statica: equilibrio, vincoli, baricentri, macchine semplici (statica, equilibrio, vincoli, reazioni vincolari, cerniera, carrello, incastro) | `schede/it/08-meccanica/statica.md` | A |
| Travature reticolari piane: sforzi nelle aste (travatura reticolare, travatura, reticolare, aste, nodi, tirante, puntone) | `schede/it/08-meccanica/travature.md` | A |
| Travi inflesse: momenti massimi e frecce (trave, trave continua, più appoggi, freccia, flessione, momento flettente, mensola) | `schede/it/08-meccanica/travi.md` | A |
| Vibrazioni, risonanza, isolamento ed equilibratura (vibrazione, vibrazioni, risonanza, frequenza propria, frequenza naturale, smorzamento, antivibranti) | `schede/it/08-meccanica/vibrazioni-equilibratura.md` | A/B |
| **09 Costruzione di macchine** | | |
| Alberi: coppia, dimensionamento, rigidezza, velocità critica (albero, coppia, potenza, giri, dimensionamento albero, torsione, flessotorsione) | `schede/it/09-costruzione-macchine/alberi.md` | A |
| Anelli elastici per alberi e fori (seeger) e gole (seeger, anello elastico, anello di arresto, gola, scanalatura, DIN 471, DIN 472) | `schede/it/09-costruzione-macchine/anelli-elastici.md` | A |
| Biella e manovella, volano (biella, manovella, manovellismo, albero a gomiti, pistone, corsa, volano) | `schede/it/09-costruzione-macchine/biella-manovella-volano.md` | A/C |
| Camme, eccentrici, arpionismi, croce di Malta (camma, camme, eccentrico, punteria, legge di moto, alzata, angolo di pressione) | `schede/it/09-costruzione-macchine/camme-arpionismi.md` | A/C |
| Catene a rulli ISO 606: misure, pignoni, scelta (catena a rulli, catena, pignone, corona, passo della catena, 08B, 10B) | `schede/it/09-costruzione-macchine/catene.md` | A/C |
| Cinghie dentate: profili, pulegge, lunghezza e interasse (cinghia dentata, cinghia sincrona, puleggia, GT2, HTD, 3M, 5M) | `schede/it/09-costruzione-macchine/cinghie-dentate.md` | A |
| Cinghie trapezoidali e poly-V: sezioni, pulegge, scelta (cinghia trapezoidale, cinghie trapezoidali, SPZ, SPA, SPB, SPC, poly-V) | `schede/it/09-costruzione-macchine/cinghie-trapezoidali.md` | A/C |
| Classi di resistenza delle viti e verifica a taglio e trazione (classe di resistenza, 8.8, 10.9, 12.9, A2-70, A4-80, snervamento vite) | `schede/it/09-costruzione-macchine/classi-viti.md` | A |
| Boccole e cuscinetti radenti (boccola, boccole, bronzina, cuscinetto radente, pv, p·v, bronzo sinterizzato) | `schede/it/09-costruzione-macchine/cuscinetti-radenti.md` | A/C |
| Cuscinetti obliqui, a rulli, conici, assiali, a rullini (cuscinetto a rulli, rulli conici, rulli cilindrici, contatto obliquo, obliquo a sfere, cuscinetto assiale, reggispinta) | `schede/it/09-costruzione-macchine/cuscinetti-rulli.md` | A/C |
| Cuscinetti radiali rigidi a sfere: dimensioni, durata, sedi (cuscinetto, cuscinetto a sfere, 608, 6204, 6804, 61804, durata) | `schede/it/09-costruzione-macchine/cuscinetti.md` | A/B/C |
| Dadi e rosette (dado, dado autobloccante, nyloc, dado basso, controdado, rosetta, rondella) | `schede/it/09-costruzione-macchine/dadi-rosette.md` | A |
| Filettature gas: G cilindrica e R conica (filettatura gas, gas cilindrica, gas conica, BSP, BSPP, BSPT, G1/4) | `schede/it/09-costruzione-macchine/filettature-gas.md` | A |
| Filettature metriche ISO: passi, preforo, sezione resistente, impegno (filettatura, filetto, passo, passo grosso, passo fine, preforo, maschiatura) | `schede/it/09-costruzione-macchine/filettature-metriche.md` | A |
| Filettature in pollici UNC e UNF: passo, preforo, foro passante, gradi delle viti (UNC, UNF, vite in pollici, filettatura americana, 1/4-20, 1/4 di pollice, 3/8-16) | `schede/it/09-costruzione-macchine/filettature-pollici.md` | A |
| Fori passanti, lamature e svasature per viti (foro passante, foro libero, lamatura, svasatura, allargatura, foro per vite, gioco foro vite) | `schede/it/09-costruzione-macchine/fori-lamature.md` | A |
| Accoppiamenti forzati: pressione, coppia, montaggio a caldo (forzamento, accoppiamento forzato, interferenza, pressatura, calettamento, calettamento a caldo, pressione di contatto) | `schede/it/09-costruzione-macchine/forzamenti.md` | A |
| Freni e innesti ad attrito (freno, freni, frizione, innesto, freno a disco, freno a nastro, freno a tamburo) | `schede/it/09-costruzione-macchine/freni-innesti.md` | A/C |
| Ghiere KM e rosette di sicurezza MB per cuscinetti (ghiera, ghiera KM, rosetta di sicurezza, rosetta MB, dado per albero, bloccare un cuscinetto, DIN 981) | `schede/it/09-costruzione-macchine/ghiere.md` | A |
| Giunti: tipi, disallineamenti, scelta (giunto, giunti, giunto elastico, giunto rigido, giunto cardanico, Oldham, giunto a soffietto) | `schede/it/09-costruzione-macchine/giunti.md` | B/C |
| Guide lineari, boccole a sfere, viti a ricircolo (guida lineare, guide lineari, rotaia, pattino, carrello, MGN12, HGR20) | `schede/it/09-costruzione-macchine/guide-lineari.md` | A/B/C |
| Ingranaggi cilindrici: moduli, geometria, forze (ingranaggio, modulo, numero di denti, diametro primitivo, interasse, rapporto di trasmissione, dentatura) | `schede/it/09-costruzione-macchine/ingranaggi.md` | A |
| Inserti filettati a caldo per plastica e stampa 3D (inserto, inserti filettati, inserto a caldo, inserto in ottone, ruthex, CNC Kitchen, filetto nella plastica) | `schede/it/09-costruzione-macchine/inserti-filettati.md` | A |
| Linguette a facce parallele e cave (linguetta, chiavetta, cava per linguetta, sede linguetta, albero, mozzo, t1) | `schede/it/09-costruzione-macchine/linguette.md` | A |
| Molle di trazione, di torsione, a tazza, a gas (balestra, barra di torsione, lamina elastica, flessura, molla di trazione, molla a tazza, molle a tazza) | `schede/it/09-costruzione-macchine/molle-altre.md` | A/C |
| Molle elicoidali di compressione (molla, molla di compressione, costante elastica, rigidezza, filo, spire, lunghezza a pacco) | `schede/it/09-costruzione-macchine/molle.md` | A |
| O-ring: cave, schiacciamento, misure (o-ring, oring, guarnizione, guarnizione toroidale, cava o-ring, sede o-ring, corda) | `schede/it/09-costruzione-macchine/o-ring.md` | A |
| Organi di manovra: pomelli, sfere, viti zigrinate, volantini (pomello, pomello a stella, manopola, sfera, impugnatura, volantino, vite zigrinata) | `schede/it/09-costruzione-macchine/organi-manovra.md` | B |
| Paraolio e tenute per alberi (paraolio, anello di tenuta, tenuta albero, corteco, simmerring, guarnizione, guarnizioni) | `schede/it/09-costruzione-macchine/paraolio.md` | A/C |
| Perni, rivetti e incollaggi (perno, perni, forcella, rivetto, rivetti, rivetto cieco, ribattino) | `schede/it/09-costruzione-macchine/perni-rivetti-incollaggi.md` | A/C |
| Profilati UPN, UPE e angolari (UPN, UPE, angolare, angolari, profilo a U, profilo a L, cantonale) | `schede/it/09-costruzione-macchine/profilati-u-l.md` | A |
| Profilati in acciaio IPE, HEA, HEB (profilato, trave IPE, HEA, HEB, momento d'inerzia, modulo di resistenza, peso al metro) | `schede/it/09-costruzione-macchine/profilati.md` | A |
| Resistenza dei denti degli ingranaggi (resistenza dei denti, Lewis, flessione al piede, pitting, pressione hertziana, verifica ingranaggi, modulo minimo) | `schede/it/09-costruzione-macchine/resistenza-ingranaggi.md` | A/C |
| Ruote elicoidali, coniche, viti senza fine, riduttori armonici e cicloidali (ruota elicoidale, ruote coniche, ingranaggio conico, coppia conica, vite senza fine, riduttore armonico, harmonic drive) | `schede/it/09-costruzione-macchine/ruote-speciali.md` | A/C |
| Profili scanalati e altri collegamenti albero-mozzo (scanalato, albero scanalato, profilo scanalato, millerighe, DIN 5480, ISO 14, calettatore) | `schede/it/09-costruzione-macchine/scanalati.md` | A/C |
| Quale trasmissione scegliere: ingranaggi, cinghie, catene, viti, riduttori (quale trasmissione, scelta della trasmissione, confronto trasmissioni, cinghia o catena, cinghia o ingranaggi, riduttore per robot, gioco angolare) | `schede/it/09-costruzione-macchine/scelta-trasmissione.md` | B/C |
| Serraggio delle viti: coppia e precarico (coppia di serraggio, precarico, serrare, chiave dinamometrica, attrito, svitamento, frenafiletti) | `schede/it/09-costruzione-macchine/serraggio-viti.md` | A |
| Testine a snodo e perni folli: misure, montaggio, regolazione (snodo, testina a snodo, snodo sferico, uniball, asta regolabile, tirante regolabile, giunto sferico) | `schede/it/09-costruzione-macchine/snodi-perni-folli.md` | B |
| Funi, catene, golfari e sollevamento (fune, funi, golfare, golfari, sollevamento, imbracatura, braca) | `schede/it/09-costruzione-macchine/sollevamento.md` | A/C |
| Spine cilindriche ed elastiche (spina, spina cilindrica, spina elastica, spina di centraggio, dowel, roll pin, taglio spina) | `schede/it/09-costruzione-macchine/spine.md` | A |
| Trasportatori: nastri, coclee, rulliere (nastro trasportatore, trasportatore, portata di un nastro, potenza di un nastro, coclea, vite trasportatrice, rulliera) | `schede/it/09-costruzione-macchine/trasportatori.md` | B/C |
| Tubi, flange e recipienti in pressione (tubo, tubi, tubazione, DN, PN, schedula, flangia) | `schede/it/09-costruzione-macchine/tubi-recipienti.md` | A/B |
| Dimensioni delle viti: TCEI, svasate, bombate, esagonali, grani (vite, TCEI, brugola, testa cilindrica, testa svasata, TSPEI, bombata) | `schede/it/09-costruzione-macchine/viti-dimensioni.md` | A |
| Viti trapezie (Tr) per movimento (vite trapezia, filettatura trapezia, Tr8x2, Tr16x4, T8, vite di manovra, vite senza fine lineare) | `schede/it/09-costruzione-macchine/viti-trapezie.md` | A |
| **15 Robotica industriale** | | |
| Flange robot ISO 9409-1 e motori NEMA (flangia robot, ISO 9409, attacco utensile, pinza, end effector, polso, NEMA 17) | `schede/it/15-robotica/interfacce-robot.md` | A/B/C |

## Norme trattate in ogni scheda

- equivalenze-uni-din-iso: UNI 5931, DIN 912, DIN 933, DIN 934, DIN 125, DIN 471, DIN 472, DIN 6885, DIN 985
- macchine-e-robot: ISO 12100, ISO 13849-1, ISO 13850, ISO 13855, ISO 13857, ISO 14119, ISO 14120, ISO 10218-1, ISO 10218-2, ISO/TS 15066
- assonometrie-sviluppi: ISO 5456-3, ISO 5456-2
- cad-fem: ISO 10303-242, ISO 16792
- catena-tolleranze: ISO 286-1, ISO 14405-1
- disegno-tecnico: ISO 5457, ISO 5455, ISO 128-2, ISO 128-3, ISO 5456-2, ISO 129-1, ISO 7200, ISO 6433
- ergonomia: ISO 14738, ISO 11228-1, ISO 13854, ISO 13857
- metodi-progettazione: ISO 3, ISO 17, ISO 12100
- particolari-lavorazione: DIN 509, DIN 332-1, DIN 332-2, ISO 6411, ISO 13444, DIN 82, ISO 1119, ISO 3040, ISO 296, ISO 299, ISO 13715, DIN 250
- quotatura: ISO 129-1, ISO 14405-1, ISO 3098-1, ISO 128-2
- rugosita: ISO 21920-1, ISO 21920-2, ISO 21920-3, ISO 1302, ISO 4287, ISO 4288
- tolleranze-generali: ISO 2768, ISO 2768-1, ISO 2768-2, ISO 22081, ISO 13715
- tolleranze-geometriche: ISO 1101, ISO 5459, ISO 8015, ISO 14405-1, ISO 2692, ISO 5458, ISO 1660
- tolleranze-iso286: ISO 286-1, ISO 286-2
- viste-sezioni: ISO 128-3, ISO 128-2, ISO 5456-2, ISO 6410-1, ISO 2203, ISO 2162-1, ISO 8826-1, ISO 9222-1, ISO 6413, ISO 2553, ISO 5845-1, ISO 6433, ISO 7573, ISO 7200
- acciai-speciali: ISO 683-3, EN 10084, EN 10083-3, ISO 683-17, ISO 4957, EN 10270-1, EN 10085
- acciai: EN 10025-2, ISO 683-1, ISO 683-2, EN 10083-2, EN 10083-3, EN 10088-3, EN 10027-1, EN 10277, EN 10346
- alluminio: EN 755-2, EN 573-3, EN 515
- altri-metalli: EN 1561, EN 1563, EN 1564, EN 1982, EN 12163, EN 12164, EN 13601, EN 12844, ISO 4381
- corrosione-usura: ISO 8044, ISO 9223, ISO 3448, ISO 6743-9, ISO 15243
- durezza: ISO 18265, ISO 6506-1, ISO 6507-1, ISO 6508-1
- ferro-carbonio: EN 10020, ISO 4948-1, EN 10027-1, EN 10027-2
- gomme-legno-vetro: ISO 1629, EN 338, ISO 48-4
- metrologia: ISO 1, ISO 3650, ISO 13385-1, ISO 3611, ISO 463, ISO 14253-1, ISO 1938-1, ISO/IEC Guide 98-3
- prove-meccaniche: ISO 6892-1, ISO 148-1, ISO 7438, ISO 204, ISO 1143, ISO 12107, ISO 20482, ISO 642, ISO 9712
- sinterizzati-compositi: ISO 5755, ISO 2740, ISO 3325, ISO 14125
- trattamenti-superficiali: ISO 1461, ISO 2081, ISO 4042, ISO 10683, ISO 10684, ISO 7599, ISO 10074, ISO 4527, ISO 6158, ISO 9717, ISO 12944-5, ISO 9223, ISO 9227
- trattamenti-termici: ISO 683-1, ISO 683-2, ISO 683-3, ISO 683-5, ISO 15787, ISO 4885, ISO 642, ISO 18203
- controllo-numerico: ISO 6983-1, ISO 841, ISO 2806
- controllo-qualita: ISO 2859-1, ISO 7870-2, ISO 9001
- deformazione-plastica: EN 10243-1, ISO 8062-1, EN 755-9, EN 10278
- fonderia: ISO 8062-3, ISO 8062-1, ISO 8062-4, EN 12680-1
- foratura-filettatura: ISO 235, ISO 529, ISO 2857, ISO 965-1, DIN 1412
- lamiera: DIN 6935, ISO 7438, EN 10131, EN 10051, ISO 2768-1
- lavorazioni-non-convenzionali: ISO 9013, ISO 14137
- macchine-utensili: ISO 230-1, ISO 230-2, ISO 286-1, ISO 21920-1
- rettifica-finitura: ISO 525, ISO 603-1, ISO 8486-1, ISO 6103
- saldatura: EN 1993-1-8, ISO 2553, ISO 5817, ISO 13920, ISO 9606-1, ISO 15614-1, ISO 3834-2, ISO 4063, ISO 9692-1, EN 1011-2
- stampa-3d: ISO/ASTM 52900, ISO/ASTM 52910, ISO/ASTM 52911-1, ISO/ASTM 52921
- stampaggio-plastiche: ISO 20457, ISO 294-4, ISO 1043-1, ISO 11469
- taglio: ISO 3002-1, ISO 3685, ISO 513
- utensili: ISO 513, ISO 1832, ISO 5608, ISO 3002-1, ISO 4957
- contatto-hertz: ISO 76
- fatica-intagli: EN 1993-1-9, DIN 743-1
- vibrazioni-equilibratura: ISO 21940-11, ISO 20816-3
- anelli-elastici: DIN 471, DIN 472, UNI 7435, UNI 7437
- catene: ISO 606, ISO 10823, DIN 8187-1, DIN 8188-1
- cinghie-dentate: ISO 13050, ISO 17396, ISO 19347, ISO 5296, ISO 5294, ISO 5295
- cinghie-trapezoidali: ISO 4183, ISO 4184, DIN 2211, DIN 2215, DIN 7753-1, ISO 5292, ISO 9982
- classi-viti: ISO 898-1, ISO 898-2, ISO 3506-1, EN 1993-1-8
- cuscinetti-radenti: ISO 3547-1, ISO 2795, ISO 4379, ISO 7902-1
- cuscinetti-rulli: ISO 15, ISO 355, ISO 104, ISO 281, ISO 76, ISO 3245
- cuscinetti: ISO 15, ISO 281, ISO 76, ISO 492, ISO 5753-1
- dadi-rosette: ISO 4032, ISO 4035, ISO 7040, ISO 10511, ISO 898-2, ISO 7089, ISO 7090, ISO 7093-1, DIN 934, DIN 985, DIN 125, DIN 9021
- filettature-gas: ISO 228-1, ISO 7-1
- filettature-metriche: ISO 68-1, ISO 261, ISO 262, ISO 724, ISO 965-1, ISO 273
- filettature-pollici: ASME B1.1, ASME B18.2.8, ISO 1222
- fori-lamature: ISO 273, DIN 974-1, DIN 74
- forzamenti: DIN 7190-1, ISO 286-1
- ghiere: ISO 2982-2, DIN 981, DIN 5406
- giunti: DIN 740-2
- guide-lineari: ISO 12090-1, ISO 14728-1, ISO 10285, ISO 3408-1, ISO 3408-5
- ingranaggi: ISO 54, ISO 53, ISO 21771-1, ISO 1328-1, ISO 6336-1, ISO 6336-2, ISO 6336-3
- linguette: DIN 6885-1, UNI 6604
- molle-altre: EN 13906-2, EN 13906-3, EN 16983, EN 16984
- molle: EN 13906-1, EN 10270-1, EN 10270-3
- o-ring: ISO 3601-1, ISO 3601-2, ISO 3601-3
- organi-manovra: DIN 319, DIN 6336, DIN 464, DIN 950
- paraolio: ISO 6194-1, DIN 3760, DIN 3761-1, EN 12756
- perni-rivetti-incollaggi: ISO 2340, ISO 2341, ISO 15977, ISO 15979, ISO 14588, ISO 10123, ISO 4587
- profilati-u-l: EN 10365, EN 10056-1, EN 10279, EN 10056-2, EN 10219-2, EN 10210-2
- profilati: EN 10365, EN 10034
- resistenza-ingranaggi: ISO 6336-1, ISO 6336-2, ISO 6336-3, ISO 6336-5, ISO 1328-1
- ruote-speciali: ISO 21771-1, ISO 23509, ISO 10828, ISO 54
- scanalati: ISO 14, ISO 4156-1, DIN 5480-1, ISO 3912
- serraggio-viti: VDI 2230, ISO 898-1, ISO 16047
- snodi-perni-folli: ISO 12240-4
- sollevamento: DIN 580, EN 12385-4, EN 13414-1, EN 818-4, ISO 16625, EN 13155
- spine: ISO 8734, ISO 2338, ISO 8752, DIN 6325, DIN 1481
- trasportatori: ISO 5048, ISO 7119
- tubi-recipienti: ISO 4200, EN 10255, EN 1092-1, EN 13480-3, EN 13445-3, ISO 6708, ISO 4126-7
- viti-dimensioni: ISO 4762, ISO 10642, ISO 7380-1, ISO 4014, ISO 4017, ISO 4026, ISO 4027, ISO 4028, ISO 4029, DIN 912, DIN 7991, DIN 931, DIN 933
- viti-trapezie: ISO 2901, ISO 2902, ISO 2903, ISO 2904
- interfacce-robot: ISO 9409-1, ISO 9787, ISO 9283, NEMA ICS 16

## Tabelle dati (CSV in `dati/`, decimali con il punto)

| File | Contenuto | Ver. |
|---|---|---|
| `dati/filettature-metriche.csv` | M1,6–M48 passo grosso e fine: d2, d3, D1, As, preforo, fori passanti | A |
| `dati/viti-iso4762.csv` | TCEI: testa, chiave, lamatura | A |
| `dati/viti-iso10642.csv` | TSPEI svasate: testa, chiave, svasatura | A |
| `dati/viti-iso7380-1.csv` | bombate esagono incassato | A |
| `dati/viti-esagonali-iso4014-4017.csv` | TE: chiavi ISO e DIN/UNI, testa, dw | A |
| `dati/grani-iso4026-4029.csv` | grani: chiave, profondità, estremità | A |
| `dati/dadi.csv` | dadi ISO 4032, 4035, 7040, DIN 934, 985 | A |
| `dati/rosette.csv` | rosette piane normali e larghe | A |
| `dati/coppie-serraggio.csv` | precarico e coppia M3–M36, classi 8.8 10.9 12.9, μ 0,08–0,20 | A |
| `dati/classi-viti-iso898.csv` | classi 4.6–12.9, A2-70, A4-80: Rm, Re, carico di prova, durezza | A/B |
| `dati/equivalenze-viteria.csv` | UNI ↔ DIN ↔ ISO per 41 elementi | A |
| `dati/linguette-din6885.csv` | linguette e cave per alberi 6–230 mm | A |
| `dati/anelli-alberi-din471.csv` | anelli elastici e gole, alberi 3–100 | A |
| `dati/anelli-fori-din472.csv` | anelli elastici e gole, fori 8–100 | A |
| `dati/spine-elastiche-iso8752.csv` | spine elastiche 1–20 mm: diametri e taglio | A |
| `dati/cuscinetti-radiali-sfere.csv` | 181 cuscinetti a sfere fino a d 120: dimensioni e smusso; C e C0 tipici per 70 | A/C |
| `dati/profilati-ipe-hea-heb.csv` | IPE, HEA, HEB: dimensioni e proprietà statiche | A |
| `dati/iso286-gradi-it.csv` | gradi IT01–IT18 in µm fino a 500 mm | A |
| `dati/iso286-scostamenti-alberi.csv` | scostamenti fondamentali c–zc in µm | A |
| `dati/iso286-j.csv` | posizioni j e J in µm | B |
| `dati/tolleranze-generali-iso2768.csv` | lineari, angolari, smussi: classi f m c v | A |
| `dati/materiali-metallici.csv` | acciai, inox, alluminio, ghise, ottone per dimensione | A/B |
| `dati/materiali-polimeri.csv` | POM, PA, PEEK e filamenti PLA, PETG, ABS, ASA | C |
| `dati/flange-robot-iso9409-1.csv` | flange porta-utensile dei robot | A/B/C |
| `dati/motori-nema.csv` | attacchi motori passo-passo NEMA 8–34 | A/B/C |
| `dati/registro-iso-vigenti.csv` | norme ISO vigenti dei settori meccanici, con le revisioni in corso | A |
| `dati/registro-iso-ritirate.csv` | norme ISO ritirate dei settori meccanici, con la sostituta | A |
| `dati/norme-da-seguire.csv` | norme confrontate con le edizioni di marzo 2016 | A |
| `dati/filettature-gas.csv` | gas G e R da 1/16 a 3 pollici: misure, preforo, lunghezze | A |
| `dati/filettature-trapezie.csv` | trapezie Tr8–Tr60 serie preferita: d2, d3, D1, D4 | A |
| `dati/cinghie-dentate.csv` | 21 profili di cinghie dentate: passo, dente, spessore, puleggia | A |
| `dati/o-ring-cave.csv` | cave per O-ring, corde 1–8 mm: statica, dinamica, assiale | A |
| `dati/o-ring-as568.csv` | 349 misure di O-ring AS568 in mm | A |
| `dati/inserti-a-caldo.csv` | inserti filettati M2–M10 per plastica: foro, parete | A |
| `dati/durezza-acciai.csv` | conversione HV, HB, HRB, HRC e Rm per acciai | A |
| `dati/proprieta-fisiche.csv` | E, G, ν, densità, dilatazione, conducibilità | B |
| `dati/registro-iso-tutte.csv` | tutte le norme ISO pubblicate, oltre 33 000: edizione vigente, ritirate, sostituta | A |
| `dati/spallamenti-cuscinetti.csv` | spallamento minimo e raccordo massimo per ogni smusso di cuscinetto | A |
| `dati/fori-ciechi-din76.csv` | profondità in più del preforo oltre il filetto utile | A |
| `dati/catene-iso606.csv` | 22 catene a rulli serie B e A: passo, rullo, perno, rottura, massa | A |
| `dati/cinghie-trapezoidali.csv` | cinghie trapezoidali classiche e strette: sezione, gola, potenza | A |
| `dati/molle-tazza-en16983.csv` | 87 molle a tazza serie A, B, C: misure e forza a 0,75·h0 | A |
| `dati/profilati-u-l.csv` | UPN, UPE, angolari a lati uguali: misure e proprietà statiche | A |
| `dati/scanalati-iso14.csv` | scanalati a fianchi paralleli, serie leggera e media | A |
| `dati/cuscinetti-altri.csv` | 322 cuscinetti obliqui, orientabili, a rulli, conici, assiali, a rullini: misure, C e C0 tipici, fattori | A/C |
| `dati/paraolio.csv` | 485 misure di paraolio per alberi 6–100 mm | A |
| `dati/golfari-din580.csv` | golfari maschi M8–M36: misure e portata | A |
| `dati/guide-lineari.csv` | rotaie MGN7–15 e HGR15–45 con pattino: misure, C, C0 | B |
| `dati/boccole-lineari.csv` | boccole a sfere LM…UU e LME…UU 4–30 mm | A |
| `dati/viti-ricircolo.csv` | viti a ricircolo SFU1204–SFU3205: chiocciola flangiata, C, C0 tipici | A/C |
| `dati/boccole-iso3547.csv` | boccole avvolte 3–80 mm: sede, flangia, lunghezze | A |
| `dati/giunti-elastomero.csv` | giunti a denti con elastomero, taglie 14–75: coppia, foro, ingombro | B |
| `dati/flange-pn16.csv` | flange PN 16 DN 10–350: fori, viti, spessore | B |
| `dati/tubi-acciaio.csv` | tubi di acciaio DN 6–300: diametro e spessori sch 40, sch 80, serie media | A |
| `dati/attrito.csv` | coefficienti di attrito statico e dinamico, a secco e lubrificati | C |
| `dati/materiali-freni.csv` | guarnizioni di attrito: coefficiente, pressione, temperatura | C |
| `dati/rivetti-iso15977.csv` | rivetti ciechi alluminio/acciaio: foro, taglio, trazione | A |
| `dati/taglio-kc.csv` | forza specifica di taglio kc1.1 ed esponente mc per materiale | B |
| `dati/taglio-velocita.csv` | velocità di taglio e avanzamenti di partenza per tornitura, fresatura, foratura, maschiatura | C |
| `dati/stampaggio-plastiche.csv` | ritiro, pareti e temperature di stampaggio dei polimeri | C |
| `dati/tolleranze-getti-iso8062.csv` | tolleranze dimensionali dei getti DCTG 4–12 | A |
| `dati/sovrametalli-getti-iso8062.csv` | sovrametalli di lavorazione dei getti, gradi A–K | A |
| `dati/zincatura-iso1461.csv` | spessore minimo della zincatura a caldo | B |
| `dati/gole-scarico-din509.csv` | gole di scarico DIN 509 E e F per diametro e carico | B |
| `dati/fori-centro-din332.csv` | fori da centro A, B, R: diametri e profondità | A |
| `dati/fori-centro-filettati-din332.csv` | fori da centro filettati D per diametro dell'albero | B |
| `dati/coni-morse.csv` | coni Morse 0–6: conicità, diametri, lunghezza | B |
| `dati/cave-t-iso299.csv` | cave a T 5–54 e viti adatte | A |
| `dati/ghiere-km.csv` | ghiere KM0–KM20 e rosette MB: filetto, ingombri, cava | A |
| `dati/filettature-pollici.csv` | UNC e UNF: diametro, passo, preforo con limiti 2B, foro passante | A |
| `dati/snodi-iso12240-4.csv` | testine a snodo serie K: foro, filetto, sfera, testa, lunghezze, inclinazione | B |
| `dati/perni-folli.csv` | perni folli KR: rullo, gambo, filetto, dado, appoggio, coppia | B |
| `dati/organi-manovra.csv` | sfere, pomelli a stella, viti zigrinate, volantini: diametro, attacco, altezza, mozzo | B |
| `dati/campionamento-aql.csv` | campione e difettosi ammessi per lotto e AQL, livello II | A |
| `dati/carte-controllo.csv` | costanti A2, D3, D4, d2, A3, B3, B4, c4 per gruppi da 2 a 10 | A |
| `dati/nastri-trasportatori.csv` | sezione del materiale e masse in moto per larghezza del nastro | B |
| `dati/confronto-materiali.csv` | E, densità, resistenza, costo al kg rispetto a S235 | C |
| `dati/traduzioni.csv` | traduzione inglese dei testi nelle tabelle |  |
| `dati/traduzioni-colonne.csv` | nomi delle colonne in inglese, per il comando table | A |
| `dati/argomenti-assenti.csv` | argomenti vicini che il manuale non tratta |  |

## Non nel manuale

Per questi argomenti dillo e usa fonti esterne: cilindri idraulici e pneumatici; macchine a fluido, motori termici, termodinamica e scambio termico; elettrotecnica, elettronica e PLC; gestione della produzione e organizzazione industriale.
