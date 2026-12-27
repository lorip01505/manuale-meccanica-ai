---
id: catena-tolleranze
en: tolerance-stack
titolo: Catena di tolleranze: gioco minimo e massimo di un montaggio
sezione: 05 Disegno e tecniche di progettazione
norme: [ISO 286-1, ISO 14405-1]
parole: [catena di tolleranze, somma delle tolleranze, gioco di montaggio, quota di chiusura, caso peggiore, metodo statistico, RSS, spessore di registro, quanto gioco resta, accumulo di tolleranze, si monta sempre, sommare gli spessori, resta gioco, non si chiude, impilare pezzi]
dati: []
verifica: A
fonti: [F150, F00]
---
# Catena di tolleranze

> In breve: il gioco finale è la somma delle quote con il loro segno; nel caso peggiore le tolleranze si **sommano tutte**, in produzione di serie si sommano i quadrati.

## Calcolo diretto

`python manuale.py calcola catena-tolleranze quote=50±0.1/-20±0.05/-29.8±0.05 minimo=0`

- Ogni quota con il segno: più se allarga il gioco, meno se lo riduce. Separatore «/».
- Tolleranza simmetrica `50±0.1` o `50+-0.1`, con scostamenti `50+0.1-0.05`, con classe ISO `-30h7`.
- Con `minimo` e `massimo` dice se i limiti sono sempre rispettati e, se no, quanti pezzi restano fuori.

## Metodo

1. Scegli il gioco che conta, per esempio tra un anello e il cuscinetto.
2. Parti da una faccia del gioco e percorri i pezzi fino all'altra faccia, una quota per pezzo: è la catena più corta.
3. Segno + nel verso del percorso, − nel verso opposto.
4. Gioco nominale = Σ quote; caso peggiore = nominale ± Σ tᵢ; statistico = centro ± √(Σ tᵢ²), con tᵢ metà campo.
5. Se una quota ha scostamenti non simmetrici, portala prima al valore medio.

## Quale metodo

| Metodo | Quando | Rischio |
|---|---|---|
| caso peggiore | pochi pezzi, prototipi, sicurezza, fino a 3–4 anelli | nessuno, ma tolleranze strette e care |
| statistico | serie, processi centrati, almeno 4 anelli indipendenti | circa 0,3 % fuori, di più se i processi non sono centrati: allora moltiplica per 1,5 |

- L'anello con la tolleranza più larga domina: nel metodo statistico pesa con il quadrato. Stringi quello, non gli altri.

## Se i conti non tornano

- Togli anelli: un pezzo unico al posto di due, lavorazioni nello stesso piazzamento.
- Aggiungi una regolazione: rasamento, distanziale misurato al montaggio, dado e controdado, molla ondulata o a tazza.
- Un solo cuscinetto bloccato, l'altro libero di scorrere: così la catena assiale non chiude mai con forza.
- Ricorda la temperatura: 100 mm di alluminio e acciaio con 40 °C in più differiscono di 0,046 mm, vedi [proprietà fisiche](../06-materiali/proprieta-fisiche.md).
- Anche forma e posizione consumano gioco: planarità e perpendicolarità sono anelli in più.

## Esempio

Sede profonda 50 ± 0,1 con dentro un distanziale 20 ± 0,05 e un cuscinetto con coperchio da 29,8 ± 0,05: gioco nominale 0,2. Caso peggiore 0–0,4; statistico 0,078–0,322. La sede pesa il 67 % della variazione.

Nella stampa 3D FDM usa per ogni quota ± 0,2 mm se non hai misurato la tua macchina (verifica C).
