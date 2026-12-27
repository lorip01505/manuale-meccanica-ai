<p align="center"><img src="assets/logo.svg" width="112" alt=""></p>

<h1 align="center">Manuale di meccanica</h1>

<p align="center"><b>Il manuale tecnico che la tua AI consulta, invece di rispondere a memoria.</b><br>
Tolleranze, filetti, coppie, cuscinetti, materiali, travi e lo stato di tutte le norme ISO. In italiano e in inglese.</p>

<p align="center">
<a href="https://github.com/lorip01505/manuale-meccanica-ai/actions/workflows/tests.yml"><img src="https://github.com/lorip01505/manuale-meccanica-ai/actions/workflows/tests.yml/badge.svg" alt="prove automatiche"></a>
<img src="https://img.shields.io/badge/python-3.9%2B-2f78b7" alt="Python 3.9 o successivo">
<img src="https://img.shields.io/badge/dipendenze-nessuna-2a8f62" alt="nessuna dipendenza">
<img src="https://img.shields.io/badge/codice-MIT-12304d" alt="codice MIT">
<img src="https://img.shields.io/badge/dati-CC%20BY%204.0-12304d" alt="dati CC BY 4.0">
</p>

<p align="center"><a href="README.md">Read in English</a></p>

https://github.com/user-attachments/assets/cdaf1904-0587-4020-b312-bbb24921ab24

## Installazione

```
npx skills add lorip01505/manuale-meccanica-ai -g
```

Installa il manuale per tutti i tuoi progetti, negli agenti che trova sul computer: Codex, Antigravity, Claude Code, Cursor e molti altri. Per sceglierli tu aggiungi per esempio `-a codex -a antigravity`. Riavvia l'agente e chiedi:

> Che foro passante e che coppia di serraggio servono per una vite M8 10.9?
>
> Dimensiona l'albero e la linguetta per 1,5 kW a 1400 giri/min.
>
> Controlla con il manuale questa nota del disegno.

È consigliato Python 3.9 o successivo, e non serve installare altro. Senza Python l'agente legge le stesse schede come testo. [Altri modi per installarlo](#altri-modi-per-installarlo).

## Che cosa fa

**Cerca i valori.** Un comando, la riga giusta, con la norma e il livello di verifica.

```console
$ python manuale.py tolleranza 25 H7/g6
Ø25 H7 (foro): +0.021 / 0 mm  → max 25.0210, min 25.0000
Ø25 g6 (albero): -0.007 / -0.020 mm  → max 24.9930, min 24.9800
Accoppiamento MOBILE: gioco da 7 a 41 µm
Fonte: ISO 286-1:2010, ISO 286-2:2010 — scheda tolleranze-iso286 — verifica A
```

**Controlla le risposte.** `verifica` trova in un testo le affermazioni che sa giudicare e le confronta con le tabelle. L'agente lo usa sulla propria bozza prima di dartela; tu puoi usarlo su qualsiasi documento.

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
Schede che ne parlano: tolleranze-generali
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
| Disegno | [tolleranze ISO 286](skills/manuale-meccanica/schede/it/05-disegno/tolleranze-iso286.md) · [tolleranze generali](skills/manuale-meccanica/schede/it/05-disegno/tolleranze-generali.md) · [tolleranze geometriche](skills/manuale-meccanica/schede/it/05-disegno/tolleranze-geometriche.md) · [rugosità](skills/manuale-meccanica/schede/it/05-disegno/rugosita.md) · [disegno tecnico](skills/manuale-meccanica/schede/it/05-disegno/disegno-tecnico.md) |
| Viteria | [filettature metriche](skills/manuale-meccanica/schede/it/09-costruzione-macchine/filettature-metriche.md) · [viti](skills/manuale-meccanica/schede/it/09-costruzione-macchine/viti-dimensioni.md) · [fori e lamature](skills/manuale-meccanica/schede/it/09-costruzione-macchine/fori-lamature.md) · [dadi e rosette](skills/manuale-meccanica/schede/it/09-costruzione-macchine/dadi-rosette.md) · [classi di resistenza](skills/manuale-meccanica/schede/it/09-costruzione-macchine/classi-viti.md) · [serraggio](skills/manuale-meccanica/schede/it/09-costruzione-macchine/serraggio-viti.md) · [inserti a caldo](skills/manuale-meccanica/schede/it/09-costruzione-macchine/inserti-filettati.md) · [filettature gas](skills/manuale-meccanica/schede/it/09-costruzione-macchine/filettature-gas.md) |
| Organi di macchine | [cuscinetti](skills/manuale-meccanica/schede/it/09-costruzione-macchine/cuscinetti.md) · [alberi](skills/manuale-meccanica/schede/it/09-costruzione-macchine/alberi.md) · [linguette](skills/manuale-meccanica/schede/it/09-costruzione-macchine/linguette.md) · [anelli elastici](skills/manuale-meccanica/schede/it/09-costruzione-macchine/anelli-elastici.md) · [spine](skills/manuale-meccanica/schede/it/09-costruzione-macchine/spine.md) · [ingranaggi](skills/manuale-meccanica/schede/it/09-costruzione-macchine/ingranaggi.md) · [cinghie dentate](skills/manuale-meccanica/schede/it/09-costruzione-macchine/cinghie-dentate.md) · [molle](skills/manuale-meccanica/schede/it/09-costruzione-macchine/molle.md) · [viti trapezie](skills/manuale-meccanica/schede/it/09-costruzione-macchine/viti-trapezie.md) · [O-ring](skills/manuale-meccanica/schede/it/09-costruzione-macchine/o-ring.md) · [forzamenti](skills/manuale-meccanica/schede/it/09-costruzione-macchine/forzamenti.md) |
| Materiali | [acciai](skills/manuale-meccanica/schede/it/06-materiali/acciai.md) · [alluminio](skills/manuale-meccanica/schede/it/06-materiali/alluminio.md) · [ghise e ottone](skills/manuale-meccanica/schede/it/06-materiali/altri-metalli.md) · [plastiche e stampa 3D](skills/manuale-meccanica/schede/it/06-materiali/polimeri-stampa3d.md) · [durezza](skills/manuale-meccanica/schede/it/06-materiali/durezza.md) · [proprietà fisiche](skills/manuale-meccanica/schede/it/06-materiali/proprieta-fisiche.md) |
| Strutture | [travi](skills/manuale-meccanica/schede/it/08-meccanica/travi.md) · [sezioni](skills/manuale-meccanica/schede/it/08-meccanica/sezioni.md) · [instabilità](skills/manuale-meccanica/schede/it/08-meccanica/instabilita.md) · [resistenza](skills/manuale-meccanica/schede/it/08-meccanica/resistenza.md) · [IPE, HEA, HEB](skills/manuale-meccanica/schede/it/09-costruzione-macchine/profilati.md) · [saldature](skills/manuale-meccanica/schede/it/07-tecnologia/saldatura.md) |
| Robot e sicurezza | [flange robot e motori NEMA](skills/manuale-meccanica/schede/it/15-robotica/interfacce-robot.md) · [sicurezza delle macchine](skills/manuale-meccanica/schede/it/02-sicurezza/macchine-e-robot.md) |
| Norme | [che cosa è cambiato dal 2016](skills/manuale-meccanica/schede/it/00-norme/novita-dopo-2016.md) · [equivalenze UNI–DIN–ISO](skills/manuale-meccanica/schede/it/00-norme/equivalenze-uni-din-iso.md) · [come citare una norma](skills/manuale-meccanica/schede/it/00-norme/usare-le-norme.md) |

In più 14 calcoli (`python manuale.py calcola` li elenca) e le tabelle in semplice CSV in [`dati/`](skills/manuale-meccanica/dati). Tutto è elencato nell'[indice](skills/manuale-meccanica/INDICE.md), compreso quello che manca.

## Ci si può fidare dei numeri?

Ogni scheda e tabella ha un livello di verifica: **A** due fonti indipendenti concordi, oppure un calcolo che coincide con valori pubblicati; **B** una fonte affidabile; **C** valore tipico, da confermare. [Tutte le fonti, con le licenze](skills/manuale-meccanica/FONTI.md).

Controllato dalle prove automatiche a ogni modifica:

- formule delle travi contro un modello a elementi finiti, proprietà delle sezioni contro un'integrazione numerica, un forzamento contro un esempio pubblicato;
- accoppiamenti foro base e albero base tra loro, sezioni resistenti e diametri dei filetti contro le formule;
- il controllo dei testi su circa 1700 frasi per lingua generate dalle tabelle, alcune giuste e altre sbagliate apposta, più testi neutri che non devono dare allarmi;
- le due lingue di ogni scheda: stessi numeri, stesse norme, stessi dati.

Confrontato una volta con dati esterni: 4478 classi ISO 286 contro un programma indipendente, nessuna differenza; coppie entro il 2 % di una tabella VDI 2230 pubblicata per 284 valori su 288; tutte le 349 misure di O-ring AS568 contro il catalogo di un produttore. Il confronto ha trovato anche errori in tabelle pubbliche: sono annotati tra le fonti.

> [!IMPORTANT]
> È un aiuto alla progettazione. Non contiene il testo delle norme e non le sostituisce, e non sostituisce il giudizio di un tecnico, per contratti, certificazioni o qualsiasi cosa che possa fare male a qualcuno. Il controllo giudica solo ciò che riconosce: il silenzio non è un'approvazione.

## Altri modi per installarlo

| Hai | Fai così |
|---|---|
| GitHub CLI | `gh skill install lorip01505/manuale-meccanica-ai manuale-meccanica --agent codex --scope user` (oppure `antigravity`, `claude-code`…) |
| Antigravity, come plugin | `agy plugin install https://github.com/lorip01505/manuale-meccanica-ai` |
| Una copia di questo repository | `python skills/manuale-meccanica/manuale.py installa --collega` lo collega a Codex e Antigravity; con `--prova` mostra che cosa farebbe |
| Un'app che parla solo MCP | comando `python`, argomenti `<percorso>/skills/manuale-meccanica/manuale.py`, `mcp`, `--lingua`, `it` |
| Una chat che legge solo pagine web | dalle [`llms.txt`](https://raw.githubusercontent.com/lorip01505/manuale-meccanica-ai/main/llms.txt) |
| Nessuna AI | è anche un normale programma da terminale: `python manuale.py --help` |

Per aggiornarlo: `npx skills update -g`. In Codex si chiama per nome con `$manuale-meccanica`, in Antigravity e Claude Code con `/manuale-meccanica`.

## Controllare i documenti in automatico

```yaml
# .github/workflows/check-docs.yml
on: [push]
jobs:
  manuale:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: lorip01505/manuale-meccanica-ai@v2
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

Codice [MIT](LICENSE), schede e dati [CC BY 4.0](LICENSE-DATA). In parte si basa su ISO Open Data e sul lavoro aperto di MechCopilot, iso-fasteners-db, standards-mcp-server, Vantech, kernelCAD, BenchReference e Longze Engineering: [note](skills/manuale-meccanica/THIRD_PARTY_NOTICES.md). Nessun legame con ISO né con gli editori e i costruttori nominati.
