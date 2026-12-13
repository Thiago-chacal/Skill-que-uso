# Ferramentas autorais do Thiago

Código/texto autoral, sem segredos, sem binários pesados. Cada ferramenta tem uma skill correspondente em `skills/ferramenta-<nome>/SKILL.md`.

| Ferramenta | O que faz | Como rodar |
|---|---|---|
| `modo-chefe/` | Agente chefe escreve especificação e testes; modelo gratuito implementa em rodadas até passar. | `python3 ferramentas/modo-chefe/chefe.py (ver README da pasta)` |
| `ultron-central/` | Roteador local que classifica o pedido e indica o departamento/agente certo, sem rede. | `python3 ferramentas/ultron-central/roteador.py` |
| `automacoes/` | Scripts defensivos: auditoria de serviços/portas/permissões, painel de saúde, catálogo de entregas, monitor de comentários somente leitura. | `python3 ferramentas/automacoes/sentinela.py (demais scripts na pasta)` |
| `vfx/` | Módulo fx.py: aura, slash, shockwave, speed lines, impacto com hitstop/flash/shake, partículas, portal, glitch de status. | `importar fx.py no render (ver arquivos da pasta)` |
| `rig-poses/` | Rig 2D com IK de 2 ossos, biblioteca de poses JSON e render com parallax/smear. | `python3 ferramentas/rig-poses/render.py` |
| `fabrica-de-historias/` | App PWA autoral: vídeo, site, código, texto, áudio, imagem, marketing e trader educacional, com agência de agentes por departamento. | `bash ferramentas/fabrica-de-historias/run.sh (servidor local porta 8765)` |
| `live2d-studio/` | Rigs em camadas do Alucard e do Kael + ferramentas autorais do studio. | `Ver ADAPTACAO.md e pastas de rig` |
| `saqueador-v4/` | Código de produção da animação RPG: câmera autorada, VFX, legendas palavra a palavra, props 3D. | `Ver README-V4.md na pasta` |
| `repertorio-9-estilos-v2/` | Nove estilos em three.js/Canvas/SVG de verdade, render determinístico quadro a quadro. | `Ver arquivos da pasta` |
| `vozes-tts/` | Scripts de geração/comparação de vozes locais: Pocket TTS, KittenTTS, Kokoro e outras. | `python3 ferramentas/vozes-tts/gerar_pocket.py (ver README)` |
| `kokoro-narrar/` | Script de narração pt-BR com Kokoro em CPU. | `python3 ferramentas/kokoro-narrar/narrar.py` |
| `neocity-registro/` | Registro de cidadãos da série NeoCity (nome, função, cadeiras do Conselho). | `python3 ferramentas/neocity-registro/registrar.py` |
| `freemocap-retarget/` | Converte landmarks de captura de movimento para poses do personagem. | `python3 ferramentas/freemocap-retarget/retarget_kael.py` |

## Ferramentas de terceiros (não republicadas aqui)

Instaladas/usadas localmente, baixar do projeto oficial: Sculta, FreeMoCap, Pocket TTS (Kyutai), Kokoro, KittenTTS, Blender, Playwright, whisperX, auto-editor, rembg, Theatre.js, Effekseer, Natron, FreeLLMAPI, Our Free Model.

Aviso: revisar qualquer script antes de executar.
