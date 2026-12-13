// Render determinístico frame a frame das cenas (three.js / Canvas / SVG).
// Protocolo da cena: window.DURATION (s), window.seek(t) desenha o frame de t
// sincronamente, window.__ready = true quando inicializada.
// Uso:
//   node render.mjs still cenas/01-lowpoly.html stills/01.png [t]
//   node render.mjs frames cenas/01-lowpoly.html frames/01 [fps]
//   node render.mjs clip   cenas/01-lowpoly.html clips/01.mp4 [fps]
import { chromium } from 'playwright-core';
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const ROOT = path.dirname(fileURLToPath(import.meta.url));
const CHROME = process.env.CHROME_PATH ||
  `${process.env.HOME}/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell`;
const W = 1080, H = 1920;

const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript',
  '.css': 'text/css', '.json': 'application/json', '.png': 'image/png', '.svg': 'image/svg+xml' };

function serve() {
  return new Promise((resolve) => {
    const srv = http.createServer((req, res) => {
      const p = path.join(ROOT, decodeURIComponent(req.url.split('?')[0]));
      if (!p.startsWith(ROOT) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) {
        res.writeHead(404); res.end(); return;
      }
      res.writeHead(200, { 'Content-Type': MIME[path.extname(p)] || 'application/octet-stream' });
      fs.createReadStream(p).pipe(res);
    });
    srv.listen(0, '127.0.0.1', () => resolve({ srv, port: srv.address().port }));
  });
}

async function openScene(browser, port, scene) {
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
  page.on('pageerror', (e) => console.error('[pageerror]', e.message));
  page.on('console', (m) => { if (m.type() === 'error') console.error('[console]', m.text()); });
  await page.goto(`http://127.0.0.1:${port}/${scene}`, { waitUntil: 'load' });
  await page.waitForFunction(() => window.__ready === true, null, { timeout: 30000 });
  return page;
}

const [mode, scene, out, arg] = process.argv.slice(2);
if (!mode || !scene || !out) { console.error('uso: render.mjs still|frames|clip <cena.html> <saida> [t|fps]'); process.exit(1); }

const { srv, port } = await serve();
const browser = await chromium.launch({
  executablePath: CHROME,
  args: ['--no-sandbox', '--use-gl=angle', '--use-angle=swiftshader',
    '--enable-unsafe-swiftshader', '--disable-dev-shm-usage', '--force-color-profile=srgb'],
});
try {
  const page = await openScene(browser, port, scene);
  const duration = await page.evaluate(() => window.DURATION || 5);
  const t0 = Date.now();
  if (mode === 'still') {
    const t = arg !== undefined ? parseFloat(arg) : duration * 0.55;
    await page.evaluate((tt) => window.seek(tt), t);
    fs.mkdirSync(path.dirname(path.resolve(out)), { recursive: true });
    await page.screenshot({ path: out });
    console.log(JSON.stringify({ mode, scene, out, t, duration, ms: Date.now() - t0 }));
  } else {
    const fps = arg !== undefined ? parseFloat(arg) : 30;
    const n = Math.round(duration * fps);
    const dir = mode === 'clip' ? fs.mkdtempSync(path.join(ROOT, '.frames-')) : out;
    fs.mkdirSync(dir, { recursive: true });
    for (let i = 0; i < n; i++) {
      await page.evaluate((tt) => window.seek(tt), i / fps);
      await page.screenshot({ path: path.join(dir, `f${String(i).padStart(5, '0')}.jpg`), type: 'jpeg', quality: 95 });
      if (i % 30 === 0) console.log(`frame ${i}/${n} ${(Date.now() - t0) / 1000}s`);
    }
    const renderMs = Date.now() - t0;
    if (mode === 'clip') {
      fs.mkdirSync(path.dirname(path.resolve(out)), { recursive: true });
      const r = spawnSync('ffmpeg', ['-y', '-framerate', String(fps), '-i', path.join(dir, 'f%05d.jpg'),
        '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-r', '30', '-crf', '17', '-preset', 'medium', out],
        { stdio: 'inherit' });
      fs.rmSync(dir, { recursive: true, force: true });
      if (r.status !== 0) throw new Error('ffmpeg falhou');
    }
    console.log(JSON.stringify({ mode, scene, out, frames: n, fps, duration,
      render_s: +(renderMs / 1000).toFixed(1), ms_per_frame: Math.round(renderMs / n) }));
  }
} finally {
  await browser.close();
  srv.close();
}
