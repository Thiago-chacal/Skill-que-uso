---
name: freedns-registro-subdominios
description: "Registro gratuito de subdomínios estilo nic.eu.org (freedns-my/freedns, PHP puro + MySQL): distribuir nomes debaixo de um domínio próprio com painel DNS, WHOIS, aprovação manual e publicação via Cloudflare ou exportação de zona. Use quando a tarefa for dar subdomínios para comunidade/projetos, montar um registro de nomes ou avaliar esse sistema. Não é domínio .com grátis: exige domínio próprio e servidor no ar."
metadata:
  origin: "adaptado de freedns-my/freedns (MIT), Reel @radaropensource Dg7FUH9BxZL, 2026-12-14"
---

# FreeDNS — registro de subdomínios (método adaptado)

## Adaptação local (Muse, 2026-12-14) — LEIA ANTES

- Fonte: https://github.com/freedns-my/freedns — licença **MIT** no arquivo LICENSE (o GitHub mostra "Other/NOASSERTION" porque o arquivo tem uma nota extra após o texto MIT; o nome freedns.my, o sufixo, os dados e as caixas de e-mail NÃO estão na licença).
- Instalado **só como texto destilado**: nenhum código do repo foi executado, nenhum servidor subiu, nenhum domínio foi registrado. Clone de leitura em `~/workspace/freedns/repo/`.
- Gates do usuário: comprar domínio, contratar hospedagem, abrir registro público ou apontar DNS de verdade são decisões dele — nunca fazer sem confirmação nomeada. Token Cloudflare/e-mail só pelo cofre, nunca no chat nem em arquivo versionado.
- Combina com `uniao-infra-devops` (nicho) e ECC sempre ativo.

## O que é

Sistema completo de registro de nomes de segundo nível, estilo nic.eu.org: o operador é dono de um domínio (ex.: `seudominio.com`) e distribui nomes debaixo dele (`pessoa.seudominio.com`). PHP 8.0+ puro, sem framework, sem Composer, sem build: sobe a pasta e abre o instalador. MySQL/MariaDB via PDO. Interface texto puro, sem JavaScript. Versão auditada: v382 (projeto novo, criado no fim de nov/2026, evolução rápida — README tem trechos de versões diferentes; conferir no repo antes de afirmar detalhe).

Componentes:
- **Páginas públicas**: pedido de nome, status por código+e-mail, gerenciador de registros, lista pública de nomes, WHOIS próprio (sem dados pessoais) + RDAP externo, política/documentação.
- **Console do usuário** (`/account/`): conta, nomes, registros, quotas, tokens de API, exportação.
- **Back office** (`/admin/`, entrada escondida): duas filas de revisão (pedidos novos e mudanças de registro), zonas/sufixos, nomes reservados, limites anti-flood, e-mail SMTP, logs de auditoria, exportação BIND/CSV/JSON.
- **Registros**: A, AAAA, CNAME, TXT e, nas versões recentes, MX, SRV, CAA, PTR, wildcard, TTL e proxy por registro. Máx. padrão 20 registros/nome; sub-nomes de um nível (`www.nome...`).
- **Publicação**: exportação manual da zona (colar no servidor DNS e recarregar) ou automática via API do Cloudflare (token Zone→DNS→Edit por sufixo; política strict aborta aprovação se a API falhar).
- **Extras**: OAuth 2.0 para terceiros, API por token (hash SHA-256, só os nomes da conta), DDNS, marketplace de domínios de terceiros (sem escrow — o registro não participa do negócio), delegação NS só para sufixos na Public Suffix List.

## Quando usar / quando não usar

Usar quando: distribuir subdomínios para comunidade (ex.: cidadãos da NeoCity), projetos ou clientes, com aprovação manual e painel para cada dono cuidar dos próprios registros.
Não usar quando: a pessoa quer um domínio próprio `.com`/`.com.br` (isso é registrar em registrador pago), ou não há domínio+servidor, ou ninguém vai moderar a fila (registro público sem moderação vira spam/phishing).

## Requisitos reais

1. **Domínio próprio** já registrado e pago (o sistema distribui nomes debaixo dele).
2. **Hospedagem** com PHP 8.1+ e MySQL/MariaDB, extensão `pdo_mysql` (README mira aaPanel, mas qualquer host PHP serve).
3. **Zonas DNS** de cada sufixo com par SOA/NS — no Cloudflare ou servidor DNS próprio; os registros dos nomes vêm da exportação/API.
4. HTTPS ligado e `cookie_secure` ativo; apagar `install.php` depois de instalar; regras Nginx/Apache negando `/inc/` e arquivos `.sql`/`.md`.
5. E-mail SMTP para confirmações e avisos de aprovação/rejeição.

## Instalação (resumo do método, só executar com decisão do usuário)

1. Criar site e banco no painel da hospedagem; anotar senha do banco (cofre).
2. Subir os arquivos para a raiz do site; conferir `pdo_mysql`.
3. Abrir `install.php`: banco, URL, título, primeira zona (o domínio), primeiro admin.
4. **Apagar `install.php`** imediatamente.
5. Entrar no admin, revisar Settings e zonas; criar a zona DNS do sufixo (SOA/NS).
6. HTTPS forçado; opcional: token Cloudflare por sufixo para publicação automática, backup diário do banco.

## Operação

- Pedido entra → fila de revisão → operador aprova/rejeita (nunca ativar nome sem registro) → registros publicados (exportação ou Cloudflare) → dono gerencia pelo console; mudanças voltam para a fila.
- Nomes reservados por zona (admin, www, mail, suporte, marcas) antes de abrir.
- Quotas por conta e limites anti-flood ligados desde o dia 1; honeypot e limites por IP/e-mail já vêm no sistema.
- Suspender nome abusivo remove os registros publicados; log de auditoria registra tudo.

## Segurança e riscos (auditoria)

Pontos fortes declarados no código/README: PDO com prepared statements, CSRF em todo POST, cookies HttpOnly+SameSite, throttling de login, IPs privados/reservados recusados nos registros, WHOIS sem dados pessoais, instalador com token de sessão que não sobrescreve config existente.
Riscos reais:
- **Abuso**: subdomínio grátis atrai spam, phishing e malware — reputação do domínio-mãe inteiro sofre. Moderação manual e política de abuso são obrigatórias, não opcionais.
- **Projeto jovem** (semanas de vida, centenas de versões): esperar bugs e mudanças rápidas; testar em ambiente fechado antes de abrir ao público.
- **Sem delegação NS** para sufixos fora da Public Suffix List: o dono não controla a zona inteira, só os registros que o sistema oferece; cookies/certificados tratam os subdomínios como parte do domínio-mãe.
- Token Cloudflare com permissão de editar DNS é chave da zona: escopo mínimo, só nas zonas distribuídas, guardado no cofre.
- Marketplace embutido não verifica posse nem segura dinheiro: deixar desligado salvo decisão explícita.

## Duplicação na biblioteca

Não duplica: `homelab-pihole-dns` é DNS local de casa (bloqueio), `uniao-infra-devops` é o mapa do nicho, skills de hosting são deploy de app. Nenhuma cobre registro público de subdomínios com aprovação e painel — esta é a peça dessa etapa.

## Limites honestos

- Não dá domínio grátis: sem domínio próprio + servidor, não há o que distribuir.
- Custo real: domínio anual + hospedagem (pode ser a mesma de outros projetos) + tempo de moderação.
- Nada aqui foi executado na auditoria: prova foi roteamento somente leitura.
