// Modelo medido por engenharia reversa (ENGENHARIA-REVERSA.md):
// coluna alta e estreita, cabeça ~1/4 da altura, SEM pernas (manto
// até as botas-bloco), mangas-coluna coladas, mãozinha no quadril,
// cachecol-faixa grossa, cinto baixo com fivela dourada grande,
// ZERO contorno, gradiente suave + hachura diagonal fina, olhos
// ovais verticais, sobrancelha reta grossa inclinada, nariz gancho.
// Personagens originais equivalentes; nenhum asset do criador.
import { clamp, lerp, rr, circ, ell, poly, grad } from './lib.js';

export const ELENCO = {
  heroi99: { pele:'#fdbd8d', cabelo:'#222631', roupa:'#33507e', roupa2:'#273f66', detalhe:'#f2b33d',
    estilo:'heroi', capa:'#2c4a8e', cachecol:null, armadura:'#c3d5e2', armadura2:'#93a9bd' },
  heroi1: { pele:'#f0b183', cabelo:'#222631', roupa:'#6b7280', roupa2:'#525863', detalhe:'#a08a5e',
    estilo:'heroi', capa:null, cachecol:'#8b5cf6', armadura:null, correia:true },
  heroiSaqueador: { pele:'#fdbd8d', cabelo:'#222631', roupa:'#7a5c38', roupa2:'#5e462a', detalhe:'#ffd166',
    estilo:'heroi', capa:null, cachecol:'#e0a83c', armadura:'#c9b18c', armadura2:'#a08a66', correia:true },
  mago: { pele:'#f6c48f', cabelo:'#7a4a26', roupa:'#3346a4', roupa2:'#27377f', detalhe:'#dcb75c',
    estilo:'mago', capa:null, cachecol:'#dcb75c' },
  arqueira: { pele:'#f8d2a8', cabelo:'#f2c14e', roupa:'#f4efe4', roupa2:'#ddd2ba', detalhe:'#f28bb4',
    estilo:'arqueira', capa:null, cachecol:'#f2a7c3' },
  ladino: { pele:'#f2c491', cabelo:'#f0b93e', roupa:'#5e728e', roupa2:'#485a72', detalhe:'#f2b33d',
    estilo:'ladino', capa:'#a02c38', cachecol:null, grin:true, armadura:'#b5cbd6', armadura2:'#8aa2b5' },
  companheira: { pele:'#9c5f36', cabelo:'#2c1e18', roupa:'#3f7a44', roupa2:'#2f5e34', detalhe:'#ffd166',
    estilo:'companheira', capa:null, cachecol:'#57a85e', grin:true, correia:true },
  goblin: { pele:'#79c25e', cabelo:'#2c5e24', roupa:'#7a5a38', roupa2:'#5e4428', detalhe:'#c9e89a',
    estilo:'goblin', capa:null, cachecol:null, grin:true },
  xama: { pele:'#63ad4e', cabelo:'#ece7da', roupa:'#5e3a8e', roupa2:'#452a6c', detalhe:'#c39bff',
    estilo:'xama', capa:null, cachecol:'#e8e2d2', grin:true },
};
const POSE_BASE = { lean:0, bob:0, crouch:0, armL:[.12,.15], armR:[-.12,.15],
  legL:.1, legR:-.1, head:0, expr:'neutro', squash:1, flip:1 };
export function pose(p={}) { return { ...POSE_BASE, ...p }; }
export function mixPose(a,b,u){ const o={}; for(const k in POSE_BASE){
  if(Array.isArray(POSE_BASE[k])) o[k]=[lerp(a[k][0],b[k][0],u),lerp(a[k][1],b[k][1],u)];
  else if(typeof POSE_BASE[k]==='number') o[k]=lerp(a[k],b[k],u);
  else o[k]=u<.5?a[k]:b[k]; } return o; }
export function shade(hex,amt){ if(!hex||hex[0]!=='#') return hex||'#888888'; const n=parseInt(hex.slice(1),16);
  return `rgb(${clamp((n>>16)+amt,0,255)},${clamp((n>>8&255)+amt,0,255)},${clamp((n&255)+amt,0,255)})`; }

const TINTA='#222631';
function sparkle(ctx,x,y,r,cor,alpha){ ctx.save(); ctx.globalAlpha=alpha; ctx.fillStyle=cor;
  poly(ctx,[[x,y-r],[x+r*.26,y-r*.26],[x+r,y],[x+r*.26,y+r*.26],[x,y+r],[x-r*.26,y+r*.26],[x-r,y],[x-r*.26,y-r*.26]]);
  ctx.fill(); ctx.restore(); }
function brilho(ctx,x,y,s,cor,forca,t,seed){ if(forca<=.02)return; const f=Math.min(1,forca);
  const g=ctx.createRadialGradient(x,y,10,x,y,270*s);
  g.addColorStop(0,`rgba(${cor[0]},${cor[1]},${cor[2]},${.16*f})`); g.addColorStop(1,`rgba(${cor[0]},${cor[1]},${cor[2]},0)`);
  ctx.fillStyle=g; ell(ctx,x,y,270*s,270*s); ctx.fill();
  for(let i=0;i<5;i++){ const a=seed*1.7+i*2.4,d=(150+(i%3)*55)*s,tw=.55+.45*Math.sin(t*3.2+i*1.9+seed);
    sparkle(ctx,x+Math.cos(a)*d,y+Math.sin(a)*d*1.25,(13+(i%2)*7)*s*tw,'#fff3cf',.85*f*tw); } }
function glossy(ctx,x,y,rx,ry,rot,alpha=.2){ ctx.save(); ctx.globalAlpha=alpha; ctx.fillStyle='#fff';
  ell(ctx,x,y,rx,ry,rot); ctx.fill(); ctx.restore(); }
// hachura diagonal fina (textura medida da referência), dentro do clip atual
function hachura(ctx,x,y,w,h,s,alpha=.09){ ctx.save(); ctx.strokeStyle=`rgba(10,10,30,${alpha})`;
  ctx.lineWidth=2.2*s; ctx.beginPath();
  for(let d=-h;d<w;d+=11*s){ ctx.moveTo(x+d,y+h); ctx.lineTo(x+d+h*.55,y); } ctx.stroke(); ctx.restore(); }
function fivela(ctx,x,y,w,h,s){ ctx.fillStyle='#c98f2a'; rr(ctx,x-w/2,y-h/2,w,h,7*s); ctx.fill();
  ctx.fillStyle='#f6c453'; rr(ctx,x-w/2+4*s,y-h/2+4*s,w-8*s,h-8*s,5*s); ctx.fill();
  ctx.fillStyle='#6e4a2a'; rr(ctx,x-w/2+12*s,y-h/2+11*s,w-24*s,h-22*s,4*s); ctx.fill();
  ctx.fillStyle='#f6c453'; rr(ctx,x-w*.22,y-3.5*s,w*.3,7*s,3*s); ctx.fill();
  glossy(ctx,x-w*.28,y-h*.3,w*.2,h*.12,-.4,.5); }
function mao(ctx,x,y,ang,s,pele){ ctx.save(); ctx.translate(x,y); ctx.rotate(ang);
  ctx.strokeStyle=pele; ctx.lineCap='round'; ctx.lineWidth=8*s;
  for(let i=-1;i<=1;i++){ ctx.beginPath(); ctx.moveTo(i*9*s,6*s); ctx.lineTo(i*11*s,20*s); ctx.stroke(); }
  ctx.fillStyle=pele; circ(ctx,0,0,14*s); ctx.fill(); ctx.restore(); }
// manga-coluna: braço grosso arredondado colado; ângulo abre p/ ação
function braco(ctx,ox,oy,[ombro,cotovelo],s,pal,tras){
  const cor=tras?pal.roupa2:pal.roupa, comp=250*s;
  const ang=ombro+cotovelo*.45;
  const mx=ox+Math.sin(ang)*comp, my=oy+Math.cos(ang)*comp;
  ctx.lineCap='round'; ctx.strokeStyle=cor; ctx.lineWidth=40*s;
  ctx.beginPath(); ctx.moveTo(ox,oy); ctx.lineTo(mx,my); ctx.stroke();
  ctx.save(); ctx.beginPath(); ctx.rect(Math.min(ox,mx)-30*s,oy-24*s,Math.abs(mx-ox)+60*s,comp+50*s); ctx.clip();
  hachura(ctx,Math.min(ox,mx)-30*s,oy-24*s,Math.abs(mx-ox)+60*s,comp+50*s,s,.07); ctx.restore();
  // punho com tiras (medido: bracelete marrom com fivelinhas)
  const px=ox+Math.sin(ang)*comp*.86, py=oy+Math.cos(ang)*comp*.86;
  ctx.strokeStyle='#6e4a2a'; ctx.lineWidth=42*s;
  ctx.beginPath(); ctx.moveTo(px-Math.sin(ang)*16*s,py-Math.cos(ang)*16*s);
  ctx.lineTo(px+Math.sin(ang)*16*s,py+Math.cos(ang)*16*s); ctx.stroke();
  mao(ctx,mx,my+8*s,ang,s,pal.pele);
  return [mx,my+10*s];
}

// pés em (x,y); altura ~660*s; cabeça Ø~176*s (~27% c/ cabelo)
export function personagem(ctx,x,y,s,pal,p,t,{brilho:br=0,corBrilho=[255,190,90],seed=7,alpha=1}={}){
  const bob=p.bob+Math.sin(t*2.1+seed)*3, dy=p.crouch*52+bob;
  const leanX=Math.sin(p.lean)*90;
  const hx=x+leanX*s, cabecaY=y-(560-dy)*s, r=88*s;
  const ombroY=y-(462-dy)*s, peitoY=y-(420-dy)*s, quadrilY=y-(168-dy*.8)*s;
  const barraY=y-(56-dy*.4)*s, larg=68*s, largBarra=74*s;
  const cxTop=x+leanX*.5*s, cxHem=x+leanX*.12*s;
  const blink=(t*.55+seed*.37)%3.4<.11;
  ctx.save(); ctx.globalAlpha=alpha;
  ctx.fillStyle='rgba(20,40,26,.45)'; ell(ctx,x,y+10*s,105*s,18*s); ctx.fill();
  brilho(ctx,hx,y-340*s,s,corBrilho,br,t,seed);
  ctx.translate(x,y); ctx.scale(p.flip,p.squash*(1+Math.sin(t*2.1+seed)*.008)); ctx.translate(-x,-y);

  // capa: painéis laterais compridos atrás da coluna
  if(pal.capa){ const onda=Math.sin(t*2.8+seed)*10*s; ctx.fillStyle=shade(pal.capa,-14);
    for(const lado of[-1,1]){ ctx.beginPath();
      ctx.moveTo(cxTop+lado*(larg+6*s),ombroY);
      ctx.quadraticCurveTo(cxHem+lado*(largBarra+34*s)+onda,(ombroY+barraY)/2,cxHem+lado*(largBarra+22*s)+onda,barraY+30*s);
      ctx.lineTo(cxHem+lado*(largBarra-16*s),barraY+30*s);
      ctx.lineTo(cxTop+lado*(larg-20*s),ombroY+30*s); ctx.closePath(); ctx.fill(); }
    ctx.save(); ctx.beginPath(); ctx.rect(cxHem-largBarra-40*s,ombroY,(largBarra+40*s)*2,barraY-ombroY+40*s); ctx.clip();
    hachura(ctx,cxHem-largBarra-40*s,ombroY,(largBarra+40*s)*2,barraY-ombroY+40*s,s,.08); ctx.restore(); }
  // cabelo comprido atrás (mago castanho / arqueira loira)
  if(pal.estilo==='mago'||pal.estilo==='arqueira'){ ctx.fillStyle=shade(pal.cabelo,-10);
    rr(ctx,hx-r*1.02,cabecaY-r*.3,r*2.04,300*s,46*s); ctx.fill(); }
  // aljava com flechas (companheira)
  if(pal.estilo==='companheira'){ ctx.save(); ctx.translate(cxTop+larg+16*s,ombroY+56*s); ctx.rotate(.22);
    ctx.fillStyle='#6e4a2a'; rr(ctx,-17*s,-6*s,34*s,120*s,12*s); ctx.fill();
    for(const fx of[-10,0,10]){ ctx.strokeStyle='#c9a86a'; ctx.lineWidth=5*s; ctx.lineCap='round';
      ctx.beginPath(); ctx.moveTo(fx*s,0); ctx.lineTo(fx*s,-66*s); ctx.stroke();
      ctx.fillStyle='#e2574c'; poly(ctx,[[fx*s,-66*s],[(fx-11)*s,-88*s],[(fx+11)*s,-88*s]]); ctx.fill(); }
    ctx.restore(); }

  // botas-bloco juntas (sem pernas)
  for(const lado of[-1,1]){ const bx=x+lado*34*s+Math.sin(lado<0?p.legL:p.legR)*46*s;
    const by=y-Math.max(0,Math.sin(lado<0?p.legL:p.legR))*26*s;
    ctx.fillStyle='#5e4023'; rr(ctx,bx-30*s,by-58*s,60*s,58*s,9*s); ctx.fill();
    ctx.fillStyle='#6e4a2a'; rr(ctx,bx-30*s,by-58*s,60*s,20*s,9*s); ctx.fill();
    ctx.fillStyle='#453016'; rr(ctx,bx-30*s,by-14*s,60*s,14*s,6*s); ctx.fill();
    fivela(ctx,bx+14*s,by-40*s,24*s,20*s,s*.75); fivela(ctx,bx+14*s,by-18*s,24*s,18*s,s*.7);
    glossy(ctx,bx-14*s,by-50*s,13*s,6*s,-.4,.18); }

  const maoTras=braco(ctx,cxTop-larg-8*s,ombroY+16*s,p.armL,s,pal,true);

  // ---- coluna do tronco ----
  const corpo=()=>{ ctx.beginPath();
    ctx.moveTo(cxTop-larg,ombroY+30*s);
    ctx.quadraticCurveTo(cxTop-larg,ombroY-12*s,cxTop-larg+34*s,ombroY-14*s);
    ctx.lineTo(cxTop+larg-34*s,ombroY-14*s);
    ctx.quadraticCurveTo(cxTop+larg,ombroY-12*s,cxTop+larg,ombroY+30*s);
    ctx.lineTo(cxHem+largBarra,barraY-14*s);
    ctx.quadraticCurveTo(cxHem+largBarra,barraY+6*s,cxHem+largBarra-24*s,barraY+6*s);
    ctx.lineTo(cxHem-largBarra+24*s,barraY+6*s);
    ctx.quadraticCurveTo(cxHem-largBarra,barraY+6*s,cxHem-largBarra,barraY-14*s);
    ctx.closePath(); };
  corpo(); ctx.fillStyle=grad(ctx,0,ombroY,0,barraY,[[0,pal.roupa],[1,shade(pal.roupa,-26)]]); ctx.fill();
  ctx.save(); corpo(); ctx.clip();
  ctx.fillStyle='rgba(16,14,40,.15)';
  poly(ctx,[[cxTop+larg*.42,ombroY-16*s],[cxTop+larg+4*s,ombroY-16*s],[cxHem+largBarra+4*s,barraY+8*s],[cxHem+largBarra*.5,barraY+8*s]]); ctx.fill();
  if(pal.armadura){ const placas=5,alt=52*s;
    for(let i=0;i<placas;i++){ const py=ombroY-8*s+i*alt;
      ctx.fillStyle=i%2?pal.armadura2:pal.armadura;
      ctx.fillRect(cxTop-larg-4*s,py,larg*2+8*s,alt-4*s);
      ctx.fillStyle='rgba(255,255,255,.4)'; ctx.fillRect(cxTop-larg-4*s,py,larg*2+8*s,6*s);
      ctx.fillStyle=shade(pal.armadura2,-46);
      for(const rx of[-.72,-.34,.34,.72]){ circ(ctx,cxTop+rx*larg,py+alt*.55,4.6*s); ctx.fill(); } }
    ctx.strokeStyle='rgba(40,52,80,.3)'; ctx.lineWidth=3.5*s;
    ctx.beginPath(); ctx.moveTo(cxTop,ombroY-8*s); ctx.lineTo(cxTop,omroFix(ombroY,placas,alt)); ctx.stroke();
    glossy(ctx,cxTop-larg*.46,ombroY+44*s,36*s,13*s,-.45,.3);
  } else {
    ctx.strokeStyle=pal.detalhe; ctx.lineWidth=5*s; ctx.lineCap='round';
    ctx.setLineDash([9*s,8*s]);
    ctx.beginPath(); ctx.moveTo(cxTop-larg*.55,ombroY+30*s); ctx.lineTo(cxHem-largBarra*.55,barraY-24*s); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(cxTop+larg*.55,ombroY+30*s); ctx.lineTo(cxHem+largBarra*.55,barraY-24*s); ctx.stroke();
    ctx.setLineDash([]);
    if(pal.estilo==='mago'){ ctx.strokeStyle=pal.detalhe; ctx.lineWidth=6*s;
      ctx.beginPath(); ctx.moveTo(cxTop,ombroY+16*s); ctx.lineTo(cxHem,barraY-20*s); ctx.stroke(); }
    if(pal.estilo==='companheira'){ ctx.strokeStyle='#e8dcc2'; ctx.lineWidth=4*s;
      for(let i=0;i<4;i++){ const ly=ombroY+(70+i*44)*s;
        ctx.beginPath(); ctx.moveTo(cxTop-18*s,ly); ctx.lineTo(cxTop+18*s,ly+22*s);
        ctx.moveTo(cxTop+18*s,ly); ctx.lineTo(cxTop-18*s,ly+22*s); ctx.stroke(); } }
    if(pal.estilo==='goblin'){ ctx.fillStyle='rgba(46,32,20,.5)';
      rr(ctx,cxHem+16*s,quadrilY+36*s,44*s,38*s,8*s); ctx.fill(); }
    if(pal.estilo==='xama'){ ctx.strokeStyle='rgba(220,190,255,.55)'; ctx.lineWidth=5*s;
      for(const[rx,ry]of[[-40,60],[36,92],[-22,128]]){ const px=cxHem+rx*s,py=quadrilY+ry*s;
        ctx.beginPath(); ctx.moveTo(px,py-15*s); ctx.lineTo(px,py+15*s);
        ctx.moveTo(px,py-7*s); ctx.lineTo(px+12*s,py-16*s); ctx.stroke(); } }
  }
  if(pal.correia){ ctx.save(); ctx.translate(cxTop,(ombroY+quadrilY)/2); ctx.rotate(.62);
    ctx.fillStyle='#7d4f26'; ctx.fillRect(-19*s,-230*s,38*s,460*s);
    ctx.strokeStyle='rgba(245,230,200,.85)'; ctx.lineWidth=3.5*s; ctx.setLineDash([9*s,8*s]);
    ctx.beginPath(); ctx.moveTo(-12*s,-230*s); ctx.lineTo(-12*s,230*s);
    ctx.moveTo(12*s,-230*s); ctx.lineTo(12*s,230*s); ctx.stroke(); ctx.setLineDash([]);
    ctx.restore(); fivela(ctx,cxTop+38*s,quadrilY-96*s,40*s,34*s,s*.85); }
  hachura(ctx,cxHem-largBarra-6*s,ombroY-16*s,(largBarra+6*s)*2,barraY-ombroY+26*s,s,.08);
  ctx.restore();

  // cinto baixo + fivela grande + bolsinha
  const cintoCx=cxHem+(cxTop-cxHem)*.35;
  ctx.fillStyle='#6e4a2a'; rr(ctx,cintoCx-largBarra-6*s,quadrilY-19*s,(largBarra+6*s)*2,38*s,9*s); ctx.fill();
  ctx.fillStyle='rgba(0,0,0,.18)'; rr(ctx,cintoCx-largBarra-6*s,quadrilY+7*s,(largBarra+6*s)*2,12*s,6*s); ctx.fill();
  fivela(ctx,cintoCx,quadrilY,52*s,44*s,s);
  ctx.fillStyle='#7d5732'; rr(ctx,cxHem+largBarra-38*s,quadrilY+14*s,46*s,52*s,11*s); ctx.fill();
  ctx.fillStyle='#5e4023'; rr(ctx,cxHem+largBarra-38*s,quadrilY+14*s,46*s,20*s,9*s); ctx.fill();
  ctx.fillStyle=pal.detalhe; circ(ctx,cxHem+largBarra-15*s,quadrilY+30*s,5.5*s); ctx.fill();

  // ombreiras: 3 ovais prateados empilhados, grandes
  if(pal.estilo==='heroi'||pal.estilo==='ladino'){ const esc=pal.estilo==='heroi'?1:.78;
    for(const lado of[-1,1]){ const ox=cxTop+lado*(larg+2*s),oy=ombroY+6*s;
      for(let i=2;i>=0;i--){ ctx.fillStyle=i%2?pal.armadura2:pal.armadura;
        ell(ctx,ox+lado*i*6*s,oy+i*17*s,(46-i*4)*s*esc,(34-i*3)*s*esc); ctx.fill(); }
      ctx.fillStyle=shade(pal.armadura2,-46); circ(ctx,ox,oy+34*s*esc,4.6*s); ctx.fill();
      glossy(ctx,ox-lado*15*s,oy-16*s,24*s*esc,9*s,lado*-.4,.38); } }

  const maoFrente=braco(ctx,cxTop+larg+8*s,ombroY+16*s,p.armR,s,pal,false);

  // cachecol-faixa grossa + ponta com franja
  if(pal.cachecol){ const cy=ombroY-26*s,cor=pal.cachecol,cor2=shade(cor,-28);
    const balanco=Math.sin(t*2.6+seed*1.7)*.09-p.lean*.35; // atraso em relação ao tronco
    ctx.save(); ctx.translate(cxTop-30*s,cy+24*s); ctx.rotate(balanco); ctx.translate(-(cxTop-30*s),-(cy+24*s));
    ctx.fillStyle=cor2; rr(ctx,cxTop-52*s,cy+24*s,44*s,128*s,13*s); ctx.fill();
    ctx.save(); rr(ctx,cxTop-52*s,cy+24*s,44*s,128*s,13*s); ctx.clip();
    hachura(ctx,cxTop-52*s,cy+24*s,44*s,128*s,s,.1); ctx.restore();
    ctx.strokeStyle=cor2; ctx.lineWidth=5.5*s; ctx.lineCap='round';
    for(let i=0;i<4;i++){ ctx.beginPath(); ctx.moveTo(cxTop-(45-i*10)*s,cy+150*s);
      ctx.lineTo(cxTop-(45-i*10)*s+Math.sin(t*5+i+seed)*4*s,cy+168*s); ctx.stroke(); }
    ctx.restore();
    ctx.fillStyle=grad(ctx,0,cy-30*s,0,cy+34*s,[[0,shade(cor,18)],[1,cor2]]);
    rr(ctx,cxTop-78*s,cy-30*s,156*s,62*s,30*s); ctx.fill();
    ctx.save(); rr(ctx,cxTop-78*s,cy-30*s,156*s,62*s,30*s); ctx.clip();
    hachura(ctx,cxTop-78*s,cy-30*s,156*s,62*s,s,.1);
    ctx.strokeStyle='rgba(255,255,255,.35)'; ctx.lineWidth=7*s;
    ctx.beginPath(); ctx.moveTo(cxTop-78*s,cy-2*s); ctx.quadraticCurveTo(cxTop,cy+16*s,cxTop+78*s,cy-6*s); ctx.stroke();
    ctx.restore(); }

  cabeca(ctx,hx,cabecaY,r,pal,p,t,blink,s,seed);
  ctx.restore();
  return { maoL:maoTras, maoR:maoFrente, cabeca:[hx,cabecaY], peito:[cxTop,peitoY], quadril:[cxHem,quadrilY] };
}
function omroFix(ombroY,placas,alt){ return ombroY-8+placas*alt; }

function cabeca(ctx,hx,hy,r,pal,p,t,blink,s,seed){
  const tilt=p.head-p.lean*.22+Math.sin(t*1.6+seed)*.025;
  ctx.save(); ctx.translate(hx,hy); ctx.rotate(tilt);
  const gob=pal.estilo==='goblin'||pal.estilo==='xama';
  if(pal.estilo==='companheira'){ ctx.fillStyle='#2f6638';
    ctx.beginPath(); ctx.moveTo(-r*1.12,r*1.05);
    ctx.quadraticCurveTo(-r*1.24,-r*.8,-r*.16,-r*1.18);
    ctx.quadraticCurveTo(r*.36,-r*1.42,r*.78,-r*1.06);
    ctx.quadraticCurveTo(r*1.2,-r*.68,r*1.12,r*1.05);
    ctx.quadraticCurveTo(0,r*1.26,-r*1.12,r*1.05); ctx.closePath(); ctx.fill();
    ctx.save(); ctx.clip(); hachura(ctx,-r*1.25,-r*1.45,r*2.5,r*2.75,s,.09); ctx.restore();
    glossy(ctx,-r*.55,-r*.8,r*.32,r*.12,-.6,.16); }
  ctx.fillStyle=pal.pele;
  for(const lado of[-1,1]){
    if(gob){ poly(ctx,[[lado*r*.78,-r*.32],[lado*r*1.8,-r*.5],[lado*r*.84,r*.26]]); ctx.fill();
      ctx.fillStyle=shade(pal.pele,-30);
      poly(ctx,[[lado*r*.92,-r*.18],[lado*r*1.48,-r*.36],[lado*r*.96,r*.1]]); ctx.fill(); ctx.fillStyle=pal.pele; }
    else if(pal.estilo!=='companheira'){ ell(ctx,lado*r*.99,r*.08,r*.15,r*.19); ctx.fill(); } }
  ell(ctx,0,0,r,r*.94); ctx.fillStyle=pal.pele; ctx.fill();
  ctx.save(); ell(ctx,0,0,r,r*.94); ctx.clip();
  ctx.fillStyle='rgba(120,60,30,.1)'; ell(ctx,r*.8,r*.28,r*.42,r*.95); ctx.fill(); ctx.restore();
  glossy(ctx,-r*.44,-r*.54,r*.28,r*.12,-.55,.16);
  if(pal.estilo==='xama'){ ctx.fillStyle=pal.cabelo; // barba só do xamã
    ctx.beginPath(); ctx.moveTo(-r*.86,-r*.02);
    ctx.quadraticCurveTo(-r*.94,r*1.0,-r*.32,r*1.56);
    ctx.quadraticCurveTo(0,r*1.8,r*.32,r*1.56);
    ctx.quadraticCurveTo(r*.94,r*1.0,r*.86,-r*.02);
    ctx.quadraticCurveTo(r*.5,r*.5,0,r*.54);
    ctx.quadraticCurveTo(-r*.5,r*.5,-r*.86,-r*.02); ctx.closePath(); ctx.fill(); }
  rosto(ctx,r,pal,p.expr,blink,s);
  // cabelo / chapéu
  if(pal.estilo==='heroi'){ ctx.fillStyle=pal.cabelo; ctx.beginPath();
    ctx.moveTo(-r*1.02,r*.12);
    for(const[px,py]of[[-1.08,-.34],[-.84,-.5],[-.76,-.94],[-.52,-.68],[-.4,-1.08],[-.14,-.78],[.02,-1.16],[.26,-.8],[.44,-1.06],[.62,-.72],[.82,-.96],[.96,-.52],[1.04,-.06]])
      ctx.lineTo(px*r,py*r);
    ctx.lineTo(r*.8,-r*.34); ctx.lineTo(r*.54,-r*.18); ctx.lineTo(r*.28,-r*.42);
    ctx.lineTo(0,-r*.22); ctx.lineTo(-r*.28,-r*.44); ctx.lineTo(-r*.54,-r*.2); ctx.lineTo(-r*.8,-r*.38);
    ctx.closePath(); ctx.fill(); glossy(ctx,-r*.38,-r*.72,r*.32,r*.1,-.5,.2); }
  else if(pal.estilo==='ladino'){ ctx.fillStyle=pal.cabelo; ctx.beginPath();
    ctx.moveTo(-r*1.0,r*.04); ctx.quadraticCurveTo(-r*1.06,-r*.8,-r*.28,-r*1.02);
    ctx.quadraticCurveTo(r*.56,-r*1.16,r*.98,-r*.5); ctx.lineTo(r*1.04,-r*.16);
    ctx.lineTo(r*.7,-r*.34); ctx.quadraticCurveTo(r*.08,-r*.54,-r*.5,-r*.3);
    ctx.lineTo(-r*.82,-r*.08); ctx.closePath(); ctx.fill();
    glossy(ctx,-r*.3,-r*.8,r*.34,r*.11,-.35,.28); }
  else if(pal.estilo==='arqueira'||pal.estilo==='mago'){ ctx.fillStyle=pal.cabelo; ctx.beginPath();
    ctx.moveTo(-r*1.02,r*.6); ctx.quadraticCurveTo(-r*1.1,-r*.72,0,-r*1.04);
    ctx.quadraticCurveTo(r*1.1,-r*.72,r*1.02,r*.6); ctx.lineTo(r*.8,r*.6);
    ctx.quadraticCurveTo(r*.86,-r*.3,r*.34,-r*.58);
    ctx.quadraticCurveTo(r*.1,-r*.7,0,-r*.52);
    ctx.quadraticCurveTo(-r*.1,-r*.7,-r*.34,-r*.58);
    ctx.quadraticCurveTo(-r*.86,-r*.3,-r*.8,r*.6); ctx.closePath(); ctx.fill();
    glossy(ctx,-r*.48,-r*.7,r*.28,r*.1,-.6,.26); }
  else if(pal.estilo==='companheira'){ ctx.fillStyle=pal.cabelo; ctx.beginPath();
    ctx.moveTo(-r*.84,-r*.26); ctx.quadraticCurveTo(-r*.78,-r*.92,0,-r*.96);
    ctx.quadraticCurveTo(r*.78,-r*.92,r*.84,-r*.26);
    ctx.lineTo(r*.56,-r*.46); ctx.lineTo(r*.28,-r*.28); ctx.lineTo(0,-r*.5);
    ctx.lineTo(-r*.28,-r*.28); ctx.lineTo(-r*.56,-r*.46); ctx.closePath(); ctx.fill();
    ctx.strokeStyle='#2f6638'; ctx.lineWidth=r*.16; ctx.lineCap='round';
    ctx.beginPath(); ctx.arc(0,-r*.04,r*.99,Math.PI*1.14,Math.PI*1.86); ctx.stroke(); }
  else if(pal.estilo==='goblin'){ ctx.strokeStyle=pal.cabelo; ctx.lineWidth=7*s; ctx.lineCap='round';
    for(const[fx,c]of[[-.25,-.3],[0,0],[.25,.3]]){ ctx.beginPath(); ctx.moveTo(fx*r,-r*.94);
      ctx.quadraticCurveTo((fx+c*.4)*r,-r*1.2,(fx+c)*r,-r*1.24); ctx.stroke(); } }
  else if(pal.estilo==='xama'){ ctx.fillStyle='#f0e8d2';
    for(let i=-2;i<=2;i++){ ctx.save(); ctx.translate(i*r*.36,-r*.84); ctx.rotate(i*.2);
      rr(ctx,-9*s,-58*s,18*s,62*s,8*s); ctx.fill();
      circ(ctx,-8*s,-60*s,11*s); ctx.fill(); circ(ctx,8*s,-60*s,11*s); ctx.fill(); ctx.restore(); }
    ctx.fillStyle='#452a6c'; rr(ctx,-r*.92,-r*.96,r*1.84,r*.24,10*s); ctx.fill();
    ctx.fillStyle=pal.detalhe; circ(ctx,0,-r*.84,10*s); ctx.fill(); }
  if(pal.estilo==='mago'){ ctx.fillStyle='#27377f'; ell(ctx,0,-r*.64,r*1.38,r*.28); ctx.fill();
    ctx.fillStyle=grad(ctx,0,-r*2.2,0,-r*.6,[[0,'#3d5cc4'],[1,'#2c4396']]);
    ctx.beginPath(); ctx.moveTo(-r*.8,-r*.68);
    ctx.quadraticCurveTo(-r*.74,-r*1.78,r*.08,-r*2.14);
    ctx.quadraticCurveTo(r*.64,-r*2.32,r*.94,-r*1.98);
    ctx.quadraticCurveTo(r*.54,-r*1.84,r*.6,-r*1.34);
    ctx.quadraticCurveTo(r*.74,-r*.98,r*.8,-r*.68); ctx.closePath(); ctx.fill();
    ctx.save(); ctx.clip(); hachura(ctx,-r,-r*2.35,r*2,r*1.75,s,.08); ctx.restore();
    glossy(ctx,-r*.34,-r*1.46,r*.18,r*.4,.28,.2);
    ctx.fillStyle='#dcb75c'; ctx.beginPath();
    ctx.moveTo(-r*.8,-r*.88); ctx.quadraticCurveTo(0,-r*.7,r*.8,-r*.88);
    ctx.lineTo(r*.8,-r*.6); ctx.quadraticCurveTo(0,-r*.42,-r*.8,-r*.6); ctx.closePath(); ctx.fill();
    fivela(ctx,0,-r*.68,44*s,36*s,s);
    sparkle(ctx,r*.5,-r*1.56,14*s,'#ffe9a8',.9); sparkle(ctx,-r*.42,-r*1.18,10*s,'#ffe9a8',.75); }
  ctx.restore();
}
function rosto(ctx,r,pal,expr,blink,s){
  const olhoY=r*.06,dx=r*.36,susto=expr==='surpreso'||expr==='grito';
  for(const lado of[-1,1]){ const ex=lado*dx;
    if(blink&&!susto){ ctx.strokeStyle=TINTA; ctx.lineWidth=7*s; ctx.lineCap='round';
      ctx.beginPath(); ctx.moveTo(ex-r*.1,olhoY); ctx.quadraticCurveTo(ex,olhoY+r*.05,ex+r*.1,olhoY); ctx.stroke(); }
    else if(expr==='feliz'&&!pal.grin){ ctx.strokeStyle=TINTA; ctx.lineWidth=8*s; ctx.lineCap='round';
      ctx.beginPath(); ctx.arc(ex,olhoY+r*.07,r*.12,Math.PI*1.15,Math.PI*1.85); ctx.stroke(); }
    else if(susto){ ctx.fillStyle='#fff'; ell(ctx,ex,olhoY,r*.15,r*.19); ctx.fill();
      ctx.fillStyle=TINTA; circ(ctx,ex,olhoY+r*.03,r*.06); ctx.fill();
      ctx.fillStyle='#fff'; circ(ctx,ex-r*.025,olhoY-r*.01,r*.022); ctx.fill(); }
    else { ctx.fillStyle=TINTA; ell(ctx,ex,olhoY,r*.07,r*.115); ctx.fill(); } }
  // sobrancelha reta, grossa, inclinada (medida)
  ctx.strokeStyle=pal.estilo==='xama'?'#b9b2a2':TINTA; ctx.lineWidth=r*.12; ctx.lineCap='round';
  for(const lado of[-1,1]){ const bx=lado*dx,by=-r*.24; ctx.beginPath();
    if(expr==='determinado'||expr==='bravo'){ ctx.moveTo(bx-lado*r*.2,by-r*.12); ctx.lineTo(bx+lado*r*.16,by+r*.05); }
    else if(expr==='triste'||expr==='preocupado'){ ctx.moveTo(bx-lado*r*.18,by+r*.04); ctx.lineTo(bx+lado*r*.15,by-r*.13); }
    else if(susto){ ctx.moveTo(bx-lado*r*.17,by-r*.1); ctx.lineTo(bx+lado*r*.17,by-r*.14); }
    else { ctx.moveTo(bx-lado*r*.18,by-r*.05); ctx.lineTo(bx+lado*r*.17,by-r*.1); }
    ctx.stroke(); }
  // nariz gancho
  ctx.strokeStyle='rgba(150,90,55,.8)'; ctx.lineWidth=6*s; ctx.lineCap='round';
  if(pal.estilo==='goblin'||pal.estilo==='xama'){ ctx.fillStyle=shade(pal.pele,-26);
    poly(ctx,[[-r*.09,r*.3],[r*.09,r*.3],[0,r*.47]]); ctx.fill(); }
  else { ctx.beginPath(); ctx.arc(r*.02,r*.26,r*.075,Math.PI*.9,Math.PI*2.15); ctx.stroke(); }
  const my=pal.estilo==='xama'?r*.6:r*.48;
  const grin=(w,h,presas)=>{ ctx.fillStyle='#fff'; rr(ctx,-w/2,my-h/2,w,h,h*.36); ctx.fill();
    ctx.strokeStyle=TINTA; ctx.lineWidth=5.5*s; ctx.stroke();
    ctx.lineWidth=4*s; ctx.strokeStyle='rgba(34,38,49,.6)';
    ctx.beginPath(); ctx.moveTo(-w/2+4*s,my); ctx.lineTo(w/2-4*s,my); ctx.stroke();
    for(const fx of[-.25,0,.25]){ ctx.beginPath(); ctx.moveTo(fx*w,my-h/2+4*s); ctx.lineTo(fx*w,my+h/2-4*s); ctx.stroke(); }
    if(presas){ ctx.fillStyle='#fff';
      poly(ctx,[[-w*.38,my+h/2-2*s],[-w*.24,my+h/2-2*s],[-w*.31,my+h/2+r*.13]]); ctx.fill();
      poly(ctx,[[w*.24,my+h/2-2*s],[w*.38,my+h/2-2*s],[w*.31,my+h/2+r*.13]]); ctx.fill(); } };
  ctx.strokeStyle=TINTA; ctx.lineCap='round';
  if(expr==='surpreso'){ ctx.fillStyle='#6e2f28'; ell(ctx,0,my+r*.05,r*.1,r*.14); ctx.fill(); }
  else if(expr==='grito'){ ctx.fillStyle='#6e2f28'; ell(ctx,0,my+r*.06,r*.18,r*.22); ctx.fill();
    ctx.fillStyle='#fff'; rr(ctx,-r*.14,my-r*.16,r*.28,r*.11,4*s); ctx.fill();
    ctx.fillStyle='#c9554a'; ell(ctx,0,my+r*.17,r*.1,r*.08); ctx.fill(); }
  else if(expr==='triste'||expr==='preocupado'){ ctx.lineWidth=7.5*s; ctx.beginPath();
    ctx.moveTo(-r*.15,my+r*.08); ctx.quadraticCurveTo(-r*.05,my-r*.03,0,my+r*.06);
    ctx.quadraticCurveTo(r*.06,my+r*.14,r*.15,my+r*.02); ctx.stroke(); }
  else if(expr==='bravo'||expr==='determinado') grin(r*.44,r*.21,pal.estilo==='goblin'||pal.estilo==='xama');
  else if(pal.grin||expr==='feliz') grin(r*.52,r*.27,pal.estilo==='goblin'||pal.estilo==='xama');
  else { ctx.lineWidth=7.5*s; ctx.beginPath(); ctx.arc(0,my-r*.1,r*.17,Math.PI*.25,Math.PI*.75); ctx.stroke(); }
  if(pal.estilo==='xama'){ ctx.fillStyle=pal.cabelo;
    ell(ctx,-r*.19,my-r*.2,r*.23,r*.1,.35); ctx.fill();
    ell(ctx,r*.19,my-r*.2,r*.23,r*.1,-.35); ctx.fill(); }
}

// demônio no mesmo modelo: coluna estreita, sem contorno, hachura
export function demonio(ctx,x,y,s,t,{caido=0,raiva=1,alpha=1}={}){
  const tremor=raiva*(1-caido)*Math.sin(t*22)*4;
  ctx.save(); ctx.globalAlpha=alpha; ctx.translate(x+tremor,y); ctx.rotate(caido*.42); ctx.scale(s,s);
  ctx.fillStyle='rgba(20,40,26,.5)'; ell(ctx,0,16,270,36); ctx.fill();
  brilho(ctx,0,-560,1.6,[255,90,60],.8*(1-caido*.6),t,61);
  const bate=Math.sin(t*2.6)*(1-caido)*24;
  for(const lado of[-1,1]){ ctx.fillStyle='#4a2440'; ctx.beginPath();
    ctx.moveTo(lado*105,-760); ctx.quadraticCurveTo(lado*380,-950-bate,lado*515,-730-bate);
    ctx.quadraticCurveTo(lado*410,-695,lado*445,-535);
    ctx.quadraticCurveTo(lado*350,-595,lado*360,-415);
    ctx.quadraticCurveTo(lado*235,-515,lado*150,-435); ctx.closePath(); ctx.fill(); }
  const pele='#a03a4a';
  for(const lado of[-1,1]){ ctx.fillStyle='#2c1a2c'; rr(ctx,lado*78-58,-56,116,56,14); ctx.fill(); }
  const bracoD=(lado,fase)=>{ const ox=lado*178,oy=-695,bal=Math.sin(t*2.2+fase)*(1-caido)*16;
    const mx=ox+lado*95,my=oy+430+bal;
    ctx.strokeStyle=pele; ctx.lineWidth=56; ctx.lineCap='round';
    ctx.beginPath(); ctx.moveTo(ox,oy); ctx.lineTo(mx,my); ctx.stroke();
    ctx.fillStyle=pele; circ(ctx,mx,my,42); ctx.fill(); ctx.fillStyle='#f0e8d2';
    for(let i=-1;i<=1;i++) poly(ctx,[[mx+i*32-12,my+32],[mx+i*32+12,my+32],[mx+i*38,my+102]]),ctx.fill(); };
  bracoD(-1,0);
  ctx.fillStyle='#5e2a44'; ctx.beginPath();
  ctx.moveTo(-188,-725); ctx.quadraticCurveTo(-188,-788,-122,-792); ctx.lineTo(122,-792);
  ctx.quadraticCurveTo(188,-788,188,-725); ctx.lineTo(205,-120);
  ctx.quadraticCurveTo(205,-92,172,-92); ctx.lineTo(-172,-92);
  ctx.quadraticCurveTo(-205,-92,-205,-120); ctx.closePath(); ctx.fill();
  ctx.save(); ctx.clip();
  for(let i=0;i<5;i++){ ctx.fillStyle=i%2?'#6e3350':'#7e3c5a';
    ctx.fillRect(-215,-788+i*88,430,80);
    ctx.fillStyle='rgba(255,255,255,.18)'; ctx.fillRect(-215,-788+i*88,430,9);
    ctx.fillStyle='#3c1c30'; for(const rx of[-150,-80,80,150]){ circ(ctx,rx,-750+i*88,7.5); ctx.fill(); } }
  hachura(ctx,-215,-800,430,720,1,.09); ctx.restore();
  glossy(ctx,-105,-700,72,24,-.45,.2);
  const pulso=1+.12*Math.sin(t*4.6);
  brilho(ctx,0,-585,.55*pulso,[255,130,60],.9*(1-caido*.55),t,63);
  ctx.fillStyle=grad(ctx,0,-650,0,-520,[[0,'#ffe2a0'],[1,'#ff5a2a']]);
  poly(ctx,[[0,-652],[50,-585],[0,-518],[-50,-585]]); ctx.fill();
  glossy(ctx,-15,-612,15,25,.4,.55);
  ctx.fillStyle='#3c2418'; rr(ctx,-198,-330,396,56,14); ctx.fill();
  fivela(ctx,0,-302,88,70,1.45);
  bracoD(1,2.1);
  for(const lado of[-1,1]){ for(let i=2;i>=0;i--){ ctx.fillStyle=i%2?'#c9b896':'#e2d4b8';
      ell(ctx,lado*(182+i*8),-762+i*26,72-i*6,50-i*5); ctx.fill(); }
    ctx.fillStyle='#e2d4b8'; poly(ctx,[[lado*214,-808],[lado*252,-890],[lado*170,-836]]); ctx.fill(); }
  const hy=-945,r=160;
  for(const lado of[-1,1]){ ctx.fillStyle='#e8dcc2'; ctx.beginPath();
    ctx.moveTo(lado*92,hy-112); ctx.quadraticCurveTo(lado*255,hy-145,lado*302,hy-322);
    ctx.quadraticCurveTo(lado*212,hy-205,lado*146,hy-152);
    ctx.quadraticCurveTo(lado*114,hy-126,lado*92,hy-112); ctx.closePath(); ctx.fill();
    ctx.fillStyle=pele; poly(ctx,[[lado*r*.86,hy-28],[lado*r*1.5,hy-62],[lado*r*.92,hy+50]]); ctx.fill(); }
  ell(ctx,0,hy,r,r*.94); ctx.fillStyle=pele; ctx.fill();
  ctx.save(); ell(ctx,0,hy,r,r*.94); ctx.clip();
  ctx.fillStyle='rgba(60,10,26,.18)'; ell(ctx,r*.8,hy+38,r*.45,r); ctx.fill(); ctx.restore();
  glossy(ctx,-r*.42,hy-r*.52,r*.28,r*.12,-.55,.18);
  for(const lado of[-1,1]){ ctx.fillStyle='#ffd9a0'; ell(ctx,lado*58,hy+2,16,23); ctx.fill();
    ctx.fillStyle=TINTA; circ(ctx,lado*58,hy+6,7.5); ctx.fill();
    ctx.strokeStyle=TINTA; ctx.lineWidth=23; ctx.lineCap='round';
    ctx.beginPath(); ctx.moveTo(lado*102,hy-64); ctx.lineTo(lado*22,hy-32); ctx.stroke(); }
  const my=hy+84; ctx.fillStyle='#fff'; rr(ctx,-82,my-32,164,63,25); ctx.fill();
  ctx.strokeStyle=TINTA; ctx.lineWidth=8; ctx.stroke();
  ctx.strokeStyle='rgba(34,38,49,.6)'; ctx.lineWidth=6;
  ctx.beginPath(); ctx.moveTo(-76,my); ctx.lineTo(76,my); ctx.stroke();
  for(const fx of[-41,0,41]){ ctx.beginPath(); ctx.moveTo(fx,my-28); ctx.lineTo(fx,my+28); ctx.stroke(); }
  ctx.fillStyle='#fff';
  poly(ctx,[[-68,my+28],[-42,my+28],[-55,my+82]]); ctx.fill();
  poly(ctx,[[42,my+28],[68,my+28],[55,my+82]]); ctx.fill();
  ctx.restore();
}

export function espada(ctx,x,y,ang,s,{quebrada=false,velha=false,brilho:br=0,t=0}={}){
  ctx.save(); ctx.translate(x,y); ctx.rotate(ang); ctx.scale(s,s);
  if(br>.05) brilho(ctx,0,-190,.8,[255,214,120],br,t,201);
  const comp=quebrada?150:330;
  ctx.fillStyle=velha?'#b0aa9a':'#dbe6f4';
  if(quebrada) poly(ctx,[[-17,-34],[-17,-comp],[-4,-comp-26],[7,-comp+8],[17,-comp-14],[17,-34]]);
  else poly(ctx,[[-17,-34],[-13,-comp+46],[0,-comp],[13,-comp+46],[17,-34]]);
  ctx.fill(); ctx.fillStyle=velha?'rgba(90,84,70,.55)':'rgba(110,135,175,.55)';
  poly(ctx,[[0,-34],[17,-34],[13,-comp+46],[0,-comp]]); ctx.fill();
  glossy(ctx,-8,-comp*.62,5,comp*.3,0,.5);
  if(velha){ ctx.fillStyle='rgba(150,90,50,.55)';
    for(const[px,py]of[[-8,-90],[7,-160],[-6,-240],[8,-290]]){ circ(ctx,px,py,6); ctx.fill(); } }
  ctx.fillStyle=velha?'#8a6f42':'#f2b33d'; rr(ctx,-58,-42,116,24,10); ctx.fill();
  glossy(ctx,-30,-36,26,6,0,.45);
  ctx.fillStyle='#5e4023'; rr(ctx,-14,-18,28,80,11); ctx.fill();
  ctx.strokeStyle='rgba(24,14,6,.65)'; ctx.lineWidth=5; ctx.lineCap='round';
  for(let i=0;i<3;i++){ ctx.beginPath(); ctx.moveTo(-14,2+i*22); ctx.lineTo(14,13+i*22); ctx.stroke(); }
  ctx.fillStyle=velha?'#a08a5e':'#ffd166'; circ(ctx,0,74,20); ctx.fill();
  glossy(ctx,-7,67,8,5,-.5,.55); ctx.restore();
}
export function arco(ctx,x,y,ang,s,{t=0,puxado=0}={}){
  ctx.save(); ctx.translate(x,y); ctx.rotate(ang); ctx.scale(s,s);
  ctx.strokeStyle='#7d5732'; ctx.lineWidth=20; ctx.lineCap='round';
  ctx.beginPath(); ctx.arc(0,0,215,-1.18,1.18); ctx.stroke();
  ctx.strokeStyle='#a67c48'; ctx.lineWidth=8;
  ctx.beginPath(); ctx.arc(0,0,208,-1.14,1.14); ctx.stroke();
  ctx.strokeStyle='#5e4023'; ctx.lineWidth=24;
  ctx.beginPath(); ctx.arc(0,0,215,-.16,.16); ctx.stroke();
  const px=Math.cos(1.18)*215,py=Math.sin(1.18)*215;
  ctx.strokeStyle='rgba(245,242,228,.95)'; ctx.lineWidth=4;
  ctx.beginPath(); ctx.moveTo(px,-py); ctx.lineTo(66-puxado*92,0); ctx.lineTo(px,py); ctx.stroke();
  if(puxado>.05){ ctx.strokeStyle='#c9a86a'; ctx.lineWidth=8;
    ctx.beginPath(); ctx.moveTo(66-puxado*92,0); ctx.lineTo(268,0); ctx.stroke();
    ctx.fillStyle='#dbe6f4'; poly(ctx,[[268,-15],[308,0],[268,15]]); ctx.fill();
    ctx.fillStyle='#f28bb4';
    poly(ctx,[[70-puxado*92,0],[32-puxado*92,-27],[52-puxado*92,0],[32-puxado*92,27]]); ctx.fill(); }
  ctx.restore();
}
export function cajado(ctx,x,y,ang,s,{t=0,esfera=1,cor=[195,120,255]}={}){
  ctx.save(); ctx.translate(x,y); ctx.rotate(ang); ctx.scale(s,s);
  ctx.strokeStyle='#5e4023'; ctx.lineWidth=22; ctx.lineCap='round';
  ctx.beginPath(); ctx.moveTo(0,192); ctx.quadraticCurveTo(14,0,0,-212); ctx.stroke();
  ctx.strokeStyle='#8a6238'; ctx.lineWidth=8;
  ctx.beginPath(); ctx.moveTo(-5,190); ctx.quadraticCurveTo(8,0,-5,-208); ctx.stroke();
  ctx.fillStyle='#f2b33d'; rr(ctx,-20,-228,40,26,9); ctx.fill();
  if(esfera>.03){ brilho(ctx,0,-282,.5,cor,esfera,t,211);
    ctx.fillStyle=grad(ctx,-30,-322,34,-242,[[0,'#f4eaff'],[.45,`rgb(${cor[0]},${cor[1]},${cor[2]})`],[1,'#4a2a72']]);
    circ(ctx,0,-282,52); ctx.fill(); glossy(ctx,-18,-304,15,10,-.6,.8);
    sparkle(ctx,44,-322,14,'#fff',.9*esfera); }
  ctx.restore();
}
export function adaga(ctx,x,y,ang,s){
  ctx.save(); ctx.translate(x,y); ctx.rotate(ang); ctx.scale(s,s);
  ctx.fillStyle='#dbe6f4'; poly(ctx,[[-11,-22],[-8,-128],[0,-164],[8,-128],[11,-22]]); ctx.fill();
  ctx.fillStyle='rgba(110,135,175,.55)'; poly(ctx,[[0,-22],[11,-22],[8,-128],[0,-164]]); ctx.fill();
  glossy(ctx,-5,-92,3.5,42,0,.5);
  ctx.fillStyle='#f2b33d'; rr(ctx,-37,-29,74,16,7); ctx.fill();
  ctx.fillStyle='#3a2c1e'; rr(ctx,-10,-13,20,54,8); ctx.fill();
  ctx.fillStyle='#ffd166'; circ(ctx,0,48,12); ctx.fill(); ctx.restore();
}
