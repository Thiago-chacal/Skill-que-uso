// V4 — camada de elevação visual (porta os princípios do nosso vfx/fx.py
// para Canvas determinístico): aura 3 camadas, shockwave, speed lines,
// partículas de impacto/poeira, portal, glitch de status, aberração
// cromática e flash de impacto, foreground com parallax.
// Regra: nunca sobre a legenda (legenda é desenhada depois, em cenas.js).
import { W, H, clamp, lerp, easeOut, easeIn, rng, TAU, circ, ell, poly, grad, rgrad } from './lib.js';

// Aura em 3 camadas (base elíptica + chamas subindo + núcleo), atrás do herói.
export function aura(ctx, x, yChao, altura, t, intensidade, cor = '255,190,90') {
  if (intensidade <= .02) return;
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  // camada 1: halo largo
  ctx.fillStyle = rgrad(ctx, x, yChao - altura * .45, 10, altura * .62, [
    [0, `rgba(${cor},${.20 * intensidade})`], [.6, `rgba(${cor},${.07 * intensidade})`], [1, `rgba(${cor},0)`]]);
  ell(ctx, x, yChao - altura * .45, altura * .40, altura * .62); ctx.fill();
  // camada 2: chamas (línguas ondulantes)
  const R = rng(777);
  for (let i = 0; i < 14; i++) {
    const fase = R(), lado = (R() - .5) * 2, larg = 26 + R() * 44;
    const u = (fase + t * (.55 + R() * .5)) % 1;
    const fx = x + lado * altura * .20 * (1 - u * .55) + Math.sin(t * 6 + i * 2.1) * 14;
    const fy = yChao - u * altura * 1.02;
    const fh = altura * .34 * (1 - u * .7) * intensidade;
    ctx.fillStyle = `rgba(${cor},${(1 - u) * .19 * intensidade})`;
    ctx.beginPath();
    ctx.moveTo(fx - larg / 2, fy);
    ctx.quadraticCurveTo(fx - larg * .2, fy - fh * .6, fx + Math.sin(t * 8 + i) * 10, fy - fh);
    ctx.quadraticCurveTo(fx + larg * .2, fy - fh * .6, fx + larg / 2, fy);
    ctx.closePath(); ctx.fill();
  }
  // camada 3: base elíptica brilhante no chão
  ctx.fillStyle = rgrad(ctx, x, yChao, 4, altura * .34, [
    [0, `rgba(255,246,214,${.38 * intensidade})`], [1, `rgba(${cor},0)`]]);
  ell(ctx, x, yChao, altura * .34, altura * .075); ctx.fill();
  ctx.restore();
}

// Onda de choque: anel elíptico expandindo + poeira na base.
export function shockwave(ctx, x, y, u, { cor = '255,225,160', maxR = 680 } = {}) {
  if (u <= 0 || u >= 1) return;
  const e = easeOut(u);
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (const [f, larg, a] of [[1, 20, .85], [.72, 11, .6], [.45, 6, .45]]) {
    ctx.strokeStyle = `rgba(${cor},${a * (1 - u)})`;
    ctx.lineWidth = larg * (1 - u) + 2;
    ell(ctx, x, y, 60 + e * maxR * f, (60 + e * maxR * f) * .62); ctx.stroke();
  }
  ctx.restore();
  poeira(ctx, x, y + 300, u, { cor: '210,190,165', n: 26, seed: 881 });
}

// Poeira/partículas de impacto com gravidade (determinístico por seed).
export function poeira(ctx, x, y, u, { cor = '210,190,165', n = 22, seed = 5, forca = 520 } = {}) {
  if (u <= 0 || u >= 1) return;
  const R = rng(seed), dt = u * .9;
  ctx.save();
  for (let i = 0; i < n; i++) {
    const a = -Math.PI * (0.08 + R() * .84), v = forca * (.3 + R() * .9);
    const px = x + Math.cos(a) * v * dt, py = y + Math.sin(a) * v * dt + 620 * dt * dt;
    const s = (5 + R() * 15) * (1 - u * .5);
    ctx.fillStyle = `rgba(${cor},${(1 - u) * .34})`;
    ell(ctx, px, py, s, s * .62); ctx.fill();
  }
  ctx.restore();
}

// Linhas de velocidade radiais (antecipação/corrida), fora do centro.
export function speedLines(ctx, cx, cy, intensidade, t, { cor = '255,240,210' } = {}) {
  if (intensidade <= .02) return;
  const R = rng(991);
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round';
  for (let i = 0; i < 42; i++) {
    const a = R() * TAU, r0 = 430 + R() * 380, comp = (120 + R() * 300) * intensidade;
    const desl = ((t * (900 + R() * 700) + R() * 900) % 500);
    const r = r0 + desl * .4;
    ctx.strokeStyle = `rgba(${cor},${.34 * intensidade * (1 - desl / 500)})`;
    ctx.lineWidth = 3 + R() * 5;
    ctx.beginPath();
    ctx.moveTo(cx + Math.cos(a) * r, cy + Math.sin(a) * r * 1.25);
    ctx.lineTo(cx + Math.cos(a) * (r + comp), cy + Math.sin(a) * (r + comp) * 1.25);
    ctx.stroke();
  }
  ctx.restore();
}

// Portal/círculo de invocação vertical com anéis girando (xamã).
export function portal(ctx, x, y, rx, ry, t, abertura, cor = '185,110,255') {
  if (abertura <= .02) return;
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  ctx.fillStyle = rgrad(ctx, x, y, 8, rx * 1.25, [
    [0, `rgba(240,220,255,${.30 * abertura})`], [.55, `rgba(${cor},${.18 * abertura})`], [1, `rgba(${cor},0)`]]);
  ell(ctx, x, y, rx * 1.25 * abertura, ry * 1.25 * abertura); ctx.fill();
  for (let i = 0; i < 3; i++) {
    const f = 1 - i * .22;
    ctx.strokeStyle = `rgba(${cor},${(.85 - i * .2) * abertura})`;
    ctx.lineWidth = 9 - i * 2.5;
    ctx.beginPath();
    ctx.ellipse(x, y, rx * f * abertura, ry * f * abertura, 0,
      t * (1.4 + i * .7) * (i % 2 ? -1 : 1), t * (1.4 + i * .7) * (i % 2 ? -1 : 1) + Math.PI * 1.55);
    ctx.stroke();
  }
  const R = rng(613);
  for (let i = 0; i < 26; i++) {
    const a = R() * TAU + t * (1 + R()), rr2 = (.55 + R() * .6) * abertura;
    ctx.fillStyle = `rgba(230,200,255,${.8 * abertura})`;
    circ(ctx, x + Math.cos(a) * rx * rr2, y + Math.sin(a) * ry * rr2, 2.5 + R() * 4); ctx.fill();
  }
  ctx.restore();
}

// Glitch de status: fatias horizontais deslocadas + franjas RGB (sobre a cena,
// antes da legenda). fonte = canvas da cena já desenhada.
export function glitchFatias(ctx, fonte, quantidade, t) {
  if (quantidade <= .02) return;
  const R = rng(Math.floor(t * 24) * 131 + 7);
  ctx.save();
  for (let i = 0; i < Math.round(9 * quantidade); i++) {
    const y = R() * 1500, h = 8 + R() * 46, dx = (R() - .5) * 90 * quantidade;
    ctx.globalAlpha = .85;
    ctx.drawImage(fonte, 0, y, W, h, dx, y, W, h);
    ctx.globalCompositeOperation = 'lighter';
    ctx.fillStyle = i % 2 ? `rgba(255,60,110,${.10 * quantidade})` : `rgba(60,220,255,${.10 * quantidade})`;
    ctx.fillRect(dx, y, W, h);
    ctx.globalCompositeOperation = 'source-over';
  }
  ctx.restore();
}

// Aberração cromática de impacto: cópias deslocadas em screen, bem curta.
export function aberracao(ctx, fonte, forca) {
  if (forca <= .02) return;
  const dx = 10 * forca;
  ctx.save(); ctx.globalCompositeOperation = 'screen'; ctx.globalAlpha = .07 * forca;
  ctx.filter = 'sepia(1) saturate(6) hue-rotate(-48deg)';
  ctx.drawImage(fonte, -dx, 0);
  ctx.filter = 'sepia(1) saturate(6) hue-rotate(150deg)';
  ctx.drawImage(fonte, dx, 0);
  ctx.restore();
}

// Bloom/halation: cópia reduzida borrada em screen (compositing estilo Natron glow).
let _bloomCv = null;
export function bloom(ctx, fonte, forca = .08) {
  if (!_bloomCv) { _bloomCv = document.createElement('canvas'); _bloomCv.width = 270; _bloomCv.height = 480; }
  const b = _bloomCv.getContext('2d');
  b.clearRect(0, 0, 270, 480);
  b.filter = 'saturate(1.4) brightness(1.15)';
  b.drawImage(fonte, 0, 0, 270, 480);
  ctx.save(); ctx.globalCompositeOperation = 'screen'; ctx.globalAlpha = forca;
  ctx.imageSmoothingEnabled = false; // glow borrado: upscale barato
  ctx.drawImage(_bloomCv, 0, 0, W, H);
  ctx.restore();
}

// Foreground com parallax: silhuetas desfocadas nas bordas (profundidade),
// pré-renderizadas uma vez por tipo (blur caro fora do loop de frames).
const _fgCache = {};
function fgCanvas(tipo) {
  if (_fgCache[tipo]) return _fgCache[tipo];
  const cv = document.createElement('canvas'); cv.width = W + 240; cv.height = H;
  const ctx = cv.getContext('2d');
  ctx.translate(120, 0);
  ctx.filter = 'blur(7px)';
  ctx.fillStyle = 'rgba(5,7,20,.82)';
  if (tipo === 'arena') {
    for (const lado of [-1, 1]) {
      const x = lado < 0 ? -70 : W + 70;
      poly(ctx, [[x - 95, H], [x - 70, 240], [x + 55, 240], [x + 95, H]]); ctx.fill();
      ctx.fillRect(x - 92, 196, 184, 64);
    }
  } else if (tipo === 'floresta' || tipo === 'escuro') {
    const R = rng(4242);
    for (let i = 0; i < 26; i++) {
      const lado = i % 2 ? 1 : -1;
      const x = lado < 0 ? R() * 150 : W - R() * 150;
      const y = R() * 1250, s = 44 + R() * 90;
      ell(ctx, x, y, s, s * .42, lado * .7); ctx.fill();
    }
    for (const lado of [-1, 1]) {
      const x = lado < 0 ? -46 : W + 46;
      poly(ctx, [[x - 62, H], [x - 26, 420], [x + 34, 420], [x + 62, H]]); ctx.fill();
    }
  } else if (tipo === 'acampamento') {
    for (const [bx, alt] of [[-30, 620], [W + 34, 760]]) {
      poly(ctx, [[bx - 44, H], [bx - 8, H - alt], [bx + 30, H - alt + 90], [bx + 52, H]]); ctx.fill();
    }
  }
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.filter = 'none';
  const g = ctx.createLinearGradient(0, 0, cv.width, 0);
  g.addColorStop(0, 'rgba(0,0,0,1)');
  g.addColorStop(220 / cv.width, 'rgba(0,0,0,1)');
  g.addColorStop(300 / cv.width, 'rgba(0,0,0,0)');
  g.addColorStop((cv.width - 300) / cv.width, 'rgba(0,0,0,0)');
  g.addColorStop((cv.width - 220) / cv.width, 'rgba(0,0,0,1)');
  g.addColorStop(1, 'rgba(0,0,0,1)');
  ctx.globalCompositeOperation = 'destination-in';
  ctx.fillStyle = g; ctx.fillRect(0, 0, cv.width, H);
  ctx.globalCompositeOperation = 'source-over';
  _fgCache[tipo] = cv;
  return cv;
}
export function foreground(ctx, t, camX, tipo) {
  const cv = fgCanvas(tipo), dx = -120 - camX * 2.2 + Math.sin(t * .8) * 4;
  // só as faixas laterais (centro é transparente): blend muito mais barato
  ctx.drawImage(cv, 0, 0, 300, H, dx, 0, 300, H);
  ctx.drawImage(cv, cv.width - 300, 0, 300, H, dx + cv.width - 300, 0, 300, H);
  if (tipo === 'acampamento') ctx.drawImage(cv, 300, 0, cv.width - 600, 260, dx + 300, 0, cv.width - 600, 260);
}

// Grão de filme sutil + grade quente nos impactos (determinístico por frame).
export function grao(ctx, t, forca = .05) {
  const R = rng(Math.floor(t * 60) * 17 + 3);
  ctx.save(); ctx.globalCompositeOperation = 'overlay';
  for (let i = 0; i < 260; i++) {
    const v = R() > .5 ? 255 : 0;
    ctx.fillStyle = `rgba(${v},${v},${v},${forca * R()})`;
    ctx.fillRect(R() * W, R() * 1620, 2.4, 2.4);
  }
  ctx.restore();
}

// Poeira ambiente flutuando (profundidade, sempre presente bem sutil).
export function poeiraAmbiente(ctx, t, cor = '255,225,190') {
  const R = rng(2024);
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let i = 0; i < 46; i++) {
    const x0 = R() * W, y0 = R() * 1550, vel = 12 + R() * 30, fase = R() * TAU;
    const y = ((y0 - t * vel) % 1600 + 1600) % 1600;
    const x = x0 + Math.sin(t * .7 + fase) * 34;
    const a = .04 + .10 * Math.abs(Math.sin(t * 1.4 + fase));
    ctx.fillStyle = `rgba(${cor},${a})`;
    circ(ctx, x, y, 1.6 + R() * 3.2); ctx.fill();
  }
  ctx.restore();
}
