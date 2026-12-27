---
id: usare-le-norme
en: using-standards
titolo: Come controllare e citare una norma
sezione: 00 Norme
norme: []
parole: [norma vigente, norma ritirata, norma inesistente, edizione, UNI EN ISO, verificare un testo, stato norma, citare, disegno vecchio, standard status, withdrawn, citare una norma, come citare]
dati: [registro-iso-tutte.csv, registro-iso-vigenti.csv, registro-iso-ritirate.csv]
verifica: A
fonti: [F01]
---
# Come controllare e citare una norma

> In breve: prima di citare una norma ISO esegui `python manuale.py norma 2768`. Scrivi sempre l'anno di edizione.

## Leggere una sigla

| Sigla | Significato |
|---|---|
| ISO 4762:2004 | norma internazionale, edizione 2004 |
| EN ISO 4762 | la stessa norma adottata in Europa |
| UNI EN ISO 4762 | la stessa norma adottata in Italia: contenuto tecnico ISO |
| UNI 5931, DIN 912 | norme nazionali, spesso superate da una ISO: vedi [equivalenze](equivalenze-uni-din-iso.md) |
| ISO/TS, ISO/TR | specifica tecnica, rapporto tecnico: non sono norme complete |
| /Amd, /Cor | modifica o correzione di un'edizione |

## Controllare lo stato

- Con Python: `python manuale.py norma 2768` mostra edizione vigente, edizione ritirata, sostituta, revisione in corso.
- Senza Python: cerca `ISO 2768` in `dati/registro-iso-tutte.csv`: colonne `vigente`, `ritirate`, `sostituita_da`.
- Una sigla ISO che non compare lì **non esiste**: i registri coprono tutte le norme pubblicate da ISO, alla data in `dati/registro-iso-data.txt`. Titoli e revisioni in corso ci sono solo per i settori meccanici.
- Si aggiorna con `python manuale.py aggiorna-norme`.
- Il registro **non** dice se UNI o DIN hanno già adottato o ritirato una norma: per quello serve il loro catalogo.

## Citare una norma

- Disegno o relazione nuovi: edizione vigente, con l'anno.
- Disegno esistente: si legge con l'edizione citata, anche se oggi è ritirata.
- Norma ritirata trovata in un disegno: segnalala e proponi la sostituta, non correggerla in silenzio.

## Controllare un testo intero

`python manuale.py verifica relazione.md` trova da solo norme inesistenti o ritirate, edizioni superate, tolleranze, coppie, fori e misure di organi in disaccordo con il manuale. Giudica solo ciò che riconosce: il resto va riletto.

## Limiti del manuale

- Contiene dati e regole riscritti, con fonte: non il testo delle norme. Per contratti, certificazioni e collaudi serve la norma originale.
- ISO vieta di usare i propri testi con strumenti AI senza permesso scritto; fanno eccezione i dati di ISO Open Data (F01). Non inserire qui PDF di norme.
