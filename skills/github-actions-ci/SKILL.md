---
name: github-actions-ci
description: "Criar e revisar CI/CD no GitHub Actions: workflows rapidos, cache, matriz, secrets, permissoes minimas, pin de actions e deploy seguro. Use quando pedirem pipeline, testes automaticos ou deploy pelo GitHub."
---

# GitHub Actions
## Estrutura
Workflow por objetivo (ci.yml, release.yml), gatilhos enxutos (push main + PR; paths-ignore p/ docs), concurrency com cancel-in-progress em PR, timeout-minutes em todo job, matriz só onde há variação real de SO/versão.
## Velocidade
Cache de dependências pela chave do lockfile (setup-* com cache), instalar com lockfile congelado (npm ci/pnpm --frozen-lockfile), jobs paralelos independentes, artefato só do necessário, não reconstruir o que o cache resolve.
## Segurança
permissions mínimas no topo (contents: read; elevar por job), actions de terceiros pinadas por SHA, nunca `pull_request_target` com checkout do PR executando código, secrets nunca em log/echo, OIDC p/ nuvem em vez de chave longa, ambientes com aprovação p/ produção, CODEOWNERS em .github/workflows.
## Qualidade do pipeline
Lint+typecheck+testes rápidos primeiro, E2E depois, falha legível (resumo no step summary), upload de relatório só em falha, status check obrigatório na branch protegida.
## Deploy
Build uma vez, promover o mesmo artefato; migração de banco separada e reversível; deploy com healthcheck e rollback; tag/release gera artefato assinado quando for app desktop/mobile.
