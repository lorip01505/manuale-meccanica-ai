---
id: inserti-filettati
en: heat-set-inserts
titolo: Inserti filettati a caldo per plastica e stampa 3D
sezione: 09 Costruzione di macchine
norme: []
parole: [inserto, inserti filettati, inserto a caldo, inserto in ottone, ruthex, CNC Kitchen, filetto nella plastica, filetto nel PETG, stampa 3D, saldatore, foro per inserto, heat-set insert, threaded insert]
dati: [inserti-a-caldo.csv]
verifica: A
fonti: [F60, F61]
---
# Inserti filettati a caldo

> In breve: `python manuale.py inserto M3`. M3 vuole un foro stampato da 4,0 mm, parete di almeno 1,6 mm e profondità pari alla lunghezza dell'inserto più 1 mm.

## Fori, mm

<!-- tabella: inserti-a-caldo.csv | filetto=filetto; lunghezze in commercio=lunghezze_mm; Ø inserto=D_inserto_mm; Ø foro ruthex=foro_ruthex_mm; Ø foro CNC Kitchen=foro_cnckitchen_mm; parete minima=parete_min_mm; nota=nota -->
| filetto | lunghezze in commercio | Ø inserto | Ø foro ruthex | Ø foro CNC Kitchen | parete minima | nota |
|---|---|---|---|---|---|---|
| M2 | 3 / 4 | 3.6 | 3.2 | 3.2 | 1.3 | – |
| M2.5 | 4 / 5.7 | 4.6 | 4 | 4 | 1.6 | – |
| M3 | 3 / 4 / 5.7 | 4.6 | 4 | 4 | 1.6 | misura più comune |
| M3 Voron | 4 | 5 | 4.4 | 4.4 | 1.6 | inserto 5x4; parete 1.3 secondo ruthex |
| M4 | 4 / 8.1 | 6.3 | 5.6 | 5.7 | 2.1 | – |
| M5 | 5.8 / 9.5 | 7.1 | 6.4 | 6.5 | 2.6 | – |
| M6 | 12.7 | 8.7 | 8 | 8.1 | 3.3 | – |
| M8 | 12.7 | 10.1 | 9.6 | 9.7 | 4.5 | – |
| M10 | 12.7 | 12.6 | – | 12 | 6 | – |
<!-- /tabella -->

- Il diametro è quello **stampato**: i fori verticali escono più piccoli del CAD, quindi stampa un provino e correggi il modello.
- Altre marche hanno zigrinature diverse: vale la scheda del costruttore.
- Foro cieco: L + 1 mm, per la plastica spinta in basso.

## Montaggio (verifica C)

- Saldatore con punta apposita, poco sopra la temperatura di rammollimento; inserisci dritto e fermati quando mancano pochi decimi, poi schiaccia a filo con una superficie piana.
- Più perimetri attorno al foro (4 o più) contano più del riempimento.
- La vite deve tirare l'inserto **contro** la plastica, non strapparlo: monta il pezzo serrato dal lato opposto a quello di inserimento quando puoi.
- La coppia è limitata dalla plastica, non dalla classe della vite: non usare la tabella di [serraggio](serraggio-viti.md).

## Alternative

- Dado in una tasca esagonale: più robusto, chiave s dalla scheda [dadi](dadi-rosette.md).
- Filetto maschiato nella plastica: solo per poche aperture. Stima della tenuta: `python manuale.py calcola impegno vite=M5 Rm=30 L=8`, con Rm tra gli strati.
