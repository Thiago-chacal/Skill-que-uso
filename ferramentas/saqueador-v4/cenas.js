// "Saqueador — Parte 1" RPG isekai no estilo da referência (@vulgodree), 17 cenas,
// seek(t) determinístico. Fundo navy/vinho, glow contido e pontual (brilho
// .15-.35, só momentos de poder), Archivo Black branco/amarelo com contorno
// navy grosso, faixas vermelhas, selo circular navy/borda laranja, UI limpa.
import { W, H, clamp, lerp, smooth, easeOut, easeIn, easeInOut, easeOutBack, easeOutElastic,
  bump, track, rng, TAU, rr, circ, ell, poly, grad, rgrad, texto, painel, faixaVermelha, seloCircular,
  glow, faiscas, brasas, vinheta, FONTE } from './lib.js';
import { arena, floresta, acampamento, escuridao, fogueira, cranio } from './cenarios.js';
import { ELENCO, pose, mixPose, personagem, demonio, espada, arco, cajado, adaga, shade } from './personagens.js';
import { DURACOES } from './duracoes.js';
import { aura, shockwave, speedLines, portal, glitchFatias, aberracao, bloom,
  foreground, grao, poeiraAmbiente, poeira } from './fx4.js';
import { cameraEm } from './camera.bundle.js';

const TEXTOS = [
  'Seus amigos te mataram só pra ver o que caía do seu corpo. Você era nível noventa e nove, o mais forte do grupo.',
  'Vocês derrubaram o último chefão, o demônio de chifres. Chefão derrotado! Você baixou a guarda. Foi seu maior erro.',
  'O golpe veio pelas costas. Seu corpo virou luz, e todos os seus itens caíram no chão, brilhando.',
  'O mago pegou seu anel. A arqueira, um item raro. O ladino, suas botas. A companheira de capa ficou com a sua capa.',
  'Pra você, sobrou uma pedra rachada. Eles riram e chamaram de lixo. Depois foram embora.',
  'Um ano depois, você acordou nível um. Sem itens, sem poderes, sem classe. Só com a memória da vida passada.',
  'Todo dia, você caçava na floresta com uma espada velha. Dano três, durabilidade dois de cinquenta.',
  'Nível dois. Nível três. Um goblin fugiu, e você seguiu até um acampamento vazio: tendas, ossos e fogueira acesa.',
  'Era armadilha. Um círculo roxo acendeu, e surgiu o Xamã Goblin. Nível doze. Quatro vezes você.',
  'Ele bloqueou com o cajado, o corte se fechou, raízes prenderam suas pernas. A esfera roxa quebrou sua espada.',
  'Você caiu, a visão escureceu, e ecoou aquela palavra: lixo. Mas você recusou morrer de novo.',
  'O sistema acendeu em ouro. Nova classe: Saqueador. Aceitar? Sua mão tremia, e você tocou no sim.',
  'Sua mão brilhou: Golpe de Herói, dano vezes três, que só acende quase morrendo ou salvando alguém. Você atravessou a esfera e cravou a lâmina quebrada no núcleo dele.',
  'O xamã virou luz. Nível cinco! Saqueador sempre pega o drop: Pele de Goblin rara, metade do dano, e Presa Dupla, dois golpes seguidos.',
  'E você roubou o poder dele: Esfera Roxa, a cada cinco segundos. Quem caçava virou o caçador.',
  'Longe, olhos de fogo acenderam na escuridão. Um uivo cortou a noite. Os goblins fugiam dele, não de você.',
  'Escolha: um, ir atrás do uivo. Dois, caçar itens melhores. Comenta um ou dois. A parte dois é você que escolhe.',
];
const NOMES = ['gancho', 'chefao', 'traicao', 'loot', 'pedra', 'renasce', 'caca', 'acampamento',
  'armadilha', 'luta', 'queda', 'saqueador', 'golpe-heroi', 'drops', 'poder-roubado', 'uivo', 'escolha'];
export const CENAS = NOMES.map((nome, i) => ({ nome, dur: DURACOES[i], texto: TEXTOS[i] }));
export const DURACAO = CENAS.reduce((a, c) => a + c.dur, 0);
const INICIOS = []; { let acc = 0; for (const c of CENAS) { INICIOS.push(acc); acc += c.dur; } }

const P = {
  idle: pose({ armL: [-.34, .5], armR: [.34, .5] }),
  triste: pose({ lean: -.06, head: .16, armL: [-.18, .14], armR: [.18, .14], expr: 'triste' }),
  aponta: pose({ lean: .1, armL: [-.34, .5], armR: [1.48, -.06] }),
  bracosAbertos: pose({ armL: [-1.28, .16], armR: [1.28, .16], expr: 'determinado' }),
  comemora: pose({ armL: [-2.72, .22], armR: [2.72, .22], expr: 'feliz', bob: -16 }),
  surpreso: pose({ lean: -.14, armL: [-.88, .85], armR: [.88, .85], expr: 'surpreso', crouch: .25 }),
  caido: pose({ lean: -.5, crouch: .85, armL: [-.95, .3], armR: [.55, .75], legL: .8, legR: -.5, expr: 'preocupado' }),
  joelhos: pose({ lean: .18, crouch: .92, head: .3, armL: [-.5, .25], armR: [.62, .3], legL: .95, legR: .85, expr: 'triste' }),
  golpe: pose({ lean: .34, armL: [-.55, .65], armR: [2.25, -.12], legL: .55, legR: -.45, expr: 'grito' }),
  guarda: pose({ lean: .14, crouch: .3, armL: [-.7, .9], armR: [.95, -.5], legL: .4, legR: -.4, expr: 'determinado' }),
  ri: pose({ lean: -.1, head: -.18, armL: [-.9, 1.15], armR: [.9, 1.15], expr: 'feliz' }),
};
function andar(t, vel = 7, amp = .62) {
  const f = Math.sin(t * vel);
  return pose({ lean: .12, bob: -Math.abs(Math.cos(t * vel)) * 13,
    armL: [-.34 + f * .55, .5], armR: [.34 - f * .55, .5],
    legL: f * amp, legR: -f * amp, expr: 'determinado' });
}
function correr(t, expr = 'determinado') {
  const f = Math.sin(t * 11);
  return pose({ lean: .30, bob: -Math.abs(Math.cos(t * 11)) * 20,
    armL: [-.5 + f * .95, 1.1], armR: [.5 - f * .95, 1.1],
    legL: f * 1.05, legR: -f * 1.05, expr });
}
// ---------- HUD / sistema ----------
function janela(ctx, x, y, titulo, linhas, { alpha = 1, escala = 1, glitch = 0, t = 0, borda = 'rgba(140,175,255,.75)', tituloCor = '#ffb03a' } = {}) {
  ctx.save(); ctx.translate(x, y); ctx.scale(escala, escala); ctx.translate(-x, -y);
  const gx = glitch ? Math.sin(t * 47) * 9 * glitch : 0;
  const h = 118 + linhas.length * 56;
  painel(ctx, x - 300 + gx, y - h / 2, 600, h, { alpha, borda: glitch > .3 ? 'rgba(255,110,140,.9)' : borda });
  texto(ctx, titulo, x + gx, y - h / 2 + 52, { font: `44px ${FONTE}`, fill: tituloCor, lw: 0, alpha });
  linhas.forEach(([k, v, c], i) => {
    const yy = y - h / 2 + 122 + i * 56;
    const jx = glitch ? Math.sin(t * 53 + i * 7) * 7 * glitch : 0;
    texto(ctx, k, x - 262 + gx, yy, { font: `32px ${FONTE}`, fill: 'rgba(168,188,232,.85)', lw: 0, align: 'left', alpha });
    texto(ctx, v, x + 262 + gx + jx, yy, { font: `${v.length > 12 ? 32 : 38}px ${FONTE}`, fill: c || '#fff', lw: 0, align: 'right', alpha });
  });
  if (glitch > .25) {
    ctx.globalCompositeOperation = 'lighter';
    for (let i = 0; i < 4; i++) {
      const yy = y - h / 2 + ((t * 613 + i * 71) % h);
      ctx.fillStyle = i % 2 ? `rgba(255,60,110,${.12 * glitch})` : `rgba(60,220,255,${.12 * glitch})`;
      ctx.fillRect(x - 300 + gx + Math.sin(t * 39 + i) * 16, yy, 600, 9);
    }
  }
  ctx.restore();
}
function barraChefe(ctx, nome, nivel, frac, alpha = 1, cor = '#ff5a4a') {
  ctx.save(); ctx.globalAlpha = alpha;
  texto(ctx, nome, 64, 104, { font: `42px ${FONTE}`, fill: '#ffffff', align: 'left', lw: 9 });
  texto(ctx, nivel, W - 64, 104, { font: `40px ${FONTE}`, fill: '#ffb03a', align: 'right', lw: 9 });
  rr(ctx, 60, 138, W - 120, 42, 21);
  ctx.fillStyle = 'rgba(13,19,48,.92)'; ctx.fill();
  ctx.strokeStyle = 'rgba(255,176,58,.8)'; ctx.lineWidth = 2.5; ctx.stroke();
  if (frac > 0) {
    rr(ctx, 66, 144, (W - 132) * clamp(frac, 0, 1), 30, 15);
    ctx.fillStyle = cor; ctx.fill();
  }
  ctx.restore();
}
function selo(ctx, x, y, linhas, escala, { rot = -.03, faixa = false } = {}) {
  if (escala <= 0) return;
  ctx.save(); ctx.translate(x, y); ctx.scale(escala, escala); ctx.rotate(rot);
  if (faixa) {
    let larg = 0, alt = 0;
    for (const [txt, , tam] of linhas) {
      ctx.font = `${tam}px ${FONTE}`;
      larg = Math.max(larg, ctx.measureText(txt).width); alt += tam * 1.08;
    }
    faixaVermelha(ctx, 0, 0, larg + 110, alt + 56);
  }
  linhas.forEach(([s, cor, tam], i) => {
    texto(ctx, s, 0, (i - (linhas.length - 1) / 2) * (tam * 1.08),
      { font: `${tam}px ${FONTE}`, fill: cor, lw: Math.round(tam * .17) });
  });
  ctx.restore();
}
function legenda(ctx, cena, local) {
  const tempos = (typeof window !== 'undefined' && window.__PALAVRAS) ? window.__PALAVRAS[cena.nome] : null;
  const palavras = cena.texto.replace(/[.,!?:]/g, '').split(/\s+/).filter(Boolean);
  const total = palavras.length;
  let idx;
  if (tempos && tempos.length === total) {
    idx = tempos.findIndex(w => local < w.fim);
    if (idx < 0) idx = total - 1;
    if (local > tempos[total - 1].fim + .45) return; // voz acabou: some
  } else {
    idx = Math.floor(clamp(local / cena.dur, 0, .999) * total);
  }
  const bloco = Math.floor(idx / 3);
  const grupo = palavras.slice(bloco * 3, bloco * 3 + 3);
  const iniBloco = tempos && tempos[bloco * 3] ? tempos[bloco * 3].ini : bloco * cena.dur / Math.ceil(total / 3);
  const entrada = bump(local, iniBloco, iniBloco + .3);
  const sobe = clamp((local - iniBloco) / .22, 0, 1);
  ctx.save();
  ctx.translate(W / 2, 1752 + (1 - easeOut(sobe)) * 26);
  ctx.scale(1 + entrada * .035, 1 + entrada * .035);
  ctx.font = `84px ${FONTE}`;
  const larguras = grupo.map(p => ctx.measureText(p.toUpperCase()).width);
  const totalL = larguras.reduce((a, b) => a + b, 0) + (grupo.length - 1) * 34;
  const escalaLeg = Math.min(1, 980 / totalL);
  ctx.scale(escalaLeg, escalaLeg);
  let x = -totalL / 2;
  grupo.forEach((p, i) => {
    const gi = bloco * 3 + i, ativa = gi === idx, jaFoi = gi < idx;
    const pop = ativa && tempos ? 1 + .13 * bump(local, tempos[gi].ini, tempos[gi].ini + .24) : 1;
    ctx.save(); ctx.translate(x + larguras[i] / 2, ativa ? -8 : 4); ctx.scale(pop, pop);
    texto(ctx, p.toUpperCase(), 0, 0, {
      font: `84px ${FONTE}`, fill: ativa ? '#ffb03a' : jaFoi ? 'rgba(255,255,255,.82)' : '#ffffff', lw: 17 });
    ctx.restore();
    x += larguras[i] + 34;
  });
  ctx.restore();
}
function fadeCena(ctx, local, dur) {
  const a = Math.max(smooth(.22, 0, local), smooth(dur - .22, dur, local)) * .92;
  if (a > .01) { ctx.fillStyle = `rgba(3,4,12,${a})`; ctx.fillRect(0, 0, W, H); }
}
// arco de slash com núcleo branco (timing: antecipação -> corte -> dissipa)
function slash(ctx, x, y, raio, u, { cor = [170, 225, 255], aIni = -2.4, aFim = .7 } = {}) {
  if (u <= 0 || u >= 1) return;
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  const a0 = lerp(aIni, aFim, easeOut(u)), alpha = Math.sin(u * Math.PI);
  for (const [larg, c] of [[86, .16], [48, .34], [18, .95]]) {
    ctx.strokeStyle = c > .9 ? `rgba(255,255,255,${c * alpha})` : `rgba(${cor[0]},${cor[1]},${cor[2]},${c * alpha})`;
    ctx.lineWidth = larg; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.arc(x, y, raio, a0 - 1.25, a0); ctx.stroke();
  }
  ctx.restore();
}
function anelLevelUp(ctx, x, yChao, t, t0, { cor = '255,214,120' } = {}) {
  for (let i = 0; i < 3; i++) {
    const ru = clamp((t - t0 - i * .5) / 1.1, 0, 1);
    if (ru <= 0 || ru >= 1) continue;
    ctx.save(); ctx.globalCompositeOperation = 'lighter';
    ctx.strokeStyle = `rgba(${cor},${(1 - ru) * .8})`; ctx.lineWidth = 9;
    ell(ctx, x, lerp(yChao, yChao - 720, easeOut(ru)), lerp(120, 300, ru), lerp(34, 84, ru)); ctx.stroke();
    ctx.restore();
  }
}
function colunaLuz(ctx, x, yChao, intensidade, cor = '255,205,110') {
  if (intensidade <= .02) return;
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  const larg = 150 + intensidade * 110;
  ctx.fillStyle = grad(ctx, x, 220, x, yChao, [
    [0, `rgba(${cor},0)`], [.55, `rgba(${cor},${.06 * intensidade})`], [1, `rgba(${cor},${.12 * intensidade})`]]);
  poly(ctx, [[x - larg * .42, 220], [x + larg * .42, 220], [x + larg, yChao], [x - larg, yChao]]); ctx.fill();
  ctx.restore();
}
function esferaRoxa(ctx, x, y, r, t, { alpha = 1 } = {}) {
  ctx.save(); ctx.globalAlpha = alpha;
  glow(ctx, x, y, r * 1.35, [185, 110, 255], .38, t, { raios: 0, particulas: 8, seed: 301 });
  ctx.fillStyle = grad(ctx, x - r * .5, y - r * .6, x + r * .6, y + r * .7,
    [[0, '#f0dcff'], [.4, '#c39bff'], [.75, '#8e3ae8'], [1, '#4e1c8e']]);
  circ(ctx, x, y, r); ctx.fill();
  // redemoinho interno
  ctx.strokeStyle = 'rgba(255,255,255,.65)'; ctx.lineWidth = r * .13; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.arc(x, y, r * .55, t * 5.2, t * 5.2 + 3.6); ctx.stroke();
  ctx.strokeStyle = 'rgba(90,30,160,.7)';
  ctx.beginPath(); ctx.arc(x, y, r * .78, -t * 3.8, -t * 3.8 + 2.6); ctx.stroke();
  ctx.fillStyle = 'rgba(255,255,255,.9)'; circ(ctx, x - r * .34, y - r * .42, r * .2); ctx.fill();
  ctx.restore();
}
// ícones de item (loot / drops)
function iconeItem(ctx, tipo, x, y, s, t) {
  const prop = (typeof window !== 'undefined' && window.__props) ? window.__props[tipo] : null;
  if (prop) {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    ctx.shadowColor = 'rgba(0,0,0,.45)'; ctx.shadowBlur = 22; ctx.shadowOffsetY = 14;
    if (tipo === 'pedra') ctx.filter = 'saturate(.3) brightness(.82)'; // pedra-lixo: sem brilho neon
    ctx.drawImage(prop, -108, -114, 216, 216);
    ctx.restore(); return;
  }
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  if (tipo === 'anel') {
    ctx.strokeStyle = '#f2b33d'; ctx.lineWidth = 17;
    circ(ctx, 0, 22, 46); ctx.stroke();
    ctx.fillStyle = '#7ee8fa';
    poly(ctx, [[0, -72], [30, -34], [0, -4], [-30, -34]]); ctx.fill();
    ctx.fillStyle = 'rgba(255,255,255,.85)'; circ(ctx, -10, -44, 8); ctx.fill();
  } else if (tipo === 'botas') {
    for (const lado of [-1, 1]) {
      ctx.fillStyle = grad(ctx, 0, -70, 0, 60, [[0, '#8e5a2a'], [1, '#54341a']]);
      poly(ctx, [[lado * 38 - 30, -72], [lado * 38 + 30, -72], [lado * 38 + 30, 18],
        [lado * 38 + 66, 34], [lado * 38 + 66, 62], [lado * 38 - 30, 62]]); ctx.fill();
      ctx.fillStyle = '#ffd166'; rr(ctx, lado * 38 - 32, -78, 64, 20, 8); ctx.fill();
      ctx.fillStyle = '#7ee8fa'; circ(ctx, lado * 38, 2, 10); ctx.fill();
    }
  } else if (tipo === 'capa') {
    const onda = Math.sin(t * 3.2) * 10;
    ctx.fillStyle = grad(ctx, 0, -80, 0, 90, [[0, '#7a3ab0'], [1, '#3e1c62']]);
    ctx.beginPath(); ctx.moveTo(-52, -78);
    ctx.quadraticCurveTo(-96 + onda, 10, -78 + onda, 88);
    ctx.quadraticCurveTo(0, 58, 78 - onda, 88);
    ctx.quadraticCurveTo(96 - onda, 10, 52, -78);
    ctx.quadraticCurveTo(0, -52, -52, -78); ctx.closePath(); ctx.fill();
    ctx.fillStyle = '#ffd166'; circ(ctx, 0, -66, 15); ctx.fill();
    ctx.fillStyle = '#ff8fb3'; circ(ctx, 0, -66, 7); ctx.fill();
  } else if (tipo === 'pedra') {
    ctx.fillStyle = grad(ctx, -60, -60, 60, 60, [[0, '#7a766e'], [1, '#45423c']]);
    poly(ctx, [[-62, 34], [-44, -38], [6, -64], [56, -30], [64, 38], [10, 58], [-40, 52]]); ctx.fill();
    ctx.strokeStyle = '#26231e'; ctx.lineWidth = 6; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(-6, -60); ctx.lineTo(8, -14); ctx.lineTo(-14, 22); ctx.lineTo(2, 54); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(8, -14); ctx.lineTo(48, -2); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(-14, 22); ctx.lineTo(-50, 30); ctx.stroke();
  } else if (tipo === 'pele') {
    ctx.fillStyle = grad(ctx, 0, -80, 0, 90, [[0, '#5eb84e'], [1, '#2c6636']]);
    ctx.beginPath(); ctx.moveTo(-58, -72);
    ctx.quadraticCurveTo(-92, 6, -70, 86);
    ctx.quadraticCurveTo(-30, 56, 0, 88);
    ctx.quadraticCurveTo(32, 56, 70, 86);
    ctx.quadraticCurveTo(92, 6, 58, -72);
    ctx.quadraticCurveTo(0, -44, -58, -72); ctx.closePath(); ctx.fill();
    ctx.strokeStyle = 'rgba(20,60,30,.6)'; ctx.lineWidth = 5;
    for (const [px, py] of [[-30, -20], [26, -34], [-8, 26], [38, 30], [-44, 38]]) {
      ctx.beginPath(); ctx.arc(px, py, 15, .3, 2.6); ctx.stroke();
    }
    ctx.fillStyle = '#e8e2d2'; circ(ctx, 0, -60, 13); ctx.fill();
  } else if (tipo === 'presa') {
    for (const lado of [-1, 1]) {
      ctx.save(); ctx.translate(lado * 40, 0); ctx.rotate(lado * .16);
      ctx.fillStyle = grad(ctx, 0, -86, 0, 80, [[0, '#fff8e2'], [1, '#c9b896']]);
      ctx.beginPath(); ctx.moveTo(-30, -82);
      ctx.quadraticCurveTo(-34, 10, -4, 84);
      ctx.quadraticCurveTo(16, 10, 30, -82);
      ctx.quadraticCurveTo(0, -62, -30, -82); ctx.closePath(); ctx.fill();
      ctx.fillStyle = '#8e2a3e'; rr(ctx, -32, -92, 64, 24, 9); ctx.fill();
      ctx.restore();
    }
  } else if (tipo === 'esfera') {
    esferaRoxa(ctx, 0, 0, 62, t);
  } else if (tipo === 'espada-velha') {
    espada(ctx, 0, 46, .5, .62, { velha: true, t });
  }
  ctx.restore();
}
function cartaoItem(ctx, x, y, tipo, nome, raridade, cor, efeito, entra, t) {
  if (entra <= 0) return;
  ctx.save(); ctx.translate(x, y); ctx.scale(entra, entra);
  glow(ctx, 0, -46, 140, cor === '#ffd166' ? [255, 209, 102] : cor === '#6ee89a' ? [110, 232, 154] : [195, 155, 255],
    .25, t, { raios: 0, particulas: 6, seed: x | 0 });
  painel(ctx, -252, -196, 504, 392, { borda: cor });
  iconeItem(ctx, tipo, 0, -78, .92, t);
  texto(ctx, nome, 0, 52, { font: `${nome.length > 13 ? 44 : 52}px ${FONTE}`, fill: '#fff', lw: 0 });
  texto(ctx, raridade, 0, 112, { font: `40px ${FONTE}`, fill: cor, lw: 0 });
  texto(ctx, efeito, 0, 160, { font: `30px ${FONTE}`, fill: 'rgba(200,220,255,.92)', lw: 0 });
  ctx.restore();
}
function danoFlutuante(ctx, x, y, s, u, cor = '#ff5a6e', tam = 92) {
  if (u <= 0 || u >= 1) return;
  const esc = easeOutBack(clamp(u * 3, 0, 1));
  ctx.save(); ctx.translate(x, y - easeOut(u) * 130); ctx.scale(esc, esc); ctx.rotate(-.05);
  ctx.globalAlpha = u > .72 ? 1 - (u - .72) / .28 : 1;
  texto(ctx, s, 0, 0, { font: `${tam}px ${FONTE}`, fill: cor, lw: 16 });
  ctx.restore();
}
const GRUPO = [
  { pal: ELENCO.mago, cor: [120, 160, 255], seed: 3 },
  { pal: ELENCO.arqueira, cor: [140, 255, 170], seed: 6 },
  { pal: ELENCO.ladino, cor: [126, 232, 250], seed: 8 },
  { pal: ELENCO.companheira, cor: [255, 160, 210], seed: 9 },
];

const CENAS_FN = [
  // 1 GANCHO — herói Nv.99 brilhando, amigos atrás, selo da traição
  (ctx, t, d) => {
    arena(ctx, t, Math.sin(t * .5) * 20);
    brasas(ctx, t, { n: 56, cor: '255,150,80' });
    demonio(ctx, 856, 1472, .8, t, { caido: 1, raiva: 0, alpha: .82 });
    const xs = [172, 352, 728, 908];
    GRUPO.forEach((g, i) => {
      personagem(ctx, xs[i], 1412, .72, g.pal,
        pose({ ...P.idle, expr: i % 2 ? 'neutro' : 'determinado' }), t,
        { brilho: .22, corBrilho: g.cor, seed: g.seed });
    });
    const esc = lerp(.94, 1.05, easeInOut(clamp(t / d, 0, 1)));
    const heroi = personagem(ctx, W / 2, 1536, esc, ELENCO.heroi99,
      pose({ lean: .06, armL: [-.5, .55], armR: [2.62, -.1], expr: 'determinado', legL: .3, legR: -.3 }), t,
      { brilho: .32, corBrilho: [255, 196, 92], seed: 1 });
    espada(ctx, heroi.maoR[0], heroi.maoR[1], -.5 + Math.sin(t * 1.8) * .05, 1.02, { brilho: .25, t });
    selo(ctx, W / 2, 330, [['SEUS AMIGOS', '#ffffff', 92], ['TE MATARAM', '#ffb03a', 112]],
      easeOutBack(clamp(t / .55, 0, 1)), { faixa: true });
    const nv = easeOutElastic(clamp((t - d * .52) / .7, 0, 1));
    if (nv > 0) {
      ctx.save(); ctx.translate(W / 2, 612); ctx.scale(nv, nv);
      seloCircular(ctx, 0, 0, 168);
      texto(ctx, 'NÍVEL', 0, -52, { font: `58px ${FONTE}`, fill: '#ffffff', lw: 10 });
      texto(ctx, '99', 0, 48, { font: `118px ${FONTE}`, fill: '#ffb03a', lw: 14 });
      ctx.restore();
    }
  },
  // 2 CHEFÃO — grupo derruba o demônio, banner, guarda baixa
  (ctx, t, d) => {
    const shake = bump(t, d * .42, d * .58) * 15;
    ctx.save(); ctx.translate(Math.sin(t * 57) * shake, Math.cos(t * 49) * shake * .7);
    arena(ctx, t, Math.sin(t * .4) * 16);
    brasas(ctx, t, { n: 60, cor: '255,150,80' });
    const cai = smooth(d * .40, d * .62, t);
    demonio(ctx, 706, 1472, .88, t, { caido: cai, raiva: 1 - cai });
    barraChefe(ctx, 'DEMÔNIO DE CHIFRES', 'Nv. 99', 1 - smooth(d * .06, d * .46, t), smooth(.3, .8, t));
    // grupo atacando à esquerda
    const mago = personagem(ctx, 138, 1448, .8, ELENCO.mago,
      pose({ lean: .18, armL: [-.5, .6], armR: [1.5, -.1], expr: 'determinado' }), t,
      { brilho: .25, corBrilho: [120, 160, 255], seed: 3 });
    cajado(ctx, mago.maoR[0], mago.maoR[1], .95, .8, { t, cor: [130, 180, 255] });
    if (t < d * .44) { // feixe do mago
      ctx.save(); ctx.globalCompositeOperation = 'lighter';
      for (const [larg, cor] of [[54, 'rgba(120,170,255,.30)'], [26, 'rgba(170,215,255,.55)'], [10, 'rgba(255,255,255,.95)']]) {
        ctx.strokeStyle = cor; ctx.lineWidth = larg; ctx.lineCap = 'round';
        ctx.beginPath(); ctx.moveTo(mago.maoR[0] + 150, mago.maoR[1] - 96);
        ctx.quadraticCurveTo(500, 760 + Math.sin(t * 9) * 26, 742, 880); ctx.stroke();
      }
      ctx.restore();
      faiscas(ctx, 742, 880, Math.floor(t / .8) * .8, t, { n: 18, cor: [170, 215, 255], seed: 411, forca: 460 });
    }
    const arq = personagem(ctx, 322, 1478, .84, ELENCO.arqueira,
      pose({ lean: .1, armL: [1.52, -.04], armR: [.72, 1.5], expr: 'determinado' }), t,
      { brilho: .24, corBrilho: [140, 255, 170], seed: 6 });
    arco(ctx, arq.maoL[0], arq.maoL[1], .12, .86, { t, puxado: t < d * .44 ? .55 + .45 * Math.sin(t * 4.2) : 0 });
    if (t > d * .12 && t < d * .46) { // flechas voando
      for (let i = 0; i < 3; i++) {
        const u = ((t - d * .12) * 1.7 + i / 3) % 1;
        const fx = lerp(470, 742, easeIn(u)), fy = lerp(1010, 920, u) - Math.sin(u * Math.PI) * 90;
        ctx.save(); ctx.translate(fx, fy); ctx.rotate(.18);
        ctx.strokeStyle = '#c9a86a'; ctx.lineWidth = 7; ctx.lineCap = 'round';
        ctx.beginPath(); ctx.moveTo(-58, 0); ctx.lineTo(44, 0); ctx.stroke();
        ctx.fillStyle = '#dbe4f8'; poly(ctx, [[44, -12], [78, 0], [44, 12]]); ctx.fill();
        ctx.restore();
      }
    }
    // herói: golpe final -> comemora -> baixa a guarda
    const golpeU = bump(t, d * .16, d * .40);
    const baixa = smooth(d * .66, d * .84, t);
    let p = mixPose(P.guarda, P.golpe, golpeU);
    p = mixPose(p, P.comemora, bump(t, d * .48, d * .70));
    p = mixPose(p, pose({ ...P.idle, expr: 'feliz', head: -.08 }), baixa);
    const hx = lerp(500, 452, baixa);
    const heroi = personagem(ctx, hx, 1536, 1.0, ELENCO.heroi99, p, t,
      { brilho: .3, corBrilho: [255, 196, 92], seed: 1 });
    espada(ctx, heroi.maoR[0], heroi.maoR[1], lerp(-2.35, .5, baixa) + golpeU * 1.5, 1.0, { brilho: .22, t });
    slash(ctx, 640, 1020, 330, clamp((t - d * .24) / (d * .16), 0, 1), { cor: [255, 214, 120] });
    danoFlutuante(ctx, 760, 700, '-48.200', clamp((t - d * .30) / (d * .22), 0, 1), '#ff5a6e', 96);
    ctx.restore();
    const banner = easeOutBack(clamp((t - d * .50) / .55, 0, 1));
    if (banner > 0) {
      ctx.save(); ctx.translate(W / 2, 392); ctx.scale(banner, banner); ctx.rotate(-.02);
      faixaVermelha(ctx, 0, 0, 940, 178);
      texto(ctx, 'CHEFÃO DERROTADO!', 0, 4, { font: `72px ${FONTE}`, fill: '#ffffff', lw: 13 });
      ctx.restore();
    }
  },
  // 3 TRAIÇÃO — golpe pelas costas, corpo vira luz, itens caem
  (ctx, t, d) => {
    arena(ctx, t, Math.sin(t * .35) * 14);
    brasas(ctx, t, { n: 48, cor: '255,150,80' });
    demonio(ctx, 880, 1472, .78, t, { caido: 1, raiva: 0, alpha: .7 });
    const golpeT = d * .30;
    const dissolve = smooth(golpeT + .25, golpeT + 2.1, t);
    // amigos atrás, avançando depois do golpe
    const avanca = smooth(golpeT + .5, golpeT + 2.4, t);
    const xs = [150, 330, 752, 930];
    GRUPO.forEach((g, i) => {
      const x = lerp(xs[i], W / 2 + (i - 1.5) * 205, avanca * .62);
      const p = i === 2 && t > golpeT - .5 && t < golpeT + .7
        ? pose({ lean: .42, armL: [-.6, .7], armR: [1.85, -.15], legL: .6, legR: -.5, expr: 'bravo' })
        : mixPose(P.idle, andar(t + i * 2), avanca * (1 - avanca) * 2.2);
      const c = personagem(ctx, x, 1424, .8, g.pal, p, t, { brilho: .2, corBrilho: g.cor, seed: g.seed });
      if (i === 2) adaga(ctx, c.maoR[0], c.maoR[1], -1.85, .92);
      if (i === 0) cajado(ctx, c.maoR[0], c.maoR[1], .35, .78, { t, cor: [130, 180, 255] });
      if (i === 1) arco(ctx, c.maoL[0], c.maoL[1], .1, .8, { t });
    });
    // herói de costas p/ câmera (flip + cabeça baixa), dissolve em luz
    if (dissolve < 1) {
      const p = mixPose(pose({ ...P.idle, expr: 'feliz', head: -.06 }),
        pose({ lean: -.34, crouch: .5, head: .34, armL: [-1.0, .4], armR: [1.0, .4], expr: 'surpreso' }),
        smooth(golpeT, golpeT + .45, t));
      colunaLuz(ctx, W / 2, 1546, dissolve * .7);
      personagem(ctx, W / 2, 1546, 1.04, ELENCO.heroi99, p, t,
        { brilho: .3 + dissolve * .25, corBrilho: [255, 220, 150], seed: 1, alpha: 1 - dissolve * .96 });
      // partículas do corpo subindo
      if (dissolve > .04) {
        ctx.save(); ctx.globalCompositeOperation = 'lighter';
        const R = rng(421);
        for (let i = 0; i < 90; i++) {
          const fase = R(), ang = R() * TAU, dist = R() * 190;
          const u = clamp(dissolve * 1.25 - fase * .35, 0, 1);
          if (u <= 0) continue;
          const px = W / 2 + Math.cos(ang) * dist * (1 - u * .4) + Math.sin(t * 2.4 + i) * 16;
          const py = lerp(1500 - R() * 620, 420, easeOut(u));
          ctx.fillStyle = `rgba(255,${214 + (R() * 30 | 0)},140,${(1 - u) * .95})`;
          circ(ctx, px, py, 3 + R() * 6); ctx.fill();
        }
        ctx.restore();
      }
    }
    // slash vermelho do golpe + flash curto
    slash(ctx, W / 2, 1120, 380, clamp((t - golpeT) / .5, 0, 1), { cor: [255, 90, 110], aIni: -2.7, aFim: .35 });
    if (t > golpeT && t < golpeT + .26) {
      ctx.fillStyle = `rgba(255,220,220,${(1 - (t - golpeT) / .26) * .35})`;
      ctx.fillRect(0, 0, W, H);
    }
    faiscas(ctx, W / 2 + 60, 1120, golpeT, t, { n: 30, cor: [255, 150, 140], seed: 423, forca: 620, dur: .7 });
    // itens caindo e pousando brilhando
    const itens = [['anel', 318], ['capa', 486], ['botas', 640], ['anel', 792]];
    itens.forEach(([tipo, x], i) => {
      const queda = clamp((t - golpeT - .55 - i * .34) / 1.05, 0, 1);
      if (queda <= 0) return;
      const y = lerp(1010, 1522, easeIn(queda)) + (queda >= 1 ? Math.sin(t * 2.6 + i * 1.8) * 9 : 0);
      glow(ctx, x, y, 110, [255, 209, 102], .3, t, { raios: 0, particulas: 6, seed: 430 + i });
      ctx.save(); ctx.translate(x, y); ctx.rotate(Math.sin(t * 2 + i) * .1);
      iconeItem(ctx, tipo, 0, 0, .82, t); ctx.restore();
      if (queda > .92 && queda < 1.4) faiscas(ctx, x, 1546, golpeT + 1.6 + i * .34, t,
        { n: 12, cor: [255, 214, 140], seed: 440 + i, forca: 280 });
    });
    selo(ctx, W / 2, 316, [['PELAS COSTAS...', '#ff8a9a', 88]],
      easeOutBack(clamp((t - golpeT - .15) / .5, 0, 1)));
  },
  // 4 LOOT — cada um pega um item, em sequência
  (ctx, t, d) => {
    arena(ctx, t, Math.sin(t * .35) * 14);
    brasas(ctx, t, { n: 42, cor: '255,150,80' });
    const xs = [148, 392, 688, 932];
    const itens = [['anel', 'ANEL'], ['anel', 'ITEM RARO'], ['botas', 'BOTAS'], ['capa', 'CAPA']];
    GRUPO.forEach((g, i) => {
      const vez = d * (.10 + i * .215);
      const pega = bump(t, vez, vez + d * .20);
      const jaPegou = smooth(vez + d * .10, vez + d * .17, t);
      const p = mixPose(P.idle, pose({ lean: .22, crouch: .55, armL: [-.4, .5], armR: [.85, -.2], expr: 'feliz' }), pega);
      const p2 = mixPose(p, pose({ ...P.comemora, bob: -10 }), jaPegou * (i === 3 ? bump(t, vez, d) : 1) * .85);
      const c = personagem(ctx, xs[i], 1496, .88, g.pal, p2, t,
        { brilho: .15 + pega * .2 + jaPegou * .08, corBrilho: g.cor, seed: g.seed });
      if (i === 0) cajado(ctx, c.maoL[0], c.maoL[1], -.3, .8, { t, cor: [130, 180, 255] });
      if (i === 1) arco(ctx, c.maoL[0], c.maoL[1], .1, .84, { t });
      if (i === 2) adaga(ctx, c.maoL[0], c.maoL[1], -2.4, .9);
      // item: no chão -> sobe pra mão -> flutua sobre a cabeça com rótulo
      const sobe = smooth(vez + d * .04, vez + d * .11, t);
      const ix = xs[i], iy = lerp(1548, 588, easeOut(sobe)) + Math.sin(t * 2.8 + i * 1.7) * 10;
      if (sobe < 1 || jaPegou > 0) {
        glow(ctx, ix, iy, 118, [255, 209, 102], .18 + sobe * .14, t, { raios: 0, particulas: 6, seed: 450 + i });
        iconeItem(ctx, itens[i][0], ix, iy, .88, t);
      }
      if (jaPegou > .4) {
        ctx.save(); ctx.globalAlpha = jaPegou;
        texto(ctx, itens[i][1], xs[i], 492, { font: `46px ${FONTE}`, fill: '#ffe9b0', lw: 10 });
        ctx.restore();
      }
      if (pega > .55 && pega < .95) faiscas(ctx, xs[i], 1496, vez + d * .09, t,
        { n: 14, cor: [255, 214, 140], seed: 460 + i, forca: 320 });
    });
    selo(ctx, W / 2, 300, [['ELES PEGARAM', '#ffffff', 80], ['TUDO.', '#ffb03a', 94]],
      easeOutBack(clamp((t - d * .06) / .5, 0, 1)), { faixa: true });
  },
  // 5 PEDRA — sobra a pedra rachada, riem, vão embora
  (ctx, t, d) => {
    arena(ctx, t, Math.sin(t * .3) * 12);
    brasas(ctx, t, { n: 34, cor: '255,150,80' });
    const sai = smooth(d * .34, d * .96, t);
    const xs = [168, 400, 680, 912];
    GRUPO.forEach((g, i) => {
      const x = xs[i] + (i < 2 ? -1 : 1) * sai * 620;
      const esc = lerp(.86, .6, sai);
      const ri = bump(t, d * .10, d * .52);
      const p = sai > .06 && sai < .98 ? andar(t + i * 1.7) : mixPose(P.idle, { ...P.ri, bob: -Math.abs(Math.sin(t * 6 + i)) * 15 }, ri);
      personagem(ctx, x, lerp(1468, 1396, sai), esc, g.pal, { ...p, flip: i < 2 ? -1 : 1 }, t,
        { brilho: .2 * (1 - sai * .6), corBrilho: g.cor, seed: g.seed });
    });
    // pedra rachada em primeiro plano, sem brilho nenhum
    const foco = easeOutBack(clamp((t - d * .08) / .6, 0, 1));
    ctx.save(); ctx.translate(W / 2, 1436); ctx.scale(foco * 2.05, foco * 2.05);
    ctx.fillStyle = 'rgba(4,4,16,.55)'; ell(ctx, 0, 66, 96, 17); ctx.fill();
    iconeItem(ctx, 'pedra', 0, 0, 1, t);
    ctx.restore();
    // mosquinha / poeira ao redor da pedra (o anti-glow)
    ctx.save(); ctx.fillStyle = 'rgba(200,190,170,.5)';
    for (let i = 0; i < 7; i++) {
      const a = t * (1.6 + i * .22) + i * 2.4;
      circ(ctx, W / 2 + Math.cos(a) * (150 + i * 16), 1366 + Math.sin(a * 1.7) * 44, 4.5); ctx.fill();
    }
    ctx.restore();
    const carimbo = easeOutBack(clamp((t - d * .40) / .42, 0, 1));
    if (carimbo > 0) {
      ctx.save(); ctx.translate(W / 2, 1052); ctx.scale(carimbo, carimbo); ctx.rotate(-.09);
      rr(ctx, -252, -88, 504, 176, 26);
      ctx.strokeStyle = '#ff4a5e'; ctx.lineWidth = 13; ctx.stroke();
      texto(ctx, '“LIXO”', 0, 6, { font: `116px ${FONTE}`, fill: '#ff5a6e', lw: 12 });
      ctx.restore();
      faiscas(ctx, W / 2, 1052, d * .40, t, { n: 16, cor: [255, 120, 130], seed: 471, forca: 380 });
    }
    selo(ctx, W / 2, 330, [['SOBROU SÓ ISSO', '#e8ecf8', 80]],
      easeOutBack(clamp(t / .5, 0, 1)));
  },
  // 6 RENASCE — 1 ano depois, nível 1, status vazio, memória
  (ctx, t, d) => {
    floresta(ctx, t, Math.sin(t * .4) * 16, { amanhecer: 1 });
    brasas(ctx, t, { n: 26, cor: '190,255,205' });
    const esc = lerp(.92, 1.02, easeInOut(clamp(t / d, 0, 1)));
    const mem = smooth(d * .58, d * .8, t);
    if (mem > 0) { // fantasma da memória: ele Nv.99 atrás, translúcido
      const g = personagem(ctx, 238, 1524, esc * 1.06, ELENCO.heroi99,
        pose({ lean: .05, armL: [-.5, .55], armR: [2.5, -.08], expr: 'determinado' }), t,
        { brilho: .25 * mem, corBrilho: [255, 220, 150], seed: 2, alpha: mem * .42 });
      ctx.save(); ctx.globalAlpha = mem * .5;
      espada(ctx, g.maoR[0], g.maoR[1], -.55, 1.0, { brilho: .15 * mem, t });
      ctx.restore();
    }
    const p = mixPose(P.surpreso, P.triste, smooth(d * .4, d * .66, t));
    personagem(ctx, 396, 1524, esc, ELENCO.heroi1, p, t, { brilho: .05, seed: 1 });
    selo(ctx, W / 2, 262, [['1 ANO DEPOIS', '#ffe9b0', 92]],
      easeOutBack(clamp(t / .55, 0, 1)));
    janela(ctx, 742, 640, 'STATUS', [
      ['NÍVEL', '1', '#ff8a9a'], ['CLASSE', '— — —', '#9aa8c8'],
      ['ITENS', '0', '#9aa8c8'], ['PODERES', '0', '#9aa8c8'],
    ], { alpha: smooth(d * .16, d * .30, t), glitch: bump(t, d * .30, d * .52) * .8, t });
    if (mem > .5) {
      ctx.save(); ctx.globalAlpha = (mem - .5) * 2;
      texto(ctx, 'A MEMÓRIA FICOU.', 330, 646, { font: `54px ${FONTE}`, fill: '#fff2b0', lw: 12 });
      ctx.restore();
    }
  },
  // 7 CAÇA — espada velha, dano 3, durabilidade 2/50, goblins
  (ctx, t, d) => {
    floresta(ctx, t, Math.sin(t * .45) * 18);
    brasas(ctx, t, { n: 24, cor: '190,255,205' });
    // goblins alvo
    const golpes = [d * .22, d * .52, d * .80];
    [[806, 1478, .6, 21], [946, 1526, .52, 22]].forEach(([gx, gy, gs, seed], gi) => {
      const hit = golpes.some(gt => t > gt && t < gt + .5);
      const treme = hit ? Math.sin(t * 46) * 9 : 0;
      const p = hit ? pose({ lean: -.4, crouch: .4, armL: [-1.1, .6], armR: [1.1, .6], expr: 'surpreso' })
        : pose({ lean: .16, crouch: .3, armL: [-.8, .8], armR: [.85, .5], expr: 'bravo', bob: Math.sin(t * 5 + seed) * 7 });
      const g = personagem(ctx, gx + treme, gy, gs, ELENCO.goblin, { ...p, flip: -1 }, t,
        { brilho: hit ? .22 : .12, corBrilho: [160, 255, 150], seed });
      adaga(ctx, g.maoR[0], g.maoR[1], -2.2, .8);
      // barrinha de HP do goblin
      rr(ctx, gx - 74, gy - 452 * gs - 66, 148, 20, 10);
      ctx.fillStyle = 'rgba(10,10,28,.85)'; ctx.fill();
      const frac = clamp(1 - golpes.filter(gt => t > gt + .1).length * (gi ? .18 : .3), .12, 1);
      rr(ctx, gx - 70, gy - 452 * gs - 62, 140 * frac, 12, 6);
      ctx.fillStyle = '#6ee89a'; ctx.fill();
    });
    // herói golpeando em ciclo (antecipação lenta, corte rápido)
    const ciclo = Math.max(...golpes.map(gt => bump(t, gt - .42, gt + .42)), 0);
    const p = mixPose(P.guarda, P.golpe, ciclo);
    const hx = 452 + ciclo * 130;
    const heroi = personagem(ctx, hx, 1536, 1.0, ELENCO.heroi1, p, t, { brilho: .1, seed: 1 });
    espada(ctx, heroi.maoR[0], heroi.maoR[1], lerp(-.9, -2.5, ciclo), .98, { velha: true, t });
    golpes.forEach((gt, i) => {
      slash(ctx, 700, 1130, 320, clamp((t - gt) / .42, 0, 1), { cor: [200, 220, 190] });
      faiscas(ctx, 806, 1150, gt + .12, t, { n: 14, cor: [200, 230, 180], seed: 481 + i, forca: 360 });
      danoFlutuante(ctx, 820, 900, '-3', clamp((t - gt - .08) / (d * .16), 0, 1), '#ffd166', 104);
    });
    // cartão da espada velha
    const entra = easeOutBack(clamp((t - d * .30) / .55, 0, 1));
    if (entra > 0) {
      ctx.save(); ctx.translate(330, 470); ctx.scale(entra, entra);
      painel(ctx, -272, -178, 544, 356, { borda: 'rgba(200,190,160,.85)' });
      iconeItem(ctx, 'espada-velha', -168, -52, .8, t);
      texto(ctx, 'ESPADA VELHA', 66, -104, { font: `50px ${FONTE}`, fill: '#e8e2d2', lw: 0 });
      texto(ctx, 'DANO 3', 66, -38, { font: `46px ${FONTE}`, fill: '#ffd166', lw: 0 });
      texto(ctx, 'DURABILIDADE 2/50', 0, 52, { font: `36px ${FONTE}`, fill: 'rgba(200,220,255,.92)', lw: 0 });
      rr(ctx, -222, 92, 444, 34, 17);
      ctx.fillStyle = 'rgba(10,10,28,.9)'; ctx.fill();
      ctx.strokeStyle = 'rgba(255,160,140,.8)'; ctx.lineWidth = 3; ctx.stroke();
      rr(ctx, -216, 98, 444 * (2 / 50) * 6, 22, 11); // trecho visível mínimo
      ctx.fillStyle = '#ff5a4a'; ctx.fill();
      texto(ctx, 'QUASE QUEBRANDO', 0, 152, { font: `36px ${FONTE}`, fill: '#ff8a9a', lw: 0 });
      ctx.restore();
    }
  },
  // 8 ACAMPAMENTO — nível 2, 3, goblin foge, acampamento vazio
  (ctx, t, d) => {
    acampamento(ctx, t, Math.sin(t * .35) * 14);
    brasas(ctx, t, { n: 30, cor: '255,180,100' });
    // goblin fugindo p/ direita e sumindo na tenda
    const foge = smooth(d * .30, d * .58, t);
    if (foge < 1) {
      const gx = lerp(700, 1130, easeIn(foge));
      personagem(ctx, gx, 1506, .58, ELENCO.goblin, correr(t, 'surpreso'), t,
        { brilho: .16, corBrilho: [160, 255, 150], seed: 21, alpha: 1 - smooth(.82, 1, foge) });
      ctx.save(); ctx.fillStyle = 'rgba(190,170,150,.30)';
      for (let i = 0; i < 5; i++) {
        const u = (t * 2.4 + i / 5) % 1;
        ell(ctx, gx - 50 - u * 170, 1506 - u * 30, 24 + u * 40, 12 + u * 15); ctx.fill();
      }
      ctx.restore();
    }
    // herói entra seguindo, para e observa
    const entra = smooth(d * .08, d * .52, t);
    const hx = lerp(90, 428, easeInOut(entra));
    const p = entra < 1 ? correr(t) : mixPose(P.guarda, pose({ ...P.idle, expr: 'preocupado', head: -.1 }), smooth(d * .62, d * .8, t));
    const heroi = personagem(ctx, hx, 1536, 1.0, ELENCO.heroi1, p, t, { brilho: .12, seed: 1 });
    espada(ctx, heroi.maoR[0], heroi.maoR[1], -.7, .98, { velha: true, t });
    // level ups 2 e 3
    anelLevelUp(ctx, hx, 1536, t, d * .06);
    anelLevelUp(ctx, hx, 1536, t, d * .24);
    const nv = t < d * .24 ? 'NÍVEL 2!' : 'NÍVEL 3!';
    const nvU = bump(t, d * .04, d * .46);
    if (nvU > 0) selo(ctx, hx, 700, [[nv, '#b8f26d', 92]], easeOutBack(clamp(nvU * 2.4, 0, 1)));
    if (t > d * .66) {
      const q = easeOutElastic(clamp((t - d * .66) / .6, 0, 1));
      ctx.save(); ctx.translate(hx + 130, 760); ctx.scale(q, q);
      texto(ctx, '?', 0, 0, { font: `130px ${FONTE}`, fill: '#ffe9b0', lw: 18 });
      ctx.restore();
      selo(ctx, W / 2, 300, [['ACAMPAMENTO VAZIO...', '#e8ecf8', 70]],
        easeOutBack(clamp((t - d * .62) / .5, 0, 1)));
    }
  },
  // 9 ARMADILHA — círculo roxo, Xamã Goblin Nv.12 surge
  (ctx, t, d) => {
    const shake = bump(t, d * .44, d * .62) * 13;
    ctx.save(); ctx.translate(Math.sin(t * 55) * shake, Math.cos(t * 47) * shake * .7);
    acampamento(ctx, t, Math.sin(t * .3) * 12);
    brasas(ctx, t, { n: 30, cor: '200,160,255' });
    const circulo = smooth(d * .10, d * .30, t);
    // círculo mágico roxo sob o herói
    if (circulo > 0) {
      ctx.save(); ctx.globalCompositeOperation = 'lighter';
      ctx.translate(392, 1548); ctx.scale(1, .30);
      for (const [r, larg, a] of [[330, 13, .95], [272, 7, .8], [196, 6, .65]]) {
        ctx.strokeStyle = `rgba(195,120,255,${a * circulo})`; ctx.lineWidth = larg;
        ctx.shadowColor = '#b45aff'; ctx.shadowBlur = 8;
        ctx.beginPath(); ctx.arc(0, 0, r * easeOut(circulo), 0, TAU); ctx.stroke();
      }
      ctx.shadowBlur = 0;
      ctx.save(); ctx.rotate(t * .9);
      ctx.strokeStyle = `rgba(220,180,255,${.85 * circulo})`; ctx.lineWidth = 6;
      ctx.beginPath();
      for (let i = 0; i <= 5; i++) {
        const a = i / 5 * TAU * 2 - Math.PI / 2;
        const px = Math.cos(a) * 272, py = Math.sin(a) * 272;
        i === 0 ? ctx.moveTo(px, py) : ctx.lineTo(px, py);
      }
      ctx.stroke(); ctx.restore();
      for (let i = 0; i < 12; i++) {
        const a = i / 12 * TAU + t * .5;
        ctx.fillStyle = `rgba(230,200,255,${.9 * circulo})`;
        circ(ctx, Math.cos(a) * 330, Math.sin(a) * 330, 11); ctx.fill();
      }
      ctx.restore();
      colunaLuz(ctx, 392, 1548, circulo * .7, '185,110,255');
    }
    const heroi = personagem(ctx, 392, 1536, 1.0, ELENCO.heroi1,
      mixPose(P.guarda, P.surpreso, smooth(d * .18, d * .36, t)), t,
      { brilho: .1 + circulo * .15, corBrilho: [195, 140, 255], seed: 1 });
    espada(ctx, heroi.maoR[0], heroi.maoR[1], -.8, .98, { velha: true, t });
    // xamã surge da luz roxa
    const surge = smooth(d * .40, d * .62, t);
    if (surge > 0) {
      colunaLuz(ctx, 806, 1526, surge * .7, '185,110,255');
      const esc = lerp(.4, .84, easeOutBack(surge));
      const xama = personagem(ctx, 806, 1526, esc, ELENCO.xama,
        pose({ lean: .12, armL: [-.7, .7], armR: [1.7, -.15], expr: 'bravo', crouch: .12 }), t,
        { brilho: .32 * surge, corBrilho: [185, 110, 255], seed: 31, alpha: surge });
      cajado(ctx, xama.maoR[0], xama.maoR[1], -.55, .92, { t, esfera: surge });
      faiscas(ctx, 806, 1240, d * .44, t, { n: 34, cor: [205, 150, 255], seed: 491, forca: 640, dur: .8 });
      barraChefe(ctx, 'XAMÃ GOBLIN', 'Nv. 12', 1, smooth(d * .56, d * .70, t), '#b45aff');
    }
    ctx.restore();
    selo(ctx, W / 2, 330, [['ERA UMA ARMADILHA!', '#e0b8ff', 76]],
      easeOutBack(clamp((t - d * .14) / .5, 0, 1)));
  },
  // 10 LUTA — bloqueio, corte fecha, raízes, esfera quebra a espada
  (ctx, t, d) => {
    acampamento(ctx, t, Math.sin(t * .35) * 14);
    brasas(ctx, t, { n: 34, cor: '200,160,255' });
    barraChefe(ctx, 'XAMÃ GOBLIN', 'Nv. 12', 1 - smooth(d * .16, d * .26, t) * .08 + smooth(d * .30, d * .44, t) * .08, 1, '#b45aff');
    const bloqueia = bump(t, d * .10, d * .30);
    const raizesU = smooth(d * .46, d * .60, t);
    const esferaU = clamp((t - d * .64) / (d * .18), 0, 1);
    const quebra = smooth(d * .80, d * .88, t);
    // xamã
    const xamaP = mixPose(pose({ lean: .1, armL: [-.7, .7], armR: [1.15, -.3], expr: 'bravo' }),
      pose({ lean: .3, crouch: .3, armL: [-.4, .9], armR: [2.0, -.1], expr: 'grito' }),
      Math.max(bloqueia, bump(t, d * .58, d * .82)));
    const xama = personagem(ctx, 812, 1526, .84, ELENCO.xama, xamaP, t,
      { brilho: .28, corBrilho: [185, 110, 255], seed: 31 });
    cajado(ctx, xama.maoR[0], xama.maoR[1], lerp(-.5, -1.5, bloqueia), .92, { t });
    // corte no xamã que se fecha
    const corte = bump(t, d * .20, d * .48);
    if (corte > 0) {
      ctx.save(); ctx.globalAlpha = corte;
      ctx.strokeStyle = '#ff5a6e'; ctx.lineWidth = 11; ctx.lineCap = 'round';
      const comp = lerp(150, 8, smooth(d * .30, d * .46, t));
      ctx.beginPath(); ctx.moveTo(812 - comp / 2, 1168); ctx.lineTo(812 + comp / 2, 1246); ctx.stroke();
      ctx.restore();
      if (t > d * .34) danoFlutuante(ctx, 812, 1010, '+CURA', clamp((t - d * .36) / (d * .18), 0, 1), '#6ee89a', 72);
    }
    // herói avança, corta, é preso e defende
    const avanca = bump(t, d * .06, d * .34);
    const hx = 392 + avanca * 190 - quebra * 90;
    let p = mixPose(P.guarda, P.golpe, bump(t, d * .12, d * .32));
    p = mixPose(p, pose({ lean: -.2, crouch: .42, armL: [-1.05, .5], armR: [1.35, -.85], expr: 'surpreso', legL: .3, legR: -.3 }),
      Math.max(raizesU * (1 - quebra), quebra));
    const heroi = personagem(ctx, hx, 1536, 1.0, ELENCO.heroi1, p, t, { brilho: .14, seed: 1 });
    slash(ctx, 650, 1120, 320, clamp((t - d * .16) / (d * .14), 0, 1), { cor: [200, 220, 190] });
    faiscas(ctx, 700, 1060, d * .225, t, { n: 24, cor: [230, 200, 255], seed: 501, forca: 560 });
    if (t > d * .20 && t < d * .40) texto(ctx, 'BLOQUEOU!', 700, 800,
      { font: `68px ${FONTE}`, fill: '#e0b8ff', lw: 13, alpha: bump(t, d * .20, d * .40) });
    // raízes prendendo as pernas
    if (raizesU > 0) {
      ctx.save(); ctx.lineCap = 'round';
      for (let i = 0; i < 5; i++) {
        const rx = hx - 104 + i * 52, alt = (170 + (i % 3) * 80) * easeOut(raizesU);
        ctx.strokeStyle = i % 2 ? '#2c6636' : '#3f8a4a'; ctx.lineWidth = 26 - (i % 3) * 5;
        ctx.beginPath(); ctx.moveTo(rx, 1562);
        ctx.quadraticCurveTo(rx + Math.sin(t * 3 + i * 2) * 22, 1562 - alt * .55,
          rx + (i - 3) * 17, 1562 - alt); ctx.stroke();
        ctx.fillStyle = '#6ee89a';
        ell(ctx, rx + (i - 3) * 17, 1562 - alt, 19, 10, (i - 3) * .4); ctx.fill();
      }
      // voltas nas pernas
      ctx.strokeStyle = '#2c6636'; ctx.lineWidth = 17;
      for (const [ly, lr] of [[1478, 104], [1422, 92]]) {
        ctx.beginPath(); ctx.ellipse(hx, ly, lr * easeOut(raizesU), 26, 0, 0, TAU); ctx.stroke();
      }
      ctx.restore();
    }
    // esfera roxa voando e quebrando a espada
    if (esferaU > 0 && esferaU < 1) {
      const ex = lerp(812, hx + 130, easeIn(esferaU)), ey = lerp(980, 1130, esferaU) - Math.sin(esferaU * Math.PI) * 60;
      ctx.save(); ctx.globalCompositeOperation = 'lighter';
      ctx.fillStyle = grad(ctx, ex + 240, ey - 30, ex, ey, [[0, 'rgba(185,110,255,0)'], [1, 'rgba(185,110,255,.45)']]);
      poly(ctx, [[ex + 30, ey - 44], [ex + 300, ey - 12], [ex + 30, ey + 44]]); ctx.fill(); ctx.restore();
      esferaRoxa(ctx, ex, ey, 62 + esferaU * 26, t);
    }
    if (quebra > 0) {
      faiscas(ctx, hx + 130, 1130, d * .82, t, { n: 36, cor: [220, 190, 255], seed: 503, forca: 700, dur: .7 });
      // ponta da lâmina voando e fincando no chão
      const voa = clamp((t - d * .82) / (d * .16), 0, 1);
      ctx.save();
      ctx.translate(lerp(hx + 130, hx - 210, easeOut(voa)), lerp(1130, 1546, easeIn(voa)));
      ctx.rotate(lerp(0, 2.6, voa));
      ctx.fillStyle = grad(ctx, -15, 0, 15, 0, [[0, '#8a8578'], [.5, '#b0aa9a'], [1, '#6e6a5e']]);
      poly(ctx, [[-15, 0], [-11, -128], [0, -168], [11, -128], [15, 0]]); ctx.fill();
      ctx.restore();
      selo(ctx, W / 2, 330, [['A ESPADA QUEBROU!', '#ff8a9a', 78]],
        easeOutBack(clamp((t - d * .82) / .45, 0, 1)));
    }
    espada(ctx, heroi.maoR[0], heroi.maoR[1], lerp(-.8, -2.3, bump(t, d * .12, d * .32)) + quebra * .7,
      .98, { velha: true, quebrada: quebra > .4, t });
  },
  // 11 QUEDA — visão escurece, eco do "lixo", recusa morrer
  (ctx, t, d) => {
    acampamento(ctx, t, Math.sin(t * .25) * 10);
    const escurece = bump(t, d * .08, d * .72);
    const levanta = smooth(d * .70, d * .94, t);
    // xamã ao fundo, esfera carregando
    const xama = personagem(ctx, 836, 1506, .8, ELENCO.xama,
      pose({ lean: .16, armL: [-.7, .7], armR: [1.9, -.12], expr: 'bravo' }), t,
      { brilho: .26, corBrilho: [185, 110, 255], seed: 31 });
    cajado(ctx, xama.maoR[0], xama.maoR[1], -.7, .9, { t, esfera: .7 + .3 * Math.sin(t * 6) });
    // herói de joelhos -> começa a levantar
    const p = mixPose(P.joelhos, pose({ lean: .22, crouch: .5, head: -.06, armL: [-.6, .7], armR: [.9, .5], expr: 'determinado' }), levanta);
    const heroi = personagem(ctx, 420, 1546, 1.02, ELENCO.heroi1, p, t,
      { brilho: .06 + levanta * .22, corBrilho: [255, 210, 130], seed: 1 });
    espada(ctx, heroi.maoR[0], heroi.maoR[1], .55, .96, { velha: true, quebrada: true, t });
    // raízes ainda presas, afrouxando
    ctx.save(); ctx.lineCap = 'round'; ctx.globalAlpha = 1 - levanta * .75;
    ctx.strokeStyle = '#2c6636'; ctx.lineWidth = 16;
    for (const [ly, lr] of [[1486, 108], [1436, 94]]) {
      ctx.beginPath(); ctx.ellipse(420, ly, lr, 25, 0, 0, TAU); ctx.stroke();
    }
    ctx.restore();
    // visão escurecendo (vinheta fechando) e reabrindo em ouro
    if (escurece > .02) {
      const r0 = lerp(H * .30, H * .10, escurece), r1 = lerp(H * .80, H * .42, escurece);
      ctx.fillStyle = rgrad(ctx, W / 2, H * .46, r0, r1,
        [[0, 'rgba(2,2,8,0)'], [1, `rgba(2,2,8,${.55 + escurece * .42})`]]);
      ctx.fillRect(0, 0, W, H);
    }
    // eco da palavra
    for (let i = 0; i < 3; i++) {
      const u = bump(t, d * (.20 + i * .16), d * (.44 + i * .16));
      if (u <= 0) continue;
      ctx.save(); ctx.globalAlpha = u * (.92 - i * .26);
      ctx.translate(W / 2, 560 + i * 128); ctx.scale(1 + i * .16, 1 + i * .16); ctx.rotate(-.04 + i * .03);
      texto(ctx, '“LIXO...”', 0, 0, { font: `104px ${FONTE}`, fill: '#ff5a6e', lw: 16 });
      ctx.restore();
    }
    if (levanta > .25) {
      colunaLuz(ctx, 420, 1546, levanta * .5);
      selo(ctx, W / 2, 372, [['NÃO. DE NOVO, NÃO.', '#fff2b0', 74]],
        easeOutBack(clamp((t - d * .74) / .5, 0, 1)));
    }
  },
  // 12 SAQUEADOR — sistema dourado, mão treme e toca SIM
  (ctx, t, d) => {
    acampamento(ctx, t, Math.sin(t * .25) * 10);
    brasas(ctx, t, { n: 44, cor: '255,205,120' });
    const aceita = smooth(d * .78, d * .90, t);
    colunaLuz(ctx, 392, 1546, .3 + aceita * .4);
    const p = mixPose(pose({ lean: .1, crouch: .34, head: -.16, armL: [-.55, .7], armR: [1.62, -.08], expr: 'surpreso' }),
      pose({ lean: .04, crouch: .12, head: -.2, armL: [-.55, .7], armR: [1.78, -.04], expr: 'determinado' }), aceita);
    const treme = (1 - aceita) * Math.sin(t * 34) * 5;
    const heroi = personagem(ctx, 392, 1546, 1.02, aceita > .5 ? ELENCO.heroiSaqueador : ELENCO.heroi1, p, t,
      { brilho: .18 + aceita * .22, corBrilho: [255, 205, 110], seed: 1 });
    espada(ctx, heroi.maoL[0], heroi.maoL[1], .5, .96, { velha: true, quebrada: true, t });
    // janela do sistema dourada
    const entra = easeOutBack(clamp((t - d * .10) / .6, 0, 1));
    if (entra > 0) {
      ctx.save(); ctx.translate(636, 640); ctx.scale(entra, entra);
      glow(ctx, 0, 0, 330, [255, 205, 110], .22 + aceita * .15, t, { raios: 0, particulas: 10, seed: 511 });
      painel(ctx, -352, -300, 704, 600, { borda: 'rgba(255,209,102,.97)' });
      texto(ctx, '⚠ SISTEMA', 0, -226, { font: `46px ${FONTE}`, fill: '#ffe9b0', lw: 0 });
      texto(ctx, 'NOVA CLASSE', 0, -148, { font: `42px ${FONTE}`, fill: 'rgba(200,220,255,.92)', lw: 0 });
      const gl = bump(t, d * .22, d * .5);
      ctx.save(); ctx.translate(gl ? Math.sin(t * 49) * 7 * gl : 0, 0);
      texto(ctx, 'SAQUEADOR', 0, -58, { font: `96px ${FONTE}`, fill: '#ffd166', lw: 6, stroke: 'rgba(90,58,10,.9)' });
      ctx.restore();
      texto(ctx, 'ACEITAR?', 0, 44, { font: `54px ${FONTE}`, fill: '#fff', lw: 0 });
      // botões SIM / NÃO
      for (const [rot, bx, cor] of [['SIM', -168, '#6ee89a'], ['NÃO', 168, '#ff8a9a']]) {
        const ativo = rot === 'SIM' && aceita > .3;
        const pulso = rot === 'SIM' ? 1 + .05 * Math.sin(t * 5.2) : 1;
        ctx.save(); ctx.translate(bx, 168); ctx.scale(pulso, pulso);
        rr(ctx, -138, -62, 276, 124, 30);
        ctx.fillStyle = ativo ? 'rgba(46,120,72,.96)' : 'rgba(20,28,58,.94)'; ctx.fill();
        ctx.strokeStyle = cor; ctx.lineWidth = ativo ? 5 : 3; ctx.stroke();
        texto(ctx, rot, 0, 4, { font: `64px ${FONTE}`, fill: cor, lw: 0 });
        ctx.restore();
      }
      ctx.restore();
      // dedo/mão tremendo em direção ao SIM
      const maoX = lerp(heroi.maoR[0], 636 - 168, smooth(d * .4, d * .8, t)) + treme;
      const maoY = lerp(heroi.maoR[1], 640 + 168, smooth(d * .4, d * .8, t)) + Math.cos(t * 29) * 4 * (1 - aceita);
      glow(ctx, maoX, maoY, 86, [255, 214, 130], .25 + aceita * .2, t, { raios: 0, particulas: 8, seed: 513 });
      ctx.fillStyle = '#f2c491'; circ(ctx, maoX, maoY, 30); ctx.fill();
      ctx.strokeStyle = '#f2c491'; ctx.lineWidth = 17; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(maoX + 12, maoY - 18); ctx.lineTo(maoX + 44, maoY - 58); ctx.stroke();
      if (aceita > .3) {
        faiscas(ctx, 636 - 168, 640 + 168, d * .80, t, { n: 36, cor: [255, 220, 140], seed: 515, forca: 620, dur: .8 });
        anelLevelUp(ctx, 392, 1546, t, d * .82);
      }
    }
    if (aceita > .55 && aceita < 1) {
      ctx.fillStyle = `rgba(255,240,200,${(1 - aceita) * .32})`;
      ctx.fillRect(0, 0, W, H);
    }
  },
  // 13 GOLPE DE HERÓI — mão brilha, atravessa a esfera, núcleo, Nv.5
  (ctx, t, d) => {
    const impactoT = d * .68;
    const shake = t > impactoT ? Math.exp(-(t - impactoT) * 3.4) * 27 : 0;
    ctx.save(); ctx.translate(Math.sin(t * 61) * shake, Math.cos(t * 53) * shake * .7);
    acampamento(ctx, t, Math.sin(t * .3) * 12);
    brasas(ctx, t, { n: 54, cor: '255,205,120' });
    barraChefe(ctx, 'XAMÃ GOBLIN', 'Nv. 12', 1 - smooth(impactoT, impactoT + .5, t), 1, '#b45aff');
    const carrega = smooth(d * .06, d * .30, t);
    const correU = smooth(d * .40, d * .68, t);
    const morre = smooth(impactoT + .18, impactoT + 1.5, t);
    // xamã lança esfera grande e depois vira luz
    if (morre < 1) {
      const xama = personagem(ctx, 820, 1526, .84, ELENCO.xama,
        mixPose(pose({ lean: .2, armL: [-.7, .7], armR: [2.0, -.1], expr: 'grito' }),
          pose({ lean: -.42, crouch: .5, armL: [-1.2, .4], armR: [1.2, .4], expr: 'surpreso' }), morre), t,
        { brilho: .3, corBrilho: [185, 110, 255], seed: 31, alpha: 1 - morre * .97 });
      cajado(ctx, xama.maoR[0], xama.maoR[1], -.7, .92, { t, esfera: 1 - morre });
      // núcleo exposto no peito no impacto
      if (t > impactoT - .3) {
        glow(ctx, 820, 1210, 110, [255, 150, 255], .4, t, { raios: 0, particulas: 8, seed: 521 });
        ctx.fillStyle = grad(ctx, 820, 1130, 820, 1290, [[0, '#f0dcff'], [1, '#8e3ae8']]);
        poly(ctx, [[820, 1126], [878, 1210], [820, 1294], [762, 1210]]); ctx.fill();
      }
      if (morre > .04) {
        ctx.save(); ctx.globalCompositeOperation = 'lighter';
        const R = rng(523);
        for (let i = 0; i < 80; i++) {
          const fase = R(), ang = R() * TAU, dist = R() * 200;
          const u = clamp(morre * 1.3 - fase * .4, 0, 1);
          if (u <= 0) continue;
          ctx.fillStyle = `rgba(215,170,255,${(1 - u) * .95})`;
          circ(ctx, 820 + Math.cos(ang) * dist * (1 - u * .4),
            lerp(1480 - R() * 560, 430, easeOut(u)), 3 + R() * 6); ctx.fill();
        }
        ctx.restore();
      }
    }
    // esfera grande no caminho
    const esferaU = clamp((t - d * .36) / (d * .34), 0, 1);
    if (esferaU > 0 && t < impactoT) {
      const ex = lerp(820, 560, easeIn(esferaU)), ey = lerp(960, 1140, esferaU);
      esferaRoxa(ctx, ex, ey, 84 + esferaU * 30, t);
    }
    // herói: levanta mão brilhando -> corre -> crava a lâmina
    const hx = lerp(392, 668, easeIn(correU));
    let p = pose({ lean: .08, crouch: .18, armL: [-.55, .7], armR: [2.78, -.06], expr: 'determinado' });
    if (correU > 0 && correU < 1) p = mixPose(p, correr(t, 'grito'), smooth(0, .25, correU));
    if (t >= impactoT) p = pose({ lean: .38, crouch: .3, armL: [-.7, .8], armR: [1.72, -.1], legL: .6, legR: -.5, expr: 'grito' });
    const hitstop = t > impactoT && t < impactoT + .34;
    if (correU > .1 && correU < 1) { // fantasmas do smear atravessando a esfera
      for (let i = 1; i <= 3; i++) {
        ctx.save(); ctx.globalAlpha = .14 - i * .035;
        personagem(ctx, hx - i * 82, 1546, 1.02, ELENCO.heroiSaqueador, p, t, { brilho: .18, corBrilho: [255, 214, 130], seed: 1 });
        ctx.restore();
      }
      ctx.save(); ctx.strokeStyle = 'rgba(255,225,160,.6)'; ctx.lineWidth = 7; ctx.lineCap = 'round';
      for (let i = 0; i < 7; i++) {
        const y = 950 + i * 82;
        ctx.beginPath(); ctx.moveTo(hx - 90, y); ctx.lineTo(hx - 90 - 260 * correU, y); ctx.stroke();
      }
      ctx.restore();
    }
    colunaLuz(ctx, hx, 1546, carrega * .45);
    const heroi = personagem(ctx, hx, 1546, 1.02, ELENCO.heroiSaqueador, p, hitstop ? impactoT : t,
      { brilho: .2 + carrega * .18, corBrilho: [255, 205, 110], seed: 1 });
    espada(ctx, heroi.maoR[0], heroi.maoR[1], t >= impactoT ? -1.62 : -.4, .98,
      { velha: true, quebrada: true, brilho: carrega * .4, t });
    // mão brilhando = golpe carregado
    if (carrega > .05 && t < impactoT) {
      glow(ctx, heroi.maoR[0], heroi.maoR[1], 140, [255, 214, 110], .5 * carrega, t,
        { raios: 6, particulas: 12, seed: 527 });
    }
    if (t > impactoT) {
      const u = clamp((t - impactoT) / 1.1, 0, 1);
      ctx.save(); ctx.globalCompositeOperation = 'lighter';
      ctx.strokeStyle = `rgba(255,225,160,${(1 - u) * .92})`; ctx.lineWidth = 16 * (1 - u) + 3;
      ell(ctx, 820, 1210, 90 + u * 640, 62 + u * 450); ctx.stroke();
      ctx.strokeStyle = `rgba(205,150,255,${(1 - u) * .7})`; ctx.lineWidth = 8 * (1 - u) + 2;
      ell(ctx, 820, 1210, 62 + u * 490, 46 + u * 340); ctx.stroke();
      ctx.restore();
      faiscas(ctx, 820, 1210, impactoT, t, { n: 44, cor: [255, 220, 150], seed: 529, forca: 820, dur: .85 });
      slash(ctx, 820, 1210, 360, clamp((t - impactoT) / .5, 0, 1), { cor: [255, 214, 120], aIni: -2.6, aFim: .5 });
      danoFlutuante(ctx, 790, 830, 'CRÍTICO ×3', clamp((t - impactoT - .05) / (d * .20), 0, 1), '#ffd166', 104);
    }
    ctx.restore();
    if (t > impactoT && t < impactoT + .3) {
      ctx.fillStyle = `rgba(255,244,214,${(1 - (t - impactoT) / .3) * .34})`;
      ctx.fillRect(0, 0, W, H);
    }
    // cartão do golpe + level up
    const card = easeOutBack(clamp((t - d * .14) / .55, 0, 1)) * (1 - smooth(d * .40, d * .50, t));
    if (card > 0) {
      ctx.save(); ctx.translate(W / 2, 430); ctx.scale(card, card);
      glow(ctx, 0, 0, 280, [255, 205, 110], .25, t, { raios: 0, particulas: 10, seed: 531 });
      painel(ctx, -400, -132, 800, 264, { borda: 'rgba(255,209,102,.97)' });
      texto(ctx, 'GOLPE DE HERÓI', 0, -58, { font: `78px ${FONTE}`, fill: '#ffd166', lw: 0 });
      texto(ctx, 'DANO ×3', 0, 22, { font: `62px ${FONTE}`, fill: '#fff', lw: 0 });
      texto(ctx, 'SÓ ACENDE QUASE MORRENDO OU SALVANDO ALGUÉM', 0, 92,
        { font: `26px ${FONTE}`, fill: 'rgba(200,220,255,.94)', lw: 0 });
      ctx.restore();
    }
    if (t > impactoT + .8) {
      anelLevelUp(ctx, 668, 1546, t, impactoT + .8);
      selo(ctx, 668, 700, [['NÍVEL 5!', '#fff2b0', 110]],
        easeOutElastic(clamp((t - impactoT - .9) / .7, 0, 1)));
    }
  },
  // 14 DROPS — drop sempre: Pele de Goblin rara + Presa Dupla
  (ctx, t, d) => {
    acampamento(ctx, t, Math.sin(t * .3) * 12);
    brasas(ctx, t, { n: 46, cor: '255,205,120' });
    colunaLuz(ctx, W / 2, 1546, .35);
    const heroi = personagem(ctx, W / 2, 1546, 1.02, ELENCO.heroiSaqueador,
      mixPose(P.comemora, pose({ ...P.idle, expr: 'feliz', armR: [2.3, .2] }), smooth(d * .3, d * .5, t)), t,
      { brilho: .3, corBrilho: [255, 205, 110], seed: 1 });
    espada(ctx, heroi.maoR[0], heroi.maoR[1], -.5, .96, { velha: true, quebrada: true, brilho: .15, t });
    selo(ctx, W / 2, 268, [['DROP GARANTIDO!', '#ffffff', 82]],
      easeOutBack(clamp(t / .55, 0, 1)), { faixa: true });
    cartaoItem(ctx, 270, 640, 'pele', 'PELE DE GOBLIN', '★ RARO', '#ffd166', 'METADE DO DANO',
      easeOutBack(clamp((t - d * .30) / .55, 0, 1)), t);
    cartaoItem(ctx, 810, 640, 'presa', 'PRESA DUPLA', 'INCOMUM', '#6ee89a', 'DOIS GOLPES SEGUIDOS',
      easeOutBack(clamp((t - d * .58) / .55, 0, 1)), t);
    anelLevelUp(ctx, W / 2, 1546, t, d * .06);
  },
  // 15 PODER ROUBADO — Esfera Roxa, recarga 5 s, caçador
  (ctx, t, d) => {
    floresta(ctx, t, Math.sin(t * .4) * 16);
    brasas(ctx, t, { n: 34, cor: '210,170,255' });
    // alvo: goblin fugindo ao fundo
    const foge = smooth(d * .42, d * .9, t);
    personagem(ctx, lerp(880, 1180, foge), 1486, .56, ELENCO.goblin,
      foge > .03 ? correr(t, 'surpreso') : pose({ lean: .14, crouch: .3, armL: [-.8, .8], armR: [.85, .5], expr: 'bravo' }), t,
      { brilho: .16, corBrilho: [160, 255, 150], seed: 22 });
    const lanca = bump(t, d * .36, d * .58);
    const p = mixPose(pose({ lean: .06, armL: [-.55, .7], armR: [2.55, -.08], expr: 'determinado' }),
      pose({ lean: .36, crouch: .24, armL: [-.8, .8], armR: [1.65, -.1], legL: .55, legR: -.45, expr: 'grito' }), lanca);
    const heroi = personagem(ctx, 420, 1546, 1.02, ELENCO.heroiSaqueador, p, t,
      { brilho: .28, corBrilho: [255, 205, 110], seed: 1 });
    espada(ctx, heroi.maoL[0], heroi.maoL[1], .5, .96, { velha: true, quebrada: true, t });
    // esfera na mão -> lançada -> recarga radial
    const voo = clamp((t - d * .47) / (d * .20), 0, 1);
    if (voo <= 0) {
      esferaRoxa(ctx, heroi.maoR[0], heroi.maoR[1] - 26, 58, t);
    } else if (voo < 1) {
      const ex = lerp(heroi.maoR[0], 880, easeIn(voo)), ey = lerp(heroi.maoR[1] - 26, 1160, voo) - Math.sin(voo * Math.PI) * 70;
      ctx.save(); ctx.globalCompositeOperation = 'lighter';
      ctx.fillStyle = grad(ctx, ex - 260, ey, ex, ey, [[0, 'rgba(185,110,255,0)'], [1, 'rgba(185,110,255,.45)']]);
      poly(ctx, [[ex - 30, ey - 42], [ex - 320, ey - 10], [ex - 30, ey + 42]]); ctx.fill(); ctx.restore();
      esferaRoxa(ctx, ex, ey, 64, t);
    } else {
      faiscas(ctx, 880, 1160, d * .67, t, { n: 30, cor: [215, 170, 255], seed: 541, forca: 640, dur: .75 });
      glow(ctx, 880, 1160, 170, [185, 110, 255], .35 * bump(t, d * .67, d * .92), t, { raios: 0, particulas: 10, seed: 543 });
    }
    const card = easeOutBack(clamp((t - d * .12) / .55, 0, 1));
    cartaoItem(ctx, 742, 520, 'esfera', 'ESFERA ROXA', 'PODER ROUBADO', '#c39bff', 'RECARGA: 5 SEGUNDOS', card, t);
    // relógio de recarga sobre a mão após lançar
    if (voo >= 1) {
      const rec = clamp((t - d * .67) / (d * .30), 0, 1);
      const cx = heroi.maoR[0], cy = heroi.maoR[1] - 26;
      ctx.save();
      circ(ctx, cx, cy, 62); ctx.fillStyle = 'rgba(16,12,36,.82)'; ctx.fill();
      ctx.strokeStyle = '#c39bff'; ctx.lineWidth = 7; ctx.stroke();
      ctx.beginPath(); ctx.moveTo(cx, cy);
      ctx.arc(cx, cy, 54, -Math.PI / 2, -Math.PI / 2 + rec * TAU); ctx.closePath();
      ctx.fillStyle = 'rgba(185,110,255,.75)'; ctx.fill();
      texto(ctx, String(Math.max(0, Math.ceil(5 - rec * 5))), cx, cy + 2,
        { font: `58px ${FONTE}`, fill: '#fff', lw: 8 });
      ctx.restore();
    }
    selo(ctx, 420, 330, [['QUEM CAÇAVA...', '#ffffff', 72], ['VIROU O CAÇADOR', '#ffd166', 80]],
      easeOutBack(clamp((t - d * .70) / .55, 0, 1)));
  },
  // 16 UIVO — olhos de fogo na escuridão, goblins fogem dele
  (ctx, t, d) => {
    escuridao(ctx, t, Math.sin(t * .3) * 12);
    // olhos de fogo longe, entre as árvores (acendem e piscam devagar)
    const acende = smooth(d * .12, d * .34, t);
    if (acende > 0) {
      const pisca = (t * .4) % 3.8 < .14 ? .12 : 1;
      for (const lado of [-1, 1]) {
        const ex = W / 2 + lado * 88, ey = 842 + Math.sin(t * 1.3) * 7;
        glow(ctx, ex, ey, 118, [255, 130, 50], .45 * acende * pisca, t, { raios: 0, particulas: 5, seed: 551 + lado });
        ctx.save(); ctx.globalAlpha = acende * pisca;
        ctx.fillStyle = '#ffb03a'; ell(ctx, ex, ey, 44, 24); ctx.fill();
        ctx.fillStyle = '#fff2b0'; ell(ctx, ex, ey, 22, 14); ctx.fill();
        ctx.fillStyle = '#2c0e08'; ell(ctx, ex, ey, 6, 16); ctx.fill();
        ctx.restore();
      }
      // silhueta enorme quase invisível ao redor dos olhos
      ctx.save(); ctx.globalAlpha = acende * .5; ctx.fillStyle = '#04060c';
      ell(ctx, W / 2, 920, 270, 240); ctx.fill();
      ctx.strokeStyle = 'rgba(255,140,80,.30)'; ctx.lineWidth = 6;
      ctx.beginPath(); ctx.ellipse(W / 2, 920, 270, 240, 0, Math.PI * 1.08, Math.PI * 1.92); ctx.stroke();
      poly(ctx, [[W / 2 - 190, 780], [W / 2 - 150, 590], [W / 2 - 66, 742]]); ctx.fill();
      poly(ctx, [[W / 2 + 190, 780], [W / 2 + 150, 590], [W / 2 + 66, 742]]); ctx.fill();
      ctx.restore();
      // redesenha olhos por cima da silhueta
      for (const lado of [-1, 1]) {
        const ex = W / 2 + lado * 88, ey = 842 + Math.sin(t * 1.3) * 7;
        ctx.save(); ctx.globalAlpha = acende * pisca;
        ctx.fillStyle = '#ffb03a'; ell(ctx, ex, ey, 44, 24); ctx.fill();
        ctx.fillStyle = '#fff2b0'; ell(ctx, ex, ey, 22, 14); ctx.fill();
        ctx.fillStyle = '#2c0e08'; ell(ctx, ex, ey, 6, 16); ctx.fill();
        ctx.restore();
      }
    }
    // ondas do uivo
    for (let i = 0; i < 3; i++) {
      const u = clamp((t - d * .38 - i * .55) / 1.7, 0, 1);
      if (u <= 0 || u >= 1) continue;
      ctx.save(); ctx.globalCompositeOperation = 'lighter';
      ctx.strokeStyle = `rgba(190,215,255,${(1 - u) * .55})`; ctx.lineWidth = 8;
      ctx.beginPath(); ctx.arc(W / 2, 860, 120 + u * 560, Math.PI * 1.14, Math.PI * 1.86); ctx.stroke();
      ctx.restore();
    }
    if (t > d * .36 && t < d * .72) {
      selo(ctx, W / 2, 430, [['AUUUUU...', '#cfe2ff', 104]], easeOutBack(clamp((t - d * .36) / .5, 0, 1)), { rot: .02 });
    }
    // goblins fugindo em primeiro plano (passam pelo herói)
    for (let i = 0; i < 3; i++) {
      const u = clamp((t - d * (.30 + i * .13)) / (d * .52), 0, 1);
      if (u <= 0 || u >= 1) continue;
      const gx = lerp(1140, -140, easeIn(u));
      personagem(ctx, gx, 1506 + i * 42, .54 + i * .05, ELENCO.goblin,
        { ...correr(t + i * 2, 'surpreso'), flip: -1 }, t,
        { brilho: .14, corBrilho: [160, 255, 150], seed: 21 + i });
    }
    // herói de costas/silhueta olhando, esfera roxa acesa na mão
    const heroi = personagem(ctx, 330, 1556, 1.04, ELENCO.heroiSaqueador,
      pose({ lean: .05, head: -.12, armL: [-.45, .6], armR: [.72, .42], expr: 'preocupado' }), t,
      { brilho: .2, corBrilho: [255, 205, 110], seed: 1 });
    espada(ctx, heroi.maoL[0], heroi.maoL[1], .5, .96, { velha: true, quebrada: true, t });
    esferaRoxa(ctx, heroi.maoR[0] + 18, heroi.maoR[1] - 20, 46, t);
  },
  // 17 ESCOLHA — 1 uivo / 2 caçar itens, comente 1 ou 2
  (ctx, t, d) => {
    escuridao(ctx, t, Math.sin(t * .3) * 12);
    brasas(ctx, t, { n: 36, cor: '255,205,120' });
    // olhos de fogo ao fundo, menores
    for (const lado of [-1, 1]) {
      const ex = 286 + lado * 52, ey = 560 + Math.sin(t * 1.3) * 6;
      glow(ctx, ex, ey, 62, [255, 130, 50], .35, t, { raios: 0, particulas: 4, seed: 561 + lado });
      ctx.fillStyle = '#ffb03a'; ell(ctx, ex, ey, 24, 14); ctx.fill();
      ctx.fillStyle = '#2c0e08'; ell(ctx, ex, ey, 4, 10); ctx.fill();
    }
    const heroi = personagem(ctx, W / 2, 1586, .96, ELENCO.heroiSaqueador,
      pose({ lean: .04, armL: [-.6, .65], armR: [.85, .4], expr: 'determinado' }), t,
      { brilho: .22, corBrilho: [255, 205, 110], seed: 1 });
    espada(ctx, heroi.maoL[0], heroi.maoL[1], .5, .96, { velha: true, quebrada: true, brilho: .12, t });
    esferaRoxa(ctx, heroi.maoR[0] + 20, heroi.maoR[1] - 22, 48, t);
    selo(ctx, W / 2, 282, [['E AGORA?', '#ffffff', 92], ['VOCÊ ESCOLHE', '#ffb03a', 84]],
      easeOutBack(clamp(t / .55, 0, 1)), { faixa: true });
    // cartões de escolha
    const opcoes = [
      { n: '1', x: 286, titulo: 'IR ATRÁS', titulo2: 'DO UIVO', cor: '#ff9d5a', quando: d * .16 },
      { n: '2', x: 794, titulo: 'CAÇAR ITENS', titulo2: 'MELHORES', cor: '#6ee89a', quando: d * .34 },
    ];
    for (const op of opcoes) {
      const entra = easeOutBack(clamp((t - op.quando) / .55, 0, 1));
      if (entra <= 0) continue;
      const pulso = 1 + .028 * Math.sin(t * 4.4 + (op.n === '1' ? 0 : 2.2));
      ctx.save(); ctx.translate(op.x, 692); ctx.scale(entra * pulso, entra * pulso);
      painel(ctx, -228, -238, 456, 476, { borda: op.cor });
      seloCircular(ctx, 0, -128, 76);
      texto(ctx, op.n, 0, -120, { font: `96px ${FONTE}`, fill: '#ffb03a', lw: 10 });
      if (op.n === '1') {
        for (const lado of [-1, 1]) {
          ctx.fillStyle = '#ffb03a'; ell(ctx, lado * 44, 34, 27, 16); ctx.fill();
          ctx.fillStyle = '#2c0e08'; ell(ctx, lado * 44, 34, 5, 11); ctx.fill();
        }
      } else {
        iconeItem(ctx, 'anel', -74, 30, .62, t);
        iconeItem(ctx, 'botas', 66, 34, .58, t);
        iconeItem(ctx, 'capa', 0, 18, .5, t);
      }
      texto(ctx, op.titulo, 0, 138, { font: `50px ${FONTE}`, fill: '#fff', lw: 0 });
      texto(ctx, op.titulo2, 0, 202, { font: `50px ${FONTE}`, fill: op.cor, lw: 0 });
      ctx.restore();
    }
    const comente = easeOutElastic(clamp((t - d * .56) / .7, 0, 1));
    if (comente > 0) {
      ctx.save(); ctx.translate(W / 2, 1152); ctx.scale(comente, comente); ctx.rotate(-.02);
      faixaVermelha(ctx, 0, 0, 860, 168);
      texto(ctx, 'COMENTE 1 OU 2', 0, 4, { font: `72px ${FONTE}`, fill: '#ffffff', lw: 14 });
      ctx.restore();
    }
    if (t > d * .78) selo(ctx, W / 2, 1286, [['A PARTE 2 É VOCÊ QUE ESCOLHE', '#e8ecf8', 46]],
      easeOutBack(clamp((t - d * .78) / .5, 0, 1)));
  },
];

// ---------- V4: tempo (hitstop/slow-mo), câmera Theatre, VFX, composite ----------
const CONGELA = { 1: .52, 2: .30, 9: .82, 11: .84, 12: .68 }; // cena -> fração do impacto
function warpTempo(i, local, dur) {
  const f = CONGELA[i]; if (f === undefined) return local;
  const tf = dur * f, congela = .14, recupera = .55;
  if (local < tf) return local;
  if (local < tf + congela) return tf + (local - tf) * .07; // hitstop
  if (local < tf + congela + recupera) {
    const u = (local - tf - congela) / recupera;
    return lerp(tf + congela * .07, tf + congela + recupera, u * u * (3 - 2 * u) * .5 + u * .5);
  }
  return local;
}
const FG = ['arena','arena','arena','arena','arena','floresta','floresta','acampamento',
  'acampamento','acampamento','acampamento','acampamento','acampamento','acampamento',
  'floresta','escuro','escuro'];
function overlayV4(ctx, i, t, d) {
  poeiraAmbiente(ctx, t, i >= 15 ? '190,215,255' : '255,225,190');
    switch (i) {
    case 0:
      aura(ctx, 540, 1546, 760, t, .36);
      break;
    case 1:
      shockwave(ctx, 706, 1250, clamp((t - d * .50) / 1.0, 0, 1));
      speedLines(ctx, 640, 1020, bump(t, d * .14, d * .42) * .8, t);
      break;
    case 2:
      aura(ctx, 540, 1546, 760, t, .35 + smooth(d * .3, d * .55, t) * .5, '255,225,170');
      shockwave(ctx, 540, 1180, clamp((t - d * .30) / .9, 0, 1), { cor: '255,170,170' });
      break;
    case 3: poeira(ctx, 540, 1540, (t % 2.4) / 2.4, { cor: '255,214,140', n: 16, seed: 31, forca: 300 }); break;
    case 4:
      ctx.fillStyle = 'rgba(70,90,140,.10)'; ctx.fillRect(0, 0, W, 1620);
      poeira(ctx, 540, 1520, (t % 3) / 3, { cor: '190,180,165', n: 14, seed: 37, forca: 240 });
      break;
    case 5:
      aura(ctx, 238, 1534, 720, t, smooth(d * .58, d * .85, t) * .4, '255,225,170');
      shockwave(ctx, 396, 1180, clamp((t - d * .62) / 1.1, 0, 1), { cor: '255,232,180', maxR: 520 });
      aura(ctx, 396, 1534, 700, t, bump(t, d * .58, d * .86) * .45, '255,225,170');
      break;
    case 6: speedLines(ctx, 700, 1130, Math.max(...[.22, .52, .80].map(f => bump(t, d * f - .1, d * f + .3))) * .75, t); break;
    case 7: {
      aura(ctx, 428, 1546, 700, t, bump(t, d * .04, d * .2) * .6 + bump(t, d * .22, d * .4) * .6, '190,255,170');
      const cad = clamp((t - d * .55) / 1.4, 0, 1);
      if (cad > 0 && cad < 1) {
        const sx = lerp(880, 300, cad), sy = lerp(150, 430, cad);
        ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round';
        ctx.strokeStyle = `rgba(220,235,255,${.8 * (1 - cad)})`; ctx.lineWidth = 6;
        ctx.beginPath(); ctx.moveTo(sx, sy); ctx.lineTo(sx + 190, sy - 92); ctx.stroke();
        ctx.fillStyle = '#ffffff'; circ(ctx, sx, sy, 7); ctx.fill(); ctx.restore();
      }
      poeira(ctx, 760, 1420, (t % 2.8) / 2.8, { cor: '255,180,100', n: 18, seed: 71, forca: 260 });
      break;
    }
    case 8:
      portal(ctx, 806, 1140, 215, 360, t, smooth(d * .40, d * .62, t));
      aura(ctx, 392, 1546, 700, t, .3, '195,140,255');
      break;
    case 9:
      aura(ctx, 812, 1536, 640, t, .42, '185,110,255');
      speedLines(ctx, 640, 1120, bump(t, d * .62, d * .84) * .9, t, { cor: '225,200,255' });
      shockwave(ctx, 520, 1200, clamp((t - d * .82) / .9, 0, 1), { cor: '220,190,255' });
      break;
    case 10: aura(ctx, 420, 1556, 720, t, smooth(d * .70, d * .98, t) * .75); break;
    case 11:
      aura(ctx, 392, 1556, 780, t, .45 + smooth(d * .78, d * .95, t) * .55);
      shockwave(ctx, 468, 808, clamp((t - d * .82) / 1.0, 0, 1));
      break;
    case 12:
      aura(ctx, lerp(392, 668, easeIn(smooth(d * .40, d * .68, t))), 1556, 780, t,
        .4 + smooth(d * .06, d * .3, t) * .45);
      speedLines(ctx, 560, 1140, bump(t, d * .40, d * .70), t);
      shockwave(ctx, 820, 1210, clamp((t - d * .68) / 1.15, 0, 1), { maxR: 760 });
      break;
    case 13: {
      aura(ctx, 540, 1556, 760, t, .6);
      const R = rng(909); ctx.save(); ctx.globalCompositeOperation = 'lighter';
      for (let k = 0; k < 60; k++) {
        const x0 = R() * W, vel = 90 + R() * 170, fase = R() * 1600;
        const y = ((fase + t * vel) % 1600);
        ctx.fillStyle = `rgba(255,${200 + (R() * 40 | 0)},110,${.5 * (1 - y / 1600)})`;
        circ(ctx, x0 + Math.sin(t * 2 + k) * 22, y, 2.5 + R() * 4); ctx.fill();
      }
      ctx.restore();
      shockwave(ctx, 810, 640, clamp((t - d * .58) / 1.0, 0, 1), { cor: '170,255,200', maxR: 460 });
      break;
    }
    case 14:
      aura(ctx, 420, 1556, 740, t, .5);
      speedLines(ctx, 700, 1140, bump(t, d * .42, d * .68) * .85, t, { cor: '225,200,255' });
      shockwave(ctx, 880, 1160, clamp((t - d * .67) / 1.0, 0, 1), { cor: '215,170,255', maxR: 520 });
      break;
    case 15: {
      ctx.save(); // névoa baixa em camadas
      for (let k = 0; k < 4; k++) {
        const y = 1330 + k * 78, desl = Math.sin(t * .35 + k * 1.8) * 90;
        ctx.fillStyle = grad(ctx, 0, y - 46, 0, y + 46,
          [[0, 'rgba(160,190,235,0)'], [.5, `rgba(160,190,235,${.10 - k * .016})`], [1, 'rgba(160,190,235,0)']]);
        ell(ctx, W / 2 + desl, y, 760, 52); ctx.fill();
      }
      ctx.restore();
      shockwave(ctx, 540, 860, clamp((t - d * .38) / 1.3, 0, 1), { cor: '190,215,255', maxR: 620 });
      break;
    }
    case 16: aura(ctx, 540, 1596, 720, t, .45); break;
  }
}
let _off = null, _offCtx = null;
export function desenha(ctx, tGlobal) {
  let i = CENAS.length - 1;
  for (let k = 0; k < CENAS.length; k++) {
    if (tGlobal < INICIOS[k] + CENAS[k].dur) { i = k; break; }
  }
  const dur = CENAS[i].dur;
  const localReal = clamp(tGlobal - INICIOS[i], 0, dur);
  const local = warpTempo(i, localReal, dur);
  if (!_off) {
    _off = document.createElement('canvas'); _off.width = W; _off.height = H;
    _offCtx = _off.getContext('2d', { willReadFrequently: true });
  }
  _offCtx.save(); _offCtx.clearRect(0, 0, W, H);
  CENAS_FN[i](_offCtx, local, dur);
  _offCtx.restore();

  const cam = cameraEm(tGlobal);
  // shake de impacto (decai a partir do impacto da cena)
  let shake = 0;
  if (CONGELA[i] !== undefined) {
    const dt = localReal - dur * CONGELA[i];
    if (dt > 0) shake = Math.exp(-dt * 5.2) * 17;
  }
  ctx.save();
  ctx.fillStyle = '#07091a'; ctx.fillRect(0, 0, W, H);
  ctx.translate(W / 2 + cam.panX + Math.sin(tGlobal * 63) * shake,
    H * .52 + cam.panY + Math.cos(tGlobal * 57) * shake * .7);
  ctx.scale(cam.zoom, cam.zoom);
  ctx.translate(-W / 2, -H * .52);
  ctx.drawImage(_off, 0, 0);
  bloom(ctx, _off, .085);
  ctx.restore();

  overlayV4(ctx, i, local, dur);
  // glitch de status / sistema
  const gl = i === 5 ? bump(local, dur * .30, dur * .52)
    : i === 11 ? bump(local, dur * .18, dur * .52) : 0;
  if (gl > .03) glitchFatias(ctx, _off, gl, tGlobal);
  // aberração + flash só no impacto decisivo
  if (CONGELA[i] !== undefined) {
    const dt = localReal - dur * CONGELA[i];
    if (dt > 0 && dt < .34) aberracao(ctx, _off, 1 - dt / .34);
  }
  foreground(ctx, tGlobal, cam.panX, FG[i]);
  grao(ctx, tGlobal, .045);
  vinheta(ctx, .17);
  legenda(ctx, CENAS[i], localReal);
  fadeCena(ctx, localReal, dur);
  return i;
}
export { INICIOS };
