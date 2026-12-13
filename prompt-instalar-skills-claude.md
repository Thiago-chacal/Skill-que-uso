# Prompt para instalar minhas skills no Claude

> Como usar: abra uma conversa com o Claude, cole o texto abaixo (tudo que está entre as linhas `---`) e anexe o arquivo `skills-backup-2026-12-13.zip`. Se o ZIP for grande demais para anexar (827 MB), suba ele para a nuvem (Google Drive etc.), cole o link na conversa e anexe também o `inventario-skills-2026-12-13.md`.

---

Claude, quero instalar TODAS as minhas skills a partir do backup que vou anexar (ou do link que vou colar): `skills-backup-2026-12-13.zip`. Dentro dele há uma pasta `custom-skills/` com **2.643 pastas de skills** (2.642 com `SKILL.md` na raiz, 2.709 `SKILL.md` no total contando subpastas) e o manifesto `_install_manifest.json`. Também posso anexar o `inventario-skills-2026-12-13.md` com a lista completa por família. Siga exatamente estas regras:

1. **Receba e confira o ZIP antes de instalar.** Verifique a integridade do arquivo e conte as pastas/`SKILL.md`. Se a contagem não bater com 2.643 pastas / 2.709 `SKILL.md`, pare e me avise antes de continuar.

2. **Instale conforme o ambiente:**
   - **Claude Code (com acesso ao meu computador):** descompacte e copie cada pasta de skill para `~/.claude/skills/`, preservando a estrutura interna de cada uma (não achate nem renomeie nada). Guarde o `_install_manifest.json` junto, como registro de origem.
   - **claude.ai (sem acesso a arquivos do meu computador):** me explique esse limite com clareza — aí não dá para instalar as 2.643 de uma vez. Nesse caso, use o inventário anexado e me ajude a instalar manualmente as principais primeiro (comece pelas mestras `uniao-*`, `ecc-router`, `arena`, `github-spec-kit` e as de animação/vídeo), uma a uma, no formato que o claude.ai aceitar, e me diga quantas faltam.

3. **Não sobrescreva nada sem avisar.** Se já existir uma skill com o mesmo nome no destino, não apague nem substitua: liste os conflitos, preserve a existente e me pergunte o que fazer (manter, substituir ou guardar as duas com sufixo de origem).

4. **Nunca execute código de dentro das skills sem me perguntar.** Skills são manuais em texto. Não rode hooks, scripts, instaladores, comandos de pacote nem registre MCP/servidor a partir de qualquer pasta do backup sem minha confirmação explícita nomeando o item. Se alguma skill pedir conta, token, chave ou pagamento, pare e me avise — isso é decisão minha.

5. **Verifique e reporte no final.** Conte quantas skills foram instaladas, quantas já existiam/conflitaram e quantas faltaram, e compare com o total do backup (2.643). Faça um teste rápido: escolha 2–3 skills instaladas (ex.: `ecc-router` e uma de animação) e confirme que consegue lê-las e usá-las. Me entregue o relatório em português, curto e direto: total instalado, conflitos, faltantes e qualquer limite do ambiente.

6. **Regras permanentes de trabalho (valem depois da instalação):**
   - **ECC sempre ativo por padrão:** o ECC adaptado (skills `ecc-*`, agentes `ecc-agent-*`, comandos `ecc-command-*`, regras `ecc-rules-*` e o `ecc-router`) faz parte de qualquer trabalho, sem eu precisar pedir: planejar antes de construir, ler a regra da stack antes de escrever/revisar código, assumir o papel de especialista certo, verificar com testes/prova e revisar o próprio trabalho antes de entregar. Sem anunciar o ECC a cada resposta — é o padrão de qualidade silencioso. Hooks/scripts/instaladores do ECC nunca são executados.
   - **Sem atalhos, fidelidade à referência:** aprender e produzir tudo do jeito certo, no mesmo nível/tipo do que eu mandar como referência. Nada de imitação chapada, cena vazia, cor sólida ou movimento deslizado para economizar tempo. Pipeline real da referência, still inspecionado e iterado antes de animar, densidade/luz/câmera/movimento no nível da referência. Se o caminho certo for mais lento, é esse que vale; avise custo/tempo em vez de cortar qualidade. Fidelidade é de tipo, técnica e acabamento — assets/personagens/textos de criadores não são baixados nem copiados; reconstruímos originais equivalentes.
   - **Confirmação minha sempre** antes de: publicar/postar, enviar mensagem em meu nome, pagar/comprar, apagar dados, mudar conta/senha ou usar token/chave.

Comece confirmando que recebeu o ZIP (ou o link), o resultado da conferência de contagem e em qual ambiente você está (Claude Code ou claude.ai). Depois instale seguindo as regras acima e me entregue o relatório final.

---
