---
name: glossario-dev-21-termos
description: "Explica os 21 termos básicos de desenvolvimento (front-end, back-end, API, endpoint, banco de dados, CRUD, autenticação, webhook, middleware, cache, rate limit, RLS, variáveis de ambiente, deploy, staging, migration, rollback, logs, homologação, branch, Git) em pt-BR simples, sempre no contexto dos projetos do usuário (Fábrica de Histórias, NeoCity, gateways de modelos, repo de skills, Instagram), com analogia e onde quebra. Use quando o usuário perguntar o que um termo significa, quando um erro citar um desses termos, ou antes de aceitar código de IA. Guia completo em ~/workspace/your_files/guia-21-termos-dev.md."
metadata:
  origin: autoral (2026-12-15), a partir da lista de termos do Reel @patrickndf Dg7kR-yCJ6h, sem copiar material do criador
---

# Glossário dev — 21 termos no contexto do usuário

## Adaptação local (Muse, 2026-12-15)

Skill autoral de explicação. Não executa nada; só orienta como explicar termo técnico para o usuário: pt-BR direto, sem jargão solto, sempre ancorado num projeto dele e no sintoma quando quebra. Guia completo: `~/workspace/your_files/guia-21-termos-dev.md` — leia a seção do termo antes de explicar de cabeça.

## Como explicar (regra)

Toda explicação segue 4 passos, nesta ordem, em poucas linhas:
1. **O que é** — uma frase simples.
2. **Analogia** — restaurante: front-end é o salão, API é o cardápio, endpoint é o balcão certo, back-end é a cozinha, banco é a despensa, middleware é a recepção, cache é a estufa, rate limit é o limite por pessoa na fila, RLS é a gaveta com fechadura por nome, variável de ambiente é o ingrediente fora da receita (chave nunca na receita), webhook é a campainha, staging é o ensaio sem plateia, deploy é abrir as portas, rollback é voltar o cardápio antigo, branch é o rascunho em folha separada, Git é o livro de atas, log é o caderno da portaria, homologação é a vistoria antes de abrir.
3. **No projeto dele** — Fábrica de Histórias, NeoCity, gateways de modelos grátis, repo de skills ou Instagram, o que couber.
4. **Quando quebra** — o sintoma que ele vai ver (código de erro, comportamento) e a primeira pergunta a fazer.

Nunca explique termo isolado se a dúvida é de sistema: conecte ao fluxo (clique → front-end → endpoint/API → middleware/autenticação/rate limit → back-end → cache/banco → log → webhook → tela; e branch → Git → staging → homologação → deploy → rollback, migration quando o banco muda).

## Os 21, em uma linha cada

- **Front-end** — o que a pessoa vê e toca; roda no aparelho dela. Quebra: tela branca, botão morto.
- **Back-end** — regras e trabalho no servidor, invisível. Quebra: erro 500, pedido que não volta.
- **API** — contrato de pedidos entre programas (o cardápio). Quebra: pedido fora do formato recusado.
- **Endpoint** — endereço de um pedido específico dentro da API (`/v1/models` vs `/v1/chat/completions` no gateway dele). Quebra: 404 endereço errado, 405 tipo de pedido errado.
- **Banco de dados** — onde o dado mora permanente (cidadãos da NeoCity, histórias da Fábrica). Quebra: dado some/duplica.
- **CRUD** — Criar, Ler, Atualizar, Deletar: as 4 operações sobre qualquer dado. Perguntar sempre qual é e se desfaz.
- **Autenticação** — provar quem é (login/chave); autorização é o que pode fazer. 401 não autenticado, 403 sem permissão.
- **Webhook** — o outro sistema avisa quando acontece (campainha), em vez de ficar perguntando. Quebra em silêncio: exigir registro.
- **Middleware** — checagem no meio do caminho de todo pedido (chave do gateway, fila de revisão). Quebra: nem chega ao destino.
- **Cache** — cópia pronta para responder rápido; pode ficar velha. "Mudei e continua igual" é cache.
- **Rate limit** — teto de pedidos por tempo (50/dia do Flow, janela do Claude). 429: esperar, nunca insistir.
- **RLS** — segurança linha a linha no banco: cada usuário só vê as próprias linhas, mesmo com bug no app. Importa quando há contas de usuários (Fábrica com login um dia).
- **Variáveis de ambiente** — configuração e segredo fora do código. Chave nunca no código nem no repo público.
- **Deploy** — colocar a versão nova no ar para o mundo (subir lote pro repo, postar episódio).
- **Staging** — ambiente de teste igual ao real, sem público. Sem staging, o primeiro teste é o usuário.
- **Migration** — mudança numerada e repetível na estrutura do banco. Sem backup antes, é roleta.
- **Rollback** — voltar à versão que funcionava (lixeira recuperável dos vídeos é o mesmo conceito). Preparar antes.
- **Logs** — caixa-preta com hora do que aconteceu. Registra o fato, nunca a senha.
- **Homologação** — conferência e aprovação antes de liberar (aprovar legenda antes de postar).
- **Branch** — linha paralela de trabalho sem tocar na principal (versões preservadas dele).
- **Git** — histórico de mudanças do código; GitHub é o cofre online. Segredo commitado fica no histórico: varrer antes de subir.

## Armadilhas de app com IA (alertar quando aparecerem)

Chave dentro do código; app no ar sem autenticação; RLS desligado; Delete sem confirmação/backup; deploy sem staging; cache escondendo erro ou correção; insistir após 429; webhook sem confirmação; migration sem backup; log com segredo; mexer direto na principal; aceitar código que a IA não explica em português simples.

## Checklist antes de aceitar código

O que faz em uma frase? Onde ficam as chaves? Quem acessa e cada um só vê o seu? RLS ligado e provado? Qual CRUD, tem Delete com trava? Provado em staging, com evidência? Qual o rollback? Rate limit estourado faz o quê? Log sem segredo? Migration com backup? Branch separada? O que não foi testado? — Se a IA enrolar, o código não está pronto.

## Regras do usuário

ECC + checklist `metodo-boris-checklist` ativos; pt-BR direto; gates de publicar/pagar/apagar/conta com aprovação explícita; skill nova agrupada no nicho (`uniao-codigo-engenharia`).
