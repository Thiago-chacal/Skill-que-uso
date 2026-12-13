// Cenários no estilo da referência (@vulgodree): fundo escuro azul-marinho/vinho
// com faixas verticais de parede/pilares, tochas de parede com chama laranja
// simples e halo quente contido, chão escuro quadriculado em perspectiva leve,
// sparkles losango brancos, formas flat simples e paleta escura saturada.
// Sem aura lavando a cena: luz só pontual (tocha/fogueira/lua).
import { W, H, clamp, lerp, rng, TAU, rr, circ, ell, poly, grad, rgrad, glow, sparkles,
  NAVY, NAVY2, VINHO, VINHO2 } from './lib.js';

export function ceuNoite(ctx, t, { topo = '#0b1030', meio = '#141b42', baixo = '#2a1638', luaX = 850, luaY = 250, estrelas = 70, seed = 5 } = {}) {
  ctx.fillStyle = grad(ctx, 0, 0, 0, H, [[0, topo], [.45, meio], [.78, baixo], [1, '#160f2c']]);
  ctx.fillRect(0, 0, W, H);
  const R = rng(seed);
  for (let i = 0; i < estrelas; i++) {
    const x = R() * W, y = R() * 1050, s = .8 + R() * 1.8, tw = .3 + .7 * Math.abs(Math.sin(t * 1.3 + R() * TAU));
    ctx.fillStyle = `rgba(220,232,255,${.5 * tw})`; circ(ctx, x, y, s); ctx.fill();
  }
  sparkles(ctx, t, { n: 12, seed: seed + 90, area: [40, 120, W - 80, 820], alpha: .65 });
  glow(ctx, luaX, luaY, 110, [190, 210, 255], .16, t, { raios: 0, particulas: 0 });
  ctx.fillStyle = '#f7ecc4'; circ(ctx, luaX, luaY, 56); ctx.fill();
  ctx.fillStyle = 'rgba(196,182,140,.55)';
  circ(ctx, luaX - 18, luaY + 12, 11); ctx.fill(); circ(ctx, luaX + 22, luaY - 20, 8); ctx.fill();
  circ(ctx, luaX + 8, luaY + 30, 6); ctx.fill();
  ctx.fillStyle = 'rgba(16,22,54,.88)';
  for (let i = 0; i < 5; i++) {
    const cx = ((i * 317 + t * (6 + i * 2.5)) % (W + 420)) - 210, cy = 130 + i * 105;
    ell(ctx, cx, cy, 150, 32); ctx.fill(); ell(ctx, cx + 90, cy + 12, 110, 25); ctx.fill();
    ell(ctx, cx - 95, cy + 14, 95, 22); ctx.fill();
  }
}
function montanhas(ctx, cam, baseY, cor, seed, amp = 190) {
  const R = rng(seed); ctx.fillStyle = cor; ctx.beginPath(); ctx.moveTo(-60, baseY);
  let x = -60;
  while (x < W + 120) { const w = 190 + R() * 260, h = amp * (.45 + R() * .8);
    ctx.lineTo(x + w / 2 - cam, baseY - h); ctx.lineTo(x + w - cam, baseY); x += w; }
  ctx.lineTo(W + 60, baseY); ctx.closePath(); ctx.fill();
}
// chão escuro quadriculado em perspectiva leve (xadrez navy/vinho apagado)
function chaoQuadriculado(ctx, y, cam = 0, { corA = '#1c2350', corB = '#121736', corC = '#241539' } = {}) {
  ctx.fillStyle = corB; ctx.fillRect(0, y, W, H - y);
  const linhas = 7;
  for (let j = 0; j < linhas; j++) {
    const y0 = y + Math.pow(j / linhas, 1.55) * (H - y);
    const y1 = y + Math.pow((j + 1) / linhas, 1.55) * (H - y);
    const cols = 8, fuga = W / 2 - cam * .5;
    for (let i = -2; i < cols + 2; i++) {
      if ((i + j) % 2) continue;
      const xTopo = fuga + (i - cols / 2) * 118, xTopo1 = fuga + (i + 1 - cols / 2) * 118;
      const esc0 = 1 + (y0 - y) / (H - y) * 1.5, esc1 = 1 + (y1 - y) / (H - y) * 1.5;
      ctx.fillStyle = j % 3 === 2 ? corC : corA;
      poly(ctx, [[fuga + (xTopo - fuga) * esc0, y0], [fuga + (xTopo1 - fuga) * esc0, y0],
        [fuga + (xTopo1 - fuga) * esc1, y1], [fuga + (xTopo - fuga) * esc1, y1]]);
      ctx.fill();
    }
    ctx.strokeStyle = 'rgba(6,8,24,.55)'; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(0, y0); ctx.lineTo(W, y0); ctx.stroke();
  }
  // faixa de sombra no encontro parede/chão
  ctx.fillStyle = grad(ctx, 0, y, 0, y + 90, [[0, 'rgba(4,6,18,.55)'], [1, 'rgba(4,6,18,0)']]);
  ctx.fillRect(0, y, W, 90);
}
function chao(ctx, y, { cor1 = '#1a2148', cor2 = '#0d1230', seed = 9 } = {}) {
  ctx.fillStyle = grad(ctx, 0, y, 0, H, [[0, cor1], [1, cor2]]);
  ctx.fillRect(0, y, W, H - y);
  const R = rng(seed);
  for (let j = 0; j < 6; j++) {
    const yy = y + 30 + j * j * 10 + j * 36, esc = .55 + j * .16;
    for (let i = 0; i < 8; i++) {
      const xx = ((i * 149 + (j % 2) * 70 + R() * 26) % (W + 80)) - 40;
      ctx.fillStyle = `rgba(255,214,160,${.018 + R() * .02})`;
      ell(ctx, xx, yy, 56 * esc, 12 * esc); ctx.fill();
      ctx.strokeStyle = 'rgba(6,8,22,.4)'; ctx.lineWidth = 2;
      ell(ctx, xx, yy, 56 * esc, 12 * esc); ctx.stroke();
    }
  }
}
// chama simples flat: gota laranja + núcleo amarelo, halo quente contido
function chama(ctx, x, y, s, t, fase = 0) {
  const bal = Math.sin(t * 7 + fase) * 6 * s;
  const alt = (104 + 16 * Math.sin(t * 8.3 + fase * 2)) * s;
  ctx.fillStyle = '#ff7a1e';
  ctx.beginPath(); ctx.moveTo(x - 30 * s, y);
  ctx.quadraticCurveTo(x - 34 * s, y - alt * .55, x + bal, y - alt);
  ctx.quadraticCurveTo(x + 34 * s, y - alt * .55, x + 30 * s, y);
  ctx.quadraticCurveTo(x, y + 14 * s, x - 30 * s, y); ctx.closePath(); ctx.fill();
  ctx.fillStyle = '#ffb03a';
  ctx.beginPath(); ctx.moveTo(x - 18 * s, y);
  ctx.quadraticCurveTo(x - 18 * s, y - alt * .38, x + bal * .7, y - alt * .66);
  ctx.quadraticCurveTo(x + 18 * s, y - alt * .38, x + 18 * s, y);
  ctx.quadraticCurveTo(x, y + 9 * s, x - 18 * s, y); ctx.closePath(); ctx.fill();
  ctx.fillStyle = '#ffe9a8';
  ell(ctx, x, y - alt * .16, 9 * s, 15 * s); ctx.fill();
}
// tocha de parede: suporte escuro + chama + halo quente pontual
function tocha(ctx, x, y, t, s = 1) {
  ctx.save();
  ctx.fillStyle = rgrad(ctx, x, y - 60 * s, 6, 210 * s, [
    [0, 'rgba(255,150,60,.30)'], [.5, 'rgba(255,120,45,.12)'], [1, 'rgba(255,120,45,0)']]);
  circ(ctx, x, y - 60 * s, 210 * s); ctx.fill();
  ctx.restore();
  ctx.strokeStyle = '#0c0f26'; ctx.lineWidth = 13 * s; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(x, y + 58 * s); ctx.lineTo(x, y - 6 * s); ctx.stroke();
  ctx.fillStyle = '#232a56';
  poly(ctx, [[x - 30 * s, y - 16 * s], [x + 30 * s, y - 16 * s], [x + 17 * s, y + 26 * s], [x - 17 * s, y + 26 * s]]);
  ctx.fill();
  ctx.fillStyle = '#ff8a2a'; rr(ctx, x - 31 * s, y - 24 * s, 62 * s, 12 * s, 6 * s); ctx.fill();
  chama(ctx, x, y - 22 * s, s, t, x * .37);
}
export function fogueira(ctx, x, y, t, s = 1) {
  ctx.save();
  ctx.fillStyle = rgrad(ctx, x, y - 56 * s, 8, 250 * s, [
    [0, 'rgba(255,150,60,.26)'], [.55, 'rgba(255,120,45,.10)'], [1, 'rgba(255,120,45,0)']]);
  ell(ctx, x, y - 40 * s, 250 * s, 190 * s); ctx.fill();
  ctx.restore();
  glow(ctx, x, y - 60 * s, 150 * s, [255, 130, 50], .3, t, { raios: 0, particulas: 8, seed: x | 0 });
  ctx.fillStyle = '#2a2f52';
  for (let i = 0; i < 7; i++) {
    const a = i / 7 * TAU;
    ell(ctx, x + Math.cos(a) * 92 * s, y + Math.sin(a) * 24 * s, 30 * s, 19 * s); ctx.fill();
  }
  ctx.strokeStyle = '#3a2418'; ctx.lineWidth = 17 * s; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(x - 64 * s, y + 16 * s); ctx.lineTo(x + 64 * s, y - 22 * s); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(x + 64 * s, y + 16 * s); ctx.lineTo(x - 64 * s, y - 22 * s); ctx.stroke();
  chama(ctx, x - 40 * s, y - 6 * s, .72 * s, t, x * .11);
  chama(ctx, x + 40 * s, y - 6 * s, .72 * s, t, x * .23 + 2);
  chama(ctx, x, y - 10 * s, 1.05 * s, t, x * .37 + 4);
}
// Arena do último chefão: parede de faixas verticais navy/vinho, pilares,
// tochas de parede, estandartes vermelhos flat, chão quadriculado.
export function arena(ctx, t, cam = 0) {
  const chaoY = 1478;
  // parede: faixas verticais alternadas navy / vinho
  const faixaW = 135;
  for (let i = -1; i < W / faixaW + 1; i++) {
    ctx.fillStyle = i % 2 ? VINHO : NAVY2;
    ctx.fillRect(i * faixaW - cam * .35, 0, faixaW + 1, chaoY);
    ctx.fillStyle = 'rgba(0,0,0,.28)';
    ctx.fillRect(i * faixaW - cam * .35, 0, 5, chaoY);
  }
  // faixa horizontal escura no topo e rodapé
  ctx.fillStyle = '#0b1030'; ctx.fillRect(0, 0, W, 120);
  ctx.fillStyle = VINHO2; ctx.fillRect(0, 120, W, 16);
  ctx.fillStyle = '#0b1030'; ctx.fillRect(0, chaoY - 54, W, 54);
  // arco central vinho com lua vermelha flat (fundo do trono, sem feixe lavado)
  const vx = W / 2 - cam * .3;
  ctx.fillStyle = '#2c1030';
  ctx.beginPath(); ctx.moveTo(vx - 215, chaoY - 54); ctx.lineTo(vx - 215, 470);
  ctx.quadraticCurveTo(vx, 190, vx + 215, 470); ctx.lineTo(vx + 215, chaoY - 54); ctx.closePath(); ctx.fill();
  ctx.strokeStyle = '#0b1030'; ctx.lineWidth = 14; ctx.stroke();
  ctx.save();
  ctx.beginPath(); ctx.moveTo(vx - 196, chaoY - 54); ctx.lineTo(vx - 196, 478);
  ctx.quadraticCurveTo(vx, 214, vx + 196, 478); ctx.lineTo(vx + 196, chaoY - 54); ctx.closePath(); ctx.clip();
  ctx.fillStyle = '#4a1836'; ctx.fillRect(vx - 200, 200, 400, chaoY);
  ctx.fillStyle = '#ff9d6e'; circ(ctx, vx + 52, 424, 82); ctx.fill();
  ctx.fillStyle = 'rgba(190,90,70,.5)';
  circ(ctx, vx + 22, 452, 16); ctx.fill(); circ(ctx, vx + 88, 388, 11); ctx.fill();
  montanhas(ctx, cam * .2, chaoY - 54, '#22102e', 71, 230);
  ctx.strokeStyle = 'rgba(11,16,48,.85)'; ctx.lineWidth = 7;
  for (let i = -2; i <= 2; i++) { ctx.beginPath(); ctx.moveTo(vx + i * 80, 220); ctx.lineTo(vx + i * 80, chaoY); ctx.stroke(); }
  ctx.restore();
  // pilares laterais + estandarte vermelho + tochas de parede
  for (const sx of [96, W - 96]) {
    const x = sx - cam * .7;
    ctx.fillStyle = '#232a56'; ctx.fillRect(x - 56, 190, 112, chaoY - 190);
    ctx.fillStyle = 'rgba(255,255,255,.07)'; ctx.fillRect(x - 56, 190, 20, chaoY - 190);
    ctx.fillStyle = VINHO2; ctx.fillRect(x - 70, 190, 140, 44); ctx.fillRect(x - 70, chaoY - 98, 140, 44);
    ctx.strokeStyle = 'rgba(6,8,24,.5)'; ctx.lineWidth = 4;
    for (let j = 0; j < 8; j++) { ctx.beginPath(); ctx.moveTo(x - 56, 350 + j * 132); ctx.lineTo(x + 56, 350 + j * 132); ctx.stroke(); }
    const onda = Math.sin(t * 1.7 + sx) * 10;
    ctx.fillStyle = '#b81f30';
    poly(ctx, [[x - 54, 300], [x + 54, 300], [x + 54 + onda, 612], [x + 16 + onda, 544],
      [x - 8 + onda, 634], [x - 34 + onda, 540], [x - 54 + onda, 620]]); ctx.fill();
    ctx.strokeStyle = '#ffb03a'; ctx.lineWidth = 6; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.arc(x + onda * .5, 424, 33, Math.PI * 1.08, Math.PI * 1.92); ctx.stroke();
    ctx.fillStyle = '#ffb03a'; circ(ctx, x + onda * .5, 442, 9); ctx.fill();
    tocha(ctx, x + (sx < W / 2 ? 148 : -148), 880, t, 1.05);
  }
  tocha(ctx, 292 - cam * .5, 660, t, .8);
  tocha(ctx, W - 292 - cam * .5, 660, t, .8);
  sparkles(ctx, t, { n: 14, seed: 77, area: [60, 220, W - 120, 980], alpha: .7 });
  chaoQuadriculado(ctx, chaoY, cam);
  // entulho de batalha flat
  ctx.fillStyle = '#1c1a3e';
  for (const [x, y, r] of [[130, 1572, 52], [206, 1604, 36], [928, 1584, 60], [852, 1618, 38]]) {
    poly(ctx, [[x - r - cam, y], [x - r * .4 - cam, y - r * .8], [x + r * .5 - cam, y - r * .65], [x + r - cam, y]]);
    ctx.fill();
  }
}
function arvore(ctx, x, y, s, cor, seed, t) {
  const R = rng(seed);
  ctx.fillStyle = '#16102c';
  poly(ctx, [[x - 26 * s, y], [x - 13 * s, y - 330 * s], [x + 13 * s, y - 330 * s], [x + 26 * s, y]]); ctx.fill();
  ctx.strokeStyle = '#16102c'; ctx.lineWidth = 15 * s; ctx.lineCap = 'round';
  for (const lado of [-1, 1]) {
    ctx.beginPath(); ctx.moveTo(x, y - 250 * s);
    ctx.quadraticCurveTo(x + lado * 95 * s, y - 330 * s, x + lado * 150 * s, y - 430 * s); ctx.stroke();
  }
  const balanco = Math.sin(t * 1.1 + seed) * 6 * s;
  ctx.fillStyle = cor;
  for (let i = 0; i < 6; i++) {
    const a = R() * TAU, d = R() * 138 * s;
    circ(ctx, x + Math.cos(a) * d + balanco, y - 470 * s + Math.sin(a) * d * .72, (92 + R() * 58) * s); ctx.fill();
  }
}
// Floresta à noite (caça / renascimento): camadas flat escuras saturadas
export function floresta(ctx, t, cam = 0, { amanhecer = 0 } = {}) {
  ceuNoite(ctx, t, { topo: amanhecer ? '#1c2650' : '#0a1233', meio: amanhecer ? '#33355e' : '#131c46',
    baixo: amanhecer ? '#5e2a44' : '#1d173e', luaX: 190, luaY: 235, seed: 13 });
  montanhas(ctx, cam * .22, 1060, '#101a3e', 31, 300);
  const R = rng(41);
  for (let i = 0; i < 7; i++) {
    arvore(ctx, -60 + i * 185 - cam * .45 + R() * 40, 1170, .78 + R() * .3, '#123528', 100 + i, t);
  }
  chao(ctx, 1160, { cor1: '#16302a', cor2: '#0a1a20', seed: 17 });
  // trilha de terra apagada
  ctx.fillStyle = 'rgba(112,88,58,.30)';
  poly(ctx, [[430 - cam * .8, 1160], [650 - cam * .8, 1160], [880 - cam, 1920], [200 - cam, 1920]]); ctx.fill();
  // grama flat + flores pontuais sem blur
  const R2 = rng(43);
  ctx.strokeStyle = 'rgba(72,170,116,.5)'; ctx.lineWidth = 4; ctx.lineCap = 'round';
  for (let i = 0; i < 48; i++) {
    const gx = R2() * W - cam * .9, gy = 1210 + R2() * 640, alt = 24 + R2() * 38;
    ctx.beginPath(); ctx.moveTo(gx, gy);
    ctx.quadraticCurveTo(gx + Math.sin(t * 2 + i) * 7, gy - alt * .6, gx + Math.sin(t * 2 + i) * 12, gy - alt); ctx.stroke();
  }
  for (let i = 0; i < 14; i++) {
    const fx = R2() * W - cam * .9, fy = 1240 + R2() * 560;
    ctx.fillStyle = i % 2 ? '#8fd8e8' : '#e8a8c8'; circ(ctx, fx, fy, 5); ctx.fill();
  }
  arvore(ctx, -84 - cam * 1.25, 1560, 1.34, '#0a241c', 201, t);
  arvore(ctx, W + 78 - cam * 1.25, 1560, 1.42, '#0a241c', 202, t);
  sparkles(ctx, t, { n: 10, seed: 49, area: [60, 640, W - 120, 760], alpha: .55 });
  // vaga-lumes discretos
  const R3 = rng(47);
  for (let i = 0; i < 18; i++) {
    const fx = (R3() * W + Math.sin(t * .7 + i * 2.3) * 44 - cam) % W;
    const fy = 760 + R3() * 760 + Math.cos(t * .9 + i * 1.7) * 30;
    const a = .18 + .5 * Math.abs(Math.sin(t * 1.9 + i * 2.9));
    ctx.fillStyle = `rgba(200,255,150,${.55 * a})`;
    circ(ctx, fx < 0 ? fx + W : fx, fy, 3.2); ctx.fill();
  }
}
function tenda(ctx, x, y, s, cor, t) {
  ctx.fillStyle = cor;
  poly(ctx, [[x - 205 * s, y], [x, y - 315 * s], [x + 205 * s, y]]); ctx.fill();
  ctx.fillStyle = 'rgba(0,0,0,.22)';
  poly(ctx, [[x, y - 315 * s], [x + 205 * s, y], [x, y]]); ctx.fill();
  ctx.strokeStyle = 'rgba(10,12,34,.7)'; ctx.lineWidth = 6 * s;
  ctx.beginPath(); ctx.moveTo(x, y - 315 * s); ctx.lineTo(x, y); ctx.stroke();
  ctx.fillStyle = '#0c0f26';
  poly(ctx, [[x - 62 * s, y], [x, y - 196 * s], [x + 62 * s, y]]); ctx.fill();
  ctx.fillStyle = 'rgba(255,220,170,.26)';
  rr(ctx, x - 148 * s, y - 128 * s, 62 * s, 52 * s, 8 * s); ctx.fill();
  rr(ctx, x + 96 * s, y - 196 * s, 52 * s, 44 * s, 8 * s); ctx.fill();
  ctx.strokeStyle = '#2c1e14'; ctx.lineWidth = 8 * s; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(x, y - 315 * s); ctx.lineTo(x, y - 392 * s); ctx.stroke();
  const onda = Math.sin(t * 4.4 + x) * 9 * s;
  ctx.fillStyle = '#b81f30';
  poly(ctx, [[x, y - 392 * s], [x + 86 * s, y - 368 * s + onda], [x, y - 340 * s]]); ctx.fill();
  ctx.fillStyle = '#e8e2d2';
  for (const lado of [-1, 1]) {
    ctx.save(); ctx.translate(x + lado * 88 * s, y - 16 * s); ctx.rotate(lado * .8);
    rr(ctx, -9 * s, -52 * s, 18 * s, 104 * s, 8 * s); ctx.fill();
    circ(ctx, -11 * s, -56 * s, 14 * s); ctx.fill(); circ(ctx, 11 * s, -56 * s, 14 * s); ctx.fill();
    circ(ctx, -11 * s, 56 * s, 14 * s); ctx.fill(); circ(ctx, 11 * s, 56 * s, 14 * s); ctx.fill();
    ctx.restore();
  }
}
export function cranio(ctx, x, y, s, rot = 0) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s);
  ctx.fillStyle = '#e8e2d2';
  ell(ctx, 0, -16, 46, 42); ctx.fill();
  rr(ctx, -30, 12, 60, 34, 10); ctx.fill();
  ctx.fillStyle = '#14102c';
  circ(ctx, -19, -14, 13); ctx.fill(); circ(ctx, 19, -14, 13); ctx.fill();
  poly(ctx, [[0, 2], [-8, 18], [8, 18]]); ctx.fill();
  ctx.strokeStyle = 'rgba(20,16,44,.75)'; ctx.lineWidth = 4;
  for (let i = -2; i <= 2; i++) { ctx.beginPath(); ctx.moveTo(i * 13, 20); ctx.lineTo(i * 13, 42); ctx.stroke(); }
  ctx.restore();
}
// Acampamento goblin vazio: tendas flat, ossos, fogueira acesa, panela
export function acampamento(ctx, t, cam = 0) {
  floresta(ctx, t, cam);
  tenda(ctx, 212 - cam * .75, 1386, .92, '#5e4630', t);
  tenda(ctx, 884 - cam * .75, 1402, 1.02, '#4a2c44', t);
  tenda(ctx, 548 - cam * .6, 1268, .68, '#54462e', t);
  ctx.strokeStyle = 'rgba(16,12,8,.85)'; ctx.lineWidth = 4;
  ctx.beginPath(); ctx.moveTo(300 - cam * .75, 1120);
  ctx.quadraticCurveTo(548 - cam * .75, 1216, 796 - cam * .75, 1112); ctx.stroke();
  for (let i = 0; i < 6; i++) {
    const u = (i + .5) / 6;
    const x = lerp(300, 796, u) - cam * .75;
    const y = (1 - u) ** 2 * 1120 + 2 * (1 - u) * u * 1216 + u * u * 1112;
    ctx.fillStyle = i % 2 ? '#6e9484' : '#9aae8e';
    ell(ctx, x, y + 34, 17, 34); ctx.fill();
    poly(ctx, [[x - 15, y + 62], [x + 15, y + 62], [x, y + 92]]); ctx.fill();
  }
  fogueira(ctx, 548 - cam, 1536, t, 1.06);
  ctx.strokeStyle = '#1e150e'; ctx.lineWidth = 9; ctx.lineCap = 'round';
  for (const lado of [-1, 1]) {
    ctx.beginPath(); ctx.moveTo(548 - cam + lado * 118, 1546);
    ctx.lineTo(548 - cam + lado * 22, 1318); ctx.stroke();
  }
  ctx.fillStyle = '#333a5e'; ell(ctx, 548 - cam, 1426, 86, 52); ctx.fill();
  ctx.fillStyle = '#6aa844'; ell(ctx, 548 - cam, 1396, 76, 20); ctx.fill();
  ctx.fillStyle = 'rgba(220,255,190,.8)';
  for (let i = 0; i < 4; i++) {
    const bx = 548 - cam - 44 + i * 30, by = 1392 + Math.sin(t * 5 + i * 2) * 4;
    circ(ctx, bx, by, 8 + (i % 2) * 4); ctx.fill();
  }
  ctx.save(); ctx.globalAlpha = .26; ctx.fillStyle = '#d8e8dc';
  for (let i = 0; i < 5; i++) {
    const u = (t * .32 + i / 5) % 1;
    ell(ctx, 548 - cam + Math.sin(t * 2 + i * 2.4) * 26 * u, 1370 - u * 210, 20 + u * 42, 14 + u * 26); ctx.fill();
  }
  ctx.restore();
  cranio(ctx, 196 - cam, 1596, .92, -.14);
  cranio(ctx, 916 - cam, 1622, 1.04, .18);
  cranio(ctx, 796 - cam, 1564, .66, .4);
  ctx.fillStyle = '#e8e2d2';
  const R = rng(53);
  for (let i = 0; i < 10; i++) {
    const x = 90 + R() * 900 - cam, y = 1560 + R() * 190;
    ctx.save(); ctx.translate(x, y); ctx.rotate(R() * TAU);
    rr(ctx, -7, -38, 14, 76, 6); ctx.fill();
    circ(ctx, -9, -42, 11); ctx.fill(); circ(ctx, 9, -42, 11); ctx.fill();
    circ(ctx, -9, 42, 11); ctx.fill(); circ(ctx, 9, 42, 11); ctx.fill();
    ctx.restore();
  }
  for (const [bx, by] of [[118, 1436], [972, 1452]]) {
    ctx.fillStyle = '#4e3826';
    rr(ctx, bx - 44 - cam, by, 88, 128, 16); ctx.fill();
    ctx.strokeStyle = 'rgba(16,12,8,.7)'; ctx.lineWidth = 6;
    ctx.beginPath(); ctx.moveTo(bx - 44 - cam, by + 34); ctx.lineTo(bx + 44 - cam, by + 34); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(bx - 44 - cam, by + 94); ctx.lineTo(bx + 44 - cam, by + 94); ctx.stroke();
  }
}
// Escuridão do uivo: navy quase preto, silhuetas flat, névoa leve
export function escuridao(ctx, t, cam = 0) {
  ctx.fillStyle = grad(ctx, 0, 0, 0, H, [[0, '#060a20'], [.6, '#0c1230'], [1, '#070a1c']]);
  ctx.fillRect(0, 0, W, H);
  const R = rng(59);
  for (let i = 0; i < 60; i++) {
    ctx.fillStyle = `rgba(200,215,255,${.2 + .4 * Math.abs(Math.sin(t * 1.2 + R() * TAU))})`;
    circ(ctx, R() * W, R() * 820, .8 + R() * 1.6); ctx.fill();
  }
  sparkles(ctx, t, { n: 10, seed: 63, area: [40, 140, W - 80, 760], alpha: .6 });
  glow(ctx, 872, 228, 100, [190, 210, 255], .15, t, { raios: 0, particulas: 0 });
  ctx.fillStyle = '#e8e2c8'; circ(ctx, 872, 228, 50); ctx.fill();
  montanhas(ctx, cam * .25, 1180, '#0e1636', 61, 330);
  for (let i = 0; i < 6; i++) arvore(ctx, -40 + i * 215 - cam * .5, 1330, 1.05, '#0a2018', 300 + i, t);
  chao(ctx, 1320, { cor1: '#111a30', cor2: '#060a1c', seed: 23 });
  ctx.save();
  for (let j = 0; j < 5; j++) {
    const y = 1240 + j * 118, desl = Math.sin(t * .34 + j * 1.7) * 70;
    ctx.fillStyle = `rgba(170,195,235,${.03 + j * .01})`;
    for (let i = 0; i < 4; i++) { ell(ctx, 120 + i * 300 + desl, y, 230, 40 + j * 7); ctx.fill(); }
  }
  ctx.restore();
  arvore(ctx, -96 - cam * 1.2, 1620, 1.5, '#061812', 401, t);
  arvore(ctx, W + 88 - cam * 1.2, 1620, 1.56, '#061812', 402, t);
}
