---
id: controllo-numerico
en: cnc-programming
titolo: Controllo numerico: assi, codici G e M, esempio
sezione: 07 Tecnologia meccanica
norme: [ISO 6983-1, ISO 841, ISO 2806]
parole: [CNC, controllo numerico, G-code, codice G, codici M, assi, zero pezzo, G54, ciclo fisso, G81, compensazione raggio, programmazione, gcode, programma CNC, movimento circolare, G02]
dati: []
verifica: A/B
fonti: [F112, F00]
---
# Controllo numerico

> In breve: G0 rapido, G1 lavoro, G2/G3 archi, G54 zero pezzo, G90 quote assolute. I codici di base sono ISO 6983-1; i cicli cambiano da un controllo all'altro: leggi il manuale della macchina.

## Assi (ISO 841)

- Z è l'asse del mandrino, positivo quando utensile e pezzo si allontanano. X è orizzontale, il più lungo; Y completa la terna destra.
- A, B, C ruotano attorno a X, Y, Z (regola della mano destra).
- Tornio: X è il **diametro** su quasi tutti i controlli, Z l'asse del pezzo.
- Si programma sempre come se si muovesse l'utensile.

## Codici G

| Codice | Funzione |
|---|---|
| G0 | posizionamento rapido |
| G1 | interpolazione lineare con avanzamento F |
| G2, G3 | arco orario, antiorario (centro con I J K o raggio R) |
| G4 | sosta (P in ms o X in s) |
| G17, G18, G19 | piano XY, XZ, YZ |
| G20, G21 | pollici, millimetri (Fanuc; G70, G71 in ISO) |
| G28 | ritorno al punto di riferimento |
| G40, G41, G42 | compensazione raggio: annulla, a sinistra, a destra |
| G43, G49 | compensazione lunghezza: attiva (H), annulla |
| G53, G54–G59 | coordinate macchina, zeri pezzo |
| G80–G89 | cicli fissi: G80 annulla, G81 fora, G83 con scarico, G84 maschia, G85 alesa |
| G90, G91 | quote assolute, incrementali |
| G94, G95 | avanzamento al minuto, al giro |
| G96, G97 | velocità di taglio costante, giri fissi (tornio) |

## Codici M

| Codice | Funzione |
|---|---|
| M0, M1 | arresto, arresto opzionale |
| M3, M4, M5 | mandrino orario, antiorario, fermo |
| M6 | cambio utensile (con T) |
| M8, M9 | refrigerante acceso, spento |
| M30 | fine programma e ritorno all'inizio |

## Esempio: 4 fori Ø6,8 profondi 16 (Fanuc)

```text
O1001 (4 HOLES D6.8)
G21 G17 G40 G49 G80 G90
T1 M6
G54 G0 X10 Y10 S1170 M3
G43 H1 Z50 M8
G99 G81 X10 Y10 Z-18 R2 F140
X50
Y30
X10
G80 M9
G0 Z100 M5
M30
```

S viene da 1000·25 / (π·6,8) = 1170 giri/min, F da 1170·0,12 = 140 mm/min. Z arriva a −18 per contare la punta: 16 + 0,3·6,8 = 18,04.

## Regole che evitano i guai

1. Prima riga di sicurezza: annulla compensazioni e cicli (G40 G49 G80) e fissa le unità.
2. Attiva G41/G42 su un tratto rettilineo più lungo del raggio, mai su un arco.
3. Sul tornio con G96 metti sempre un limite di giri (G50 S… o G92 S…): verso il centro i giri tendono all'infinito.
4. Contornatura concorde (utensile a sinistra del pezzo, G41, mandrino orario): finitura migliore se la macchina non ha gioco.
5. Prova a vuoto con Z rialzato, poi blocco singolo. Un programma scritto da un'AI va sempre simulato prima.
