# Alucard Avatar — pacote Live2D (formato LangCore Studio upstream)

Personagem refeito a partir do **avatar do assistente**
(`~/workspace/avatars/avatar-1796742289139606160-0.webp`, uso autorizado
pelo usuário em 2026-12-12): figura alta e esguia, chapéu preto de aba
reta enorme, rosto pálido alongado, olhos vermelhos estreitos, sorriso de
lado, cabelo preto longo, casaco vermelho longo de lapelas grandes sobre
terno/colete pretos e gravata vermelha, mãos pálidas.

Método: segmentação da arte do avatar em 47 camadas alinhadas
(`build_layers.py`, canvas 864×1152, recorte até a coxa) — fundo branco
removido por flood-fill, peças separadas por polígonos (cabelo, braços,
casaco, terno, lapelas, gravata, chapéu, mechas), rosto repintado em
gradiente pálido com sombra e olhos/boca redesenhados para animar
(piscar, vogais, presas). Nenhum crédito gasto; foto do usuário não usada.

Instalado como padrão da cópia local do upstream (`order -3`, id
`alucard-avatar`); Kael (order -1) e Alucard flat anterior (order -2)
guardados e selecionáveis. Prova no studio: neutro, Happy+vogal A
(boca aberta com presas), inclinado (Head Roll +13°, Yaw +5°) —
`studio-avatar-*.png`, servidor encerrado ao final.
Vídeo falando: `~/workspace/your_files/live2d-alucard-avatar-falando.mp4`
(Pocket rafael local, boca pelo envelope RMS; creditar Kyutai ao publicar).

Limitações: rosto repintado é mais liso que a pintura do avatar; boca
pequena no enquadramento de corpo; mecha solta (ahoge) balança forte na
física do studio; lip-sync por envelope, não visema fonético; recorte
termina na coxa (sem pés).
