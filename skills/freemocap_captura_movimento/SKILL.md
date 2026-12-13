# FreeMoCap — captura de movimento + retarget para o rig 2D

FreeMoCap 1.8.2 (AGPL-3.0) instalado e provado nesta VM em 2026-12-11.
Sem câmera aqui: o uso real é processar vídeo gravado no celular/PC do
usuário e alimentar nosso rig de poses em código.

## Instalação (já feita; receita de reinstalação)

Local: `~/workspace/freemocap/` (venv Python 3.11.18 via uv local).
Armadilha central: o pin oficial `mediapipe==0.10.14` (via
skellytracker[all]==2025.10.1024) **não existe no PyPI** — versões
antigas do mediapipe foram removidas; a mais antiga disponível é
0.10.15. Instalar com os pins oficiais falha em qualquer Python.
Solução provada: uv + Python 3.11 + override mínimo do mediapipe.

```bash
mkdir -p ~/workspace/freemocap ~/workspace/.tmp
python3 -m venv ~/workspace/freemocap/uv-venv
TMPDIR=~/workspace/.tmp ~/workspace/freemocap/uv-venv/bin/pip install uv
export UV_PYTHON_INSTALL_DIR=~/workspace/freemocap/python
export UV_CACHE_DIR=~/workspace/freemocap/uv-cache TMPDIR=~/workspace/.tmp
~/workspace/freemocap/uv-venv/bin/uv python install 3.11
~/workspace/freemocap/uv-venv/bin/uv venv --python 3.11 ~/workspace/freemocap/venv
# torch CPU primeiro (evita wheels CUDA gigantes)
~/workspace/freemocap/uv-venv/bin/uv pip install \
  --python ~/workspace/freemocap/venv/bin/python \
  --index-url https://download.pytorch.org/whl/cpu \
  "torch==2.8.*" "torchvision==0.23.*"
printf 'mediapipe==0.10.15\n' > ~/workspace/freemocap/override.txt
~/workspace/freemocap/uv-venv/bin/uv pip install \
  --python ~/workspace/freemocap/venv/bin/python \
  --override ~/workspace/freemocap/override.txt "freemocap==1.8.2"
```

Custo: ~3,4 GB em `~/workspace/freemocap/` (uv-cache 3,1 GB incluso;
venv usa hardlinks do cache). GUI abre headless com
`QT_QPA_PLATFORM=offscreen ~/workspace/freemocap/venv/bin/freemocap`
(sem `--help`: abre a janela principal; matar com timeout).

## Prova executada (2026-12-11)

Dados oficiais de teste `freemocap_test_data.zip` (release
`test_data_v06_09_25` de github.com/freemocap/skellysamples), Cam1:
720×1280, 222 frames, 6 fps. Tracker MediaPipe Holistic do
skellytracker (`prova/prova_tracker.py`):

- saída `(222, 553, 3)` = 33 body + 21+21 mãos + 478 face, em **pixels**
  (o recorder já converte; não multiplicar por largura/altura)
- body sem NaN; total 8,5% NaN (mãos/face fora de quadro)
- 23,6 s de processamento nesta CPU (~9,4 fps efetivos)
- vídeo anotado + contact sheet em `~/workspace/freemocap/prova/`

```python
from skellytracker.trackers.mediapipe_tracker.mediapipe_holistic_tracker import MediapipeHolisticTracker
tracker = MediapipeHolisticTracker(model_complexity=2)
data = tracker.process_video(input_video_filepath=..., output_video_filepath=..., use_tqdm=False)
```

## Retarget para o rig do Kael

`~/workspace/freemocap/retarget_kael.py landmarks.npy LARG ALT saida.json --fps N`
gera poses no formato de `personagem.pose()`/`desenhar(p=...)`
(`~/workspace/menino-rpg-reels-v3/personagem.py`): `mao_e/mao_d/pe_e/pe_d`
relativos ao quadril, `inclina`, `agacha`, `cabeca`.

Mapeamento (índices PoseLandmark): quadril = média 23/24; peito/ombros
11/12; mãos = pulsos 15/16; pés = tornozelos 27/28; cabeça = linha das
orelhas 7/8. Detalhes que importam:

- **Espelho**: esquerda da pessoa = direita da tela; `mao_e` recebe o
  pulso direito (16) e vice-versa, senão os braços cruzam.
- **Proporção chibi**: braços escalam pelo tronco (ombro→quadril = 128px
  do rig), pernas pela perna (quadril→tornozelo em pé = 300px). Escala
  única deixa o pé a ~140px e o IK dobra o joelho demais.
- NaN interpolado no tempo + média móvel de 5 frames antes do retarget.
- `agacha` = encurtamento vertical da perna vs mediana em pé (0..140).
- Limitação: o rig é orientado a perfil; mocap frontal gera pernas
  cruzadas em alguns frames (bend do IK). Capturar de perfil/lateral
  para andar/correr/golpe; frontal serve para gestos de braço/tronco.
- Expressão (`expr`) não vem do mocap: definir por cena/roteiro.
  Face/hands landmarks (478+42) ficam disponíveis p/ boca/mãos depois.

## Fluxo para uma captura real do Kael

1. Usuário grava vídeo (celular em tripé, corpo inteiro, boa luz,
   fundo limpo; perfil para deslocamento, frontal para gesto).
2. Processar aqui com o tracker (1 câmera = landmarks 2D + z relativo;
   3D métrico de verdade pede 2-3 câmeras + calibração ChArUco no
   FreeMoCap completo).
3. `retarget_kael.py` → poses JSON → interpolar p/ 30 fps, aplicar
   timing anime (hold de impacto, antecipação) por cima do mocap cru —
   mocap direto sem edição de timing fica "flutuante" em cartoon.
4. Render com `personagem.desenhar` + VFX/legenda do pipeline v3.

## Limitações honestas

- VM sem câmera: captura ao vivo é no PC/celular; aqui só processamento.
- 1 câmera não dá 3D métrico nem profundidade confiável (z é relativo).
- mediapipe 0.10.15 ≠ pin oficial 0.10.14 (inexistente no PyPI);
  funcionou na prova completa, mas é desvio documentado do upstream.
- AGPL-3.0: uso interno ok; distribuir derivado exige abrir código.
