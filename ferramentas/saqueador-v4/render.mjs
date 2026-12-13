// Render determinístico frame a frame (contrato seek(t), igual ao pipeline
// dos 9 estilos v2). Captura direto do canvas (toDataURL JPEG) — bem mais
// rápido que screenshot do compositor sob SwiftShader, mesma imagem.
// Uso:
//   node render.mjs still <t> <saida.png>
//   node render.mjs stills            (1 still por cena em stills/)
//   node render.mjs frames [inicio fim]  (JPEGs em frames/, retomável)
import { chromium } from 'playwright-core';
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.dirname(fileURLToPath(import.meta.url));
const CHROME = process.env.CHROME_PATH ||
  `${process.env.HOME}/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell`;
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.json': 'application/json', '.png': 'image/png' };

function serve() {
  return new Promise((resolve) => {
    const srv = http.createServer((req, res) => {
      const p = path.join(ROOT, decodeURIComponent(req.url.split('?')[0]));
      if (!p.startsWith(ROOT) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { res.writeHead(404); res.end(); return; }
      res.writeHead(200, { 'Content-Type': MIME[path.extname(p)] || 'application/octet-stream' });
      fs.createReadStream(p).pipe(res);
    });
    srv.listen(0, '127.0.0.1', () => resolve({ srv, port: srv.address().port }));
  });
}
const [mode, a1, a2] = process.argv.slice(2);
const { srv, port } = await serve();
const browser = await chromium.launch({
  executablePath: CHROME,
  args: ['--no-sandbox', '--disable-dev-shm-usage', '--force-color-profile=srgb'],
});
try {
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  page.on('pageerror', e => console.error('[pageerror]', e.message));
  page.on('console', m => { if (m.type() === 'error') console.error('[console]', m.text()); });
  await page.goto(`http://127.0.0.1:${port}/index.html`, { waitUntil: 'load' });
  await page.waitForFunction(() => window.__ready === true, null, { timeout: 30000 });
  const info = await page.evaluate(() => ({ dur: window.DURATION, cenas: window.CENAS, inicios: window.INICIOS }));
  const captura = (t, tipo = 'image/jpeg', q = .92) => page.evaluate(([tt, tp, qq]) => {
    window.seek(tt);
    return document.getElementById('c').toDataURL(tp, qq);
  }, [t, tipo, q]);
  const salva = (dataUrl, out) => {
    fs.mkdirSync(path.dirname(path.resolve(out)), { recursive: true });
    fs.writeFileSync(out, Buffer.from(dataUrl.split(',')[1], 'base64'));
  };
  const t0 = Date.now();
  if (mode === 'still') {
    salva(await captura(parseFloat(a1), 'image/png'), a2);
    console.log(JSON.stringify({ mode, t: parseFloat(a1), out: a2, ms: Date.now() - t0 }));
  } else if (mode === 'stills') {
    for (let i = 0; i < info.cenas.length; i++) {
      const t = info.inicios[i] + info.cenas[i].dur * .62;
      const out = path.join(ROOT, 'stills', `${String(i + 1).padStart(2, '0')}-${info.cenas[i].nome}.png`);
      salva(await captura(t, 'image/png'), out);
      console.log(out, 't=' + t.toFixed(2));
    }
    console.log(JSON.stringify({ mode, cenas: info.cenas.length, duracao: info.dur, ms: Date.now() - t0 }));
  } else if (mode === 'frames') {
    const fps = parseInt(process.env.FPS || '60'), n = Math.round(info.dur * fps);
    const ini = a1 !== undefined ? parseInt(a1) : 0;
    const fim = a2 !== undefined ? parseInt(a2) : n;
    const dir = path.join(ROOT, 'frames');
    fs.mkdirSync(dir, { recursive: true });
    let feitos = 0;
    for (let i = ini; i < fim; i++) {
      const out = path.join(dir, `f${String(i).padStart(5, '0')}.jpg`);
      if (fs.existsSync(out) && fs.statSync(out).size > 4000) continue;
      salva(await captura(i / fps), out);
      feitos++;
      if (feitos % 150 === 0) console.log(`frame ${i}/${n} ${((Date.now() - t0) / 1000).toFixed(0)}s`);
    }
    console.log(JSON.stringify({ mode, frames: n, renderizados: feitos, duracao: info.dur,
      s: +((Date.now() - t0) / 1000).toFixed(1) }));
  } else { console.error('uso: render.mjs still <t> <out> | stills | frames [ini fim]'); process.exit(1); }
} finally { await browser.close(); srv.close(); }
