---
id: ingranaggi
en: gears
titolo: Ingranaggi cilindrici: moduli, geometria, forze
sezione: 09 Costruzione di macchine
norme: [ISO 54, ISO 53, ISO 21771-1, ISO 1328-1, ISO 6336-1, ISO 6336-2, ISO 6336-3]
parole: [ingranaggio, modulo, numero di denti, diametro primitivo, interasse, rapporto di trasmissione, dentatura, elicoidale, sottotaglio, angolo di pressione, gear, satelliti, epicicloidale, riduttore, ruota dentata]
dati: []
verifica: A
fonti: [F00, F43]
---
# Ingranaggi cilindrici

> In breve: d = m·z, testa d + 2m, piede d − 2,5m, interasse m·(z1 + z2)/2. Angolo di pressione 20°. Due ruote ingranano solo con lo stesso modulo.

## Moduli unificati ISO 54, mm

| Serie | Moduli |
|---|---|
| I, preferita | 1 – 1,25 – 1,5 – 2 – 2,5 – 3 – 4 – 5 – 6 – 8 – 10 – 12 – 16 – 20 – 25 – 32 – 40 – 50 |
| II | 1,125 – 1,375 – 1,75 – 2,25 – 2,75 – 3,5 – 4,5 – 5,5 – (6,5) – 7 – 9 – 11 – 14 – 18 – 22 – 28 – 36 – 45 |

Sotto 1 mm (0,5 e 0,8 nei piccoli riduttori) ISO 54 non fissa valori: scegli in base alle ruote in commercio.

## Geometria, denti dritti senza correzione

Calcolo diretto: `python manuale.py calcola ingranaggi m=2 z1=18 z2=54 T=10 n=1400`.

| Grandezza | Formula |
|---|---|
| passo | p = π·m |
| diametro primitivo | d = m·z |
| diametro di testa | da = m·(z + 2) |
| diametro di piede | df = m·(z − 2,5) |
| diametro di base | db = d·cos 20° |
| interasse | a = m·(z1 + z2) / 2 |
| rapporto | i = z2 / z1 = n1 / n2 |
| larghezza usuale | b = 8–12·m (verifica C) |

- Senza sottotaglio: z ≥ 17 (2 / sin² 20° = 17,1). Con meno denti serve correzione del profilo.
- Ruota interna: da = m·(z − 2), df = m·(z + 2,5), a = m·(z2 − z1)/2.
- Epicicloidale: z_anello = z_solare + 2·z_satellite; montabile con N satelliti equidistanti se (z_solare + z_anello) / N è intero. Anello fermo, entrata solare: i = 1 + z_anello / z_solare.
- Elicoidali: m_t = m_n / cos β, d = m_t·z.

## Forze sul dente

- Ft = 2·T / d; Fr = Ft · tan 20°. Elicoidali: Fr = Ft · tan 20° / cos β, Fa = Ft · tan β.
- T in N·mm se d è in mm.

## Resistenza

Verifica rapida a flessione e a pitting, con le tensioni limite dei materiali: [resistenza-ingranaggi](resistenza-ingranaggi.md). Quella completa segue ISO 6336. Elicoidali, coniche, viti senza fine e riduttori per robot: [ruote-speciali](ruote-speciali.md). Per ruote stampate in 3D non esistono ammissibili normati: si prova.

Cinghia, catena o ingranaggi: [scelta della trasmissione](scelta-trasmissione.md).
