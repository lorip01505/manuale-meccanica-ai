---
id: perni-rivetti-incollaggi
en: pins-rivets-adhesives
titolo: Perni, rivetti e incollaggi
sezione: 09 Costruzione di macchine
norme: [ISO 2340, ISO 2341, ISO 15977, ISO 15979, ISO 14588, ISO 10123, ISO 4587]
parole: [perno, perni, forcella, rivetto, rivetti, rivetto cieco, ribattino, incollaggio, colla, adesivo strutturale, frenafiletti, loctite, bloccante, rivet, adhesive, incollare due pezzi, incollare tubi, rivettare, doppia sezione, perno a taglio]
dati: [rivetti-iso15977.csv]
verifica: A/C
fonti: [F95, F99, F00]
---
# Perni, rivetti e incollaggi

> In breve: un perno si verifica a pressione, flessione e taglio (quasi sempre comanda la pressione); un rivetto a taglio e a pressione sul foro; una colla lavora bene solo a taglio, mai a pelatura.

## Perno con forcella

Forza F, diametro d, spessore dell'occhio b, spessore di ogni branca c.

| Verifica | Formula |
|---|---|
| pressione nell'occhio | p = F / (d·b) |
| pressione nella forcella | p = F / (2·d·c) |
| taglio su due piani | τ = 2·F / (π·d²) |
| flessione, perno con gioco | σ = 4·F·(b + 2·c) / (π·d³) |

- Perno che ruota sotto carico: p al massimo 5–15 MPa acciaio su acciaio ingrassato, oppure i limiti della [boccola](cuscinetti-radenti.md) (verifica C).
- Perno fermo: p fino a 0,35·Rm del materiale più debole con carico statico, metà con carico alternato (verifica C).
- Perni ISO 2341 con testa, ISO 2340 senza testa: d 3, 4, 5, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 27, 30 mm, tolleranza h11, bloccati con copiglia.
- Occhio: larghezza b = 1,5–1,7·d, diametro esterno 2–2,5·d.

Esempio: F = 5000 N, d = 10, b = 15, c = 7,5: p = 33,3 MPa, τ = 31,8 MPa, σ = 191 MPa.

## Rivetti ciechi ISO 15977, corpo in alluminio e chiodo in acciaio

Forze minime garantite, in N, per un rivetto. L e H sono le classi.

<!-- tabella: rivetti-iso15977.csv | d mm=d_mm; foro min mm=foro_min_mm; foro max mm=foro_max_mm; taglio L=taglio_L_N; trazione L=trazione_L_N; taglio H=taglio_H_N; trazione H=trazione_H_N -->
| d mm | foro min mm | foro max mm | taglio L | trazione L | taglio H | trazione H |
|---|---|---|---|---|---|---|
| 2.4 | 2.5 | 2.6 | 250 | 350 | 350 | 550 |
| 3 | 3.1 | 3.2 | 400 | 550 | 550 | 850 |
| 3.2 | 3.3 | 3.4 | 500 | 700 | 750 | 1100 |
| 4 | 4.1 | 4.2 | 850 | 1200 | 1250 | 1800 |
| 4.8 | 4.9 | 5 | 1200 | 1700 | 1850 | 2600 |
| 5 | 5.1 | 5.2 | 1400 | 2000 | 2150 | 3100 |
| 6 | 6.1 | 6.2 | 2100 | 3000 | 3200 | 4600 |
| 6.4 | 6.5 | 6.6 | 2200 | 3150 | 3400 | 4850 |
<!-- /tabella -->

- Forza di progetto: dividi per 2–2,5 (statico) e verifica la lamiera a pressione: F ≤ d·s·Rm.
- Distanza dal bordo almeno 2·d, passo 3–6·d. Lunghezza: spessore totale più circa 1,2·d, dentro il campo di serraggio del costruttore.
- Alluminio contro acciaio inox bagnati: corrosione galvanica dell'alluminio. Vedi [corrosione](../06-materiali/corrosione-usura.md).

## Incollaggi

| Adesivo (verifica C) | Taglio su acciaio MPa | T max °C | Uso |
|---|---|---|---|
| epossidico bicomponente | 10–28 | 80–120 | metalli, compositi; il più resistente |
| acrilico (MMA) | 14–24 | 80–120 | metalli e plastiche, superfici poco pulite |
| poliuretanico | 7–17 | 80–90 | urti, materiali diversi, giochi grandi |
| cianoacrilato | 7–14 | 80 | piccoli pezzi, veloce, fragile |
| bloccante per accoppiamenti cilindrici | 25–30 | 150 | cuscinetti e boccole con gioco fino a 0,25 mm |

- Giunto a sovrapposizione: τ medio = F / (larghezza·lunghezza). Tieni la tensione di progetto a 1/4–1/5 del valore di tabella.
- Allungare la sovrapposizione serve poco: il carico sta alle estremità. Meglio allargare.
- Spessore della colla 0,05–0,2 mm; sgrassa, carteggia, sgrassa di nuovo. Evita pelatura e strappo con un ripiegamento o un rivetto in testa.
- Coppia di un mozzo incollato: T = τ·π·d²·L / 2 (N·mm). Esempio: d = 20, L = 20, τ = 5 MPa → 62,8 N·m.

## Frenafiletti

| Tipo (verifica C) | Smontaggio | Uso |
|---|---|---|
| debole, viola | a mano | viti piccole fino a M6 |
| medio, blu | con utensili normali | uso generale, M6–M20 |
| forte, rosso o verde | scaldando a 250 °C | permanenti |

Senza ossigeno e su metallo attivo indurisce in ore; su inox e zincato serve un attivatore. Attacca alcune plastiche (ABS, PC): non usarlo su stampe 3D.
