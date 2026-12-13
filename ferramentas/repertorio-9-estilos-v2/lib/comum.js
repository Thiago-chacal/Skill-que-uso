// Utilidades compartilhadas das cenas. Determinístico: nada de Math.random
// sem seed, nada de relógio — tudo deriva de t via window.seek(t).
export const W = 1080, H = 1920;
export const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
export const lerp = (a, b, t) => a + (b - a) * t;
export const smooth = (a, b, x) => { const t = clamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
export const easeOut = (t) => 1 - Math.pow(1 - t, 3);
export const easeInOut = (t) => t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
export const easeOutBack = (t) => { const c = 1.70158; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); };
// RNG com seed (mulberry32) para scatter determinístico
export function rng(seed) {
  let a = seed >>> 0;
  return () => { a |= 0; a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
}
// Rótulo discreto do estilo (canto inferior, elegante, não cobre a cena)
export function rotulo(num, nome, sub) {
  const d = document.createElement('div');
  d.innerHTML = `<div style="font:600 30px/1.15 system-ui,sans-serif;letter-spacing:.14em;color:#fff">${num} · ${nome}</div>` +
    (sub ? `<div style="font:400 24px/1.2 system-ui,sans-serif;color:rgba(255,255,255,.78);margin-top:4px">${sub}</div>` : '');
  d.style.cssText = 'position:fixed;left:44px;bottom:48px;z-index:10;padding:18px 24px;border-radius:18px;' +
    'background:rgba(10,14,24,.46);text-shadow:0 2px 10px rgba(0,0,0,.45)';
  document.body.appendChild(d);
  return d;
}
export function baseCSS(bg = '#000') {
  const s = document.createElement('style');
  s.textContent = `*{margin:0;padding:0;box-sizing:border-box}html,body{width:${W}px;height:${H}px;overflow:hidden;background:${bg}}canvas{display:block}`;
  document.head.appendChild(s);
}
// Vinheta + grade leve por cima (Canvas 2D ou CSS). Para three.js, usar overlay div.
export function vinhetaCSS(forca = 0.32) {
  const d = document.createElement('div');
  d.style.cssText = `position:fixed;inset:0;z-index:5;pointer-events:none;background:radial-gradient(ellipse 90% 75% at 50% 46%,transparent 55%,rgba(5,8,18,${forca}) 100%)`;
  document.body.appendChild(d);
  return d;
}
