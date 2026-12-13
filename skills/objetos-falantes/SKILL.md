---
name: objetos-falantes
description: "Fazer Reels de histórias animadas por IA no formato 'objetos falantes' / 'novelinha de frutas': frutas, legumes e objetos com rosto e voz vivendo dramas de novela, séries interativas de fantasia/RPG e explicadores com personagens falantes — episódios verticais 9:16 em pt-BR, com cliffhanger e votação do público nos comentários. Use quando o pedido for criar, continuar ou imitar esse formato (frutas falantes, novelinha, objetos que falam, série animada por IA em partes). Cobre ficha de personagem, prompts de imagem e vídeo, lip sync, vozes, legendas cinéticas e montagem do episódio."
---

> **Fonte:** skill autoral local, escrita a partir de pesquisa própria em 2026-12-11 (14 Reels enviados pelo usuário + busca por criadores parecidos e análise de formato). Não é tradução de repositório externo. Referências de formato: @frutinhashistorinhas, @iafruta, @iafrut4, @objetosempanico, @objetos_ensinand0, @novelasdaisa, @seriesdasfrutas.br, @omatofala, @historiascombento, @nieloboia, @ale.fagund, @souza.ias, @piloto_fly.corp, @voxellab.tv. Ferramentas citadas vivem nas skills `grok-media`, `ai-video-gen`, `kling-official`, `veo-3`, `scenario-kling`, `eachlabs-video-generation`, `eachlabs-video-edit`, `lip-sync`, `story-bible`, `reels-script`, `subtitles-captions`, `video-talkcraft`.

# Objetos falantes — novelinha de frutas e histórias seriadas animadas por IA

## O que é o formato

Vídeos verticais 9:16 em que objetos inanimados — frutas, legumes, utensílios,
plantas — ganham rosto, boca, braços e voz e vivem histórias humanas: dramas de
novela (ciúme, traição, herança, vingança), comédia do cotidiano brasileiro,
fantasia/RPG interativo ou curiosidades explicadas pelo próprio objeto. É o
formato que viralizou no Brasil em 2026 como "novelinha de frutas",
"frutas falantes" e "objetos falantes" (#objetosfalantes, #historiasfrutas,
#frutas, #ia, #drama). Os maiores perfis passam de 1 milhão de seguidores.

Traços que definem o formato (observados nos 14 Reels de referência):

1. **Personagem = objeto antropomórfico fixo.** A fruta continua fruta do começo
   ao fim: corpo de fruta, rosto humano, cabelo feito da própria fruta (cabelo
   de caqui, cabelo de uva, cabeça de abacaxi). Cada personagem tem uma **ficha
   fixa** — espécie, cor, roupa, voz, traço de personalidade — reutilizada em
   todas as cenas e episódios. A quebra dessa ficha (personagem que vira gente
   no meio da cena) é o erro mais visível do formato.
2. **Diálogo falado, não narração.** Ao contrário do estilo Kantz (narração
   calma sobre imagens), aqui os personagens **conversam em cena**, com
   lip sync: cada fala é uma tomada curta (5–15 s) de um personagem falando
   para a câmera ou para outro personagem. A voz é gerada por IA (ou nativa
   do modelo de vídeo) em pt-BR, com sotaque e emoção marcados no prompt.
3. **Serialização com cliffhanger.** Episódios numerados ("Parte 1", "Ep 09",
   "Ep 13"), 47 s a 2 min 44 s (a maioria entre 1 e 2 min), terminando no meio
   de uma revelação ou decisão. A legenda e o final pedem explicitamente a
   continuação ("Continua... Parte 2").
4. **Interatividade: o público decide.** Nas séries de fantasia/RPG o episódio
   termina com 2–3 opções e a mais votada nos comentários vira o próximo
   episódio ("Comenta: BAÚ ou ARQUEIRO?"). É o motor de comentários e de
   retorno do público.
5. **Legendas cinéticas em tela.** O texto da fala aparece em destaque na tela
   (palavras-chave em caixa alta, quebras por frase curta), sincronizado com a
   fala — não é legenda discreta de acessibilidade, é parte do visual.
6. **Mundo brasileiro e cotidiano.** Salão de beleza, praia, padaria, escola,
   aluguel, Pix, OLX, sogra na final Brasil x Argentina. O humor e o drama
   vêm de situações que o público reconhece.
7. **Ritmo de novela, não de sketch.** Cenas de 8–15 s encadeadas, viradas a
   cada 20–30 s, trilha leve por baixo, silêncio dramático antes da revelação.

### Subformatos (todos da mesma família)

| Subformato | Exemplo | Duração típica | Motor |
| --- | --- | --- | --- |
| Novelinha de frutas (drama) | @frutinhashistorinhas, @iafruta, @novelasdaisa | 1–2:30 min, partes | Diálogo + cliffhanger |
| Objetos falantes — bronca/conselho | @objetosempanico, @objetos_ensinand0 | 15–60 s, avulso | 1 objeto, 1 fala, punchline |
| Explicador com personagem falante | @omatofala, @criamundo.ia, @voxellab.tv | 45 s–1:45 min | Objeto explica o próprio mistério |
| Série fantasia/RPG interativa | @ale.fagund, @souza.ias, @piloto_fly.corp | 1–2 min, episódios | Votação nos comentários |
| Drama humano animado | @historiascombento, @nieloboia | 1:30–2:45 min | Narração + cenas dialogadas |
| Comédia 3D cotidiana | @beto.seliga, @paciencia.dinho | 1–1:50 min | Situação + reviravolta |

## Como difere do que já fazemos

- **Kantz / stick figure (farol v1/v2):** bonecos-palito 2D sobre fundo 3D,
  narração calma em 3ª pessoa, mistério contemplativo, 1 voz. Objetos falantes
  é o oposto: personagens cheios (3D cartoon / anime), **diálogo em cena**,
  várias vozes, melodrama acelerado.
- **Low-poly Blender (farol v1):** personagens modelados e animados à mão,
  render lento. Objetos falantes usa **geração por IA** (imagem → vídeo com
  fala), sem modelagem: o custo é de créditos de API, não de horas de render.
- **PlayStation/Lula/IA a serviço da humanidade:** documentário narrado com
  legendas sincronizadas, 1 voz, 8 cenas. Objetos falantes é ficção seriada,
  multi-vozes, com arco entre episódios e participação do público.

## Pipeline recomendado

```
1. Bíblia da série (story-bible) → 2. Roteiro do episódio (reels-script)
→ 3. Ficha de cada personagem (imagem de referência) → 4. Vozes (ElevenLabs
ou voz nativa do modelo) → 5. Clipes por fala (imagem→vídeo com lip sync)
→ 6. Extensão/ajuste (eachlabs-video-edit) → 7. Legendas cinéticas
(subtitles-captions) → 8. Montagem 9:16 + cliffhanger + CTA de voto
```

### 1. Bíblia e ficha de personagem

Antes do primeiro clipe, fixe por personagem (guardar em `story-bible`):

- **Espécie/objeto + corpo:** ex. "Otávio, homem de pele roxa, cabelo feito de
  figos roxos; Cíntia, pele rosa, cabelo de caquis".
- **Roupa e adereços fixos** (avental, colar de pérolas, boné) — repetir
  literalmente em todo prompt de imagem.
- **Voz:** nome da voz, tom (brava, chorosa, irônica), velocidade.
- **Traço:** 1 frase ("ganancioso e carismático", "vítima que revida").
- **Cenários fixos:** salão, praia, cozinha — 1 imagem de referência por local.

Regra de ouro: **a ficha vai colada no início de todo prompt de imagem**.
Sem ela, o modelo redesenha o personagem a cada cena.

### 2. Roteiro do episódio (60–120 s)

Estrutura de episódio-padrão (novelinha):

1. **Gancho (0–5 s):** a frase mais chocante da cena, dita olhando para a
   câmera ("Ele vendeu meu cabelo por cinquenta reais!").
2. **Contexto (5–30 s):** 2–3 trocas de diálogo que situam o conflito.
3. **Escalada (30–70 s):** virada — descoberta, traição, proposta indecente;
   1 reviravolta a cada ~25 s.
4. **Cliffhanger (últimos 10 s):** revelação cortada no meio + cartela
   "Continua... Parte N+1" + pergunta para os comentários.
5. **CTA:** "Comenta X ou Y — a mais votada vira o próximo episódio" (só nas
   séries interativas) ou "Segue pra não perder a parte 2".

Cada fala = 1 tomada de 5–15 s. Escrever o roteiro já dividido por tomadas,
com quem fala, a fala exata entre aspas e a ação ("ela aperta o avental,
chorando"). Roteiro curto-formato: ver `reels-script` e `short-form-video-script`.

### 3. Geração das imagens (1 por tomada)

- Modelo de imagem: qualquer gerador com referência (Nano Banana / Flux /
  Grok Imagine) — ver `grok-media` e `ai-video-gen`.
- Formato **9:16**, personagem em plano médio ou close, boca visível, rosto
  de frente ou 3/4, sem mãos perto da boca (o lip sync falha aí).
- Prompt-modelo: `"[FICHA DO PERSONAGEM], [roupa fixa], [expressão], [ação],
  [cenário fixo], iluminação suave, estilo 3D cartoon Pixar, cores saturadas,
  vertical 9:16, foco no rosto"`.
- Gerar a imagem da tomada a partir da **imagem de referência do personagem**
  (reference-image) sempre que o modelo permitir — é o que segura a
  consistência.

### 4. Animação com fala (o coração do formato)

Escolher a rota por orçamento:

| Rota | Quando usar | Skill |
| --- | --- | --- |
| **Grok Imagine (grátis)** | Rota gratuita; clipes ~6–8 s com lip sync; estender copiando o último frame e gerando o próximo trecho (é o método dos tutoriais BR) | `grok-media` |
| **Seedance 2.0** | Áudio nativo sincronizado + diálogo entre aspas no prompt, 4–15 s por clipe; melhor custo/qualidade pago | `ai-video-gen`, `eachlabs-video-generation` |
| **Kling v2.6 / V3 / V4** | Avatar (imagem + áudio) ou Lipsync (vídeo + áudio); motion control para repetir gestos; R2V/elements para consistência entre episódios | `kling-official`, `scenario-kling` |
| **Veo 3.1** | Maior fidelidade, áudio nativo, extensão de clipe (estender 8 s → mais 8 s) | `veo-3`, `ai-video-gen` |
| **Omnihuman / Infinitalk / Kling Avatar** | Foto + áudio pronto → personagem falando (corpo inteiro no Omnihuman); ideal quando a voz já está gravada | `eachlabs-video-generation`, `lip-sync` (open-weights) |
| **Open-weights local (LTX-2.3 / Wan + InfiniteTalk)** | Sem custo por clipe, mas exige Colab/ComfyUI com RAM suficiente (o gargalo que matou o remake do PlayStation no Colab grátis) | `lip-sync`, `ltx2` |

Regras de prompt de vídeo com fala:

- Escrever a fala **entre aspas e em pt-BR** no prompt: `Ele fala em
  português do Brasil: "Quantas vezes vou ter que dizer que tomate vai fora
  da geladeira?"`.
- Marcar emoção e tom: "voz brava, tom de bronca divertida", "chorando",
  "sussurrando".
- Pedir explicitamente: "sincronização labial precisa, boca acompanha a
  fala, expressões faciais exageradas, leve movimento de cabeça, câmera parada".
- **1 fala por clipe.** Diálogo com 2 personagens = 2 clipes (plano/contraplano),
  nunca 1 clipe com 2 bocas falando.
- Clipe curto demais para a fala? Estender com o último frame (Grok) ou
  `veo3-1-extend-video` / `pixverse-v5-extend` (`eachlabs-video-edit`).

### 5. Vozes

- Se o modelo de vídeo não gerar a voz: gerar a narração/falas antes com
  ElevenLabs (ver `voiceover` / `fish-audio-tts`) — 1 voz por personagem,
  sempre a mesma — e animar a imagem com esse áudio (Omnihuman, Infinitalk,
  Kling Avatar, Sync Lipsync v2 Pro).
- Dublar depois com `sync-lipsync-v2-pro` (`eachlabs-video-edit`) ou
  `lip-sync` (LTX/Wan) se o clipe nasceu mudo.

### 6. Legendas cinéticas

- Texto da fala em tela, em frases curtas, palavras-chave em destaque;
  sincronizar por palavra quando possível (`video-talkcraft`,
  `subtitles-captions`).
- Posição: parte inferior, sem cobrir a boca do personagem. Fonte pesada,
  contorno, 2–3 linhas no máximo por vez.

### 7. Montagem e publicação

- Concatenar as tomadas na ordem do roteiro, 1080x1920, 30 fps; cortes
  duros entre falas (o formato não usa fades longos); trilha leve por baixo,
  abaixando nas falas.
- Capa: frame do gancho + título da parte ("PARTE 1").
- Legenda do Reel: título + "Parte N" + hashtags `#objetosfalantes #ia
  #drama #historiasfrutas` (adaptar ao subformato) + pergunta de votação
  quando interativo.
- **Nunca publicar sem aprovação explícita do usuário** (regra permanente).

## Checklist de qualidade (antes de entregar o episódio)

- [ ] Cada personagem é o mesmo em todas as tomadas (rosto, roupa, cabelo-fruta)?
- [ ] Nenhum personagem virou gente ou outra fruta no meio da cena?
- [ ] Boca sincronizada com a fala em todas as tomadas? (conferir 1 frame por fala)
- [ ] Fala em pt-BR, sem sotaque estrangeiro nem palavra em inglês?
- [ ] Cliffhanger no final + "Parte N+1" + CTA de comentário?
- [ ] Legendas legíveis, sem cobrir boca/rosto?
- [ ] Episódio entre 45 s e 2:30 min, vertical 9:16, 1080x1920?

## Armadilhas conhecidas

- **Consistência é o calcanhar de Aquiles:** o erro nº 1 é o personagem
  mudar de rosto/roupa entre cenas. Mitigar com imagem de referência +
  ficha colada no prompt + R2V/elements (Kling V4 R2V, Wan R2V).
- **Falas longas quebram o lip sync:** limitar cada tomada a 1 frase curta
  (5–15 s). Dividir falas longas em 2 tomadas.
- **Modelos traduzem a fala:** Veo/Kling às vezes devolvem a fala em inglês
  quando o prompt está em inglês — escrever o prompt da cena em inglês mas
  a fala entre aspas em pt-BR, com "speaks Brazilian Portuguese" explícito.
- **Conteúdo sensível:** novelinhas de frutas frequentemente dramatizam
  violência doméstica e abuso — o formato atrai público infantil pelo visual.
  Manter o drama no ciúme/segredos/reviravoltas, sem violência explícita.
- **Custo:** cada tomada é uma geração paga (exceto Grok gratuito). Um
  episódio de 90 s ≈ 8–12 clipes. Orçar antes com a tabela de preços da
  skill de geração usada.
