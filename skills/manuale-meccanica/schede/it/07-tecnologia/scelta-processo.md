---
id: scelta-processo
en: choosing-a-process
titolo: Quale processo di fabbricazione scegliere
sezione: 07 Tecnologia meccanica
norme: []
parole: [quale processo, scelta del processo, come lo faccio, confronto lavorazioni, quantità, lotto, tolleranza ottenibile, rugosità ottenibile, spessore minimo, fresare o stampare, fusione o lavorazione, costo dello stampo, da quanti pezzi conviene]
dati: []
verifica: C
fonti: [F157, F00]
---
# Quale processo scegliere

> In breve: decide la **quantità**, poi la forma e il materiale. Fino a poche decine di pezzi lavorazione, lamiera o stampa 3D; da mille in su un processo con stampo. Le tolleranze strette si danno solo alle superfici che servono e si fanno a macchina dopo.

## Confronto (valori tipici, verifica C)

| Processo | Tolleranza, mm | Ra, µm | Parete minima, mm | Lotto conveniente | Attrezzatura |
|---|---|---|---|---|---|
| fresatura e tornitura CNC | ± 0,01–0,1 | 0,4–3,2 | 0,8–1,5 | 1–5000 | quasi nulla |
| lamiera: laser e piega | ± 0,1–0,5 | 0,8–6,3 | 0,5 | 1–10 000 | quasi nulla |
| saldatura di profilati | ± 1–2 | – | 2 | 1–1000 | dime |
| fusione in sabbia | ± 1–3 | 6,3–25 | 4 | 1–1000 | bassa |
| microfusione a cera persa | ± 0,1–0,2 | 1,6–3,2 | 1,5 | 10–10 000 | media |
| pressofusione | ± 0,05–0,3 | 0,8–3,2 | 1–3 | oltre 5000 | alta |
| stampaggio a caldo | ± 0,1–0,5 | 1,6–12,5 | 3–5 | oltre 1000 | alta |
| estrusione | ± 0,1–0,3 | 1–25 | 1–1,5 | oltre 500 kg | bassa |
| sinterizzazione | ± 0,05–0,1 | 1–3 | 1,5–2 | oltre 1000 | alta |
| stampaggio a iniezione | ± 0,05–0,2 | 0,2–1,6 | 0,8–1 | oltre 1000 | alta |
| stampa 3D FDM | ± 0,2–0,5 | 10–25 | 0,8–1,2 | 1–100 | nessuna |
| stampa 3D SLS, MJF | ± 0,1–0,3 | 10–15 | 0,7–1 | 1–5000 | nessuna |
| stampa 3D metallo | ± 0,1–0,2 | 8–20 | 0,5–1 | 1–200 | nessuna |

Le tolleranze valgono per quote di circa 100 mm: crescono con la misura, vedi la scheda di ogni processo.

## Percorso di scelta

1. Quanti pezzi, in totale e per lotto?
2. Quale materiale è obbligatorio? Acciaio da bonifica: lavorazione o stampaggio a caldo. Ghisa: fusione. Termoplastico: iniezione o stampa 3D.
3. Che forma ha?

| Forma | Prima idea |
|---|---|
| di rivoluzione | [tornitura](taglio.md) da barra |
| piastra o blocco con fori | fresatura da pieno o da estruso |
| scatola, staffa, carter sottile | [lamiera](lamiera.md) |
| telaio grande | [profilati saldati](saldatura.md) o imbullonati |
| profilo costante lungo | [estruso](deformazione-plastica.md) |
| cava con spessori diversi, interni | [fusione](fonderia.md) o [stampa 3D](stampa-3d.md) |
| guscio in plastica in serie | [stampaggio](stampaggio-plastiche.md) |

4. Quali superfici chiedono IT7 o meglio, Ra sotto 1,6? Lascia sovrametallo e lavorale dopo.
5. Calcola il pareggio tra i due processi migliori, vedi [metodi](../05-disegno/metodi-progettazione.md).

## Regole che valgono quasi sempre

- Pochi piazzamenti: ogni volta che si gira il pezzo si perdono 0,02–0,05 mm e soldi.
- Spessori uniformi in tutto ciò che si fonde o si inietta.
- Raggi interni grandi, fori passanti, profondità sotto 4 volte il diametro.
- Prototipo e serie possono usare processi diversi: disegna subito per quello della serie, con sformi e spessori giusti.
- Il materiale più economico è spesso il più caro da lavorare: S235 si taglia peggio di C45, l'inox 304 costa il doppio in macchina.
