---
id: cinematica
en: kinematics
titolo: Cinematica: moti, leggi di moto degli assi, meccanismi, braccio a due aste
sezione: 08 Meccanica
norme: []
parole: [cinematica, velocità, accelerazione, moto rotatorio, velocità angolare, profilo trapezio, legge di moto, polinomio 3-4-5, quadrilatero articolato, Grashof, gradi di libertà, cinematica inversa, jacobiano, Coriolis, tempo di posizionamento, tempo per fare 90 gradi, velocità di un giunto del robot, quanto tempo ci mette, dove arriva la punta del braccio, angoli dei giunti]
dati: []
verifica: A
fonti: [F00, F98, F143]
---
# Cinematica

> In breve: per spostare una corsa s in un tempo T servono almeno v = 1,5·s/T e a = 4,5·s/T² con il profilo a trapezio. Da queste due si sceglie il motore.

## Moti elementari

| Moto | Formule |
|---|---|
| uniforme | s = v·t |
| uniformemente accelerato | v = v₀ + a·t; s = v₀·t + a·t²/2; v² = v₀² + 2·a·s |
| caduta libera | v = √(2·g·h), g = 9,81 m/s² |
| rotatorio | ω = 2·π·n / 60; v = ω·r; accelerazione centripeta ω²·r |
| rotatorio accelerato | ω = ω₀ + α·t; φ = ω₀·t + α·t²/2 |
| armonico | x = A·sin(ω·t); vmax = A·ω; amax = A·ω² |

- 1 giro/min = 6 °/s = 0,1047 rad/s.
- Corpo rigido nel piano: v_B = v_A + ω × AB. Il centro di istantanea rotazione sta all'incrocio delle perpendicolari a due velocità.
- Coriolis: 2·ω·v_rel, quando un pezzo scorre su un altro che ruota.

## Leggi di moto di un asse

Calcolo diretto: `python manuale.py calcola moto corsa=90 tempo=0.5`, oppure con velocità e accelerazione massime `calcola moto corsa=500 v=400 acc=2000`.

vmax = Cv·s/T, amax = Ca·s/T²; s corsa in mm o gradi, T tempo totale.

| Legge | Cv | Ca | Uso |
|---|---|---|---|
| triangolo | 2 | 4 | accelerazione più bassa, urti agli estremi |
| trapezio a tre tempi uguali | 1,5 | 4,5 | passo-passo e assi comuni |
| cubica | 1,5 | 6 | semplice, accelerazione non nulla agli estremi |
| polinomio 3-4-5 | 1,875 | 5,774 | robot: parte e arriva con accelerazione nulla |
| cicloidale | 2 | 6,283 | alta velocità, poche vibrazioni |
| polinomio 4-5-6-7 | 2,188 | 7,513 | anche lo strappo è nullo agli estremi |

- Se s < vmax²/a la velocità massima non si raggiunge: il profilo diventa un triangolo, T = 2·√(s/a). Altrimenti T = s/v + v/a.
- Più assi insieme: calcola T per ogni asse, prendi il più lento e rallenta gli altri sullo stesso T.

## Meccanismi piani

- Gradi di libertà (Grübler): F = 3·(n − 1) − 2·p₁ − p₂, con n membri telaio compreso, p₁ perni e guide, p₂ contatti con rotolamento e strisciamento.
- Quadrilatero articolato (Grashof): un'asta fa il giro completo se corta + lunga ≤ somma delle altre due.

| L'asta più corta è | Meccanismo |
|---|---|
| vicina al telaio | manovella – bilanciere |
| il telaio | doppia manovella |
| la biella, opposta al telaio | doppio bilanciere |

- Angolo di trasmissione tra biella e bilanciere: tienilo tra 40° e 140°, altrimenti il meccanismo si blocca (verifica B).
- Parallelogramma: aste opposte uguali, il piatto resta orizzontale. È il trucco dei bracci che tengono dritta la pinza.
- Manovella e biella: [manovellismo](../09-costruzione-macchine/biella-manovella-volano.md). Camme: [camme](../09-costruzione-macchine/camme-arpionismi.md). Rotismi epicicloidali: [ruote speciali](../09-costruzione-macchine/ruote-speciali.md).

## Braccio a due aste nel piano

Aste L₁ e L₂, angoli θ₁ dall'asse x e θ₂ della seconda asta rispetto alla prima.

- Diretta: x = L₁·cos θ₁ + L₂·cos(θ₁ + θ₂); y = L₁·sin θ₁ + L₂·sin(θ₁ + θ₂).
- Inversa: cos θ₂ = (x² + y² − L₁² − L₂²) / (2·L₁·L₂); θ₁ = atan2(y, x) − atan2(L₂·sin θ₂, L₁ + L₂·cos θ₂). Due soluzioni: gomito su o giù, cioè θ₂ positivo o negativo.
- Punto raggiungibile solo se |L₁ − L₂| ≤ √(x² + y²) ≤ L₁ + L₂. Vicino al braccio disteso (θ₂ = 0) le velocità dei giunti crescono senza limite: è una singolarità.
- Coppie dovute a una forza (Fx, Fy) sulla punta: τ₁ = x·Fy − y·Fx; τ₂ = L₂·(cos(θ₁ + θ₂)·Fy − sin(θ₁ + θ₂)·Fx).

## Esempio

Giunto che fa 90° in 0,5 s: con il trapezio 270 °/s = 45 giri/min e 28,3 rad/s²; con il 3-4-5 337,5 °/s = 56,3 giri/min e 36,3 rad/s².
