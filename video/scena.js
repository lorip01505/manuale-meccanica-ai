// Video di presentazione: ogni fotogramma dipende solo dal tempo, quindi la registrazione è ripetibile.
// Anteprima: apri scena.html#en oppure scena.html#it in un browser. Barra spaziatrice: pausa.
"use strict";

const LINGUA = (location.hash.replace("#", "") || "en").slice(0, 2);
const T = window.TESTI[LINGUA];
document.documentElement.lang = LINGUA;
const COMANDO_INSTALLA = "npx skills add lorip01505/mechanical-handbook-ai -g";
const INDIRIZZO = "github.com/lorip01505/mechanical-handbook-ai";
// Risultati di esame/results-2026-12-27.json: giuste a memoria e con il manuale.
const PUNTEGGI = [["Claude Sonnet 5.5, low", 8, 30], ["Gemini 4 Hydrogen, low", 21, 30], ["Gemini 4 Carbon, medium", 24, 30], ["Antigravity default", 25, 30]];

// ---------------------------------------------------------------------------
// Animazioni
// ---------------------------------------------------------------------------

const limita = (x) => Math.min(1, Math.max(0, x));
const morbida = (x) => 1 - Math.pow(1 - x, 3);
const elastica = (x) => 1 + 2.1 * Math.pow(x - 1, 3) + 1.1 * Math.pow(x - 1, 2);

// Attributi di un elemento animato: data-e effetto, data-a inizio (s, dalla scena), data-d durata, data-z uscita.
const EFFETTI = {
  appari: (el, x) => { el.style.opacity = x; },
  su: (el, x) => { el.style.opacity = x; el.style.transform = `translateY(${(1 - morbida(x)) * 34}px)`; },
  destra: (el, x) => { el.style.opacity = x; el.style.transform = `translateX(${(1 - morbida(x)) * 70}px)`; },
  sinistra: (el, x) => { el.style.opacity = x; el.style.transform = `translateX(${-(1 - morbida(x)) * 70}px)`; },
  salta: (el, x) => { el.style.opacity = limita(x * 3); el.style.transform = `${el.dataset.base || ""} scale(${x === 0 ? 0.6 : 0.6 + 0.4 * elastica(x)})`; },
  timbra: (el, x) => { el.style.opacity = limita(x * 2.5); el.style.transform = `rotate(-9deg) scale(${2.2 - 1.2 * morbida(x)})`; },
  traccia: (el, x) => { el.style.strokeDasharray = "1 1"; el.style.strokeDashoffset = 1 - morbida(x); el.style.opacity = x > 0 ? 1 : 0; },
  apri: (el, x) => { el.style.clipPath = `inset(-20px ${(1 - morbida(x)) * 100}% -20px -20px)`; },
  scendi: (el, x) => { el.style.transform = `translateY(${morbida(x) * Number(el.dataset.di)}px)`; el.style.opacity = x > 0 && x < 1 ? 1 : 0; },
  scrivi: (el, x) => {
    if (el.dataset.testo === undefined) el.dataset.testo = el.textContent;
    const testo = el.dataset.testo;
    el.textContent = testo.slice(0, Math.round(testo.length * x));
  },
  conta: (el, x) => {
    const valore = Math.round(morbida(x) * Number(el.dataset.fino));
    el.textContent = valore.toLocaleString(LINGUA === "it" ? "it-IT" : "en-US", { useGrouping: "always" });
  },
  allarga: (el, x) => { el.style.width = `${morbida(x) * Number(el.dataset.largo)}px`; },
};

const e = (effetto, inizio, durata = 0.5, uscita = "") => `data-e="${effetto}" data-a="${inizio}" data-d="${durata}"${uscita === "" ? "" : ` data-z="${uscita}"`}`;
const didascalie = (voci) => voci.map(([inizio, fine, testo]) => `<div class="didascalia" ${e("su", inizio, 0.45, fine)}>${testo}</div>`).join("");

// ---------------------------------------------------------------------------
// Disegni
// ---------------------------------------------------------------------------

/** Vite M14 sopra una piastra in sezione con il foro passante, in scala 13 px/mm. */
function vitePiastra({ inizio, quota, correzione, tCorrezione, colore }) {
  const mm = 13, cx = 330, testa = 60, alta = 8.8 * mm, larga = 23.4 * mm, gambo = 14 * mm, lungo = 18 * mm, py = 470, spessore = 112, foro = 15.5 * mm;
  // Filetto disegnato come vuole ISO 6410-1: cresta grossa, fondo sottile, linea grossa dove finisce.
  const fondo = gambo / 2 - 1.23 * mm, yf = testa + alta + 62;
  const filetti = `<path d="M${cx - fondo} ${yf}V${testa + alta + lungo + 14}M${cx + fondo} ${yf}V${testa + alta + lungo + 14}" stroke="#12304d" stroke-width="2"/>
    <path d="M${cx - gambo / 2} ${yf}H${cx + gambo / 2}M${cx - gambo / 2} ${testa + alta + lungo}H${cx + gambo / 2}" stroke="#12304d" stroke-width="4.5"/>`;
  const linea = 'stroke="#12304d" stroke-width="4.5" stroke-linejoin="round" fill="#fff"';
  const sx = cx - foro / 2, dx = cx + foro / 2, yq = py + spessore + 74;
  return `
    <g ${e("su", inizio, 0.6)}>
      <path d="M${cx - larga / 2} ${testa + 14}Q${cx} ${testa - 10} ${cx + larga / 2} ${testa + 14}V${testa + alta}H${cx - larga / 2}Z" ${linea}/>
      <path d="M${cx - larga / 4} ${testa + 4}V${testa + alta}M${cx + larga / 4} ${testa + 4}V${testa + alta}" stroke="#12304d" stroke-width="3"/>
      <path d="M${cx - gambo / 2} ${testa + alta}V${testa + alta + lungo}L${cx - gambo / 2 + 16} ${testa + alta + lungo + 18}H${cx + gambo / 2 - 16}L${cx + gambo / 2} ${testa + alta + lungo}V${testa + alta}Z" ${linea}/>
      ${filetti}
    </g>
    <g ${e("su", inizio + 0.25, 0.6)}>
      <rect x="40" y="${py}" width="${sx - 40}" height="${spessore}" fill="url(#tratteggio)" stroke="#12304d" stroke-width="4.5"/>
      <rect x="${dx}" y="${py}" width="${620 - dx}" height="${spessore}" fill="url(#tratteggio)" stroke="#12304d" stroke-width="4.5"/>
      <path d="M${sx} ${py}H${dx}M${sx} ${py + spessore}H${dx}" stroke="#12304d" stroke-width="3"/>
    </g>
    <path d="M${cx} 18V${py + spessore + 40}" stroke="#5b7083" stroke-width="2.5" stroke-dasharray="30 9 6 9" ${e("appari", inizio + 0.5, 0.5)}/>
    <g ${e("appari", inizio + 0.8, 0.5)}>
      <path d="M${sx} ${py + spessore + 8}V${yq + 14}M${dx} ${py + spessore + 8}V${yq + 14}" stroke="${colore}" stroke-width="2.5"/>
      <path d="M${sx} ${yq}H${dx}" stroke="${colore}" stroke-width="3" marker-start="url(#freccia)" marker-end="url(#freccia)"/>
    </g>
    <text x="${dx + 26}" y="${yq + 17}" font-size="52" font-weight="600" fill="${colore}" ${e("appari", inizio + 1, 0.4)}>${quota}</text>
    ${correzione ? `
      <path pathLength="1" d="M${dx + 16} ${yq + 6}L${dx + 128} ${yq - 8}" stroke="#d23f3f" stroke-width="7" stroke-linecap="round" fill="none" ${e("traccia", tCorrezione, 0.35)}/>
      <text x="${dx + 26}" y="${yq + 82}" font-size="58" font-weight="700" fill="#d23f3f" ${e("su", tCorrezione + 0.35, 0.4)}>${correzione}</text>` : ""}`;
}

/** Campi di tolleranza di Ø25 H7/g6 in scala: 11 px per µm. */
function campiTolleranza(inizio) {
  const s = 11, zero = 330, x1 = 92, x2 = 262, largo = 128;
  const y = (micrometri) => zero - micrometri * s;
  const quota = (x, a, b, testo, t, lato) => `
    <g ${e("appari", t, 0.4)}>
      <path d="M${x} ${y(a)}V${y(b)}" stroke="#12304d" stroke-width="3" marker-start="url(#freccia)" marker-end="url(#freccia)"/>
      <text x="${x + (lato === "sx" ? -12 : 14)}" y="${(y(a) + y(b)) / 2 + 10}" font-size="28" text-anchor="${lato === "sx" ? "end" : "start"}" fill="#12304d">${testo}</text>
    </g>`;
  const limite = (x, micrometri, testo, t, ancora) => `<text x="${x}" y="${y(micrometri) + 9}" font-size="27" text-anchor="${ancora}" fill="#5b7083" ${e("appari", t, 0.4)}>${testo}</text>`;
  return `
    <path d="M20 ${zero}H510" stroke="#12304d" stroke-width="3" ${e("appari", inizio, 0.4)}/>
    <text x="512" y="${zero - 14}" text-anchor="end" font-size="27" fill="#5b7083" ${e("appari", inizio, 0.4)}>${T.linea_zero}</text>
    <g ${e("su", inizio + 0.3, 0.5)}>
      <rect x="${x1}" y="${y(21)}" width="${largo}" height="${21 * s}" fill="url(#tratteggioVerde)" stroke="#2a8f62" stroke-width="4"/>
      <text x="${x1 + largo / 2}" y="${y(21) - 18}" text-anchor="middle" font-size="31" font-weight="600" fill="#2a8f62">${T.zona_foro}</text>
    </g>
    <g ${e("su", inizio + 0.7, 0.5)}>
      <rect x="${x2}" y="${y(-7)}" width="${largo}" height="${13 * s}" fill="url(#tratteggioBlu)" stroke="#2f78b7" stroke-width="4"/>
      <text x="${x2 + largo / 2}" y="${y(-20) + 42}" text-anchor="middle" font-size="31" font-weight="600" fill="#2f78b7">${T.zona_albero}</text>
    </g>
    ${limite(x1 - 12, 21, "+21", inizio + 0.6, "end")}${limite(x1 - 12, 0, "0", inizio + 0.6, "end")}
    ${limite(x2 + largo + 12, -7, "−7", inizio + 1, "start")}${limite(x2 + largo + 12, -20, "−20", inizio + 1, "start")}
    ${quota(x2 + 34, 0, -7, "", inizio + 1.5, "dx")}
    <text x="${x2 + 58}" y="${y(-3.5) + 10}" font-size="28" fill="#12304d" ${e("appari", inizio + 1.5, 0.4)}>${T.gioco_min}</text>
    ${quota(x1 + largo + 20, 21, -20, "", inizio + 1.9, "dx")}
    <text x="${x1 + largo + 36}" y="${y(12)}" font-size="28" fill="#12304d" ${e("appari", inizio + 1.9, 0.4)}>${T.gioco_max}</text>`;
}

/** Supporto per 6204 in sezione, quote prese da «cad sede-cuscinetto 6204, foro-vite M5». Scala 7,4 px/mm. */
function supporto(inizio) {
  const s = 7.4, cy = 392, x0 = 330;
  const spalla = 4 * s, largo = 14 * s, gola = 1.85 * s, bordo = 3.8 * s, tutto = spalla + largo + gola + bordo;
  const r = (diametro) => (diametro / 2) * s, meta = 40 * s, vite = 30 * s;
  const n = (testo) => (LINGUA === "it" ? testo.replace(/\./g, ",") : testo);
  const grosso = 'stroke="#12304d" stroke-width="4" stroke-linejoin="round"';
  // Metà superiore del pezzo, con la lamatura della vite a sinistra; sotto è specchiata.
  const mezza = (v) => {
    const y = (d) => cy - v * d;
    const xs = x0 + spalla, xg = xs + largo, xf = xg + gola, xe = x0 + tutto, lam = 5.4 * s;
    const sopra = `M${x0} ${y(meta)}H${xe}V${y(vite + r(5.5))}H${x0 + lam}V${y(vite + r(10))}H${x0}Z`;
    const sotto = `M${x0} ${y(vite - r(10))}H${x0 + lam}V${y(vite - r(5.5))}H${xe}V${y(r(47))}H${xf}V${y(r(49.5))}H${xg}V${y(r(47))}H${xs}V${y(r(40))}H${x0}Z`;
    return `<path d="${sopra}${sotto}" fill="url(#tratteggio)" ${grosso}/>
      <path d="M${x0} ${y(vite + r(10))}V${y(vite - r(10))}M${x0 + lam} ${y(vite + r(5.5))}V${y(vite - r(5.5))}M${xe} ${y(vite + r(5.5))}V${y(vite - r(5.5))}" stroke="#12304d" stroke-width="2.5"/>
      <path d="M${x0 - 26} ${y(vite)}H${xe + 26}" stroke="#5b7083" stroke-width="2.2" stroke-dasharray="24 7 5 7"/>`;
  };
  const xs = x0 + spalla, xe = x0 + tutto;
  const cuscinetto = [1, -1].map((v) => {
    const alto = (d) => cy - v * r(d), da = Math.min(alto(47), alto(39.6)), db = Math.min(alto(27.4), alto(20));
    return `<rect x="${xs + 1}" y="${da}" width="${largo - 2}" height="${r(47) - r(39.6)}" rx="5" fill="url(#tratteggioBlu)" stroke="#2f78b7" stroke-width="3.5"/>
      <rect x="${xs + 1}" y="${db}" width="${largo - 2}" height="${r(27.4) - r(20)}" rx="5" fill="url(#tratteggioBlu)" stroke="#2f78b7" stroke-width="3.5"/>
      <circle cx="${xs + largo / 2}" cy="${cy - v * r(33.5)}" r="${3.95 * s}" fill="#fff" stroke="#2f78b7" stroke-width="3.5"/>`;
  }).join("");
  const seeger = [1, -1].map((v) => `<rect x="${xs + largo + 1}" y="${Math.min(cy - v * r(49.5), cy - v * r(42.5))}" width="${1.75 * s}" height="${r(49.5) - r(42.5)}" fill="#ff9f1c" stroke="#b86c00" stroke-width="2.5"/>`).join("");
  const testo = (x, y, t, contenuto, ancora = "start", colore = "#2a8f62") => `<text x="${x}" y="${y}" font-size="33" font-weight="600" text-anchor="${ancora}" fill="${colore}" ${e("su", t, 0.35)}>${n(contenuto)}</text>`;
  const verticale = (x, d, t, contenuto, y) => `
    <g ${e("appari", t, 0.35)}><path d="M${xe - 4} ${cy - r(d)}H${x + 12}M${xe - 4} ${cy + r(d)}H${x + 12}" stroke="#2a8f62" stroke-width="2"/>
      <path d="M${x} ${cy - r(d)}V${cy + r(d)}" stroke="#2a8f62" stroke-width="3" marker-start="url(#freccia)" marker-end="url(#freccia)"/></g>
    ${testo(x + 16, y, t, contenuto)}`;
  const orizzontale = (xa, xb, y, da, t, contenuto, ancora, xt) => `
    <g ${e("appari", t, 0.35)}><path d="M${xa} ${da}V${y - 12}M${xb} ${da}V${y - 12}" stroke="#2a8f62" stroke-width="2"/>
      <path d="M${xa} ${y}H${xb}" stroke="#2a8f62" stroke-width="3" ${xb - xa > 60 ? 'marker-start="url(#freccia)" marker-end="url(#freccia)"' : ""}/></g>
    ${testo(xt, y - 12, t, contenuto, ancora)}`;
  const richiamo = (x1, y1, x2, y2, t, righe, ancora) => `
    <path pathLength="1" d="M${x1} ${y1}L${x2} ${y2}" stroke="#2a8f62" stroke-width="3" fill="none" ${e("traccia", t, 0.3)}/>
    ${righe.map((voce, i) => testo(x2 + (ancora === "end" ? -10 : 10), y2 + 10 + i * 40, t + 0.1 * i, voce, ancora)).join("")}`;
  const q = inizio + 2.4;
  return `
    <g ${e("su", inizio, 0.6)}>${mezza(1)}${mezza(-1)}</g>
    <path d="M${x0 - 60} ${cy}H${xe + 60}" stroke="#5b7083" stroke-width="2.4" stroke-dasharray="30 9 6 9" ${e("appari", inizio + 0.4, 0.4)}/>
    <g ${e("destra", inizio + 0.9, 0.6)}>${cuscinetto}</g>
    <g ${e("destra", inizio + 1.5, 0.5)}>${seeger}</g>
    ${verticale(xe + 62, 47, q, "Ø47 H7", cy - 16)}
    ${testo(xe + 78, cy + 26, q + 0.1, "+0.025 / 0")}
    ${richiamo(xs + largo + gola / 2, cy - r(49), xe + 72, cy - r(49.5) - 66, q + 0.6, ["Ø49.5 × 1.85"], "start")}
    ${richiamo(x0 + 6, cy - vite - r(10) + 6, x0 - 70, cy - meta - 8, q + 1.2, ["Ø10 × 5.4", "Ø5.5"], "end")}
    ${orizzontale(xs, xs + largo, cy + meta + 62, cy + meta + 6, q + 1.8, "14", "middle", xs + largo / 2 - 1)}
    ${richiamo(x0 + 3, cy + r(40), x0 - 70, cy + r(40) - 40, q + 2.4, ["Ø40"], "end")}
    ${testo(x0 - 80, cy + r(40) + 10, q + 2.5, LINGUA === "it" ? "max Ø41,4" : "max Ø41.4", "end", "#5b7083")}`;
}

// ---------------------------------------------------------------------------
// Scene
// ---------------------------------------------------------------------------

const SCENE = [
  {
    inizio: 0, fine: 3.6,
    html: () => `
      <svg class="p" style="left:835px;top:150px" width="250" height="250" viewBox="0 0 512 512"><use href="#marchio"/></svg>
      <div class="p" style="left:0;width:1920px;top:446px;text-align:center;font-size:122px;font-weight:700;letter-spacing:-2px">${T.titolo}</div>
      <div class="p" style="left:260px;width:1400px;top:616px;text-align:center;font-size:48px;line-height:1.25;color:var(--tenue);text-wrap:balance">${T.sottotitolo}</div>
      <div class="p" style="left:84px;top:962px;font-size:32px;color:var(--tenue)">${T.minuto}</div>`,
  },
  {
    inizio: 3.6, fine: 13.4,
    html: () => `
      <div class="bolla mia" style="left:330px;top:150px;width:800px;font-size:39px" ${e("su", 0.3)}>${T.domanda}</div>
      <div class="bolla sua" style="left:84px;top:392px;width:860px;font-size:44px" ${e("su", 2.0)}>${T.risposta}</div>
      <div class="p" style="left:98px;top:640px;width:880px;font-size:27px;color:var(--tenue)" ${e("appari", 2.8)}>${T.nota_risposta}</div>
      <svg class="p" style="left:1190px;top:88px" width="650" height="800" viewBox="0 0 650 800">
        ${vitePiastra({ inizio: 0.5, quota: "Ø15", correzione: "Ø15.5".replace(".", LINGUA === "it" ? "," : "."), tCorrezione: 5.6, colore: "#12304d" })}
      </svg>
      <div class="p" style="left:98px;top:720px;font-size:38px;font-weight:600;color:var(--rosso)" ${e("su", 6.1)}>✗ &nbsp;${T.foro}</div>
      ${didascalie([[0.6, 5.3, T.problema_1], [5.5, 99, T.problema_2]])}`,
  },
  {
    inizio: 13.4, fine: 28,
    html: () => {
      const riga = (testo, t) => `<div ${e("appari", t, 0.12)}>${testo}</div>`;
      return `
      <div class="terminale" style="left:84px;top:104px;width:1224px;height:730px" ${e("su", 0)}>
        <div class="barra"><i></i><i></i><i></i></div>
        <div class="corpo"><div class="comando"><span ${e("scrivi", 0.7, 1.3)}>${T.comando_1}</span></div>${T.uscita_1.map((testo, i) => riga(testo, 2.2 + i * 0.13)).join("")}<div style="height:26px"></div><div class="comando" ${e("appari", 7.2, 0.1)}><span ${e("scrivi", 7.3, 0.9)}>${T.comando_2}</span></div>${T.uscita_2.map((testo, i) => riga(testo, 8.5 + i * 0.13)).join("")}</div>
      </div>
      <svg class="p" style="left:1330px;top:100px" width="520" height="740" viewBox="0 0 650 800" ${e("appari", 2.4, 0.4, 7.2)}>
        ${vitePiastra({ inizio: 2.4, quota: LINGUA === "it" ? "Ø15,5" : "Ø15.5", colore: "#2a8f62" })}
      </svg>
      <svg class="p" style="left:1330px;top:150px" width="530" height="640" viewBox="0 0 530 640" ${e("appari", 8.4, 0.4)}>${campiTolleranza(8.5)}</svg>
      ${didascalie([[0.4, 6.9, T.cerca_1], [7.2, 99, T.cerca_2]])}`;
    },
  },
  {
    inizio: 28, fine: 40.4,
    html: () => {
      const riga = (nome, valore, t) => `<div ${e("appari", t, 0.15)}>  ${nome} = <mark>${valore}</mark></div>`;
      const n = LINGUA === "it";
      const quote = [
        [n ? "sede diametro" : "housing diameter", "47 H7 +0.025 / 0"], [n ? "cuscinetto larghezza" : "bearing width", "14"], [n ? "spallamento sede foro max" : "housing shoulder bore max", "41.4"],
        [n ? "anello nella sede gola diametro" : "circlip in housing groove diameter", "49.5 +0.250 / 0"], [n ? "anello nella sede gola larghezza min" : "circlip in housing groove width min", "1.85"],
        [n ? "foro passante" : "clearance hole", "5.5 (5.3–5.8)"], [n ? "lamatura diametro" : "counterbore diameter", "10 (≥ 9)"], [n ? "lamatura profondità" : "counterbore depth", "5.4 (≥ 5)"],
      ];
      return `
      <div class="bolla mia" style="left:84px;top:104px;width:930px;font-size:37px" ${e("su", 0.1)}>${T.richiesta_pezzo}</div>
      <div class="terminale" style="left:84px;top:290px;width:1010px;height:552px" ${e("su", 1.0)}>
        <div class="barra"><i></i><i></i><i></i></div>
        <div class="corpo" style="font-size:25.5px;line-height:1.62"><div class="comando"><span ${e("scrivi", 1.4, 1.2)}>${T.comando_cad}</span></div>${quote.map(([nome, valore], i) => riga(nome, valore, 2.8 + i * 0.12)).join("")}<div ${e("appari", 3.9, 0.15)}>  … ISO 15, ISO 286-2, DIN 472, ISO 273, ISO 4762</div></div>
      </div>
      <svg class="p" style="left:1078px;top:76px" width="760" height="790" viewBox="0 0 760 790">${supporto(3.0)}</svg>
      ${didascalie([[0.3, 6.6, T.progetta_1], [6.9, 99, T.progetta_2]])}`;
    },
  },
  {
    inizio: 40.4, fine: 54,
    html: () => {
      const y = (i) => 250 + i * 192;
      const righe = T.righe_bozza.map(([prima, sbagliato, giusto], i) => {
        const t = 7.0 + i * 0.75;
        return `
          <div class="p" style="left:150px;top:${y(i) + 20}px;font-size:38px;white-space:nowrap" ${e("appari", 0.5 + i * 0.25)}>${prima}<span style="position:relative;display:inline-block">${sbagliato}
            <span style="position:absolute;left:-4px;right:-4px;top:50%;height:6px;border-radius:3px;background:var(--rosso)" ${e("apri", t, 0.3)}></span></span></div>
          <div class="p" style="left:150px;top:${y(i) + 80}px;font-size:42px;font-weight:700;color:var(--verde);white-space:nowrap" ${e("su", t + 0.3, 0.35)}>✓ ${giusto}</div>`;
      }).join("");
      const esiti = T.esiti.map(([livello, testo], i) => `
          <div class="scheda" style="left:1010px;top:${y(i) + 4}px;width:826px;height:140px;border-left-color:${i < 2 ? "var(--rosso)" : "var(--giallo)"}" ${e("destra", 3.9 + i * 0.62, 0.45)}>
            <span class="etichetta ${livello}">${livello}</span><div class="mono" style="font-size:29px;margin-top:14px;white-space:nowrap">${testo}</div></div>`).join("");
      return `
      <div class="terminale" style="left:84px;top:96px;width:1752px;height:96px" ${e("su", 2.0, 0.4)}><div class="corpo" style="padding:24px 32px;font-size:31px"><span class="comando"><span ${e("scrivi", 2.3, 0.9)}>${T.comando_3}</span></span></div></div>
      <div class="foglio" style="left:84px;top:226px;width:890px;height:618px" ${e("su", 0.1)}></div>
      <div class="p" style="left:112px;top:240px;font-size:24px;color:var(--tenue)" ${e("appari", 0.4)}></div>
      ${righe}
      <div class="p" style="left:84px;top:236px;width:890px;height:5px;background:var(--arancio);box-shadow:0 0 26px 7px rgba(255,159,28,0.5)" data-di="596" ${e("scendi", 3.5, 2.2)}></div>
      ${esiti}
      <div class="p" style="left:606px;top:704px"><div style="border:7px solid var(--verde);color:var(--verde);border-radius:14px;padding:10px 24px 6px;font-size:54px;font-weight:700;letter-spacing:2px;background:rgba(247,245,239,0.94)" ${e("timbra", 9.9, 0.35)}>${T.timbro}</div></div>
      ${didascalie([[0.3, 6.7, T.controllo_1], [7.0, 99, T.controllo_2]])}`;
    },
  },
  {
    inizio: 54, fine: 64.2,
    html: () => {
      const colori = ["var(--giallo)", "var(--rosso)", "var(--inchiostro)"];
      const casi = T.casi.map(([norma, stato, oggi], i) => `
        <div class="scheda" style="left:1150px;top:${372 + i * 160}px;width:686px;height:138px;border-left-color:${colori[i]}" ${e("destra", 3.4 + i * 0.75, 0.45)}>
          <div style="font-size:39px;font-weight:700">${norma} <span style="font-weight:600;font-size:31px;color:${colori[i]};margin-left:10px">${stato}</span></div>
          <div style="font-size:33px;margin-top:9px;color:var(--tenue)">${oggi}</div></div>`).join("");
      const numero = (n) => n.toLocaleString(LINGUA === "it" ? "it-IT" : "en-US", { useGrouping: "always" });
      return `
      <canvas id="quadratini" class="p" style="left:84px;top:104px" width="1000" height="668"></canvas>
      <div class="p" style="left:84px;top:796px;font-size:29px;color:var(--tenue)" ${e("appari", 2.6)}>
        <span style="color:var(--azzurro)">■</span> ${numero(REGISTRO.vigenti)} ${T.vigenti} &nbsp;&nbsp; <span style="color:#c3ccd3">■</span> ${numero(REGISTRO.quante - REGISTRO.vigenti)} ${T.ritirate} &nbsp;&nbsp; ${T.un_quadratino}</div>
      <div class="p" style="left:1150px;top:92px;font-size:158px;font-weight:700;line-height:1;letter-spacing:-3px" data-fino="${REGISTRO.quante}" ${e("conta", 0.2, 2.6)}>0</div>
      <div class="p" style="left:1158px;top:264px;font-size:46px;color:var(--tenue)" ${e("appari", 0.4)}>${T.norme}</div>
      ${casi}
      ${didascalie([[0.3, 5.9, T.registro_1], [6.2, 99, T.registro_2]])}`;
    },
    disegna: (t) => disegnaQuadratini(limita((t - 0.2) / 2.6)),
  },
  {
    inizio: 64.2, fine: 73,
    html: () => {
      const scala = 1120 / 30, sinistra = 560;
      const gruppi = PUNTEGGI.map(([nome, prima, dopo], i) => {
        const y = 262 + i * 134, t = 0.7 + i * 0.35;
        const barra = (alto, voti, inizio, colore) => `
          <div class="p" style="left:${sinistra}px;top:${alto}px;height:42px;border-radius:6px;background:${colore}" data-largo="${voti * scala}" ${e("allarga", inizio, 0.9)}></div>
          <div class="p" style="left:${sinistra + voti * scala + 18}px;top:${alto - 5}px;font-size:42px;font-weight:700" ${e("appari", inizio + 0.8, 0.3)}>${voti}</div>`;
        return `
          <div class="p" style="left:84px;top:${y + 25}px;width:448px;text-align:right;font-size:33px;font-weight:600;white-space:nowrap" ${e("appari", t)}>${nome}</div>
          ${barra(y, prima, t + 0.1, "#9fb0bf")}${barra(y + 48, dopo, t + 1.1, "var(--arancio)")}`;
      }).join("");
      const voce = (colore, testo) => `<span style="display:inline-block;width:34px;height:26px;border-radius:5px;background:${colore};vertical-align:-3px;margin-right:12px"></span>${testo}`;
      return `
      <div class="p" style="left:84px;top:96px;font-size:62px;font-weight:700" ${e("su", 0.1)}>${T.esame}</div>
      <div class="p" style="left:84px;top:180px;font-size:33px;color:var(--tenue);display:flex;gap:54px" ${e("appari", 0.4)}><div>${voce("#9fb0bf", T.a_memoria)}</div><div>${voce("var(--arancio)", T.con_manuale)}</div></div>
      ${gruppi}
      <div class="p" style="left:84px;top:816px;font-size:27px;color:var(--tenue)" ${e("appari", 3.0)}>${T.nota_misura}</div>
      ${didascalie([[0.3, 4.4, T.misura_1], [4.7, 99, T.misura_2]])}`;
    },
  },
  {
    inizio: 73, fine: 81.8, resta: true,
    html: () => `
      <svg class="p" style="left:84px;top:104px" width="150" height="150" viewBox="0 0 512 512" ${e("appari", 0)}><use href="#marchio"/></svg>
      <div class="p" style="left:268px;top:112px;font-size:84px;font-weight:700;letter-spacing:-1px" ${e("su", 0.1)}>${T.installa}</div>
      <div class="p" style="left:272px;top:214px;font-size:34px;color:var(--tenue)" ${e("appari", 0.4)}>${INDIRIZZO}</div>
      <div class="terminale" style="left:84px;top:300px;width:1752px;height:122px" ${e("su", 0.6)}><div class="corpo" style="padding:28px 40px;font-size:42px"><span class="comando"><span ${e("scrivi", 1.0, 1.2)}>${COMANDO_INSTALLA}</span></span></div></div>
      <div class="p" style="left:84px;top:470px;display:flex;gap:24px">${T.programmi.map((nome, i) => `<div style="border:3px solid var(--inchiostro);border-radius:50px;padding:15px 36px 12px;font-size:38px;font-weight:600;background:#fff" ${e("salta", 2.3 + i * 0.18, 0.45)}>${nome}</div>`).join("")}</div>
      <div class="p" style="left:84px;top:606px;width:1752px;font-size:38px;line-height:1.5;color:var(--tenue)" ${e("su", 3.3, 0.6)}>${T.argomenti}</div>
      <div class="p" style="left:84px;top:762px;display:flex;gap:56px;font-size:36px;font-weight:600">${T.numeri.map((voce, i) => `<div ${e("su", 4.0 + i * 0.15, 0.4)}><span style="color:var(--azzurro)">${voce[0]}</span> ${voce[1]}</div>`).join("")}</div>
      ${didascalie([[3.9, 99, T.libero]])}`,
  },
];
const DURATA = SCENE[SCENE.length - 1].fine;
const PASSAGGIO = 0.45;

// ---------------------------------------------------------------------------
// Quadratini delle norme ISO
// ---------------------------------------------------------------------------

let bit = null;
function disegnaQuadratini(quota) {
  const tela = document.getElementById("quadratini");
  if (!bit) bit = Uint8Array.from(atob(REGISTRO.bit), (c) => c.charCodeAt(0));
  const colonne = 223, passo = tela.width / colonne, lato = passo - 1.1, contesto = tela.getContext("2d");
  contesto.clearRect(0, 0, tela.width, tela.height);
  const fino = Math.round(REGISTRO.quante * morbida(quota));
  for (const [stato, colore] of [[1, "#2f78b7"], [0, "#c3ccd3"]]) {
    contesto.fillStyle = colore;
    for (let i = 0; i < fino; i += 1) {
      if (((bit[i >> 3] >> (7 - (i & 7))) & 1) === stato) contesto.fillRect((i % colonne) * passo, Math.floor(i / colonne) * passo, lato, lato);
    }
  }
}

// ---------------------------------------------------------------------------
// Montaggio
// ---------------------------------------------------------------------------

function cornice() {
  const numeri = [1, 2, 3, 4, 5, 6, 7, 8], lettere = ["A", "B", "C", "D", "E", "F"];
  const cx = (i) => 48 + (1824 / 8) * (i + 0.5), cy = (i) => 48 + (984 / 6) * (i + 0.5);
  let testo = '<rect x="18" y="18" width="1884" height="1044" stroke="#12304d" stroke-width="2"/><rect x="48" y="48" width="1824" height="984" stroke="#12304d" stroke-width="4"/>';
  numeri.forEach((n, i) => {
    testo += `<text x="${cx(i)}" y="40" font-size="19" text-anchor="middle" fill="#5b7083">${n}</text><text x="${cx(i)}" y="1054" font-size="19" text-anchor="middle" fill="#5b7083">${n}</text>`;
    if (i) testo += `<path d="M${48 + 228 * i} 18V48M${48 + 228 * i} 1032V1062" stroke="#12304d" stroke-width="2"/>`;
  });
  lettere.forEach((n, i) => {
    testo += `<text x="33" y="${cy(i) + 7}" font-size="19" text-anchor="middle" fill="#5b7083">${n}</text><text x="1887" y="${cy(i) + 7}" font-size="19" text-anchor="middle" fill="#5b7083">${n}</text>`;
    if (i) testo += `<path d="M18 ${48 + 164 * i}H48M1872 ${48 + 164 * i}H1902" stroke="#12304d" stroke-width="2"/>`;
  });
  document.getElementById("cornice").innerHTML = testo;
}

function monta() {
  cornice();
  document.getElementById("c-titolo").textContent = T.titolo.toUpperCase();
  document.getElementById("c-tavola").textContent = T.tavola;
  const palco = document.getElementById("palco");
  SCENE.forEach((scena) => {
    scena.nodo = document.createElement("section");
    scena.nodo.innerHTML = scena.html();
    palco.appendChild(scena.nodo);
    scena.animati = [...scena.nodo.querySelectorAll("[data-e]")];
  });
}

window.disegna = (t) => {
  let attiva = 0;
  SCENE.forEach((scena, indice) => {
    if (t >= scena.inizio) attiva = indice;
    const entra = indice === 0 ? 1 : limita((t - scena.inizio) / PASSAGGIO);
    const esce = scena.resta ? 0 : limita((t - scena.fine + 0.2) / PASSAGGIO);  // le due scene si incrociano: mai un fotogramma vuoto
    const visibile = entra > 0 && esce < 1;
    scena.nodo.style.display = visibile ? "" : "none";
    if (!visibile) return;
    scena.nodo.style.opacity = Math.min(entra, 1 - esce);
    scena.nodo.style.transform = `translateX(${(1 - morbida(entra)) * 60 - esce * esce * 60}px)`;
    const locale = t - scena.inizio;
    scena.animati.forEach((el) => {
      const quota = limita((locale - Number(el.dataset.a)) / Number(el.dataset.d));
      EFFETTI[el.dataset.e](el, quota);
      if (el.dataset.z !== undefined && locale > Number(el.dataset.z)) el.style.opacity = 1 - limita((locale - Number(el.dataset.z)) / 0.3);
    });
    if (scena.disegna) scena.disegna(locale);
  });
  document.getElementById("c-scena").textContent = T.tavole[attiva];
  document.getElementById("c-numero").textContent = `${attiva + 1} / ${SCENE.length}`;
};
window.DURATA = DURATA;

monta();
window.disegna(0);

if (!location.search.includes("registra")) {
  let inizio = performance.now(), fermo = null;
  const salto = Number(new URLSearchParams(location.search).get("t") || 0);
  const ciclo = (adesso) => {
    if (fermo === null) window.disegna(((adesso - inizio) / 1000 + salto) % DURATA);
    requestAnimationFrame(ciclo);
  };
  document.addEventListener("keydown", (evento) => {
    if (evento.code !== "Space") return;
    if (fermo === null) fermo = performance.now();
    else { inizio += performance.now() - fermo; fermo = null; }
  });
  requestAnimationFrame(ciclo);
}
