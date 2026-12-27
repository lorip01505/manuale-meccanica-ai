---
id: dinamica
en: dynamics
titolo: Dinamica: inerzia, energia, urti, scelta del motore
sezione: 08 Meccanica
norme: []
parole: [dinamica, momento d'inerzia di massa, inerzia, Huygens-Steiner, inerzia ridotta, coppia di accelerazione, energia cinetica, urto, forza centrifuga, scelta del motore, dimensionare motore, passo-passo, servomotore, coppia efficace, rapporto di riduzione, come scelgo il motore, motore per un giunto, quanto motore serve, coppia del motore, motore del gomito, motore della spalla, fermare una massa, inerzia di una puleggia, regolatore centrifugo, regolatore di Watt, macchina a regime, lavoro motore e resistente]
dati: []
verifica: A/B
fonti: [F00, F142, F189]
---
# Dinamica

> In breve: coppia del motore = (coppia statica + J·α) / (i·η) + inerzia del rotore. Controlla poi giri, punta e coppia efficace. Il riduttore riduce l'inerzia del carico con il quadrato del rapporto.

## Leggi

| Traslazione | Rotazione |
|---|---|
| F = m·a | T = J·α |
| lavoro L = F·s | lavoro L = T·φ |
| potenza P = F·v | potenza P = T·ω = T·n / 9,55 (W, N·m, giri/min) |
| energia cinetica m·v² / 2 | energia cinetica J·ω² / 2 |
| quantità di moto F·t = m·Δv | T·t = J·Δω |

Energia potenziale: m·g·h. Molla: k·x² / 2.

## Momenti d'inerzia di massa

Calcolo diretto, con la massa dal materiale: `python manuale.py calcola inerzia tipo=cilindro D=100 L=20 materiale=alluminio distanza=150`.

| Corpo | Asse | J |
|---|---|---|
| cilindro pieno, disco | il proprio | m·D² / 8 |
| cilindro cavo | il proprio | m·(D² + d²) / 8 |
| cilindro, lunghezza L | trasversale nel baricentro | m·(3·D²/4 + L²) / 12 |
| sfera piena | per il centro | m·D² / 10 |
| parallelepipedo a × b × h | parallelo ad h | m·(a² + b²) / 12 |
| asta sottile L | a metà / a un'estremità | m·L² / 12 – m·L² / 3 |
| massa concentrata a distanza r | – | m·r² |

Asse parallelo a distanza e (Steiner): J = J₀ + m·e². In un braccio robotico questo termine è quasi tutto.

## Inerzia riportata al motore

| Trasmissione | J visto dal motore |
|---|---|
| riduttore di rapporto i | J / i² |
| cinghia o cremagliera, puleggia di raggio r, massa m | m·r² |
| vite di passo p (m per giro), massa m | m·(p / (2·π))² |

- Rapporto che accelera di più un'inerzia pura: i = √(J / Jm). Con il peso da vincere e i giri limitati conviene spesso un rapporto più alto.

## Scelta del motore

Calcolo diretto, giunto con massa in fondo al braccio: `python manuale.py calcola motore massa=2 braccio=300 n=30 i=50 tacc=0.2 tempo=0.3 pausa=0.5 Jm=0.05`.

1. Moto: giri e accelerazione del carico, da [cinematica](cinematica.md).
2. Coppia al carico: statica nella posizione peggiore più J·α.
3. Al motore: T = (T_statica + J·α) / (i·η) + Jm·α·i, giri n·i.
4. Coppia efficace sul ciclo: √(Σ Tᵢ²·tᵢ / Σ tᵢ), da confrontare con la coppia nominale.

| Motore | Controlli (verifica B) |
|---|---|
| passo-passo | coppia letta sulla curva pull-out **ai giri richiesti**, mai la coppia di tenuta; margine 1,5–2; J riportato / Jm sotto 10, sotto 5 per NEMA 17 e più piccoli |
| servo, brushless | punta sotto la coppia di picco e coppia efficace sotto la nominale, con il 20 % di margine |
| in corrente continua con spazzole | coppia efficace sotto la nominale: a rotore fermo si scalda in pochi secondi |

Un braccio che regge un peso deve tenerlo anche da spento: freno, vite irreversibile o contrappeso.

## Macchina a regime

- A regime, in ogni ciclo: lavoro del motore = lavoro utile + lavoro perso in attriti. Se il motore dà di più, la macchina accelera.
- Dentro il ciclo la velocità oscilla: la limita il [volano](../09-costruzione-macchine/biella-manovella-volano.md). Quando cambia il carico la tiene il **regolatore**: oggi un encoder e l'azionamento.
- Regolatore centrifugo di Watt: altezza del cono h = g/ω² = 895/n² metri, con n in giri/min: a 60 giri/min 0,25 m, a 300 solo 1 cm. Per questo vale solo a bassi giri.

## Urti e arresti

- Peso che cade da h su un elemento elastico: freccia dinamica = δ·(1 + √(1 + 2·h/δ)), con δ freccia statica. Anche con h = 0 la forza è doppia.
- Arresto di una massa m a velocità v in uno spazio s: forza media m·v² / (2·s). Con una molla la punta è v·√(k·m), circa il doppio della media.
- Forza centrifuga: m·ω²·r. Anello sottile che ruota: σ = ρ·v²; per l'acciaio a 100 m/s fa 78,5 MPa, qualunque sia lo spessore.

## Esempio

Massa 2 kg a 300 mm, giunto a 30 giri/min raggiunti in 0,2 s, riduttore 50:1 con η 0,9: coppia statica 5,88 N·m, J 0,18 kg·m², α 15,7 rad/s². Al motore 1500 giri/min, 0,131 N·m a regime e 0,198 N·m in accelerazione.
