# VFX 2D/anime em código (CPU)

Módulo reutilizável de efeitos para os Reels de animação RPG, aprendido e
provado em 2026-12-11. Skills: `vfx_anime_2d_codigo`,
`vfx_impacto_hitstop_shake`, `vfx_particulas_ambiente`,
`vfx_glow_compositing_ffmpeg`, `vfx_elemental_rpg` em
`~/workspace/custom-skills/`. Relatório completo:
`~/workspace/goals/aprender-a-fazer-anima-es-e-hist-rias-de-ia/files/vfx-aprendizado-2026-12-11.md`.

## Arquivos
- `fx.py` — biblioteca de efeitos (PIL + numpy, sem GPU).
- `demo.py` — vídeo de teste com 8 efeitos rotulados sobre personagem
  simples; gera `~/workspace/your_files/vfx-teste.mp4` +
  `vfx-teste-contact-sheet.png`. Rodar: `python3 demo.py` (nesta pasta).

## API rápida
```python
import fx
from fx import Particles

# glow/bloom barato: máscara L do emissor -> blur em 1/4 -> soma
img = fx.glow(img, mascara, (255, 180, 60), radius=40, strength=0.8,
              core_strength=0.3)

# aura em 3 camadas atrás do personagem
for width, height, col in [(600, 1120, (255,110,22)),
                           (460, 1000, (255,178,52)),
                           (320, 860, (255,238,185))]:
    m = fx.aura_mask((1080, 1920), cx, ground_y, height, width, t, intensity)
    img = fx.glow(img, m, col, radius=38, strength=0.65, core_strength=0.32)
# desenhar personagem aqui (aura fica atrás)

# slash: corpo colorido + núcleo branco
m = fx.slash_mask(size, cx, cy, 520, angle_deg, progress)
img = fx.glow(img, m, (90, 200, 255), radius=54, strength=0.95)
m2 = fx.slash_mask(size, cx, cy, 500, angle_deg, progress, width_frac=0.13)
img = fx.glow(img, m2, (255, 255, 255), radius=22, strength=0.95,
              core_strength=0.7)

# impacto OP (dt = segundos desde o contato; hitstop congela o mundo,
# não o efeito)
img = fx.shockwave(img, x, ground_y, dt / 0.55, max_r=640)
img = fx.speed_lines(img, x, y, max(0, 1 - dt / 0.4), t)
img = fx.flash(img, 0.82 * exp(-dt * 16))
img = fx.chromatic(img, 15 * exp(-dt * 9))
img = fx.apply_shake(img, *fx.shake_offset(dt, amplitude=34, decay=6.5))

# partículas com força
p = Particles()
p.burst(x, y, 60, 1000, (255, 214, 130), life=0.8, size=7, kind="spark")
p.burst(x, ground_y, 36, 560, (196, 178, 160), life=1.15, size=17,
        kind="dust", gravity=-60, drag=2.6,
        angle_center=-pi/2, angle_spread=2.4)
p.emit(x, H - 60, 0, -75, (255, 166, 80), life=3.2, size=4.5, kind="ember")
# por frame: p.step(1/30, t); img = fx.add_layer(img, p.draw(size))

# sistema RPG
img = fx.level_up(img, cx, ground_y, progress, t)   # atrás do personagem
img = fx.glitch(img, amount, t)                     # rajadas curtas
img = fx.portal(img, cx, cy, rx, ry, t, open_p=1.0)
m = fx.lightning_mask(size, x, 60, x, ground_y, t)  # + glow x2
img = fx.vignette(img, 0.42)
```

## Regras que o módulo pressupõe
- Timing em 3 tempos: antecipação → impacto (curto) → dissipação (longa).
- Efeito de luz = camada + blur + soma; núcleo sólido legível, glow secundário.
- Partícula sempre com velocidade, drag e gravidade/empuxo do material.
- Nada de efeito sobre rosto, legenda ou janela de status (exceto o glitch
  da própria janela).
- Escalar intensidade com a importância: ataque básico ≠ ultimate.

## Custo
Frame 1080×1920 com vários efeitos: ~0,06–0,6 s nesta VM (cena de aura é a
mais pesada). Otimizações já no código: blur em 1/4 de resolução, máscara de
aura em meia resolução, blends via ImageChops (C), fundo e vinheta cacheados.
