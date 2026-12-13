---
name: davision-android-auditoria-defensiva
description: >
  Auditoria defensiva e somente-leitura de celular (Android ou iPhone):
  entrevista, backup, tabela explicada Manter/Perguntar/Remover-manual e
  checklist de privacidade/segurança guiado pelas Configurações do próprio
  aparelho. Use para "celular cheio de anúncio", bloatware, suspeita de app
  perigoso ou revisão de privacidade — sem conectar o aparelho ao computador.
license: autoral pt-BR defensiva (referência auditada: Mingo07-dev/Clean_your_phone, MIT; a parte executiva via ADB foi recusada — só o método de entrevista/tabela/checklist, reescrito, sem comandos de remoção)
---

# Auditoria defensiva de celular — adaptação segura (post @davision.eth, item 8)

Fonte auditada em 2026-12-12: `github.com/Mingo07-dev/Clean_your_phone`,
público, MIT, 2 commits. O original é uma skill de debloat via ADB/USB:
scripts de scan, remoção e restauração mexendo nos pacotes do aparelho
(sem root, reversível segundo o autor). **Veredito: não instalar o
original.** Mexer no celular do usuário via depuração USB é ação
importante/irreversível na prática (app de banco, SMS, notificação e
atualização de fabricante podem quebrar) e não entra por um post.
Entrou só esta versão autoral defensiva, somente leitura e guiada.

## Proibições desta skill (sem exceção)
- Nunca conectar o aparelho por USB/ADB, nunca pedir para ativar
  depuração USB ou opções de desenvolvedor, nunca rodar script de
  scan/remoção/restauração, nunca desinstalar/desativar pacote por
  comando. Nenhum comando de remoção é ensinado aqui de propósito.
- Se um dia o usuário quiser debloat de verdade, é tarefa separada:
  pedido explícito dele, backup confirmado, lista aprovada item a item
  e confirmação nomeada antes de qualquer mudança no aparelho.

## Método (só conversa + Configurações do aparelho)
1. **Entrevista primeiro**: quem usa o celular (trabalho, pessoal, pai/
   mãe, criança), o que é intocável (banco, WhatsApp, rádio FM,
   aparelho auditivo, trabalho), qual é a queixa concreta (anúncio,
   lentidão, bateria, medo de vírus).
2. **Portão de backup**: antes de qualquer remoção manual, confirmar
   backup de fotos/contatos/conversas importantes. Sem backup, para.
3. **Inventário explicado**: o usuário lê a lista em Configurações >
   Apps (ou manda prints) e cada app ganha linha em linguagem simples:
   o que é, o que faz, por que manter ou tirar, risco — e veredito
   **Manter / Perguntar / Remover-manual**. Desconhecido = Perguntar,
   nunca chute. Serviços ocultos de fabricante/rede social, loja do
   fabricante que empurra instalação e "revista" de tela de bloqueio
   são candidatos clássicos a Remover-manual; telefonia, SMS, Play
   Services, atualizações e acessibilidade em uso são Manter.
4. **Checklist de segurança guiado** (o usuário olha, a gente explica):
   admins do dispositivo, serviços de acessibilidade, ouvintes de
   notificação, sobreposição a outros apps, instalar apps desconhecidos,
   VPN/DNS privado estranhos, apps padrão trocados, nível do patch de
   segurança, apps fora da loja oficial. Achou algo que ele não
   reconhece: não apaga no susto — identifica, explica, decide junto.
5. **Remoção só manual e pelo dono**: Configurações > Apps > Desinstalar
   (ou desativar quando o sistema oferece), um por vez, só da lista
   aprovada. Depois: testar ligações, SMS, dados, câmera, banco,
   notificações, pagamentos e Bluetooth; app que voltar após atualização
   entra de novo na tabela. Restauração de fábrica é último recurso,
   com backup e aprovação explícita.
6. **iPhone**: mesmo método — remover app da Apple que não usa pelas
   Configurações e revisar privacidade (rastreamento, localização,
   fotos, microfone, anúncios personalizados). Sem jailbreak, nunca.
7. **Privacidade do processo**: lista de apps e prints ficam na conversa
   local; nada é enviado a serviço externo para "analisar".

## Prova
`~/workspace/davision-8skills/provas/08-android-auditoria-simulada.md` —
tabela Manter/Perguntar/Remover-manual com pacotes fictícios, sem tocar
em aparelho nenhum.
