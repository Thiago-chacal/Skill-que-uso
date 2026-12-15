---
name: brand-system-lote-criativos
description: "Fluxo de produção de criativos em lote com brand system único: referências do nicho → brand system documentado → divisão entre agentes/modelos (Muse, Claude, Grok) → produção HTML→MP4 via HyperFrames → régua de qualidade → entrega. Use quando o pedido for lote de criativos, variações de anúncio/Reel, brand system para IA ou escalar produção de vídeo curto mantendo identidade."
metadata:
  origin: autoral (2026-12-14), fluxo provado com lote NeoCity em ~/workspace/brand-lote/
---

# Brand System + Lote de Criativos

Um brand system só, lido por todos os agentes, produzindo variações em lote sem
perder identidade. Prova executada: NeoCity — brand system em
`~/workspace/brand-lote/BRAND-SYSTEM-NEOCITY.md`, gerador
`~/workspace/brand-lote/gerar_lote.py`, 5 criativos verticais renderizados com a
CLI HyperFrames local, contact sheet em `~/workspace/your_files/`.

## Adaptação local (Muse)

- HyperFrames já está na biblioteca (14 skills `hyperframes*`/`heygen-*`); não
  reinstalar. CLI local via `npx hyperframes` (Apache 2.0, sem conta paga):
  nesta VM exige `TMPDIR` fora de `/tmp` (tmpfs pequeno) e Chrome existente via
  `CHROME_PATH`/`PUPPETEER_EXECUTABLE_PATH` (o download próprio é recusado pela
  permissão de grupo do home). Sem CLI, o mesmo pipeline HTML→MP4 roda com
  Playwright + ffmpeg — declarar qual caminho foi usado.
- ECC sempre ativo + checklist; fidelidade à referência, still-first inspecionado.
- Assets/textos de criadores nunca são copiados: referências servem de régua de
  tipo/técnica; brand system e criativos são originais do projeto.
- Publicar/postar lote só com aprovação explícita de legenda e conta.

## Fluxo

1. **Referências do nicho** — junte ~10 criativos de referência (do próprio
   projeto primeiro; de terceiros só como régua visual, sem copiar asset/texto).
   Extraia: paleta, tipografia, HUD/assinatura, estrutura de gancho, legenda, CTA.
2. **Brand system documentado** — um arquivo único com tokens (cores hex),
   tipografia, assinatura/HUD fixo, regras visuais inegociáveis, tom de voz,
   formatos do lote (gancho, episódio, cidadão, bastidor, chamada) e contrato de
   saída. Esse arquivo é o contexto fixo de todos os agentes.
3. **Divisão entre agentes/modelos** — cada agente recebe: brand system + suas
   referências + o contrato de saída (composição HTML HyperFrames 1080×1920,
   timeline GSAP pausada registrada em `window.__timelines`, determinística:
   seed fixa, sem relógio/rede/`repeat:-1`). Muse executa e renderiza aqui;
   Claude/Grok produzem variações/roteiros no mesmo contrato para render local.
   Um template parametrizado por dados (título, legenda, selo, seed) vale mais
   que N arquivos soltos: variação = linha de dados, identidade = template.
4. **Produção** — gerar composições → `hyperframes lint` (0 erros) → render MP4
   1080×1920 30 fps → stills de cada criativo.
5. **Régua de qualidade** — inspecionar stills lado a lado com a referência:
   HUD presente, contador visível, legenda legível fora da zona de risco,
   um gancho por peça, regras do projeto respeitadas (ex.: moradores só na
   calçada, elemento citado destacado). Iterar template, não peça a peça.
6. **Entrega** — contact sheet do lote + MP4s nomeados por tipo, legenda do post
   rascunhada, nada postado sem aprovação.

## Limites honestos

- Lote em template mantém identidade, mas não substitui episódio autoral:
  use para variações/chamadas; o episódio principal continua produção dedicada.
- Modelos externos (Claude/Grok) não renderizam aqui: eles entregam no contrato,
  o render e a régua ficam locais.
