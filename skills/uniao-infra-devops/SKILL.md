---
name: uniao-infra-devops
description: "Skill-mestra do nicho Infra e DevOps: une 160 skills complementares da biblioteca num fluxo único. Use quando o pedido for deste nicho; ela escolhe a melhor peça para cada etapa sem duplicar. Originais mantidos."
metadata:
  origin: autoral, união por nicho (2026-12-13)
---

# União — Infra e DevOps

Camada de união sobre **160 skills** deste nicho. As originais continuam existindo e sendo a fonte de detalhe; esta skill-mestra só organiza **qual peça usar em cada etapa**, na ordem certa.

## Fluxo unificado

auditoria → instalação isolada → telemetria desligada → prova → watchdog/backup → gates de segurança

## Famílias componentes (mais numerosas)

`firzus-*` (8), `arsallls-*` (6), `homelab-*` (5), `security-*` (5), `build-*` (3), `cost-*` (3), `network-*` (3), `scientific-*` (3), `adr-*` (2), `capawesome-*` (2)

## Peças de entrada (amostra do inventário completo)

- `adr-create` — Create a new Architecture Decision Record with sequential numbering and AgentDB registration
- `adr-reindex` — Reconcile the ADR index against a DELETED ADR file or relation line by dropping and rebuilding adr-patterns + adr-edges from scratch (script
- `agntcy-status` — Show AGNTCY/SLIM/CASA integration status: whether the SLIM runtime is installed, an endpoint configured, which transport is default, and wha
- `analyze-app` — Statically inspect a local JavaScript or Electron app you are authorized to study and explain how a feature works with file+line evidence. U
- `angular-developer-official` — Generates Angular code and provides architectural guidance. Trigger when creating projects, components, services, or HTTP communication, or 
- `arsallls-cisco-ios-patterns` — Cisco IOS and IOS-XE configuration syntax, show commands, privilege levels,
- `arsallls-homelab-network-setup` — Home network architecture from scratch — gateway placement, switch and
- `arsallls-netmiko-ssh-automation` — Multi-vendor network device SSH automation using Python Netmiko — connecting,
- `arsallls-network-bgp-diagnostics` — BGP neighbor state analysis, stuck session troubleshooting, AS path inspection,
- `arsallls-network-config-validation` — Pre-deployment validation of Cisco IOS/IOS-XE configuration — catching
- `arsallls-network-interface-health` — Diagnosing network interface errors including CRC errors, input/output
- `backup-restic-skills` — Backup incremental cifrado das skills e automações com restic local. Use p/ backup, snapshot, restaurar arquivo e conferir integridade.
- `brownfield-retrospective` — Run the ECC engineering process retroactively against an existing project slice. Audit current state, reconstruct past decisions, produce a 
- `browser-test` — UI test recipe -- composes browser-record (capture) + browser-replay (verify) so every test produces a replayable RVF artifact, not an ephem
- `build-mcp-app` — This skill should be used when the user wants to build an "MCP app", add "interactive UI" or "widgets" to an MCP server, "render components 
- `build-mcp-server` — This skill should be used when the user asks to "build an MCP server", "create an MCP", "make an MCP integration", "wrap an API for Claude",
- `build-mcpb` — This skill should be used when the user wants to "package an MCP server", "bundle an MCP", "make an MCPB", "ship a local MCP server", "distr
- `canary-watch` — Monitors and verifies deployed URLs after releases by checking HTTP endpoints, SSE streams, static assets, console errors, and performance r
- `capawesome-cli` — Guides the agent through running, authenticating, and using the Capawesome CLI (@capawesome/cli) for Capawesome Cloud. Covers running the CL
- `capawesome-mcp` — Guides the agent through connecting an MCP client to the hosted Capawesome MCP server, which exposes always-current Capawesome documentation
- `capgo-cloud-migration` — Guides the agent through migrating an existing Capacitor project from Capgo to Capawesome Cloud. Detects Capgo usage (the @capgo/capacitor-u
- `carrier-relationship-management` — Manage truckload, LTL, and intermodal carrier portfolios: sourcing and FMCSA vetting, freight rate and fuel-surcharge negotiation, RFPs and 
- `cc0_asset_sourcing` — Encontrar e validar personagens, props e animações CC0 (KayKit, Quaternius, Kenney, Mesh2Motion) com licença conferida por pack para Reels 3
- `central-automacoes` — Central de automações pessoais em ~/workspace/automacoes (saúde dos serviços, catálogo de entregas, vigia de páginas, sentinela, monitor de 
- `cf-cli` — Cloudflare's official cf CLI (beta) for the public Cloudflare API and Workers projects. Use for finding and running Cloudflare commands from

Inventário completo do nicho: `~/workspace/skills-uniao/inventario.json` (filtrar `niche == "infra-devops"`).

## Regras do usuário neste nicho

- Sem atalhos, fidelidade à referência: still-first inspecionado e comparado antes de declarar pronto/fiel.
- ECC sempre ativo + checklist `metodo-boris-checklist` (perguntar, planejar, régua, regra permanente, interrupção cedo).
- Repo/skill pausado que ajuda na tarefa é ativado sem pedir de novo, mantendo originais.
- Gates: publicar, enviar, pagar, apagar ou mudar conta só com aprovação explícita; aviso novo de segurança exige confirmação pós-aviso.
- Grátis sem cartão por padrão; custo/cota real declarados antes de gastar.

## Sobreposição — o que evitar

Não rode duas famílias que fazem a mesma etapa (ex.: dois roteadores, dois frameworks de agentes, duas pipelines de vídeo). Escolha a peça mais específica da etapa, prove, e só troque se a prova falhar. Duplicatas conhecidas ficam como referência, não como caminho padrão.

## Adições recentes agrupadas neste nicho

Regra do usuário (2026-12-14): toda skill nova é agrupada no seu nicho na mestra correspondente, no mesmo lote em que sobe.

- `changedetection-vigia-paginas` — vigia de página/preço/estoque com alerta (changedetection.io, Apache 2.0, adaptado) (2026-12-14)
- `n8n-automacao-portatil` — fluxos de automação portáteis em JSON (n8n fair-code, adaptado; hospedar é decisão do usuário) (2026-12-14)
