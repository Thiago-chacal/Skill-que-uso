# Protocolo das cenas v2 (obrigatório)

Regra do usuário (2026-12-11): sem atalhos, fidelidade de tipo/técnica/acabamento
ao Reel de referência (@karam.mahaan, 9 estilos em three.js/Canvas/SVG).
Cena abaixo do nível volta para iteração. Assets/textos do criador NÃO são
copiados — cenas originais nossas, mesmo tipo e nível.

## Pipeline (já montado e testado pelo coordenador)
- Projeto: `~/workspace/repertorio-9-estilos-v2/` — three 0.187.0 e
  playwright-core 1.66.0 locais em `node_modules/` (sem CDN).
- Chromium headless shell em cache do Playwright; WebGL via SwiftShader.
- Render: `node render.mjs still cenas/NN-nome.html stills/NN-nome.png [t]`
  `node render.mjs clip cenas/NN-nome.html clips/NN-nome.mp4 [fps]`
  (frames JPEG q95 1080×1920 → ffmpeg libx264 crf17, 30 fps)
- Utilidades: `lib/comum.js` (rng com seed, easing, rotulo, vinhetaCSS, baseCSS).
- Custo medido sob carga paralela (RPG v3 renderizando): render three.js
  ~20-30 ms/frame em página; screenshot ~2-3 s/frame sob carga (readback
  SwiftShader). Primeiro frame paga compilação de shader. Não otimize
  cortando qualidade; otimize geometria/instancing/sombra.
- NÃO toque em `render.mjs`/`lib/comum.js` sem necessidade real; se tocar,
  avise no relatório. Não toque em menino-rpg-reels-v3/ nem vfx/.

## Contrato de cada cena `cenas/NN-nome.html`
- 1080×1920, `window.DURATION` entre 4.5 e 6 s.
- `window.seek(t)` determinístico: desenha o frame de t sincronamente,
  sem relógio, sem Math.random sem seed, sem estado que dependa da ordem
  das chamadas. `window.__ready = true` ao fim da inicialização.
- three.js: importmap `"three": "../node_modules/three/build/three.module.js"`,
  antialias, ACESFilmicToneMapping, sombras PCFSoft (mapa 1024-2048),
  fog/atmosfera, flatShading low-poly onde o estilo pede.
- Rótulo discreto via `rotulo('N/9', 'NOME', 'subtítulo curto pt-BR')`.
- Vinheta/grade leves permitidas; nada de caixa gigante cobrindo a cena.

## Portão de qualidade (eliminatório)
1. Renderize o still em t≈55% da duração e LEIA a imagem (muse.read).
2. Julgue como o usuário julgaria comparando com o referência: profundidade
   em camadas, densidade de cenário/props, luz e sombra, paleta com
   gradientes (zero cor sólida chapada em área grande), composição vertical
   cheia (sem metade vazia), personagem/objeto principal legível e bonito.
3. Se estiver chapado/vazio/plano: itere (1-3 rodadas) — mais camadas,
   props, luz, atmosfera, câmera — até o still ficar bonito de verdade.
4. Só então renderize o clip completo e confira 2-3 frames extraídos
   (início/meio/fim) com ffmpeg + leitura visual.
5. Movimento: câmera viva (dolly/orbit/pan + parallax), antecipação,
   follow-through, movimento secundário (fumaça, bandeira, cabelo, água,
   partículas). Nada deslizando linear.

## Entrega por cena
- `cenas/NN-nome.html`, `stills/NN-nome.png` (still final aprovado),
  `clips/NN-nome.mp4` (sem áudio; o coordenador monta o final com áudio).
- Relatório: técnica, rodadas de still e o que mudou, custo de render
  medido (frames, s/frame), avaliação honesta vs referência, limitações.
