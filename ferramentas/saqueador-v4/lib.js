// Utilidades determinísticas + primitivas de desenho no estilo da referência
// (@vulgodree): fundo escuro navy/vinho, formas flat simples, glow contido e
// pontual (só momentos de poder), tipografia Archivo Black branca/amarela com
// contorno navy grosso, faixas vermelhas e selo circular navy/borda laranja.
// Tudo deriva de t (window.seek), sem relógio e sem Math.random sem seed.
export const NAVY = '#101736', NAVY2 = '#1a2148', VINHO = '#3a1530', VINHO2 = '#571f3d';
export const LARANJA = '#ff8a2a', AMARELO = '#ffb03a', VERMELHO = '#d92b3a';
export const FONTE = "'Archivo Black',system-ui,sans-serif";
export const W = 1080, H = 1920;
export const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
export const lerp = (a, b, t) => a + (b - a) * t;
export const smooth = (a, b, x) => { const t = clamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
export const easeOut = t => 1 - Math.pow(1 - t, 3);
export const easeIn = t => t * t * t;
export const easeInOut = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
export const easeOutBack = t => { const c = 1.70158; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); };
export const easeOutElastic = t => t === 0 ? 0 : t === 1 ? 1 :
  Math.pow(2, -10 * t) * Math.sin((t * 10 - .75) * (2 * Math.PI / 3)) + 1;
// pulso que sobe e desce entre a..b (0 fora)
export const bump = (t, a, b) => { const u = (t - a) / (b - a); return (u < 0 || u > 1) ? 0 : Math.sin(u * Math.PI); };
// trilha de valores: keys [[tempo, valor], ...] com easing suave entre chaves
export function track(t, keys) {
  if (t <= keys[0][0]) return keys[0][1];
  for (let i = 1; i < keys.length; i++) {
    if (t <= keys[i][0]) {
      const [t0, v0] = keys[i - 1], [t1, v1] = keys[i];
      return lerp(v0, v1, easeInOut(clamp((t - t0) / (t1 - t0), 0, 1)));
    }
  }
  return keys[keys.length - 1][1];
}
export function rng(seed) {
  let a = seed >>> 0;
  return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a);
    t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
}
export const TAU = Math.PI * 2;

// ---------- primitivas ----------
export function rr(ctx, x, y, w, h, r) {
  ctx.beginPath();
  ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r);
  ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath();
}
export function circ(ctx, x, y, r) { ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); }
export function ell(ctx, x, y, rx, ry, rot = 0) { ctx.beginPath(); ctx.ellipse(x, y, rx, ry, rot, 0, TAU); }
export function poly(ctx, pts) {
  ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]);
  for (let i = 1; i < pts.length; i++) ctx.lineTo(pts[i][0], pts[i][1]);
  ctx.closePath();
}
export function grad(ctx, x0, y0, x1, y1, stops) {
  const g = ctx.createLinearGradient(x0, y0, x1, y1);
  for (const [o, c] of stops) g.addColorStop(o, c);
  return g;
}
export function rgrad(ctx, x, y, r0, r1, stops) {
  const g = ctx.createRadialGradient(x, y, r0, x, y, r1);
  for (const [o, c] of stops) g.addColorStop(o, c);
  return g;
}
// texto com contorno (legenda/HUD)
export function texto(ctx, s, x, y, { font = `64px ${FONTE}`, fill = '#fff',
  stroke = NAVY, lw = 12, align = 'center', alpha = 1 } = {}) {
  ctx.save(); ctx.globalAlpha = alpha; ctx.font = font; ctx.textAlign = align; ctx.textBaseline = 'middle';
  ctx.lineJoin = 'round';
  if (lw > 0) { ctx.strokeStyle = stroke; ctx.lineWidth = lw; ctx.strokeText(s, x, y); }
  ctx.fillStyle = fill; ctx.fillText(s, x, y); ctx.restore();
}
// painel de sistema limpo: navy flat, borda fina, sem blur/glow
export function painel(ctx, x, y, w, h, { r = 18, alpha = 1, borda = 'rgba(140,175,255,.75)' } = {}) {
  ctx.save(); ctx.globalAlpha = alpha;
  rr(ctx, x, y, w, h, r);
  ctx.fillStyle = 'rgba(13,19,48,.94)'; ctx.fill();
  ctx.strokeStyle = borda; ctx.lineWidth = 2.5; ctx.stroke();
  rr(ctx, x + 7, y + 7, w - 14, h - 14, Math.max(8, r - 6));
  ctx.strokeStyle = 'rgba(255,255,255,.10)'; ctx.lineWidth = 1.5; ctx.stroke();
  ctx.restore();
}
// faixa vermelha (selo/banner da referência): retângulo com pontas dobradas
export function faixaVermelha(ctx, x, y, w, h, { rot = 0, alpha = 1 } = {}) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.globalAlpha = alpha;
  const dobra = Math.min(34, h * .42);
  ctx.fillStyle = '#8e1626';
  poly(ctx, [[-w / 2 - dobra, -h / 2 + 12], [-w / 2, -h / 2 + 12], [-w / 2, h / 2 - 12],
    [-w / 2 - dobra, h / 2 - 12], [-w / 2 - dobra + 20, 0]]); ctx.fill();
  poly(ctx, [[w / 2 + dobra, -h / 2 + 12], [w / 2, -h / 2 + 12], [w / 2, h / 2 - 12],
    [w / 2 + dobra, h / 2 - 12], [w / 2 + dobra - 20, 0]]); ctx.fill();
  ctx.fillStyle = VERMELHO; rr(ctx, -w / 2, -h / 2, w, h, 14); ctx.fill();
  ctx.fillStyle = 'rgba(255,255,255,.14)'; rr(ctx, -w / 2, -h / 2, w, h * .34, 14); ctx.fill();
  ctx.restore();
}
// selo circular navy com borda laranja (referência)
export function seloCircular(ctx, x, y, r, { alpha = 1 } = {}) {
  ctx.save(); ctx.globalAlpha = alpha;
  circ(ctx, x, y, r); ctx.fillStyle = NAVY; ctx.fill();
  ctx.strokeStyle = LARANJA; ctx.lineWidth = Math.max(6, r * .07); ctx.stroke();
  circ(ctx, x, y, r * .86);
  ctx.strokeStyle = 'rgba(255,176,58,.55)'; ctx.lineWidth = 2.5; ctx.stroke();
  ctx.restore();
}
// sparkles losango brancos (4 pontas) cintilando, bem contidos
export function sparkles(ctx, t, { n = 16, seed = 17, area = [40, 180, W - 80, 1180], alpha = .8 } = {}) {
  const R = rng(seed);
  ctx.save(); ctx.fillStyle = '#ffffff';
  for (let i = 0; i < n; i++) {
    const x = area[0] + R() * area[2], y = area[1] + R() * area[3];
    const fase = R() * TAU, tam = 7 + R() * 11;
    const a = alpha * Math.pow(Math.abs(Math.sin(t * 1.6 + fase)), 3);
    if (a < .04) continue;
    ctx.globalAlpha = a;
    poly(ctx, [[x, y - tam], [x + tam * .30, y - tam * .30], [x + tam, y],
      [x + tam * .30, y + tam * .30], [x, y + tam], [x - tam * .30, y + tam * .30],
      [x - tam, y], [x - tam * .30, y - tam * .30]]);
    ctx.fill();
  }
  ctx.restore();
}

// ---------- glow contido e pontual ----------
// Halo curto + núcleo pequeno; raios só se pedidos e discretos.
// intensidade típica .15-.35 (momento de poder até ~.5). Nunca sobre legenda.
export function glow(ctx, x, y, raio, cor, intensidade, t, { raios = 0, particulas = 12, seed = 7 } = {}) {
  if (intensidade <= 0.01) return;
  const [r, g, b] = cor;
  const pulso = 1 + 0.06 * Math.sin(t * 3.1);
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  // halo amplo
  let gr = rgrad(ctx, x, y, 0, raio * 1.3 * pulso, [
    [0, `rgba(${r},${g},${b},${0.16 * intensidade})`],
    [0.45, `rgba(${r},${g},${b},${0.06 * intensidade})`],
    [1, `rgba(${r},${g},${b},0)`]]);
  ctx.fillStyle = gr; circ(ctx, x, y, raio * 1.3 * pulso); ctx.fill();
  // raios
  ctx.translate(x, y); ctx.rotate(t * 0.12);
  for (let i = 0; i < raios; i++) {
    const a = i / raios * TAU, comp = raio * (0.95 + 0.22 * Math.sin(t * 2.3 + i * 1.7));
    const gg = grad(ctx, 0, 0, Math.cos(a) * comp, Math.sin(a) * comp, [
      [0, `rgba(${r},${g},${b},${0.08 * intensidade})`], [1, `rgba(${r},${g},${b},0)`]]);
    ctx.fillStyle = gg;
    poly(ctx, [[Math.cos(a - .045) * raio * .25, Math.sin(a - .045) * raio * .25],
      [Math.cos(a) * comp, Math.sin(a) * comp],
      [Math.cos(a + .045) * raio * .25, Math.sin(a + .045) * raio * .25]]);
    ctx.fill();
  }
  ctx.rotate(-t * 0.12); ctx.translate(-x, -y);
  // núcleo quente
  gr = rgrad(ctx, x, y, 0, raio * 0.7, [
    [0, `rgba(255,246,214,${0.32 * intensidade})`],
    [0.55, `rgba(${r},${g},${b},${0.16 * intensidade})`],
    [1, `rgba(${r},${g},${b},0)`]]);
  ctx.fillStyle = gr; circ(ctx, x, y, raio * 0.7); ctx.fill();
  // partículas subindo em espiral
  const R = rng(seed);
  for (let i = 0; i < particulas; i++) {
    const fase = R(), vel = 0.10 + R() * 0.16, ang0 = R() * TAU, dist = 0.35 + R() * 0.85;
    const u = (fase + t * vel) % 1;
    const ang = ang0 + u * 2.4;
    const px = x + Math.cos(ang) * raio * dist * (1 - u * .35);
    const py = y + raio * .75 - u * raio * 1.9;
    const s = (2 + R() * 4.5) * (1 - u * .6);
    ctx.fillStyle = `rgba(255,${205 + (R() * 40 | 0)},130,${(1 - u) * .5 * intensidade})`;
    circ(ctx, px, py, s); ctx.fill();
  }
  ctx.restore();
}
// faíscas direcionadas (impacto, martelo, bloqueio)
export function faiscas(ctx, x, y, t0, t, { n = 22, cor = [255, 190, 90], seed = 3, forca = 420, dur = .55 } = {}) {
  const u = (t - t0) / dur; if (u < 0 || u > 1) return;
  const R = rng(seed);
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round';
  for (let i = 0; i < n; i++) {
    const a = R() * TAU, v = forca * (0.35 + R() * 0.9);
    const px = x + Math.cos(a) * v * u * dur, py = y + Math.sin(a) * v * u * dur + 500 * (u * dur) ** 2;
    const cauda = 26 * (1 - u) + 6;
    ctx.strokeStyle = `rgba(${cor[0]},${cor[1]},${cor[2]},${(1 - u) * .95})`;
    ctx.lineWidth = 4.5 * (1 - u) + 1;
    ctx.beginPath(); ctx.moveTo(px, py);
    ctx.lineTo(px - Math.cos(a) * cauda, py - Math.sin(a) * cauda); ctx.stroke();
  }
  ctx.restore();
}
// brasas/poeira de luz ambiente
export function brasas(ctx, t, { n = 26, seed = 11, cor = '255,176,92', area = [0, 500, W, 1500] } = {}) {
  const R = rng(seed);
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let i = 0; i < Math.round(n * .55); i++) {
    const x0 = area[0] + R() * area[2], y0 = area[1] + R() * area[3];
    const vel = 14 + R() * 30, fase = R() * TAU;
    const y = y0 - ((t * vel + fase * 60) % (area[3] + 120));
    const x = x0 + Math.sin(t * .8 + fase) * 26;
    const a = .05 + .13 * Math.abs(Math.sin(t * 1.7 + fase));
    ctx.fillStyle = `rgba(${cor},${a})`;
    circ(ctx, x, y < area[1] - 60 ? y + area[3] + 120 : y, 1.6 + R() * 2.4); ctx.fill();
  }
  ctx.restore();
}
// vinheta + grade
export function vinheta(ctx, forca = .2) {
  ctx.save();
  ctx.fillStyle = rgrad(ctx, W / 2, H * .44, H * .28, H * .78, [
    [0, 'rgba(4,6,16,0)'], [1, `rgba(4,6,16,${forca})`]]);
  ctx.fillRect(0, 0, W, H); ctx.restore();
}
