---
name: n8n-automacao-portatil
description: "Automação visual por nós com n8n (n8n-io/n8n, fair-code Sustainable Use License): fluxos gatilho→integrações→ação exportáveis em JSON, para rodar no PC/hospedagem do usuário sem depender desta máquina. Use quando a tarefa for montar automação portátil, ligar serviços (formulário, planilha, e-mail, webhook, IA) ou desenhar fluxo que outra IA também edita. Não é MIT: uso interno/pessoal grátis, hospedar para terceiros montarem workflow exige licença comercial."
metadata:
  origin: "adaptado de n8n-io/n8n (Sustainable Use License, fair-code), Reel @luanmatos.ia Dg8DUUjxfn_, 2026-12-14"
---

# n8n — automação portátil (método adaptado)

## Adaptação local (Muse, 2026-12-14) — LEIA ANTES

- Fonte: https://github.com/n8n-io/n8n — licença **Sustainable Use License
  (fair-code)**, não é open source nem MIT. Self-hosted grátis sem limite de
  workflows/execuções para uso interno do próprio negócio ou pessoal;
  proibido sem licença comercial: hospedar para terceiros criarem/editarem os
  próprios workflows, white-label, revender. Arquivos `.ee.` são Enterprise.
  n8n Cloud é assinatura paga à parte.
- Instalado **só como texto destilado**: nenhum código do repo foi executado,
  nenhuma instância subiu, nenhuma conta criada.
- Gates do usuário: hospedar instância, criar conta Cloud, conectar conta/
  token de serviço ou ligar fluxo que envia mensagem/post são decisões dele.
  Credencial só pelo cofre; **nunca** em workflow exportado, nó de código
  ou arquivo versionado.
- Combina com `uniao-agentes-orquestracao`/`uniao-infra-devops`; ECC sempre ativo.

## O que é

Automação por nós arrastáveis: um gatilho (webhook, agendamento, e-mail,
formulário, mudança em serviço) alimenta nós de integração, lógica e IA até
uma ação (registrar, avisar, postar, responder). Centenas de integrações
prontas; nó de código para o que falta; credenciais cifradas na instância;
workflow exporta/importa em JSON — é o formato portátil entre máquinas e IAs.

## Quando usar / quando não usar

Usar: fluxo que precisa rodar fora daqui (PC/hospedagem dele), ligar serviços
que já têm nó pronto, automação repetitiva com regra clara e saída conferível,
desenhar fluxo em JSON para Claude/Grok/Muse editarem o mesmo arquivo.
Não usar: tarefa que o Muse já faz melhor com julgamento (texto, imagem,
decisão), envio em massa sem régua de aprovação, ou oferecer a instância
para terceiros montarem workflows (licença não permite).

## Requisitos reais

1. **Instância no ar**: Docker em VPS/PC ou n8n Cloud pago; HTTPS e webhook
   público para gatilhos externos.
2. Banco da instância (SQLite começa, Postgres para sério) e backup dele —
   é onde moram workflows e credenciais cifradas.
3. Conta/token de cada serviço ligado, pelo cofre, com escopo mínimo.
4. Autenticação forte na instância: quem entra nela alcança as contas ligadas.

## Método (resumo, só executar com decisão do usuário)

1. Desenhar o fluxo em texto: gatilho, entradas, regra, saída, o que acontece
   se falhar — antes de arrastar nó.
2. Montar com dados de teste; credencial de verdade só no fim, pelo cofre.
3. Régua: rodar manual conferindo cada nó; fluxo que envia para fora nasce
   desligado e só liga com aprovação do usuário.
4. Exportar JSON limpo (sem credencial, sem segredo em nó de código) para
   versionar/portar; importar é o caminho de volta.
5. Monitorar execução e erro; automação sem alerta de falha morre calada.

## Segurança e riscos

- Workflow exportado mal revisado vaza segredo: revisar JSON antes de compartilhar.
- Instância exposta fraca = chave das contas conectadas.
- Licença: ganhar dinheiro **com** o resultado pode; ganhar dinheiro
  **vendendo acesso ao n8n** para outros criarem workflows, não pode.
- Nó de código é código: mesma régua de revisão de qualquer script.

## Duplicação na biblioteca

Automações atuais rodam com o Muse (crons, hooks, skills de workflow) e
continuam sendo o caminho principal aqui. O n8n agrega portabilidade e
integração pronta fora desta máquina — não duplica, complementa.

## Limites honestos

- Sem instância no ar, é só desenho de fluxo; hospedagem/Cloud é decisão e
  possível custo do usuário.
- Integração pronta não garante que o serviço aceite automação nos termos dele:
  conferir antes de ligar conta importante.
- Nada foi executado na auditoria: prova foi roteamento somente leitura.
