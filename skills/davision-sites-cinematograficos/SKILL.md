---
name: davision-sites-cinematograficos
description: >
  Landing pages e heros cinematográficos de nível premiado: partir de uma
  referência real, mídia em primeiro lugar, especificação precisa, construir
  e depois olhar screenshot e corrigir. Use para site, landing page, hero,
  portfólio ou prompt de construtor (Lovable/Bolt/v0) com visual de cinema.
license: autoral pt-BR (referência auditada: Motionsites-AI/claude-skill; instruções/código do original são MIT, mas exemplos e mídia são © MotionSites — nenhum exemplo, mídia ou URL deles foi copiado)
---

# Sites cinematográficos — adaptação local segura (post @davision.eth, item 6)

Fonte auditada em 2026-12-12: `github.com/Motionsites-AI/claude-skill`,
público, 4 commits. Licença mista: instruções e código MIT; prompts de
exemplo e mídia © MotionSites (uso permitido nos sites construídos com a
skill). O pacote gratuito é amostra de um produto pago (MotionSites
Unlimited + MCP premium) — **upsell e MCP externo ficaram fora**, assim
como plugin marketplace, zip de release, os 16 designs, a prateleira de
76 vídeos e qualquer URL de mídia deles. Sem conta/cartão no que entrou.
Vizinhas: `landing-page` (conversão/copy), `web-design-guidelines`
(auditoria), `framer-motion` (biblioteca). Esta é a camada de gosto
cinematográfico + olhar-e-corrigir.

## Por que site de IA fica genérico (e o antídoto)
Três causas: plano vago, nenhuma mídia real, ninguém olha o resultado.
Antídoto, nesta ordem:
1. **Referência real primeiro**: escolha UMA direção de design acabada
   que combine com o briefing (referência do usuário ou repertório
   nosso) e adapte — copy, cores e mídia do projeto, nunca cópia de
   asset/texto do criador. Decida, não interrogue: briefing curto vira
   decisão registrada, não questionário.
2. **Mídia antes do layout**: hero cinematográfico nasce de mídia forte
   (vídeo/imagem nossa, gerada ou licenciada). Sem mídia, desenhe a cena
   em código (Canvas/CSS/three.js) com profundidade — cor sólida chapada
   é proibida pela regra da casa.
3. **Especificação precisa antes de codar**: composição, escala
   tipográfica, cor, movimento e copy escritos com números; depois
   construa (projeto existente ou `index.html` único que abre em
   qualquer lugar).
4. **Olhar e corrigir**: screenshot do resultado, checklist curto, UMA
   rodada de correção do que importa (hierarquia, respiro, contraste,
   alinhamento, movimento) — não loop infinito. Still inspecionado
   antes de entregar, como em toda produção visual da casa.

## Regras de gosto (números de partida, ajuste ao projeto)
- Tipo: display grande com `clamp()` fluido, tracking negativo leve em
  título (-0.02 a -0.04em), caixa-alta só em eyebrow pequeno com
  tracking largo (+0.2em). Uma família display + uma de texto, no máximo.
- Espaço: respiro generoso, margens fluidas, um foco por tela; hero =
  uma promessa, um CTA. Letterbox/barras de cinema só se servirem à cena.
- Cor: fundo escuro ou claro decidido pela mídia; acento único; texto
  sobre mídia sempre com véu/gradiente garantindo contraste real.
- Movimento com timing de cinema: entrada palavra a palavra com blur
  que resolve (stagger 60–90 ms, ease-out longo), parallax sutil de
  camadas, vidro líquido (liquid glass) em cartões sobre a cena,
  histórias de scroll com pin só quando há narrativa. Movimento
  deslizado e genérico reprova.
- Técnicas (implementação nossa, sem código deles): loop de vídeo sem
  emenda com mídia própria, headline blur-in, carrossel de profundidade,
  scroll story, 3D real com three.js local, grão de filme leve.
- Modo prompt: se o usuário pedir prompt p/ Lovable/Bolt/v0/Cursor em
  vez de código, entregue a especificação completa (composição, tipo,
  cor, mídia, movimento, copy) — sem depender de biblioteca paga.

## Segurança e limites
- Nada de MCP externo, conta MotionSites, assinatura ou mídia hospedada
  por terceiros em página publicada; mídia é nossa/licenciada e local.
- Screenshot/QA com nosso Playwright/Chromium já instalado; não
  `pip install` nada por causa desta skill.
- Prova nossa: `~/workspace/davision-8skills/provas/06-site-cinematografico.html`
  + screenshot (hero original com blur-in, vidro líquido, parallax, grão).
