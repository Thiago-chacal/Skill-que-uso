---
name: figma-framelink-mcp-design-to-code
description: Design-to-code a partir do Figma via Framelink MCP (GLips/Figma-Context-MCP, MIT) — dados de layout/estilo simplificados para o agente implementar no framework do projeto. Substituto aberto do figma/mcp-server-guide (sem licença + assento pago). Uso real depende de conta/token Figma do usuário; nada conectado por padrão.
---

# Figma → código com Framelink MCP (aberto, MIT)

> **Origem:** texto adaptado/destilado em 2026-12-12 de
> GLips/Figma-Context-MCP ("Framelink MCP for Figma", MIT, © 2025 Graham
> Lipsman; clone de referência em
> `~/workspace/repos-restantes/clones/GLips_Figma-Context-MCP/`).
> Substitui a função do figma/mcp-server-guide oficial, que ficou fora por
> não ter licença e depender de assento pago. **Nada foi conectado:**
> uso real exige conta Figma e token pessoal do usuário, criados por ele.

## O que ele faz (e o que não faz)

- Servidor MCP que lê um arquivo/frame/grupo do Figma pela API REST e
  devolve ao agente só o relevante: hierarquia, layout, espaçamentos,
  tipografia, cores e estilos — resposta simplificada para caber no
  contexto e gerar código fiel, em vez de adivinhar de um screenshot.
- Ferramentas típicas: buscar dados do design (`get_figma_data`) e baixar
  imagens/assets do frame (`download_figma_images`).
- **Não gera o código**: entrega os fatos do design; quem implementa (no
  framework/convenções do projeto) é o agente. Não é o Dev Mode MCP
  oficial da Figma (sem seleção ao vivo/Code Connect).

## Fluxo de uso (quando o usuário autorizar conectar)

1. Usuário cria token pessoal no Figma (Settings → Security → Personal
   access tokens), escopo mínimo de leitura de conteúdo do arquivo;
   token nunca vai para o chat nem para o repositório — cofre/env local.
2. Configurar o servidor MCP no cliente (pacote npm `figma-developer-mcp`,
   transporte stdio) apontando para a variável do token, sem embutir o
   valor em arquivo versionado.
3. Colar o link do frame específico (não o arquivo inteiro) e pedir a
   implementação nomeando framework, componentes existentes e tokens de
   design do projeto — reutilizar componente do projeto vence recriar.
4. Conferir contra o frame: espaçamento, hierarquia tipográfica, estados
   (hover/vazio/erro) que o dado estático não mostra; screenshot de
   comparação antes de declarar pronto (still-first, regra do usuário).
5. Assets baixados: verificar licença/direito de uso antes de publicar;
   design de terceiro não vira produto por ter sido baixado.

## Limites honestos

- Token lê tudo que a conta alcança: escopo mínimo, revogar ao terminar,
  nunca token de time amplo entregue a agente.
- Arquivo grande estoura contexto: trabalhar frame a frame.
- Sem conta/token do usuário, esta skill é só método — alternativa sem
  Figma: exportar frame como imagem/SVG e reconstruir original equivalente
  (ver `hyperframes-figma` para vídeo; design system do projeto manda).

## Adaptação local (2026-12-12)

Instalada adaptada (frente substitutos A): só texto, sem executar
hooks/scripts/instaladores do repo, sem `allowed-tools`, nenhum MCP ligado,
nenhuma conta criada, nenhum token pedido ou guardado. Quem executa é o
Muse. Gates do usuário sempre valem: publicar, enviar, pagar/comprar,
apagar ou mudar contas só com aprovação explícita.
