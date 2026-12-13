---
name: playwright-e2e-testes
description: "Escrever testes E2E confiaveis com Playwright: locators acessiveis, auto-wait, fixtures, auth reaproveitada, rede mockada, visual e CI. Use quando pedirem teste de navegador, fluxo critico ou regressao visual."
---

# Playwright E2E
## Princípios
Testar comportamento do usuário, não implementação: locator por role/label/texto (getByRole, getByLabel), nunca XPath frágil nem classe CSS. Nada de sleep fixo: auto-wait + expect.poll/toPass; web-first assertions (toBeVisible, toHaveText).
## Estrutura
Page objects só p/ fluxo repetido; fixtures p/ setup (usuário, dados semeados via API — não pela UI); storageState p/ login uma vez por papel; testes independentes e paralelizáveis, dados únicos por teste.
## Rede e tempo
Mockar terceiros instáveis (route.fulfill) e nunca o próprio backend em teste de integração real; relógio controlado (clock) p/ expiração; timezone/locale fixos no config.
## Cobertura certa
Fluxos críticos ponta a ponta (cadastro, compra, publicar) poucos e estáveis; regra de negócio em teste unitário/integração; visual regression só em telas-chave com máscara de conteúdo dinâmico.
## CI e depuração
Trace/screenshot/vídeo só em falha (retain-on-failure), retry só em CI e investigando flaky (quarentena com prazo, não retry infinito), relatório HTML como artefato, shard quando a suíte cresce. Rodar headed local p/ depurar com --debug/UI mode.
