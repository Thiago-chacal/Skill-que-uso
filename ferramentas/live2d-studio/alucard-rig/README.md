# Alucard (versão anime) — pacote Live2D (formato LangCore Studio upstream)

Personagem **original nosso** desenhado em código: vampiro aristocrata anime
(cabelo longo escuro, olhos vermelhos com pupila vertical, presas discretas,
casaco longo de gola alta com forro vermelho, chapéu de aba com faixa
vermelha, luvas brancas, gema vermelha). Nenhuma arte, folha ou design de
terceiro foi baixado ou copiado — é a nossa versão anime do Alucard.

## Conteúdo
- `rig.json` — schema 2 (pixels), canvas 864×1152, 47 partes com id
  semântico, group, zIndex, pivot, mesh, bounds, src, clipBy; `bust: false`.
- `parts/*.png` — 47 PNGs transparentes alinhados (pixel-aligned).
- `avatar.png` / `composite-neutral.png` — composite neutro.
- `pack.json` — registro para `src/characters/alucard/` (order -2: é o
  personagem padrão da cópia local; o Kael, order -1, continua guardado).
- `export_layers.py` — regenera camadas + rig a partir do desenho.
- `prove_studio.js` — prova automatizada no studio (Playwright headless).
- `render_video.py` + `fala.wav` — vídeo vertical falando (nosso pipeline,
  boca pelo envelope RMS da voz Pocket rafael local).

## Como carregar no studio upstream (local)
O renderer resolve `src` a partir da raiz do app (`./characters/alucard/...`).
Instalação feita em 2026-12-12 na cópia local `../upstream/`:

```bash
mkdir -p ../upstream/src/characters/alucard ../upstream/public/characters/alucard/parts
cp pack.json ../upstream/src/characters/alucard/
cp rig.json avatar.png ../upstream/public/characters/alucard/
cp parts/*.png ../upstream/public/characters/alucard/parts/
cd ../upstream
npx vite --config config/vite.config.ts --host 127.0.0.1 --port 5173 --strictPort
# abrir http://127.0.0.1:5173/ — abre já no Alucard (order -2)
```

## Mapeamento de camadas (47)
Cabelo: back_hair(+sheen), hair_side_R/L, hair_bangs (franja + chapéu),
hair_bangs_sheen (faixa do chapéu), ahoge (mecha solta). Corpo: arm_R/L
(mangas + luvas), body_inner (casaco), body_pocket (camisa/colete),
body_hem, body_neck, collar_hoodie (gola alta), strap_R/L (correntes),
brooch_pendant (gravata + gema). Cabeça: ear_R/L pontudas, ear_L_earring,
face_base, blush, nose, brow_R/L. Olhos ×2: sclera, iris vermelha,
highlights, cílios, crease, closed. Boca: cavity, tongue, teeth com
presas, lip_open, pout, closed (sorriso com presinha).

Ausentes de propósito: orelhas de gato, saia, fitas, óculos (o chapéu
ocupou o acessório), olhos "starry" — nenhuma camada falsa.

## Limitações
- Arte flat desenhada em código (proporção adulta anime, não pintada);
  malhas retangulares simples.
- Lip-sync por envelope acerta ritmo/abertura, não é visema fonético.
- Studio é editor/palco; Reel vertical sai pelo nosso `render_video.py`.
