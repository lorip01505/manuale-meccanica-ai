---
id: metodi-progettazione
en: design-methods
titolo: Metodi di progettazione: requisiti, scelta, FMEA, DFMA, numeri normali, costi, tempi
sezione: 05 Disegno e tecniche di progettazione
norme: [ISO 3, ISO 17, ISO 12100]
parole: [metodo di progettazione, progettazione, requisiti, lista dei requisiti, matrice morfologica, matrice decisionale, FMEA, DFMA, DFA, numeri normali, Renard, punto di pareggio, costo, PERT, Gantt, prototipo, da dove parto, quale soluzione scelgo, stampo o stampa 3D, conviene, costo per pezzo, da cosa comincio, rischi del progetto]
dati: []
verifica: B/C
fonti: [F150, F00]
---
# Metodi di progettazione

> In breve: scrivi i requisiti con un numero e un modo per verificarli, confronta almeno tre soluzioni con gli stessi criteri, elimina i pezzi inutili, e controlla i rischi prima di costruire.

## Le fasi (schema VDI 2221)

| Fase | Risultato |
|---|---|
| 1. chiarire il compito | lista dei requisiti |
| 2. funzioni | che cosa deve fare, senza dire come |
| 3. principi | soluzioni per ogni funzione, schizzi |
| 4. moduli | parti, interfacce, chi fa che cosa |
| 5. progetto di massima | ingombri, calcoli principali, componenti scelti |
| 6. progetto completo | tutti i pezzi, verifiche, tolleranze |
| 7. documenti | tavole, distinta, istruzioni |

Si torna indietro quando serve: correggere un requisito costa poco, correggere uno stampo costa molto.

## Requisiti

- Ogni riga: che cosa, valore con unità, obbligatorio o desiderato, come si verifica. «Leggero» non è un requisito; «massa sotto 2,5 kg, pesata» sì.
- Voci da non dimenticare: carichi e cicli, velocità, ingombro, ambiente, durata, sicurezza, rumore, manutenzione, montaggio, quantità, costo, norme.

## Generare e scegliere

- Matrice morfologica: una riga per funzione, una colonna per soluzione; ogni concetto è un percorso.
- Matrice decisionale: pesi dei criteri con somma 100, voti 1–5, totale = Σ peso·voto. Se due soluzioni stanno entro il 10 % sono pari: decidi con una prova.
- Prima escludi chi non rispetta un requisito obbligatorio, poi dai i voti.

## Numeri normali (ISO 3)

Taglie, potenze e diametri di una famiglia crescono con un rapporto costante.

| Serie | Rapporto | Valori da 1 a 10 |
|---|---|---|
| R5 | 1,6 | 1 – 1,6 – 2,5 – 4 – 6,3 |
| R10 | 1,25 | 1 – 1,25 – 1,6 – 2 – 2,5 – 3,15 – 4 – 5 – 6,3 – 8 |
| R20 | 1,12 | aggiunge 1,12 – 1,4 – 1,8 – 2,24 – 2,8 – 3,55 – 4,5 – 5,6 – 7,1 – 9 |

Per la stessa ragione le quote libere conviene arrotondarle a 10, 12, 16, 20, 25, 32, 40, 50, 63, 80, 100.

## Meno pezzi, più facili (DFMA)

- Un pezzo separato serve solo se: si muove rispetto agli altri, deve essere di un altro materiale, oppure deve staccarsi per montare o riparare. Altrimenti uniscilo al vicino.
- Efficienza di montaggio = 3·N_min / t, con N_min pezzi davvero necessari e t tempo di montaggio in secondi.
- Montaggio dall'alto, pezzi che si centrano da soli, che non si montano a rovescio, una sola misura di vite, spazio per la chiave.
- Pezzi commerciali prima di quelli speciali; una lavorazione e un piazzamento in meno valgono più di qualche grammo.

## Rischi: FMEA

| Colonna | Domanda |
|---|---|
| modo di guasto | come può non fare la sua funzione? |
| effetto, gravità S (1–10) | che cosa succede, a chi? |
| causa, frequenza O (1–10) | perché, quanto spesso? |
| controllo, rilevabilità D (1–10) | me ne accorgo prima? |

Il manuale AIAG-VDA del 2019 ha tolto il prodotto S·O·D: si usa una priorità di azione alta, media, bassa in cui la gravità conta di più. Con S 9–10 si interviene sempre. Per la sicurezza delle persone serve l'analisi di ISO 12100, vedi [macchine e robot](../02-sicurezza/macchine-e-robot.md).

## Costi e quantità

- Costo unitario = costi fissi (stampo, programma, attrezzatura) / quantità + materiale + tempo · costo orario.
- Quantità di pareggio tra due processi: Q = (F₂ − F₁) / (c₁ − c₂), con F costi fissi e c costo per pezzo.
- Esempio: stampa 3D 0 € e 8 € al pezzo, stampo 4000 € e 0,5 € al pezzo: pareggio a 533 pezzi.

## Tempi: PERT e Gantt

- Durata attesa = (a + 4·m + b) / 6, scarto tipo (b − a) / 6, con a ottimista, m più probabile, b pessimista.
- Percorso critico: la catena di attività più lunga; un ritardo lì sposta la consegna, altrove no.

## Prima di costruire

1. Verifiche fatte e scritte: resistenza, rigidezza, durata, interferenze, peso, motori.
2. Il montaggio si può fare nell'ordine previsto, con utensili veri.
3. Prototipo che prova il rischio più grande, non quello più facile.
4. Ogni prova ha un criterio scritto prima: passa o non passa.
