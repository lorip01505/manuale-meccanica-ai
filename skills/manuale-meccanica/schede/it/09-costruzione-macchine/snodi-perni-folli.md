---
id: snodi-perni-folli
en: rod-ends-cam-followers
titolo: Testine a snodo e perni folli: misure, montaggio, regolazione
sezione: 09 Costruzione di macchine
norme: [ISO 12240-4]
parole: [snodo, testina a snodo, snodo sferico, uniball, asta regolabile, tirante regolabile, giunto sferico, perno folle, rullo di camma, rotella con perno, KR22, cam follower, rullo di guida, disallineamento, ISO 12240]
dati: [snodi-iso12240-4.csv, perni-folli.csv]
verifica: B
fonti: [F163, F164, F00]
---
# Testine a snodo e perni folli

> In breve: la testina a snodo collega un'asta che deve anche inclinarsi (circa 13°) e si regola a vite; il perno folle è un rullo robusto già montato su una vite, per camme e guide.

## Testine a snodo serie K, mm

<!-- tabella: snodi-iso12240-4.csv | foro d=d_mm; filetto=filetto; sfera B=B_mm; testa C1=C1_mm; testa Ø=testa_mm; femmina h=h_femmina_mm; maschio h=h_maschio_mm; filetto maschio=filetto_maschio_mm; chiave=chiave_mm; inclina °=inclinazione_gradi -->
| foro d | filetto | sfera B | testa C1 | testa Ø | femmina h | maschio h | filetto maschio | chiave | inclina ° |
|---|---|---|---|---|---|---|---|---|---|
| 5 | M5 | 8 | 6 | 18 | 27 | 33 | 20 | 9 | 13 |
| 6 | M6 | 9 | 6.75 | 20 | 30 | 36 | 22 | 11 | 13 |
| 8 | M8 | 12 | 9 | 24 | 36 | 42 | 25 | 14 | 14 |
| 10 | M10 | 14 | 10.5 | 28 | 43 | 48 | 29 | 17 | 13 |
| 12 | M12 | 16 | 12 | 32 | 50 | 54 | 33 | 19 | 13 |
| 14 | M14 | 19 | 13.5 | 36 | 57 | 60 | 36 | 22 | 16 |
| 16 | M16 | 21 | 15 | 42 | 64 | 66 | 40 | 22 | 15 |
| 20 | M20x1.5 | 25 | 18 | 50 | 77 | 78 | 47 | 30 | 14 |
<!-- /tabella -->

h = dal centro della sfera all'estremità. Quote per il CAD: `python manuale.py cad snodo 8`

- Asta regolabile: uno snodo con filetto destro e uno sinistro; ruotando l'asta si allunga o si accorcia. Un controdado per parte.
- Avvita almeno 1,5 volte il diametro. Il foro di spia sull'asta mostra se il filetto arriva abbastanza dentro.
- Lavora bene tirato o compresso lungo l'asse; un carico di lato lo sfila. Montalo in doppia forcella, non a sbalzo.
- La portata dipende dal produttore: un M8 in acciaio con PTFE regge circa 10 kN fermi e molto meno in movimento.
- Nel braccio di un robot il gioco dello snodo si somma: per precisione servono versioni precaricate o cuscinetti.

## Perni folli KR, mm

<!-- tabella: perni-folli.csv | sigla=sigla; rullo Ø=D_mm; rullo C=C_mm; gambo Ø=perno_mm; totale B=B_mm; gambo lungo=gambo_mm; filetto=filetto; appoggio Ø min=appoggio_mm; coppia N·m=coppia_Nm -->
| sigla | rullo Ø | rullo C | gambo Ø | totale B | gambo lungo | filetto | appoggio Ø min | coppia N·m |
|---|---|---|---|---|---|---|---|---|
| KR16 | 16 | 11 | 6 | 28 | 16 | M6 | 12.5 | 3 |
| KR19 | 19 | 11 | 8 | 32 | 20 | M8 | 15 | 8 |
| KR22 | 22 | 12 | 10 | 36 | 23 | M10x1 | 17.5 | 15 |
| KR26 | 26 | 12 | 10 | 36 | 23 | M10x1 | 17.5 | 15 |
| KR30 | 30 | 14 | 12 | 40 | 25 | M12x1.5 | 23 | 22 |
| KR32 | 32 | 14 | 12 | 40 | 25 | M12x1.5 | 23 | 22 |
| KR35 | 35 | 18 | 16 | 52 | 32.5 | M16x1.5 | 27.6 | 58 |
| KR40 | 40 | 20 | 18 | 58 | 36.5 | M18x1.5 | 31.5 | 87 |
| KR47 | 47 | 24 | 20 | 66 | 40.5 | M20x1.5 | 36.5 | 120 |
<!-- /tabella -->

Quote per il CAD, con lo spessore giusto della piastra: `python manuale.py cad perno-folle KR22`

- Foro H7, faccia d'appoggio piana e larga almeno come in tabella, dado alla coppia indicata.
- Il KR22 e il KR26 hanno filetto M10 × 1 (SKF) o M10 × 1,25 (NTN): controlla prima di ordinare il dado.
- Rullo bombato per piste non perfettamente parallele; versione eccentrica (KRE) per annullare il gioco contro la guida.
- Pista dura: un rullo temprato su acciaio dolce la segna. Verifica la pressione con [Hertz](../08-meccanica/contatto-hertz.md).
- Un cuscinetto a sfere normale non è un perno folle: l'anello esterno è sottile e si ovalizza sotto un carico concentrato.
