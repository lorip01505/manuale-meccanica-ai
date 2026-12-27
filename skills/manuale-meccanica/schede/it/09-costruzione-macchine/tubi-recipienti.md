---
id: tubi-recipienti
en: pipes-vessels
titolo: Tubi, flange e recipienti in pressione
sezione: 09 Costruzione di macchine
norme: [ISO 4200, EN 10255, EN 1092-1, EN 13480-3, EN 13445-3, ISO 6708, ISO 4126-7]
parole: [tubo, tubi, tubazione, DN, PN, schedula, flangia, PN16, recipiente in pressione, serbatoio, spessore del tubo, PED, velocità nei tubi, pipe, pressure vessel, fondo bombato, DN50, aria compressa, bombola, serbatoio in pressione, flangia per tubo, dilatazione dei tubi, compensatore, giunto di dilatazione, lira di dilatazione, valvola di sicurezza, valvola di sfiato, sovrapressione]
dati: [tubi-acciaio.csv, flange-pn16.csv]
verifica: A/B
fonti: [F19, F92, F101, F00, F182]
---
# Tubi, flange e recipienti in pressione

> In breve: il DN è un nome, non un diametro: DN 50 ha esterno 60,3 mm. Spessore: e = p·De / (2·f·z + p), con p in MPa. Sopra 0,5 bar vale la direttiva PED.

## Tubi di acciaio

<!-- tabella: tubi-acciaio.csv | DN=DN; pollici=NPS_pollici; De mm=De_mm; sch 40 mm=sch40_mm; sch 80 mm=sch80_mm; EN 10255 media mm=media_EN10255_mm -->
| DN | pollici | De mm | sch 40 mm | sch 80 mm | EN 10255 media mm |
|---|---|---|---|---|---|
| DN6 | 1/8 | 10.2 | 1.73 | 2.41 | 2 |
| DN8 | 1/4 | 13.5 | 2.24 | 3.02 | 2.3 |
| DN10 | 3/8 | 17.2 | 2.31 | 3.2 | 2.3 |
| DN15 | 1/2 | 21.3 | 2.77 | 3.73 | 2.6 |
| DN20 | 3/4 | 26.9 | 2.87 | 3.91 | 2.6 |
| DN25 | 1 | 33.7 | 3.38 | 4.55 | 3.2 |
| DN32 | 1-1/4 | 42.4 | 3.56 | 4.85 | 3.2 |
| DN40 | 1-1/2 | 48.3 | 3.68 | 5.08 | 3.2 |
| DN50 | 2 | 60.3 | 3.91 | 5.54 | 3.6 |
| DN65 | 2-1/2 | 76.1 | 5.16 | 7.01 | 3.6 |
| DN80 | 3 | 88.9 | 5.49 | 7.62 | 4 |
| DN100 | 4 | 114.3 | 6.02 | 8.56 | 4.5 |
| DN125 | 5 | 139.7 | 6.55 | 9.53 | 5 |
| DN150 | 6 | 168.3 | 7.11 | 10.97 | – |
| DN200 | 8 | 219.1 | 8.18 | 12.7 | – |
| DN250 | 10 | 273 | 9.27 | 15.09 | – |
| DN300 | 12 | 323.9 | 10.31 | 17.48 | – |
<!-- /tabella -->

- Diametri ISO 4200 / EN 10220. ASME B36.10M differisce di pochi decimi, tranne DN 65 (73,0) e DN 125 (141,3).
- I tubi EN 10255 si filettano gas: vedi [filettature-gas](filettature-gas.md).
- Tubi idraulici di precisione (EN 10305): 6×1, 8×1, 10×1,5, 12×1,5, 16×2, 20×2, 25×3 mm.

## Flange PN 16 (EN 1092-1), mm

<!-- tabella: flange-pn16.csv | DN=DN; tubo De=De_tubo_mm; D=D_mm; K fori=K_mm; foro Ø=foro_mm; viti=n_viti; filetto=vite; spessore piana=s_piana_mm; risalto Ø=risalto_mm -->
| DN | tubo De | D | K fori | foro Ø | viti | filetto | spessore piana | risalto Ø |
|---|---|---|---|---|---|---|---|---|
| DN10 | 17.2 | 90 | 60 | 14 | 4 | M12 | 14 | 40 |
| DN15 | 21.3 | 95 | 65 | 14 | 4 | M12 | 14 | 45 |
| DN20 | 26.9 | 105 | 75 | 14 | 4 | M12 | 14 | 58 |
| DN25 | 33.7 | 115 | 85 | 14 | 4 | M12 | 16 | 68 |
| DN32 | 42.4 | 140 | 100 | 18 | 4 | M16 | 18 | 78 |
| DN40 | 48.3 | 150 | 110 | 18 | 4 | M16 | 18 | 88 |
| DN50 | 60.3 | 165 | 125 | 18 | 4 | M16 | 19 | 102 |
| DN65 | 76.1 | 185 | 145 | 18 | 8 | M16 | 20 | 122 |
| DN80 | 88.9 | 200 | 160 | 18 | 8 | M16 | 20 | 138 |
| DN100 | 114.3 | 220 | 180 | 18 | 8 | M16 | 22 | 158 |
| DN125 | 139.7 | 250 | 210 | 18 | 8 | M16 | 22 | 188 |
| DN150 | 168.3 | 285 | 240 | 22 | 8 | M20 | 24 | 212 |
| DN200 | 219.1 | 340 | 295 | 22 | 12 | M20 | 26 | 268 |
| DN250 | 273 | 405 | 355 | 26 | 12 | M24 | 29 | 320 |
| DN300 | 323.9 | 460 | 410 | 26 | 12 | M24 | 32 | 378 |
<!-- /tabella -->

Fori a cavallo degli assi verticali, mai sugli assi. DN 65 PN 16: esiste anche a 4 fori, ammessa su accordo. Una sola fonte (verifica B): per l'ordine controlla il catalogo.

## Spessore

Calcolo diretto: `python manuale.py calcola tubo pressione=16 D=114.3 s=3.6 Re=235 Rm=360`.

| Caso | Formula (p e f in MPa) |
|---|---|
| tubo o fasciame, da diametro esterno | e = p·De / (2·f·z + p) |
| fasciame, da diametro interno | e = p·Di / (2·f·z − p) |
| sfera | e = p·Di / (4·f·z − p) |
| tensione ammissibile, acciai non austenitici | f = min(Rp0,2 / 1,5; Rm / 2,4) alla temperatura di progetto |
| fondo piano saldato, stima | e = 0,45·Di·√(p / f) |

- z efficienza della saldatura: 1 con controlli completi, 0,85 a campione, 0,7 solo visivo.
- Aggiungi corrosione (1 mm acciaio al carbonio, 0 inox) e tolleranza del tubo (−12,5 % per i tubi senza saldatura).
- Parete spessa (De/Di oltre 1,2): usa Lamé, σ = p·(De² + Di²) / (De² − Di²) al bordo interno.
- La tensione longitudinale è metà di quella circonferenziale: un recipiente si apre lungo la generatrice.

## Velocità consigliate (verifica C)

| Fluido | m/s |
|---|---|
| acqua, aspirazione | 0,5–1,5 |
| acqua, mandata | 1–3 |
| aria compressa | 6–10 |
| vapore saturo | 20–40 |
| olio idraulico, mandata | 3–6 |
| olio idraulico, aspirazione | 0,5–1,2 |

Diametro interno: d = 18,8·√(Q / v), con Q in m³/h, v in m/s, d in mm.

## Dilatazione delle tubazioni

- Acciaio 1,2 mm per metro ogni 100 °C, inox austenitico 1,7. Calcolo: `python manuale.py calcola dilatazione L=10000 dT=100`
- Una curva assorbe la dilatazione se il tratto libero dopo la curva è lungo L = √(3·E·D·ΔL/σ). Acciaio con σ 100 MPa: L = 79·√(D·ΔL).
- Esempio: DN 50 (D 60,3), 10 m, 100 °C: ΔL 12 mm, tratto libero 2,1 m.
- Il compensatore a soffietto spinge sui punti fissi con pressione · area: DN 100 a 10 bar, circa 10 kN. Servono guide e ancoraggi veri.

## Valvola di sicurezza

- Tarata non sopra la pressione massima ammissibile PS; mentre scarica la pressione non deve superare 1,1·PS (PED). Nessun rubinetto tra recipiente e valvola.
- Sezione minima per gas (ISO 4126-7): A = Qm·√(Z·T/M) / (C·p0·Kdr), con A in mm², Qm in kg/h, T in K, M in kg/kmol, p0 in bar assoluti; C = 2,70 per aria.
- Esempio: aria 500 kg/h, PS 10 bar, p0 = 12 bar, 293 K, Kdr 0,7 → 70 mm², passaggio Ø 9,5.
- Solo valvole marcate CE con la portata dichiarata; mai costruirla o ritararla da sé.

## Regole di sicurezza

- PED 2014/68/UE: sopra 0,5 bar relativi. Piccoli volumi e pressioni basse seguono la corretta prassi costruttiva (articolo 4, paragrafo 3), gli altri hanno categoria da I a IV con marcatura CE.
- Prova idraulica: pressione almeno 1,43 volte la massima ammissibile. Mai provare con aria: l'energia accumulata è centinaia di volte più alta.
- Serbatoi stampati in 3D o tubi di plastica incollati non sono recipienti per aria compressa.
