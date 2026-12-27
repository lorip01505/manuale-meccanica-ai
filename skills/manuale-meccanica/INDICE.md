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
| O-ring e cava | `python manuale.py oring 20x2.5` |
| inserto a caldo | `python manuale.py inserto M3` |
| motore passo-passo NEMA | `python manuale.py motore 17` |
| flangia robot ISO 9409-1 | `python manuale.py flangia 50` |
| durezza e resistenza | `python manuale.py durezza 45 HRC` |
| profilato | `python manuale.py profilo IPE200` |
| materiale | `python manuale.py materiale S355` |
| norma vigente o ritirata, equivalenze UNI/DIN/ISO | `python manuale.py norma 2768` |
| calcolo (travi, durata, alberi, molle…) | `python manuale.py calcola` |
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
| Sicurezza di macchine e robot: regole in vigore (sicurezza, marcatura CE, direttiva macchine, regolamento macchine, 2023/1230, 2006/42/CE, valutazione dei rischi) | `schede/it/02-sicurezza/macchine-e-robot.md` | A |
| **05 Disegno e tecniche di progettazione** | | |
| Disegno tecnico: formati, scale, linee, proiezioni (disegno, formato foglio, A3, A4, scala, linee, tratto) | `schede/it/05-disegno/disegno-tecnico.md` | B |
| Rugosità superficiale: Ra, Rz, gradi N e lavorazioni (rugosità, finitura superficiale, Ra, Rz, N6, N7, N8) | `schede/it/05-disegno/rugosita.md` | A |
| Tolleranze generali (ISO 2768:2026, ex ISO 2768-1 e 2768-2) (tolleranze generali, quote senza tolleranza, 2768-m, 2768-mK, classe m, classe f, smussi) | `schede/it/05-disegno/tolleranze-generali.md` | A |
| Tolleranze geometriche GPS: simboli e riferimenti (tolleranze geometriche, planarità, perpendicolarità, posizione, coassialità, parallelismo, cilindricità) | `schede/it/05-disegno/tolleranze-geometriche.md` | B |
| Tolleranze dimensionali e accoppiamenti ISO 286 (tolleranza, accoppiamento, foro base, albero base, H7, g6, h6) | `schede/it/05-disegno/tolleranze-iso286.md` | A |
| **06 Tecnologia dei materiali** | | |
| Acciai da costruzione, da bonifica e inossidabili (acciaio, S235, S275, S355, C45, 42CrMo4, 39NiCrMo3) | `schede/it/06-materiali/acciai.md` | A/B |
| Leghe di alluminio per estrusi e barre (alluminio, 6060, 6063, 6082, 6061, 7075, ergal) | `schede/it/06-materiali/alluminio.md` | A/B |
| Ghise e ottone (ghisa, ghisa grigia, ghisa sferoidale, GJL-250, GJS-500-7, G25, ottone) | `schede/it/06-materiali/altri-metalli.md` | B |
| Durezza degli acciai: HV, HB, HRC e resistenza (durezza, HRC, HB, HBW, HV, HRB, Rockwell) | `schede/it/06-materiali/durezza.md` | A |
| Tecnopolimeri e materiali per stampa 3D FDM (plastica, polimero, POM, delrin, nylon, PA6, PA66) | `schede/it/06-materiali/polimeri-stampa3d.md` | C |
| Proprietà fisiche: modulo E, densità, dilatazione, conducibilità (modulo elastico, Young, modulo di taglio, Poisson, densità, massa volumica, dilatazione termica) | `schede/it/06-materiali/proprieta-fisiche.md` | B |
| **07 Tecnologia meccanica** | | |
| Saldatura: cordoni d'angolo, livelli di qualità, norme (saldatura, cordone d'angolo, altezza di gola, lato cordone, MIG, TIG, livello B C D) | `schede/it/07-tecnologia/saldatura.md` | A |
| **08 Meccanica** | | |
| Carico di punta: Eulero e Johnson (carico di punta, instabilità, Eulero, snellezza, lunghezza libera di inflessione, asta compressa, colonna) | `schede/it/08-meccanica/instabilita.md` | A |
| Verifica di resistenza statica e a fatica (von Mises, tensione ideale, Tresca, coefficiente di sicurezza, fatica, Goodman, intaglio) | `schede/it/08-meccanica/resistenza.md` | A/C |
| Caratteristiche geometriche delle sezioni (momento d'inerzia, modulo di resistenza, W, sezione rettangolare, tubo, sezione circolare, torsione) | `schede/it/08-meccanica/sezioni.md` | A |
| Travi inflesse: momenti massimi e frecce (trave, freccia, flessione, momento flettente, mensola, appoggiata, incastro) | `schede/it/08-meccanica/travi.md` | A |
| **09 Costruzione di macchine** | | |
| Alberi: coppia, dimensionamento, rigidezza, velocità critica (albero, coppia, potenza, giri, dimensionamento albero, torsione, flessotorsione) | `schede/it/09-costruzione-macchine/alberi.md` | A |
| Anelli elastici per alberi e fori (seeger) e gole (seeger, anello elastico, anello di arresto, gola, scanalatura, DIN 471, DIN 472) | `schede/it/09-costruzione-macchine/anelli-elastici.md` | A |
| Cinghie dentate: profili, pulegge, lunghezza e interasse (cinghia dentata, cinghia sincrona, puleggia, GT2, HTD, 3M, 5M) | `schede/it/09-costruzione-macchine/cinghie-dentate.md` | A |
| Classi di resistenza delle viti e verifica a taglio e trazione (classe di resistenza, 8.8, 10.9, 12.9, A2-70, A4-80, snervamento vite) | `schede/it/09-costruzione-macchine/classi-viti.md` | A |
| Cuscinetti radiali rigidi a sfere: dimensioni, durata, sedi (cuscinetto, cuscinetto a sfere, 608, 6204, 6804, 61804, durata) | `schede/it/09-costruzione-macchine/cuscinetti.md` | A/B/C |
| Dadi e rosette (dado, dado autobloccante, nyloc, dado basso, controdado, rosetta, rondella) | `schede/it/09-costruzione-macchine/dadi-rosette.md` | A |
| Filettature gas: G cilindrica e R conica (filettatura gas, gas cilindrica, gas conica, BSP, BSPP, BSPT, G1/4) | `schede/it/09-costruzione-macchine/filettature-gas.md` | A |
| Filettature metriche ISO: passi, preforo, sezione resistente, impegno (filettatura, filetto, passo, passo grosso, passo fine, preforo, maschiatura) | `schede/it/09-costruzione-macchine/filettature-metriche.md` | A |
| Fori passanti, lamature e svasature per viti (foro passante, foro libero, lamatura, svasatura, allargatura, foro per vite, gioco foro vite) | `schede/it/09-costruzione-macchine/fori-lamature.md` | A |
| Accoppiamenti forzati: pressione, coppia, montaggio a caldo (forzamento, accoppiamento forzato, interferenza, pressatura, calettamento, calettamento a caldo, pressione di contatto) | `schede/it/09-costruzione-macchine/forzamenti.md` | A |
| Ingranaggi cilindrici: moduli, geometria, forze (ingranaggio, modulo, numero di denti, diametro primitivo, interasse, rapporto di trasmissione, dentatura) | `schede/it/09-costruzione-macchine/ingranaggi.md` | A |
| Inserti filettati a caldo per plastica e stampa 3D (inserto, inserti filettati, inserto a caldo, inserto in ottone, ruthex, CNC Kitchen, filetto nella plastica) | `schede/it/09-costruzione-macchine/inserti-filettati.md` | A |
| Linguette a facce parallele e cave (linguetta, chiavetta, cava per linguetta, sede linguetta, albero, mozzo, t1) | `schede/it/09-costruzione-macchine/linguette.md` | A |
| Molle elicoidali di compressione (molla, molla di compressione, costante elastica, rigidezza, filo, spire, lunghezza a pacco) | `schede/it/09-costruzione-macchine/molle.md` | A |
| O-ring: cave, schiacciamento, misure (o-ring, oring, guarnizione, guarnizione toroidale, cava o-ring, sede o-ring, corda) | `schede/it/09-costruzione-macchine/o-ring.md` | A |
| Profilati in acciaio IPE, HEA, HEB (profilato, trave IPE, HEA, HEB, momento d'inerzia, modulo di resistenza, peso al metro) | `schede/it/09-costruzione-macchine/profilati.md` | A |
| Serraggio delle viti: coppia e precarico (coppia di serraggio, precarico, serrare, chiave dinamometrica, attrito, svitamento, frenafiletti) | `schede/it/09-costruzione-macchine/serraggio-viti.md` | A |
| Spine cilindriche ed elastiche (spina, spina cilindrica, spina elastica, spina di centraggio, dowel, roll pin, taglio spina) | `schede/it/09-costruzione-macchine/spine.md` | A |
| Dimensioni delle viti: TCEI, svasate, bombate, esagonali, grani (vite, TCEI, brugola, testa cilindrica, testa svasata, TSPEI, bombata) | `schede/it/09-costruzione-macchine/viti-dimensioni.md` | A |
| Viti trapezie (Tr) per movimento (vite trapezia, filettatura trapezia, Tr8x2, Tr16x4, T8, vite di manovra, vite senza fine lineare) | `schede/it/09-costruzione-macchine/viti-trapezie.md` | A |
| **15 Robotica industriale** | | |
| Flange robot ISO 9409-1 e motori NEMA (flangia robot, ISO 9409, attacco utensile, pinza, end effector, polso, NEMA 17) | `schede/it/15-robotica/interfacce-robot.md` | A/B/C |

## Norme trattate in ogni scheda

- equivalenze-uni-din-iso: UNI 5931, DIN 912, DIN 933, DIN 934, DIN 125, DIN 471, DIN 472, DIN 6885, DIN 985
- macchine-e-robot: ISO 12100, ISO 13849-1, ISO 13850, ISO 13855, ISO 13857, ISO 14119, ISO 14120, ISO 10218-1, ISO 10218-2, ISO/TS 15066
- disegno-tecnico: ISO 5457, ISO 5455, ISO 128-2, ISO 128-3, ISO 5456-2, ISO 129-1, ISO 7200, ISO 6433
- rugosita: ISO 21920-1, ISO 21920-2, ISO 21920-3, ISO 1302, ISO 4287, ISO 4288
- tolleranze-generali: ISO 2768, ISO 2768-1, ISO 2768-2, ISO 22081, ISO 13715
- tolleranze-geometriche: ISO 1101, ISO 5459, ISO 8015, ISO 14405-1, ISO 2692, ISO 5458, ISO 1660
- tolleranze-iso286: ISO 286-1, ISO 286-2
- acciai: EN 10025-2, ISO 683-1, ISO 683-2, EN 10083-2, EN 10083-3, EN 10088-3, EN 10027-1
- alluminio: EN 755-2, EN 573-3, EN 515
- altri-metalli: EN 1561, EN 1563, EN 12164
- durezza: ISO 18265, ISO 6506-1, ISO 6507-1, ISO 6508-1
- saldatura: EN 1993-1-8, ISO 2553, ISO 5817, ISO 13920, ISO 9606-1, ISO 15614-1, ISO 3834-2
- anelli-elastici: DIN 471, DIN 472, UNI 7435, UNI 7437
- cinghie-dentate: ISO 13050, ISO 17396, ISO 19347, ISO 5296, ISO 5294, ISO 5295
- classi-viti: ISO 898-1, ISO 898-2, ISO 3506-1, EN 1993-1-8
- cuscinetti: ISO 15, ISO 281, ISO 76, ISO 492, ISO 5753-1
- dadi-rosette: ISO 4032, ISO 4035, ISO 7040, ISO 10511, ISO 898-2, ISO 7089, ISO 7090, ISO 7093-1, DIN 934, DIN 985, DIN 125, DIN 9021
- filettature-gas: ISO 228-1, ISO 7-1
- filettature-metriche: ISO 68-1, ISO 261, ISO 262, ISO 724, ISO 965-1, ISO 273
- fori-lamature: ISO 273, DIN 974-1, DIN 74
- forzamenti: DIN 7190-1, ISO 286-1
- ingranaggi: ISO 54, ISO 53, ISO 21771-1, ISO 1328-1, ISO 6336-1, ISO 6336-2, ISO 6336-3
- linguette: DIN 6885-1, UNI 6604
- molle: EN 13906-1, EN 10270-1, EN 10270-3
- o-ring: ISO 3601-1, ISO 3601-2, ISO 3601-3
- profilati: EN 10365, EN 10034
- serraggio-viti: VDI 2230, ISO 898-1, ISO 16047
- spine: ISO 8734, ISO 2338, ISO 8752, DIN 6325, DIN 1481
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
| `dati/traduzioni.csv` | traduzione inglese dei testi nelle tabelle |  |
| `dati/argomenti-assenti.csv` | argomenti vicini che il manuale non tratta |  |

## Non nel manuale

Per questi argomenti dillo e usa fonti esterne: cinghie trapezoidali e poly-V; catene a rulli; resistenza dei denti degli ingranaggi (ISO 6336); ruote coniche, viti senza fine e riduttori armonici; cuscinetti a rulli, obliqui, conici e assiali; tabelle di UPN, UPE e angolari; parametri di taglio delle macchine utensili; piegatura e imbutitura della lamiera; molle di trazione, di torsione, a tazza e a gas; giunti, freni e frizioni; guide lineari e viti a ricircolo di sfere; cilindri idraulici e pneumatici; macchine a fluido, termodinamica e scambio termico; elettrotecnica, elettronica e PLC; equilibratura e vibrazioni; recipienti e tubi in pressione; funi, golfari e accessori di sollevamento; rivetti e incollaggi; trattamenti termici e superficiali.
