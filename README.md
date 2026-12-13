# Minhas Skills para o Claude

Biblioteca pessoal de skills do Thiago para usar no Claude (app iPhone, claude.ai e Claude Code).

- **2649 pastas de skills** em `skills/` (arquivos de texto: SKILL.md e referências), incluindo `ego-lite-navegador-agente` (referência do navegador ego lite, só repertório)
- `inventario-skills.md` — lista completa agrupada por família
- `prompt-instalar-skills-claude.md` — prompt pronto para colar numa conversa com o Claude
- `skills-mcp/` — servidor MCP somente leitura para o Claude ler/buscar as skills pelo conector
- `ferramentas/` — ferramentas autorais do Thiago (código), cada uma com skill `skills/ferramenta-<nome>/`

## Como usar no Claude

Cole numa conversa com o Claude:

> Acesse meu repositório https://github.com/Thiago-chacal/Skill-que-uso , leia o inventario-skills.md e use as skills da pasta skills/ conforme eu pedir. Comece listando as famílias e o total. Regras: ECC ativo por padrão; sem atalhos, fidelidade à referência; nunca execute scripts/hooks das skills sem me perguntar; confirmação minha antes de publicar, pagar, apagar ou mudar conta.

No Claude Code (computador): clone o repositório e copie `skills/*` para `~/.claude/skills/`.

## Avisos

- Skills são textos de instrução. Scripts dentro das pastas **não devem ser executados sem revisão**.
- Arquivos binários/grandes (2235 arquivos, imagens e afins) ficaram fora deste repositório por limite do GitHub; o backup completo em ZIP fica guardado localmente pelo dono.
- Parte das skills foi adaptada de projetos open-source dos respectivos autores; créditos e licenças estão dentro de cada pasta quando aplicável.
