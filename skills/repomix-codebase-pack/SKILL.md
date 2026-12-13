---
name: repomix-codebase-pack
description: Empacotar codebase num arquivo único amigável a LLM (XML/Markdown/JSON) com contagem de tokens, respeito a .gitignore, compressão por estrutura e varredura de segredos — método do Repomix (yamadashy/repomix, MIT). Complementa o Graphify (grafo persistente) com snapshot descartável; substituto limpo da função de mapa/contexto do Trail-Code (telemetria).
---

# Repomix — snapshot de codebase para contexto

> **Origem:** texto adaptado/destilado em 2026-12-12 de yamadashy/repomix
> (MIT, © 2024 Kazuki Yamada; clone de referência em
> `~/workspace/repos-restantes/clones/yamadashy_repomix/`). Entra como
> substituto pequeno e limpo na frente do Trail-Code: sem telemetria por
> padrão no método aqui descrito e sem duplicar o Graphify.

## Quando usar cada um

- **Graphify** (`graphify`): mapa persistente, perguntas repetidas sobre
  arquitetura/relações, grafo que evolui com o projeto.
- **Repomix** (esta): snapshot único e descartável para uma análise —
  revisar/refatorar/resumir um recorte, alimentar modelo sem acesso a
  arquivos, medir quanto o recorte custa em tokens antes de enviar.
- Memória/ECC seguem cuidando de decisão e processo; pack não é memória.

## Método

1. **Recortar antes de empacotar**: include só do que a pergunta precisa
   (ex.: `src/**/*.ts,**/*.md`), ignore de teste/build/vendor. Pack do repo
   inteiro quase sempre é contexto desperdiçado no meio da janela.
2. **Respeitar ignores**: `.gitignore`/`.ignore`/`.repomixignore` sempre;
   conferir a lista de arquivos incluídos antes de gerar.
3. **Varredura de segredos**: o Repomix usa Secretlint para deixar fora
   arquivos com formato de credencial conhecido — tratar como rede de
   segurança, não garantia: revisar o pack antes de enviar a qualquer
   serviço externo; segredo achado = parar e avisar, nunca incluir.
4. **Contar tokens e orçar**: contagem por arquivo e total; se estourar o
   orçamento, comprimir (extração de assinaturas/estrutura via Tree-sitter,
   `--compress`) ou fatiar por diretório — nunca truncar no meio.
5. **Formato**: XML (padrão, bom para delimitar arquivos), Markdown, JSON
   ou texto puro conforme o consumidor; cabeçalho com a pergunta/instrução.
6. **Descartar**: pack é artefato temporário com código dentro — não
   versionar, não publicar, apagar após o uso se contiver algo sensível.

## Execução

A ferramenta em si (`npx repomix` / MCP `--mcp`) **não foi instalada nem
executada** nesta adaptação; rodar de verdade é decisão do usuário, com o
recorte e o destino do pack aprovados. Sem ela, o método se aplica à mão:
listar arquivos do recorte, excluir ignores/segredos, concatenar com
delimitadores por caminho e estimar tokens (~4 caracteres/token) para
decidir se cabe — foi assim na prova desta frente.

## Adaptação local (2026-12-12)

Instalada adaptada (frente substitutos A): só texto, sem executar
hooks/scripts/instaladores do repo, sem `allowed-tools`, nenhum MCP ligado.
Quem executa é o Muse. Gates do usuário sempre valem: publicar, enviar
(código/pack para fora inclusive), pagar/comprar, apagar ou mudar contas
só com aprovação explícita.
