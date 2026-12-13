---
name: live2d_studio
title: Live2D em camadas — personagem original com boca sincronizada
description: Rig 2D em camadas de código (cabelo, rosto, olhos/pálpebras, boca-visema, corpo, acessório com física) com piscar, olhar, movimento secundário e lip-sync guiado pelo envelope RMS do áudio local (Pocket/Kokoro). Método adaptado do LangCore Live2D Studio, sem usar a arte deles e sem custo de separação por IA. Provado 2026-12-12.
---

# Live2D em camadas (personagem original, boca sincronizada)

> **Fonte:** post do @rammcodes_ (DgyHMGiI-lb) sobre
> Misakago/langcore-live2d-studio. Auditoria e adaptação em
> `~/workspace/live2d-studio/ADAPTACAO.md`; prova em
> `~/workspace/live2d-studio/prova/` (personagem.html + render.js).
> Texto desta skill é autoral; nenhum código/arte do repo foi copiado.

## Licenças e limites (não negociáveis)
- Código do studio deles: **AGPL-3.0** — uso local/estudo ok; hospedar versão
  modificada como serviço exige publicar o código-fonte correspondente.
- Arte/modelo da personagem deles: **CC BY-NC-ND 4.0** — nunca usar nos
  nossos vídeos, nem como prova publicada. Personagem é sempre original nosso.
- Separação em 47 camadas deles usa modelo de imagem (Nano Banana 3) com
  cota de gerador ou chave Google AI Studio (`gemini-3-pro-image-preview`) —
  ou seja, **custa cota/dinheiro**. Nosso caminho grátis: desenhar o
  personagem já em camadas separadas em código (Canvas/SVG), como na prova.

## Método (nosso pipeline provado)
1. **Personagem em camadas de verdade**, ordem de desenho: fundo →
   cabelo de trás → corpo/roupa → pescoço → orelhas → rosto → blush →
   sobrancelhas → olhos (branco, íris, pupila, brilho, linha de cílio) →
   nariz → boca-visema (cavidade, dentes, língua) → franja → mechas
   laterais → ahoge → acessório (brinco/pingente).
2. **Parâmetros do rig**: respiração/bob, inclinação de cabeça, olhar
   (gaze X/Y), piscar (pálpebra fecha em ~160 ms a cada ~3 s), balanço de
   mechas/ahoge (seno defasado = movimento secundário), pêndulo de
   pingente/brinco, cordões da roupa.
3. **Boca sincronizada pelo áudio real**: gerar fala local (Pocket rafael
   em `~/workspace/kokoro-tts/venv/bin/pocket-tts` ou Kokoro), extrair
   envelope RMS por quadro (30 fps), normalizar com piso e suavizar;
   abertura da boca = envelope, largura estreita ao abrir, dentes/língua
   aparecem com a abertura. Boca fechada = sorriso.
4. **Still-first**: renderizar stills (boca fechada, falando, piscando,
   olhar) com Chromium headless, inspecionar e iterar antes do vídeo.
5. **Vídeo**: quadros 1080×1920 a 30 fps via playwright-core (Chromium em
   `~/.cache/ms-playwright/`), montar com ffmpeg + fala com atraso inicial,
   verificar com ffprobe. Nada postar sem aprovação do usuário.

## Quando usar
Diálogo de personagem em Reel (Kael e próximos), apresentador/VTuber,
qualquer cena em que boca e voz precisam bater — substitui diálogo gerado
por IA com boca inconsistente.

## Limitações honestas
- Qualidade do rig depende da arte em camadas: desenho em código é flat/
  chibi; para arte pintada nível Live2D comercial, seria preciso folha de
  personagem em camadas desenhada (ou pagar a separação por IA, decisão do
  usuário).
- Lip-sync por envelope RMS acerta abertura/fechamento e ritmo, mas não é
  visema fonético completo (não distingue "o" de "a" pela forma).
- Face tracking por webcam (MediaPipe/ARKit 52 do studio deles) não foi
  provado: sem câmera do usuário nesta VM.
- O studio deles não foi buildado/executado aqui (clone só auditado por
  leitura); quem roda é o nosso pipeline equivalente.
