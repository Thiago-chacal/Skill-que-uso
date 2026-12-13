# Saqueador Parte 1 — v4 (arsenal)

Modelo de personagem da v3 (engenharia reversa medida) mantido.
Elevação com as ferramentas da casa:

- **Theatre.js** (`@theatre/core` 0.7.2): câmera autorada em keyframes
  (`camera-theatre.js` → `camera.bundle.js`) — push-in, punch-in nos
  impactos, tracking, pull-back, por cena.
- **VFX nosso** (`fx4.js`, princípios do `vfx/fx.py`): aura 3 camadas,
  shockwave, speed lines, portal do xamã, glitch de status, aberração
  cromática de impacto, bloom/halation, poeira, névoa, grão, foreground
  com parallax. Nunca sobre a legenda.
- **Timing anime**: hitstop/slow-mo nos 5 impactos (chefão, traição,
  quebra da espada, SIM, golpe ×3) com recuperação; shake de impacto;
  movimento secundário (cachecol com atraso, cabeça com lag, respiração).
- **REANIMATE**: análise da v3 (`analise-reanimate/`) guiou beats internos
  (pulso da memória no vale 37–46 s, estrela cadente no topo morto do
  acampamento, shockwaves em drops/poder/uivo).
- **Sculta**: props 3D (`props/` GLB+PNG) — pedra rachada, presa dupla,
  anel raro, espada do herói — como inserts de item.
- **whisperX**: legenda palavra a palavra (`legendas-palavras.json`),
  palavra ativa amarela com pop; some quando a voz acaba.
- **Áudio**: Pocket rafael (Kyutai CC BY) + SFX sintetizados por beat
  (`audio/sfx.py`) + drone/sino ambiente, loudnorm −14 LUFS
  (`audio/final-v4.wav`, medido −13,6 LUFS).
- **60 fps** (v3 era 30), render determinístico seek(t), 4 shards.

Limites honestos: Natron não rodou (libGL ausente após troca de VM —
bloom equivalente em Canvas); Effekseer PNG só via GUI (VFX em Canvas);
legenda por bloco de 3 palavras com ativa sincronizada (não karaokê
letra a letra); props 3D são inserts, personagem segue 2D medido.
