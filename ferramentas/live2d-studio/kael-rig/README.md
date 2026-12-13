# Kael — pacote Live2D (formato LangCore Studio upstream)

Personagem **original nosso** convertido para o formato do
Misakago/langcore-live2d-studio. Nenhuma arte de terceiro: as 47 camadas
foram exportadas do nosso desenho em código (`../prova/personagem.html`)
por `export_layers.py`.

## Conteúdo
- `rig.json` — schema 2 (coordenadas em pixels), canvas 864×1152,
  47 partes com `id` semântico, `group`, `zIndex`, `pivot`, `meshCols/Rows`,
  `bounds`, `src`, `clipBy` onde aplicável; `bust: false`.
- `parts/*.png` — 47 PNGs transparentes recortados nos bounds, alinhados
  ao mesmo canvas (pixel-aligned).
- `avatar.png` — composite neutro (boca fechada, olhos abertos).
- `pack.json` — registro do personagem para `src/characters/kael/`.
- `export_layers.py` — regenera camadas + rig a partir do desenho.
- `prove_studio.js` — prova automatizada no studio (Playwright headless).

## Como carregar no studio upstream (local)
O renderer resolve `src` a partir da **raiz do app**, não da pasta do rig
(por isso os srcs são `./characters/kael/parts/...`). Instalação feita em
2026-12-12 na cópia local `../upstream/`:

```bash
mkdir -p ../upstream/src/characters/kael ../upstream/public/characters/kael/parts
cp pack.json ../upstream/src/characters/kael/
cp rig.json avatar.png ../upstream/public/characters/kael/
cp parts/*.png ../upstream/public/characters/kael/parts/
cd ../upstream
npx vite --config config/vite.config.ts --host 127.0.0.1 --port 5173 --strictPort
# abrir http://127.0.0.1:5173/ — Kael é o padrão local (order -1 no pack)
```

## Mapeamento de camadas (47)
Cabelo: back_hair, back_hair_sheen, hair_side_R/L, hair_bangs,
hair_bangs_sheen, ahoge. Corpo: arm_R/L, body_inner, body_pocket,
body_hem, body_neck, collar_hoodie, strap_R/L (cordões), brooch_pendant.
Cabeça/rosto: ear_R/L, ear_L_earring, face_base, blush, nose, brow_R/L.
Olhos (×2): sclera, iris (com pupila), highlight_main, highlight_sub,
lashes_lower, lashes_upper, crease, closed. Boca: mouth_cavity,
mouth_tongue, mouth_teeth, mouth_lip_open, mouth_pout, mouth_closed.

Ausentes de propósito (o Kael não tem): orelhas de gato, saia, fitas,
bolsa de quadril, olhos "starry" — nenhuma camada falsa para fechar número;
as 47 saíram de subdivisões reais (brilhos, cílios, visemas, cordões,
bolso/barra do moletom, brilhos do cabelo).

## Limitações
- Arte flat/chibi desenhada em código; malhas retangulares simples
  (deformação Bézier do motor, sem malha autoral fina por camada).
- Boca: visemas por forma (cavity/teeth/tongue/pout/closed) controlados
  pelos parâmetros do studio; lip-sync por áudio é o do studio/our pipeline.
- Para Reel, o caminho continua sendo nosso pipeline
  (`../prova/personagem.html` + render) ou capturar o palco do studio;
  o studio é editor/palco interativo, não exportador de vídeo vertical.
