---
name: graphql-api-moderna
description: "Projetar e implementar API GraphQL moderna: schema, resolvers, DataLoader/N+1, paginacao, erros, auth, seguranca (depth/complexity), subscriptions e cliente tipado. Use quando pedirem GraphQL, Apollo, urql ou migrar REST."
---

# GraphQL moderno
## Quando vale
Clientes variados pedindo formas diferentes dos mesmos dados, grafo de relações rico. CRUD simples de um cliente só: REST/tRPC costuma ser menos custo.
## Schema
Schema-first, nomes de domínio (não de tabela), tipos não-nulos onde a verdade é garantida, enums fechados, IDs opacos, paginação por cursor (connection edges/pageInfo), mutations com input object e payload com erros de domínio tipados, depreciação com @deprecated antes de remover.
## Resolvers sem N+1
DataLoader por requisição p/ toda relação; medir com log de queries; autorização no resolver/campo (nunca confiar no cliente esconder campo), contexto com usuário uma vez.
## Segurança e custo
Limite de profundidade e complexidade, timeout, desabilitar introspecção em produção se o risco justificar, persisted queries p/ cliente próprio, rate limit por operação/custo, validar variáveis (tamanho de lista), nunca expor stack/SQL no erro.
## Cliente
Codegen de tipos a partir do schema, cache normalizado (Apollo/urql graphcache), fragments por componente, optimistic update só onde reversível, subscription só p/ tempo real real (senão polling/refetch).
## Testes
Contrato do schema em CI (breaking change detectado), testes de resolver com banco de teste, teste de autorização por papel em campo sensível.
