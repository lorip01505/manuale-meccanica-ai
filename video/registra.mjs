// Registra scena.html fotogramma per fotogramma con Edge o Chrome senza finestra e lo passa a ffmpeg.
//   node video/registra.mjs en uscita.mp4            tutto il video
//   node video/registra.mjs en cartella 1.5 8 20     solo i fotogrammi ai secondi indicati, in PNG
import { spawn } from "node:child_process";
import { existsSync, mkdirSync, rmSync, writeFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const QUI = dirname(fileURLToPath(import.meta.url));
const [lingua = "en", uscita = "video.mp4", ...secondi] = process.argv.slice(2);
const FPS = 30;
const PORTA = 9300 + Math.floor(Math.random() * 500);
const candidati = [
  process.env.BROWSER,
  "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe", "C:/Program Files/Google/Chrome/Application/chrome.exe",
  "/usr/bin/google-chrome", "/usr/bin/chromium", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
];
const browser = candidati.find((percorso) => percorso && existsSync(percorso));
if (!browser) throw new Error("Serve Chrome o Edge: indica il percorso nella variabile BROWSER");

const profilo = join(QUI, ".profilo-" + PORTA);
const processo = spawn(browser, [
  "--headless=new", `--remote-debugging-port=${PORTA}`, `--user-data-dir=${profilo}`, "--window-size=1920,1080", "--hide-scrollbars",
  "--force-device-scale-factor=1", "--no-first-run", "--disable-extensions", "--allow-file-access-from-files", "about:blank",
], { stdio: "ignore" });
const attendi = (ms) => new Promise((fatto) => setTimeout(fatto, ms));

async function collega() {
  for (let prova = 0; prova < 80; prova += 1) {
    try {
      const pagine = await (await fetch(`http://127.0.0.1:${PORTA}/json`)).json();
      const pagina = pagine.find((voce) => voce.type === "page");
      if (pagina) return pagina.webSocketDebuggerUrl;
    } catch { /* il browser sta ancora partendo */ }
    await attendi(150);
  }
  throw new Error("il browser non risponde");
}

const presa = new WebSocket(await collega());
await new Promise((aperta) => presa.addEventListener("open", aperta, { once: true }));
let numero = 0;
const attese = new Map();
presa.addEventListener("message", ({ data }) => {
  const messaggio = JSON.parse(data);
  if (!attese.has(messaggio.id)) return;
  const [riuscito, fallito] = attese.get(messaggio.id);
  attese.delete(messaggio.id);
  if (messaggio.error) fallito(new Error(messaggio.error.message)); else riuscito(messaggio.result);
});
const comando = (method, params = {}) => new Promise((riuscito, fallito) => {
  numero += 1;
  attese.set(numero, [riuscito, fallito]);
  presa.send(JSON.stringify({ id: numero, method, params }));
});
const valuta = async (expression) => {
  const esito = await comando("Runtime.evaluate", { expression, awaitPromise: true, returnByValue: true });
  if (esito.exceptionDetails) throw new Error(esito.exceptionDetails.exception?.description ?? esito.exceptionDetails.text);
  return esito.result.value;
};

try {
  await comando("Emulation.setDeviceMetricsOverride", { width: 1920, height: 1080, deviceScaleFactor: 1, mobile: false });
  await comando("Page.navigate", { url: `${pathToFileURL(join(QUI, "scena.html")).href}?registra#${lingua}` });
  for (let prova = 0; prova < 100 && !(await valuta("typeof window.disegna === 'function' && document.readyState === 'complete'")); prova += 1) await attendi(100);
  await valuta("document.fonts.ready.then(() => true)");
  const durata = await valuta("window.DURATA");
  const fotogramma = async (t, formato) => {
    await valuta(`window.disegna(${t})`);
    const { data } = await comando("Page.captureScreenshot", formato === "png" ? { format: "png" } : { format: "jpeg", quality: 96 });
    return Buffer.from(data, "base64");
  };
  if (secondi.length) {
    mkdirSync(uscita, { recursive: true });
    for (const t of secondi) writeFileSync(join(uscita, `${lingua}-${String(t).padStart(5, "0")}.png`), await fotogramma(Number(t), "png"));
    console.log(`${secondi.length} fotogrammi in ${resolve(uscita)}`);
  } else {
    const ffmpeg = spawn("ffmpeg", [
      "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", String(FPS), "-c:v", "mjpeg", "-i", "-",
      "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
      "-vf", "scale=in_range=pc:in_color_matrix=bt601:out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int+full_chroma_inp", "-movflags", "+faststart", uscita,
    ], { stdio: ["pipe", "inherit", "inherit"] });
    const quanti = Math.round(durata * FPS);
    for (let i = 0; i < quanti; i += 1) {
      if (!ffmpeg.stdin.write(await fotogramma(i / FPS, "jpeg"))) await new Promise((vuoto) => ffmpeg.stdin.once("drain", vuoto));
      if (i % 300 === 0) console.log(`${i} / ${quanti}`);
    }
    ffmpeg.stdin.end();
    const codice = await new Promise((finito) => ffmpeg.on("close", finito));
    if (codice !== 0) throw new Error(`ffmpeg: codice ${codice}`);
    console.log(`${resolve(uscita)}: ${durata} s, ${quanti} fotogrammi`);
  }
} finally {
  presa.close();
  processo.kill();
  await attendi(600);
  try { rmSync(profilo, { recursive: true, force: true, maxRetries: 8, retryDelay: 250 }); } catch { /* cartella temporanea ancora in uso */ }
}
