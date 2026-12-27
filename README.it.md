<p align="center"><img src="assets/logo.svg" width="112" alt=""></p>

<h1 align="center">Manuale di meccanica</h1>

<p align="center"><b>Il manuale tecnico che la tua AI usa mentre progetta e mentre risponde, invece di andare a memoria.</b><br>
108 schede su disegno, materiali, lavorazioni, meccanica e organi di macchine, 57 calcoli e lo stato di tutte le norme ISO. In italiano e in inglese.</p>

<p align="center">
<a href="https://github.com/lorip01505/mechanical-handbook-ai/actions/workflows/tests.yml"><img src="https://github.com/lorip01505/mechanical-handbook-ai/actions/workflows/tests.yml/badge.svg" alt="prove automatiche"></a>
<img src="https://img.shields.io/badge/python-3.9%2B-2f78b7" alt="Python 3.9 o successivo">
<img src="https://img.shields.io/badge/dipendenze-nessuna-2a8f62" alt="nessuna dipendenza">
<img src="https://img.shields.io/badge/codice-MIT-12304d" alt="codice MIT">
<img src="https://img.shields.io/badge/dati-CC%20BY%204.0-12304d" alt="dati CC BY 4.0">
</p>

<p align="center"><a href="README.md">Read in English</a></p>

https://github.com/user-attachments/assets/fd5e9509-a7b9-4c0c-9809-8b31116fa1b2

## Installazione

```
npx skills add lorip01505/mechanical-handbook-ai -g
```

Installa il manuale per tutti i tuoi progetti, negli agenti che trova sul computer: Codex, Antigravity, Claude Code, Cursor e molti altri. Per sceglierli tu aggiungi per esempio `-a codex -a antigravity`. Riavvia l'agente e chiedi:

> Modella un blocco in 6082 per un cuscinetto 6204, con seeger e quattro viti M5 a brugola.
>
> Che foro passante e che coppia di serraggio servono per una vite M8 10.9?
>
> Scegli motore e riduttore per il giunto di un robot che solleva 2 kg a 300 mm.
>
> Controlla con il manuale questa nota del disegno.

Non serve nominarlo: l'agente lo apre da solo quando il compito è un pezzo, un disegno o un valore normato.

È consigliato Python 3.9 o successivo, e non serve installare altro. Senza Python l'agente legge le stesse schede come testo. [Altri modi per installarlo](#altri-modi-per-installarlo).

## Che cosa fa

**Dà le quote mentre l'AI progetta.** Fori per viti e filettati, sedi e spallamenti dei cuscinetti, cave per linguette, gole per seeger e O-ring, gole di scarico, inserti, paraolio, guide lineari, attacchi di motori e robot, ruote, pignoni, pulegge, filetti in pollici, snodi, perni folli, accoppiamenti: 32 elementi, tutti i numeri dello schizzo in una sola richiesta, invece di una ricerca su internet per ognuno.

```console
$ python manuale.py cad foro-vite M5 cilindrica
Foro per vite M5 ISO 4762
  foro passante = 5.5 (5.3–5.8)
  lamatura diametro = 10 (≥ 9)
  lamatura profondità = 5.4 (≥ 5)
  testa diametro = 8.5
  testa altezza = 5
  chiave = 4
  nota: foro in serie media ISO 273; con la rosetta allarga la lamatura al suo diametro e aggiungi il suo spessore
mm; ISO 273, ISO 4762 — scheda fori-lamature — verifica A
```

`--python` dà variabili con un nome per uno script CadQuery o FreeCAD, `--json` gli stessi dati per qualsiasi altro programma. Finito il modello, le misure lette dal pezzo tornano al manuale:

```console
$ python manuale.py cad foro-vite M5 --confronta foro_passante=5.5 lamatura_diametro=8.5
Foro per vite M5 ISO 4762
  OK foro passante: modello 5.5, manuale 5.5 (5.3–5.8)
  DA RIVEDERE lamatura diametro: modello 8.5, manuale 10 (≥ 9)
2 quote confrontate, 1 da rivedere — ISO 273, ISO 4762 — scheda fori-lamature
```

**Cerca i valori.** Un comando, la riga giusta, con la norma e il livello di verifica.

```console
$ python manuale.py tolleranza 25 H7/g6
Ø25 H7 (foro): +0.021 / 0 mm  → max 25.0210, min 25.0000
Ø25 g6 (albero): -0.007 / -0.020 mm  → max 24.9930, min 24.9800
Accoppiamento MOBILE: gioco da 7 a 41 µm
Fonte: ISO 286-1:2010, ISO 286-2:2010 — scheda tolleranze-iso286 — verifica A
```

**Calcola.** Motori, alberi, ingranaggi, cinghie, catene, cuscinetti, molle, travi, travature, fatica, vibrazioni, catene di tolleranze, stato di tensione, scelta del materiale, lamiera, taglio, trasportatori: 57 calcoli, con formule e limiti in una scheda.

```console
$ python manuale.py calcola motore massa=2 braccio=300 n=30 i=50 tacc=0.2 Jm=0.05
braccio orizzontale: coppia statica 5.884 N·m, J 0.18 kg·m² (massa concentrata)
motore a 1500 giri/min; coppia a regime 0.1308 N·m
accelerazione 15.71 rad/s² al carico: coppia di punta 0.1975 N·m, in frenata 0.064 N·m
potenza di punta 31.03 W
inerzia del carico riportata / inerzia del motore = 14.4 (passo-passo: resta sotto 10)
Passo-passo: leggi la coppia sulla curva pull-out a quei giri, con margine 1,5–2. Servo: 20 % di margine su punta e coppia efficace.
Formule e limiti: scheda dinamica
```

**Controlla risposte e script.** `verifica` trova in un testo le affermazioni che sa giudicare e le confronta con le tabelle, comprese le variabili di uno script CAD come `CBORE_D = 8.5  # lamatura M5`. L'agente lo usa sulla propria bozza prima di dartela; tu puoi usarlo su qualsiasi file.

<!-- check: off -->
```console
$ python manuale.py verifica "Ø25 H7 vale +0,025/0 mm. Stringi le viti M8 8.8 a 35 N·m. Rugosità secondo ISO 1302."
ERRORE riga 1: «Ø25 H7 vale +0.025/0 mm» → Ø25 H7 = +0.021 / 0 mm [scheda tolleranze-iso286]
ERRORE riga 1: «M8 8.8 35 N·m» → massimo 24.6 N·m con μ 0.12: la vite si snerva [scheda serraggio-viti]
AVVISO riga 1: «ISO 1302» → RITIRATA → ISO 21920-1:2021 [scheda rugosita]
affermazioni controllate: 3 (errori 2, avvisi 1, giuste 0). Il resto del testo non è stato giudicato.
```
<!-- check: on -->

**Sa quali norme sono vive.** Contiene tutto il registro ISO Open Data, più di 33 000 norme: vigenti, superate, ritirate. Un numero che non c'è è inventato. L'elenco si aggiorna da solo ogni settimana.

<!-- check: off -->
```console
$ python manuale.py norma ISO 2768-1
ISO 2768-1:1989 — RITIRATA → sostituita da ISO 2768:2026
    General tolerances — Part 1: Tolerances for linear and angular dimensions without individual tolerance indications
    https://www.iso.org/standard/7748.html
Schede che ne parlano: tolleranze-generali, lamiera
Registro ISO Open Data del 2026-12-27 — verifica A
```
<!-- check: on -->

**Dice quando non sa.** Gli argomenti che mancano sono elencati, e l'agente deve dirlo invece di riempire il vuoto.

## Serve davvero?

Trenta domande con una sola risposta giusta, stesso modello con e senza manuale:

| Modello, in Antigravity | A memoria | Con il manuale |
|---|---|---|
| Claude Sonnet 5.5, sforzo basso | 8 / 30 | **30 / 30** |
| Gemini 4 Hydrogen, sforzo basso | 21 / 30 | **30 / 30** |
| Gemini 4 Carbon, sforzo medio | 24 / 30 | **30 / 30** |
| Modello predefinito di Antigravity | 25 / 30 | **30 / 30** |

Una prova per caso, 27 dicembre 2026. Le domande sono state scelte difficili (misure meno comuni, coppie calcolate, norme aggiornate da poco); sui valori di tutti i giorni i modelli forti vanno già bene, solo che non puoi sapere quali risposte sono quelle sbagliate. L'esame misura se un'AI trova e usa i valori, non se il manuale è giusto. [Domande, risposte e correttore](esame/README.md): prova la tua AI.

## Che cosa contiene

| Area | Schede |
|---|---|
| Disegno e progettazione | [tolleranze ISO 286](skills/manuale-meccanica/schede/it/05-disegno/tolleranze-iso286.md) · [tolleranze generali](skills/manuale-meccanica/schede/it/05-disegno/tolleranze-generali.md) · [tolleranze geometriche](skills/manuale-meccanica/schede/it/05-disegno/tolleranze-geometriche.md) · [catena di tolleranze](skills/manuale-meccanica/schede/it/05-disegno/catena-tolleranze.md) · [rugosità](skills/manuale-meccanica/schede/it/05-disegno/rugosita.md) · [quotatura](skills/manuale-meccanica/schede/it/05-disegno/quotatura.md) · [viste e sezioni](skills/manuale-meccanica/schede/it/05-disegno/viste-sezioni.md) · [formati, scale, linee](skills/manuale-meccanica/schede/it/05-disegno/disegno-tecnico.md) · [gole, fori da centro, coni, cave a T](skills/manuale-meccanica/schede/it/05-disegno/particolari-lavorazione.md) · [metodi di progettazione](skills/manuale-meccanica/schede/it/05-disegno/metodi-progettazione.md) · [assonometrie e sviluppi](skills/manuale-meccanica/schede/it/05-disegno/assonometrie-sviluppi.md) · [file CAD e FEM](skills/manuale-meccanica/schede/it/05-disegno/cad-fem.md) · [archi, poligoni, fori in cerchio](skills/manuale-meccanica/schede/it/05-disegno/geometria-utile.md) · [ergonomia](skills/manuale-meccanica/schede/it/05-disegno/ergonomia.md) |
| Materiali | [quale materiale scegliere](skills/manuale-meccanica/schede/it/06-materiali/scelta-materiale.md) · [acciai](skills/manuale-meccanica/schede/it/06-materiali/acciai.md) · [acciai per utensili, molle, cuscinetti](skills/manuale-meccanica/schede/it/06-materiali/acciai-speciali.md) · [alluminio](skills/manuale-meccanica/schede/it/06-materiali/alluminio.md) · [ghise, bronzi, titanio, zama](skills/manuale-meccanica/schede/it/06-materiali/altri-metalli.md) · [plastiche](skills/manuale-meccanica/schede/it/06-materiali/polimeri-stampa3d.md) · [sinterizzati e compositi](skills/manuale-meccanica/schede/it/06-materiali/sinterizzati-compositi.md) · [diagramma ferro-carbonio](skills/manuale-meccanica/schede/it/06-materiali/ferro-carbonio.md) · [trattamenti termici](skills/manuale-meccanica/schede/it/06-materiali/trattamenti-termici.md) · [trattamenti superficiali](skills/manuale-meccanica/schede/it/06-materiali/trattamenti-superficiali.md) · [corrosione e usura](skills/manuale-meccanica/schede/it/06-materiali/corrosione-usura.md) · [durezza](skills/manuale-meccanica/schede/it/06-materiali/durezza.md) · [prove meccaniche](skills/manuale-meccanica/schede/it/06-materiali/prove-meccaniche.md) · [metrologia](skills/manuale-meccanica/schede/it/06-materiali/metrologia.md) · [proprietà fisiche](skills/manuale-meccanica/schede/it/06-materiali/proprieta-fisiche.md) · [gomme, legno, vetro](skills/manuale-meccanica/schede/it/06-materiali/gomme-legno-vetro.md) |
| Lavorazioni | [velocità e potenza di taglio](skills/manuale-meccanica/schede/it/07-tecnologia/taglio.md) · [utensili](skills/manuale-meccanica/schede/it/07-tecnologia/utensili.md) · [foratura e filettatura](skills/manuale-meccanica/schede/it/07-tecnologia/foratura-filettatura.md) · [rettifica e finitura](skills/manuale-meccanica/schede/it/07-tecnologia/rettifica-finitura.md) · [laser, elettroerosione, getto d'acqua](skills/manuale-meccanica/schede/it/07-tecnologia/lavorazioni-non-convenzionali.md) · [programmazione CNC](skills/manuale-meccanica/schede/it/07-tecnologia/controllo-numerico.md) · [macchine utensili](skills/manuale-meccanica/schede/it/07-tecnologia/macchine-utensili.md) · [lamiera](skills/manuale-meccanica/schede/it/07-tecnologia/lamiera.md) · [fucinatura, laminazione, estrusione](skills/manuale-meccanica/schede/it/07-tecnologia/deformazione-plastica.md) · [fonderia](skills/manuale-meccanica/schede/it/07-tecnologia/fonderia.md) · [stampaggio a iniezione](skills/manuale-meccanica/schede/it/07-tecnologia/stampaggio-plastiche.md) · [stampa 3D](skills/manuale-meccanica/schede/it/07-tecnologia/stampa-3d.md) · [saldatura](skills/manuale-meccanica/schede/it/07-tecnologia/saldatura.md) · [quale processo scegliere](skills/manuale-meccanica/schede/it/07-tecnologia/scelta-processo.md) · [controllo qualità](skills/manuale-meccanica/schede/it/07-tecnologia/controllo-qualita.md) |
| Meccanica | [statica](skills/manuale-meccanica/schede/it/08-meccanica/statica.md) · [cinematica](skills/manuale-meccanica/schede/it/08-meccanica/cinematica.md) · [dinamica e scelta del motore](skills/manuale-meccanica/schede/it/08-meccanica/dinamica.md) · [attriti e rendimenti](skills/manuale-meccanica/schede/it/08-meccanica/attriti-rendimenti.md) · [resistenza](skills/manuale-meccanica/schede/it/08-meccanica/resistenza.md) · [sezioni](skills/manuale-meccanica/schede/it/08-meccanica/sezioni.md) · [travi](skills/manuale-meccanica/schede/it/08-meccanica/travi.md) · [travature reticolari](skills/manuale-meccanica/schede/it/08-meccanica/travature.md) · [carico di punta](skills/manuale-meccanica/schede/it/08-meccanica/instabilita.md) · [fatica e intagli](skills/manuale-meccanica/schede/it/08-meccanica/fatica-intagli.md) · [contatto di Hertz](skills/manuale-meccanica/schede/it/08-meccanica/contatto-hertz.md) · [piastre e gusci](skills/manuale-meccanica/schede/it/08-meccanica/piastre-gusci.md) · [vibrazioni ed equilibratura](skills/manuale-meccanica/schede/it/08-meccanica/vibrazioni-equilibratura.md) |
| Viteria e collegamenti | [filettature metriche](skills/manuale-meccanica/schede/it/09-costruzione-macchine/filettature-metriche.md) · [filettature gas](skills/manuale-meccanica/schede/it/09-costruzione-macchine/filettature-gas.md) · [viti](skills/manuale-meccanica/schede/it/09-costruzione-macchine/viti-dimensioni.md) · [fori e lamature](skills/manuale-meccanica/schede/it/09-costruzione-macchine/fori-lamature.md) · [dadi e rosette](skills/manuale-meccanica/schede/it/09-costruzione-macchine/dadi-rosette.md) · [classi di resistenza](skills/manuale-meccanica/schede/it/09-costruzione-macchine/classi-viti.md) · [serraggio](skills/manuale-meccanica/schede/it/09-costruzione-macchine/serraggio-viti.md) · [inserti a caldo](skills/manuale-meccanica/schede/it/09-costruzione-macchine/inserti-filettati.md) · [rivetti e incollaggi](skills/manuale-meccanica/schede/it/09-costruzione-macchine/perni-rivetti-incollaggi.md) · [spine](skills/manuale-meccanica/schede/it/09-costruzione-macchine/spine.md) · [filettature in pollici](skills/manuale-meccanica/schede/it/09-costruzione-macchine/filettature-pollici.md) · [pomelli e volantini](skills/manuale-meccanica/schede/it/09-costruzione-macchine/organi-manovra.md) |
| Alberi, cuscinetti, tenute | [alberi](skills/manuale-meccanica/schede/it/09-costruzione-macchine/alberi.md) · [linguette](skills/manuale-meccanica/schede/it/09-costruzione-macchine/linguette.md) · [scanalati](skills/manuale-meccanica/schede/it/09-costruzione-macchine/scanalati.md) · [forzamenti](skills/manuale-meccanica/schede/it/09-costruzione-macchine/forzamenti.md) · [anelli elastici](skills/manuale-meccanica/schede/it/09-costruzione-macchine/anelli-elastici.md) · [cuscinetti a sfere](skills/manuale-meccanica/schede/it/09-costruzione-macchine/cuscinetti.md) · [cuscinetti a rulli e assiali](skills/manuale-meccanica/schede/it/09-costruzione-macchine/cuscinetti-rulli.md) · [boccole](skills/manuale-meccanica/schede/it/09-costruzione-macchine/cuscinetti-radenti.md) · [guide lineari e viti a ricircolo](skills/manuale-meccanica/schede/it/09-costruzione-macchine/guide-lineari.md) · [giunti](skills/manuale-meccanica/schede/it/09-costruzione-macchine/giunti.md) · [freni e innesti](skills/manuale-meccanica/schede/it/09-costruzione-macchine/freni-innesti.md) · [paraolio](skills/manuale-meccanica/schede/it/09-costruzione-macchine/paraolio.md) · [O-ring](skills/manuale-meccanica/schede/it/09-costruzione-macchine/o-ring.md) · [ghiere](skills/manuale-meccanica/schede/it/09-costruzione-macchine/ghiere.md) · [snodi e perni folli](skills/manuale-meccanica/schede/it/09-costruzione-macchine/snodi-perni-folli.md) |
| Trasmissioni | [ingranaggi](skills/manuale-meccanica/schede/it/09-costruzione-macchine/ingranaggi.md) · [resistenza dei denti](skills/manuale-meccanica/schede/it/09-costruzione-macchine/resistenza-ingranaggi.md) · [elicoidali, coniche, vite senza fine, armonici](skills/manuale-meccanica/schede/it/09-costruzione-macchine/ruote-speciali.md) · [cinghie dentate](skills/manuale-meccanica/schede/it/09-costruzione-macchine/cinghie-dentate.md) · [cinghie trapezoidali](skills/manuale-meccanica/schede/it/09-costruzione-macchine/cinghie-trapezoidali.md) · [catene](skills/manuale-meccanica/schede/it/09-costruzione-macchine/catene.md) · [viti trapezie](skills/manuale-meccanica/schede/it/09-costruzione-macchine/viti-trapezie.md) · [camme e arpionismi](skills/manuale-meccanica/schede/it/09-costruzione-macchine/camme-arpionismi.md) · [biella, manovella, volano](skills/manuale-meccanica/schede/it/09-costruzione-macchine/biella-manovella-volano.md) · [quale trasmissione scegliere](skills/manuale-meccanica/schede/it/09-costruzione-macchine/scelta-trasmissione.md) |
| Molle, recipienti, strutture | [molle di compressione](skills/manuale-meccanica/schede/it/09-costruzione-macchine/molle.md) · [altre molle](skills/manuale-meccanica/schede/it/09-costruzione-macchine/molle-altre.md) · [tubi e recipienti](skills/manuale-meccanica/schede/it/09-costruzione-macchine/tubi-recipienti.md) · [sollevamento](skills/manuale-meccanica/schede/it/09-costruzione-macchine/sollevamento.md) · [IPE, HEA, HEB](skills/manuale-meccanica/schede/it/09-costruzione-macchine/profilati.md) · [UPN e angolari](skills/manuale-meccanica/schede/it/09-costruzione-macchine/profilati-u-l.md) · [nastri e coclee](skills/manuale-meccanica/schede/it/09-costruzione-macchine/trasportatori.md) |
| Robot e sicurezza | [flange robot e motori NEMA](skills/manuale-meccanica/schede/it/15-robotica/interfacce-robot.md) · [sicurezza delle macchine](skills/manuale-meccanica/schede/it/02-sicurezza/macchine-e-robot.md) |
| Norme | [che cosa è cambiato dal 2016](skills/manuale-meccanica/schede/it/00-norme/novita-dopo-2016.md) · [equivalenze UNI–DIN–ISO](skills/manuale-meccanica/schede/it/00-norme/equivalenze-uni-din-iso.md) · [come citare una norma](skills/manuale-meccanica/schede/it/00-norme/usare-le-norme.md) |

In più 57 calcoli (`python manuale.py calcola` li elenca) e 74 tabelle in semplice CSV in [`dati/`](skills/manuale-meccanica/dati). Tutto è elencato nell'[indice](skills/manuale-meccanica/INDICE.md), compreso quello che manca.

**Che cosa non è**: un libro di testo, né tutto un manuale di carta. Copre disegno e progettazione, materiali, lavorazioni, meccanica e costruzione di macchine con schede brevi: i valori, le formule, i limiti e le scelte che servono mentre si progetta, non la teoria che ci sta dietro. Matematica, termotecnica, macchine a fluido, oleodinamica e pneumatica, elettrotecnica, automazione e gestione della produzione qui non ci sono.

## Ci si può fidare dei numeri?

Ogni scheda e tabella ha un livello di verifica: **A** due fonti indipendenti concordi, oppure un calcolo che coincide con valori pubblicati; **B** una fonte affidabile; **C** valore tipico, da confermare. [Tutte le fonti, con le licenze](skills/manuale-meccanica/FONTI.md).

Controllato dalle prove automatiche a ogni modifica:

- travi e loro frequenze proprie contro modelli a elementi finiti, travature contro l'equilibrio di ogni nodo, piastre contro soluzioni in serie, sezioni e inerzie contro un'integrazione numerica, un forzamento contro un esempio pubblicato;
- fattori di intaglio contro una seconda fonte pubblicata, molle a tazza contro le forze stampate nella loro norma, catene di tolleranze contro tutte le combinazioni dei limiti;
- accoppiamenti foro base e albero base tra loro, sezioni resistenti e diametri dei filetti contro le formule;
- la classifica dei materiali più leggeri contro pezzi dimensionati uno per uno, le tensioni principali contro un piano che ruota, i piani di campionamento contro la distribuzione binomiale;
- ogni quota da disegnare contro le stesse tabelle nelle due lingue, e contro la geometria che deve rispettare, per esempio lo schiacciamento di un O-ring;
- il controllo dei testi su circa 1700 frasi per lingua generate dalle tabelle, alcune giuste e altre sbagliate apposta, più testi neutri che non devono dare allarmi;
- le due lingue di ogni scheda: stessi numeri, stesse norme, stessi dati.

Confrontato una volta con dati esterni: 4478 classi ISO 286 contro un programma indipendente, nessuna differenza; coppie entro il 2 % di una tabella VDI 2230 pubblicata per 284 valori su 288; tutte le 349 misure di O-ring AS568 contro il catalogo di un produttore. Il confronto ha trovato anche errori in tabelle pubbliche: sono annotati tra le fonti.

> [!IMPORTANT]
> È un aiuto alla progettazione. Non contiene il testo delle norme e non le sostituisce, e non sostituisce il giudizio di un tecnico, per contratti, certificazioni o qualsiasi cosa che possa fare male a qualcuno. Il controllo giudica solo ciò che riconosce: il silenzio non è un'approvazione.

## Altri modi per installarlo

| Hai | Fai così |
|---|---|
| GitHub CLI | `gh skill install lorip01505/mechanical-handbook-ai manuale-meccanica --agent codex --scope user` (oppure `antigravity`, `claude-code`…) |
| Antigravity, come plugin | `agy plugin install https://github.com/lorip01505/mechanical-handbook-ai` |
| Una copia di questo repository | `python skills/manuale-meccanica/manuale.py installa --collega` lo collega a Codex e Antigravity; con `--prova` mostra che cosa farebbe |
| Un'app che parla solo MCP | comando `python`, argomenti `<percorso>/skills/manuale-meccanica/manuale.py`, `mcp`, `--lingua`, `it` |
| Una chat che legge solo pagine web | dalle [`llms.txt`](https://raw.githubusercontent.com/lorip01505/mechanical-handbook-ai/main/llms.txt) |
| Nessuna AI | è anche un normale programma da terminale: `python manuale.py --help` |

Per aggiornarlo: `npx skills update -g`. In Codex si chiama per nome con `$manuale-meccanica`, in Antigravity e Claude Code con `/manuale-meccanica`.

## Usarlo dai tuoi programmi

Un plug-in CAD, uno script o un server MCP possono chiedere le quote al manuale. Non c'è niente da installare né da importare: [un esempio funzionante in Python](esempi/da_un_programma.py), pronto da copiare.

| Il tuo programma | Come |
|---|---|
| in qualsiasi linguaggio | lancia `python <percorso>/manuale.py cad "sede-cuscinetto 6204, foro-vite M5" --json` e leggi l'uscita: misure in mm, chiavi sempre in inglese, codice d'uscita 2 se un elemento non è disponibile |
| un client AI con più server MCP | aggiungi questo accanto al server del CAD: il modello chiama `quote` qui e poi disegna con il tuo. I risultati portano `structuredContent` |
| un tuo agente o le sue istruzioni | «Per gli elementi meccanici normalizzati prendi le quote da `manuale.py cad …`, non a memoria né dal web; dopo aver modellato rilancialo con `--confronta`.» |

```json
{"mcpServers": {"manuale-meccanica": {"command": "python", "args": ["<percorso>/skills/manuale-meccanica/manuale.py", "mcp", "--lingua", "it"]}}}
```

## Controllare i documenti in automatico

```yaml
# .github/workflows/check-docs.yml
on: [push]
jobs:
  manuale:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: lorip01505/mechanical-handbook-ai@v2
        with:
          files: docs/**/*.md README.md
          language: it
```

Gli errori compaiono accanto alla riga che li contiene. Per mostrare apposta un valore sbagliato mettilo tra `<!-- verifica: no -->` e `<!-- verifica: si -->`.

## Aggiungere i tuoi dati

I dati dei cataloghi dei costruttori e i numeri di pagina del tuo manuale di carta non si possono pubblicare, ma puoi tenerli accanto a questo. Mettili nella cartella `.manuale-meccanica` della tua cartella utente: gli aggiornamenti non la toccano e niente esce dal tuo computer.

| File | Effetto |
|---|---|
| `dati/cuscinetti-radiali-sfere.csv` con le colonne `sigla,C_kN,C0_kN` | i valori del tuo catalogo sostituiscono quelli tipici; vale per tutte le tabelle |
| `pagine.csv` con le colonne `scheda,libro,pagina` | le risposte ti dicono anche a che pagina guardare nel tuo manuale |
| `schede/quello-che-vuoi.md` | le tue schede, cercate insieme alle altre |

## Contribuire

Hai trovato un numero sbagliato? È la segnalazione più utile che puoi fare: [come segnalarlo o correggerlo](CONTRIBUTING.md). Vanno bene italiano e inglese.

## Licenza e ringraziamenti

Codice [MIT](LICENSE), schede e dati [CC BY 4.0](LICENSE-DATA). In parte si basa su ISO Open Data e sul lavoro aperto di MechCopilot, iso-fasteners-db, standards-mcp-server, Vantech, kernelCAD, BenchReference e Longze Engineering: [note](skills/manuale-meccanica/THIRD_PARTY_NOTICES.md). Nessun legame con Hoepli, ISO né con altri editori o costruttori.
