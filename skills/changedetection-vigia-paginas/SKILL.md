---
name: changedetection-vigia-paginas
description: "Vigiar página web e alertar quando muda (dgtlmoon/changedetection.io, Apache 2.0): preço, estoque, texto, PDF ou JSON, com seletor no trecho certo, gatilho por regra e notificação Telegram/e-mail/webhook. Use quando a tarefa for monitorar preço/estoque/página, saber quando algo voltar ou cair, ou montar alerta de mudança. Exige servidor no ar para rodar sozinho; sem servidor, o método roda via cron aqui."
metadata:
  origin: "adaptado de dgtlmoon/changedetection.io (Apache 2.0), Reel @luanmatos.ia Dg8DUUjxfn_, 2026-12-14"
---

# changedetection.io — vigia de páginas (método adaptado)

## Adaptação local (Muse, 2026-12-14) — LEIA ANTES

- Fonte: https://github.com/dgtlmoon/changedetection.io — licença **Apache 2.0**
  confirmada no LICENSE. Self-hosted completo e grátis; o hospedado deles é pago.
- Instalado **só como texto destilado**: nenhum código do repo foi executado
  (o clone de leitura sinalizou num check de risco; leitura foi só de texto),
  nenhum servidor subiu, nenhuma conta criada.
- Gates do usuário: hospedar, criar conta no serviço pago, guardar login de
  site vigiado ou ligar alerta para canal externo são decisões dele.
  Credencial só pelo cofre, nunca no chat nem em arquivo versionado.
- Combina com `uniao-infra-devops` e com hooks/crons do Muse; ECC sempre ativo.

## O que é

Vigia de páginas: busca a URL no intervalo definido, compara com a versão
anterior e notifica só quando o que importa muda. Python/Flask, Docker padrão
(porta 5000, dados em `/datastore`), leve sem navegador (~100–200 MB RAM);
com Chrome/Playwright (~1 GB+) para páginas que só montam com JavaScript.

Peças do método:
- **Mirar o trecho**: seletor visual, CSS, XPath ou JSONPath/jq — vigiar o
  preço, não a página inteira (banner e anúncio rotativo não disparam alerta).
- **Gatilhos e filtros**: disparar só se texto/regex aparecer, ignorar trecho,
  extrair só o valor; modo preço+restock lê os metadados do produto, guarda
  histórico em gráfico e alerta por faixa ou percentual.
- **Browser steps**: clicar, preencher, logar antes de checar (Playwright) —
  só com conta que pode ficar guardada no servidor.
- **Regra por LLM**: intenção em linguagem simples ("só avisa se cair abaixo
  de X") e resumo do diff; aceita endpoint OpenAI-compatível local — página
  sensível nunca vai para LLM externo.
- **Notificação**: Apprise (Telegram, Discord, e-mail, webhook, 85+ canais),
  por vigia ou global. Tem API e MCP para outra IA consultar as vigias.

## Quando usar / quando não usar

Usar: preço de domínio/hospedagem/ferramenta, produto que volta ao estoque,
página de vaga, edital/documento que muda, release de software, JSON de API.
Não usar: vigiar em intervalo agressivo site alheio (abuso; respeitar o site),
página atrás de login sensível sem decisão do usuário, ou quando um cron aqui
já resolve sem servidor novo.

## Requisitos reais

1. **Servidor no ar 24h** (VPS, PC, hospedagem com Docker) — sem isso não vigia.
2. Senha no painel e HTTPS se exposto; backup da pasta de dados.
3. Canal de alerta configurado (token de bot/webhook pelo cofre).
4. Opcional: navegador Playwright para página JS; LLM local/externo para resumo.

## Método (resumo, só executar com decisão do usuário)

1. Definir a vigia: URL, trecho (seletor), condição de alerta, intervalo
   educado (1–3 h para preço; minutos só para estoque disputado).
2. Testar a primeira leitura e o diff antes de ligar o alerta.
3. Ligar notificação e confirmar com um alerta de teste.
4. Revisar falso positivo na primeira semana: ajustar seletor/ignorar trecho.
5. Sem servidor ainda: rodar o mesmo desenho com cron + leitura de página
   aqui no Muse, declarando que a vigia mora nesta máquina.

## Segurança e riscos

- Painel sem senha exposto = lista de vigias e credenciais vazadas.
- Login guardado para browser steps é credencial em servidor: conta mínima,
  cofre, nunca a conta principal.
- Intervalo curto demais pode bloquear o IP e prejudicar o site vigiado.
- Diff enviado a LLM externo ou canal de alerta pode conter dado sensível:
  mirar trecho mínimo e canal privado.

## Duplicação na biblioteca

Hooks/crons do Muse vigiam evento e horário aqui dentro; skills de
monitoramento são de agente/infra. Nenhuma cobre vigia externa com diff,
seletor e alerta — esta é a peça dessa etapa.

## Limites honestos

- Não roda sozinho sem servidor; hospedagem é decisão e custo do usuário.
- Site com anti-bot forte pode bloquear a leitura; browser steps ajudam, não garantem.
- Nada foi executado na auditoria: prova foi roteamento somente leitura.
