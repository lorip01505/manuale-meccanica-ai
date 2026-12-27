---
id: foratura-filettatura
en: drilling-threading
titolo: Foratura, alesatura, maschiatura, filettatura
sezione: 07 Tecnologia meccanica
norme: [ISO 235, ISO 529, ISO 2857, ISO 965-1, DIN 1412]
parole: [foratura, punta elicoidale, trapano, alesatura, alesatore, sovrametallo, maschiatura, maschio, maschio a rullare, filettatura al tornio, foro profondo, drilling, reaming, tapping, punta da trapano, fare un foro H7, foro preciso, maschio rotto, a quanti giri la punta]
dati: []
verifica: A/C
fonti: [F105, F106, F108, F00]
---
# Foratura, alesatura, filettatura

> In breve: una punta fa IT11–IT13 e Ra 3–12 µm; per H7 serve alesare o barenare. Preforo di un filetto: `python manuale.py vite M8`.

## Punte HSS: avanzamento per giro, mm

| Ø punta mm | 1–2 | 2–3 | 3–4 | 5–6 | 6–7 | 8–10 | 10–12 | 12–14 | 16–18 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|
| acciaio, inox, ghisa | 0,01 | 0,025 | 0,05 | 0,063 | 0,08 | 0,13 | 0,145 | 0,16 | 0,20 | 0,24 |
| alluminio | 0,02 | 0,038 | 0,063 | 0,076 | 0,12 | 0,18 | 0,20 | 0,225 | 0,275 | 0,325 |

Velocità: scheda [taglio](taglio.md). Forza e coppia: `python manuale.py calcola taglio op=foratura materiale=C45 D=10 Vc=25 f=0.15`.

- Angolo di punta: 118° uso generale, 130–140° acciai duri e inox, 90–100° plastiche.
- Fondo cieco: la punta aggiunge 0,3·D con 118°, 0,18·D con 140°.
- Oltre 3·D scarica il truciolo ogni 1–2·D; oltre 8–10·D serve punta a cannone o con fori di refrigerazione.
- Punta oltre 12 mm: prima un foro pilota largo quanto il nocciolo. Su superfici inclinate, prima una spianatura.
- Ottone e plastica: togli la spoglia al tagliente, altrimenti la punta si pianta.

## Alesatura

| Ø foro mm | sovrametallo sul diametro mm (verifica C) |
|---|---|
| fino a 5 | 0,1 |
| 5–10 | 0,15–0,2 |
| 10–20 | 0,2–0,3 |
| 20–30 | 0,3–0,4 |

- Velocità un terzo della foratura, avanzamento 2–3 volte: mai tornare indietro girando al contrario.
- L'alesatore segue il foro: corregge diametro e rugosità (H7, Ra 0,8–1,6 µm), non la posizione. Per la posizione serve barenare.

## Maschiatura

- Preforo per maschio a tagliare: d − P. Dati per ogni filetto con `python manuale.py filetto M8x1`.
- Maschio a rullare (senza truciolo; alluminio, acciaio dolce, inox): preforo più grande, circa d − 0,45·P.

| Filetto | M3 | M4 | M5 | M6 | M8 | M10 | M12 |
|---|---|---|---|---|---|---|---|
| preforo a rullare mm | 2,8 | 3,7 | 4,65 | 5,55 | 7,4 | 9,3 | 11,2 |

- Foro passante: maschio con imbocco corretto (truciolo avanti). Foro cieco: maschio elicoidale (truciolo indietro).
- Profondità utile: 1,5·d in acciaio, 2–2,5·d in alluminio; oltre non aumenta la tenuta. Controllo: `python manuale.py calcola impegno vite=M8 Rm=215`.
- Il maschio rompe se il preforo è stretto: 0,1 mm in più toglie molta coppia e poca resistenza.

## Altri modi di fare un filetto

| Metodo | Quando |
|---|---|
| al tornio, utensile singolo | filetti grandi, coassialità, passi speciali: profondità 0,61·P sul raggio in 5–10 passate a truciolo decrescente |
| fresa a filettare, interpolazione elicoidale | fori ciechi, inox, titanio, pezzi costosi: se rompe non resta nel foro |
| rullatura esterna | grandi serie: +10–20 % di resistenza a fatica, materiale duttile, diametro di partenza circa d2 |
| inserto elicoidale o a caldo | alluminio e plastica che si smontano spesso: [inserti](../09-costruzione-macchine/inserti-filettati.md) |
