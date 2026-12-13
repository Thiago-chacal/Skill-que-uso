---
name: ego-lite-navegador-agente
description: "Referência do ego (lite), navegador onde o agente trabalha logado nas contas do usuário. Só repertório: não instalar nem usar sem nova decisão do usuário, quando ele tiver computador."
---

# ego (lite) — navegador para o agente trabalhar logado

Skill autoral de referência, escrita a partir da análise feita em 2026-12-12
(Reel do @theodacoda). Não é cópia de material do projeto e **não autoriza
instalar nem usar** o navegador — ver "Decisão do usuário" abaixo.

## O que é

O ego (lite), do projeto `citrolabs/ego-lite`, é um navegador pensado para
agentes de IA: em vez de o agente abrir um navegador limpo e precisar logar
em tudo de novo, ele trabalha **dentro das sessões já logadas do usuário**
(Instagram, e-mail, ferramentas de trabalho etc.), vendo as mesmas páginas
que o usuário vê e agindo nelas.

## Como funciona (conceito)

- O usuário usa o ego (lite) como navegador normal e faz login nas contas dele.
- O agente se conecta a esse navegador por uma skill/ponte e opera as abas
  com a sessão ativa: navegar, ler, clicar, preencher e executar tarefas
  nos sites onde o usuário já está autenticado.
- A vantagem prática é eliminar o atrito de login (senha, código, verificação)
  a cada tarefa do agente.

## Plataformas

- **macOS e Windows** apenas, na análise de 2026-12-12.
- **Linux estava no roadmap**, sem versão disponível então.
- O usuário ainda não tem computador próprio (trabalha pelo celular), então
  hoje não há onde rodar.

## Licença

- A **skill** de integração é **MIT** (código aberto, auditável).
- O **binário do navegador é fechado**: não dá para auditar o que ele faz
  por dentro com as sessões e cookies das contas logadas.

## Riscos honestos

- Entregar sessões logadas (Instagram, e-mail, banco, trabalho) a um binário
  não auditável é o risco central: se o programa coletar cookies/tokens ou
  for comprometido, o estrago é nas contas reais do usuário.
- Agente agindo logado pode publicar, enviar ou alterar coisas em nome do
  usuário; qualquer uso futuro precisa dos mesmos gates de sempre
  (confirmação antes de publicar, enviar, pagar, apagar ou mudar conta).
- Não comentar palavra-chave em post nenhum para "ganhar acesso", não baixar
  instalador e não criar conta sem nova decisão explícita do usuário.

## Quando valeria usar — e as alternativas que já temos

Valeria considerar se um dia o usuário tiver Mac/Windows e uma tarefa
recorrente que exija a sessão real dele num site sem conector/API, depois de
reavaliar o risco do binário fechado com informação atualizada.

Hoje o caso já está coberto sem esse risco:

- **Navegador do Muse** — o agente navega e trabalha logado nas contas que
  o usuário autorizou, com o usuário podendo assistir e assumir a sessão.
- **Playwright MCP** (skill `playwright_mcp_navegacao`) — navegador de
  verdade controlado pelo agente para navegar, clicar, preencher e testar.
- **agent-browser** (skill `agent-browser`) — automação de navegador para
  login, formulários, cliques, capturas e testes de interface.
- **Conectores oficiais** (Instagram, Gmail, GitHub etc.) — preferir sempre
  que existirem: acesso limitado, revogável e sem entregar a sessão inteira.

## Decisão do usuário (2026-12-12, mantida)

Guardar no repertório e **reavaliar quando ele tiver computador**. Em
2026-12-13 ele pediu para incluir esta skill no pacote/repositório de
skills — isso é só guardar o texto junto das outras, **não** é autorização
para instalar o navegador, comentar em post ou mudar a decisão de uso.
