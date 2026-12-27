---
id: scelta-trasmissione
en: choosing-a-drive
titolo: Quale trasmissione scegliere: ingranaggi, cinghie, catene, viti, riduttori
sezione: 09 Costruzione di macchine
norme: []
parole: [quale trasmissione, scelta della trasmissione, confronto trasmissioni, cinghia o catena, cinghia o ingranaggi, riduttore per robot, gioco angolare, arcmin, cinghia piana, ruote di frizione, rapporto per stadio, riduttore senza gioco, variatore, variatore di velocità, CVT, cambio continuo, velocità variabile, inverter]
dati: []
verifica: B/C
fonti: [F158, F156, F140, F00, F184]
---
# Quale trasmissione scegliere

> In breve: distanza grande e poco rumore, cinghia; urti e sporco, catena; spazio stretto e coppia, ingranaggi; rapporto alto in un giunto di robot, epicicloidale o armonico; moto lineare, vite o cremagliera.

## Confronto (verifica C)

| Trasmissione | Rapporto per stadio | η | v massima, m/s | Gioco |
|---|---|---|---|---|
| ruote cilindriche | 1–8 | 0,96–0,99 | 25–50 | da regolare con l'interasse |
| ruote coniche | 1–5 | 0,96–0,99 | 20–40 | da registrare con spessori |
| vite senza fine | 5–80 | 0,40–0,90 | – | 5–20 arcmin |
| epicicloidale | 3–10 | 0,94–0,97 | – | 1–15 arcmin, precisi sotto 3 |
| armonico | 30–160 | 0,65–0,85 | – | sotto 1 arcmin |
| cicloidale | 10–120 | 0,80–0,93 | – | sotto 1–2 arcmin |
| cinghia dentata | 1–10 | 0,96–0,98 | 40–70 | nessuno, ma elastica |
| cinghia trapezoidale | 1–10 | 0,94–0,97 | 10–50 | slitta: rapporto non esatto |
| cinghia piana | 1–8 | 0,96–0,98 | fino a 100 | slitta |
| catena a rulli | 1–7 | 0,97–0,98 | 3–15 | presente, cresce con l'usura |

1 arcmin su un braccio lungo 500 mm è uno spostamento di 0,15 mm in punta.

## Scegli dal bisogno

| Mi serve | Prima scelta | Perché |
|---|---|---|
| alberi lontani, silenzio, poca manutenzione | [cinghia dentata](cinghie-dentate.md) | niente olio, rapporto esatto |
| motore elettrico e ventola o pompa | [cinghia trapezoidale](cinghie-trapezoidali.md) | assorbe gli urti, protegge slittando |
| coppia alta a bassi giri, ambiente sporco | [catena](catene.md) | robusta, si ripara |
| poco spazio, molta potenza | [ingranaggi](ingranaggi.md) | la più compatta |
| assi a 90° | [coniche o vite senza fine](ruote-speciali.md) | la vite può essere irreversibile |
| giunto di robot, rapporto 50–160 | armonico o cicloidale | gioco quasi nullo |
| giunto economico | epicicloidale più cinghia dentata | la cinghia allontana il motore dal giunto |
| moto lineare preciso | [vite a ricircolo](guide-lineari.md) | rigida, rendimento alto |
| corsa lunga e veloce | cinghia dentata aperta o cremagliera | la vite lunga vibra |

- Il rapporto totale si divide tra gli stadi in modo che il primo, veloce e poco caricato, sia il più grande.
- Metti il gioco e l'elasticità **prima** del rapporto più alto: al carico arrivano divisi per i.

## Variatori

- Meccanici: cinghia larga su pulegge che si aprono e si chiudono, campo di velocità fino a circa 5:1; toroidali fino a 8:1. Slittano: il rapporto non è esatto.
- Oggi la prima scelta è il motore con inverter o servoazionamento e un riduttore fisso: meno pezzi, velocità esatta. A bassi giri controlla che il motore si raffreddi.

## Cinghie piane

Con anima in poliammide o poliestere: macchine veloci e nastri. Allungamento di montaggio 1,5–3 %. La puleggia più grande è bombata, così la cinghia resta al centro (ISO 22, verifica B):

| Ø puleggia | 40–112 | 125–140 | 160–180 | 200–224 | 250–280 | 315–500 |
|---|---|---|---|---|---|---|
| altezza della bombatura | 0,3 | 0,4 | 0,5 | 0,6 | 0,8 | 1,0 |

Larghezza della puleggia: almeno 1,1 volte la cinghia.

## Ruote di frizione

- Forza trasmessa F = μ·N; serve una pressione N alta sui cuscinetti: con gomma su acciaio μ 0,3 (a secco), sicurezza 1,3–1,5.
- Ruota morbida motrice, dura condotta: se slitta si consuma in modo uniforme. Scorrimento 1–3 %.
- Usi: piccole potenze, protezione dal sovraccarico, avanzamento di un filo o di un nastro.
