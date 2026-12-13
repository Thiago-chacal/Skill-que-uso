---
name: davision-threejs-cinematografico
description: >
  Cena three.js em tempo real com cara de filme (não de game engine): brief
  de look a partir de referência, cadeia de pós de lente de cinema, hora
  dourada, atmosfera, materiais gastos, linguagem de câmera e checagem por
  frames medidos. Use para cena 3D cinematográfica, trailer 3D ou auditar
  por que uma cena parece jogo.
license: autoral pt-BR (referência auditada: michaelheina/threejs-cinematic-skill-for-agents, MIT; método resumido com palavras próprias, nenhum código/exemplo de terceiro copiado)
---

# Three.js cinematográfico — adaptação local segura (post @davision.eth, item 7)

Fonte auditada em 2026-12-12: `github.com/michaelheina/threejs-cinematic-skill-for-agents`,
público, MIT, 3 commits. A skill original é texto (`SKILL.md` +
`references/`); os exemplos completos pedem `npm install`/esbuild/
Playwright e a demo pede GPU decente; sons de terceiros (Pixabay) não
vêm no repo e a trilha é de serviço pago (ElevenLabs) — **exemplos,
instaladores e áudio externo ficaram fora**. Sem conta/cartão no que
entrou. Vizinhas: `threejs-*` (módulos técnicos: postprocessing,
lighting, materials…), `lowpoly_threejs_cena`, `cinematic-video-prompt`
(prompt p/ vídeo IA). Esta é o workflow de look-dev de filme por cima.

## Workflow
1. **Brief de look antes de codar**: da referência (imagem ou texto)
   extraia proporção, lente provável (mm/FOV), onde o sol está e a que
   altura, névoa/haze, grade de cor, qual é o herói e as pistas de
   escala. Diga de volta em poucas linhas e só então construa.
2. **Cadeia de pós desde o primeiro dia** (não no fim): é ela que faz
   "filmado", não o modelo. Ordem de partida: render linear → bloom
   seletivo só em emissores/sol → aberração cromática sutil nas bordas →
   halation leve → curva fílmica (ACES/Hable) com split-tone (luz
   esquenta, sombra esfria) → vinheta → grão de filme fixo. Preto com
   ponto preto de verdade; levantar o preto lava a cena.
3. **Bloqueie o mundo na câmera herói**: terreno, céu, atmosfera e sol
   primeiro; herói depois; vegetação/vida por último. Frame de checagem
   após cada passo, comparado lado a lado com a referência.
4. **Luz de hora dourada sem tingir na mão**: cor do sol deriva da
   altura dele (baixo = quente e rasante, sombras longas e frias);
   céu e névoa na mesma família de cor do ar. Calor mora na luz,
   não num filtro sépia global.
5. **Material herói gasto**: metal que lê como metal sem brilho de
   plástico, sujeira/ferrugem escorrendo, painéis com variação —
   procedural nosso (ruído/vertex color), sem baixar textura de
   terceiro sem licença conferida (CC0 ok, registrar fonte).
6. **Linguagem de câmera**: lente por plano (tele comprime, grande
   abre), push-in lento, foco com rack focus quando houver dois
   planos de interesse, mão do operador quase imperceptível. Um
   movimento por plano; corte no ritmo se for trailer.
7. **Medir, não só olhar**: compare zonas do frame com a referência
   (média de luminância, percentis, saturação por região) e corrija o
   desvio maior. Flicker e fantasma de motion blur só aparecem em
   movimento: confira sequência de frames, não só still.
8. **Entrega**: página HTML única quando possível; diga hardware-alvo.
   Render offline frame a frame (sub-frames p/ motion blur real) só
   quando o pedido for filme, com nosso pipeline seek+ffmpeg.

## Adaptação à nossa VM (sem GPU)
- SwiftShader/CPU: reduza resolução de render e passes caros (sem
  raymarching pesado de nuvem, sem SAO/bokeh anamórfico completo);
  substitua por equivalentes leves que leem igual no still: névoa
  exponencial, sprites de nuvem com luz, god rays falsos por gradiente,
  bloom de limiar alto, grão/vinheta/CA em shader único barato.
- three.js local já instalado (`~/workspace/repertorio-9-estilos-v2/`),
  sem CDN e sem `npm install` novo por causa desta skill.
- Números do original foram afinados numa produção só: são ponto de
  partida, não preset universal — confira no still e ajuste.
- Prova nossa: `~/workspace/davision-8skills/provas/07-threejs-cinematografico.html`
  + still (ilha/monólito hora dourada, névoa, ACES, grão, vinheta).
