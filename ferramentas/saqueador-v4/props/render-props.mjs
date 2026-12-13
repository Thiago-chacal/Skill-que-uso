// Renderiza os props .glb desta pasta em PNG transparente 800x800 (three.js,
// Chromium headless). Uso: node props/render-props.mjs [prop...]  (da raiz do saqueador-v4)
import { chromium } from 'playwright-core';
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const PROPS = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.dirname(PROPS);
const CHROME = process.env.CHROME_PATH ||
  `${process.env.HOME}/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell`;
const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.glb': 'model/gltf-binary' };

const srv = http.createServer((req, res) => {
  const p = path.join(ROOT, decodeURIComponent(req.url.split('?')[0]));
  if (!p.startsWith(ROOT) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { res.writeHead(404); res.end(); return; }
  res.writeHead(200, { 'Content-Type': MIME[path.extname(p)] || 'application/octet-stream' });
  fs.createReadStream(p).pipe(res);
});
await new Promise(r => srv.listen(0, '127.0.0.1', r));
const port = srv.address().port;

const nomes = process.argv.slice(2).length ? process.argv.slice(2)
  : ['espada-heroi', 'pedra-rachada', 'presa-dupla', 'anel-raro'];
const browser = await chromium.launch({ executablePath: CHROME, args: ['--no-sandbox', '--disable-dev-shm-usage', '--force-color-profile=srgb'] });
try {
  const page = await browser.newPage({ viewport: { width: 1600, height: 1600 } });
  page.on('pageerror', e => console.error('[pageerror]', e.message));
  for (const nome of nomes) {
    await page.goto(`http://127.0.0.1:${port}/props/preview.html?prop=${nome}`, { waitUntil: 'load' });
    await page.waitForFunction(() => window.__ready === true, null, { timeout: 30000 });
    const dataUrl = await page.evaluate(() => window.__png);
    const out = path.join(PROPS, `${nome}.raw.png`);
    fs.writeFileSync(out, Buffer.from(dataUrl.split(',')[1], 'base64'));
    console.log(out, fs.statSync(out).size);
  }
} finally { await browser.close(); srv.close(); }
