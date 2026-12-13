---
name: xcode-claude-plugin
description: Plugin oficial Xcode da Apple no Claude Code — instalar no Mac, fluxo build/teste simulador, custos e alternativa sem Mac (PWA/Expo). Use quando o usuário quiser criar app iOS/macOS com IA ou perguntar do plugin Xcode.
---

# Xcode no Claude Code (plugin oficial Apple)

## Adaptação local segura (2026-12-13)
Reel @akira_ariki. Verificado: entrada `xcode` (autor Apple Inc.) no marketplace oficial `claude-plugins-official` desde 2026-11-06; o plugin é gerado pelo Xcode local via `xcrun agent plugin path --plugin-format claude` e expõe MCP (`xcrun mcpbridge`): build/run/test de schemes, previews SwiftUI, simulador/dispositivo, logs/diagnósticos, busca na doc Apple. Sem hooks/agentes no inventário público; ~16 skills.
Nossa VM é Linux, sem Mac/Xcode — plugin NÃO roda aqui. Skill guarda método + roteiro pra quando houver Mac; nada instalado/executado de terceiros.

## Requisitos e custos (dizer antes)
- Mac com Xcode atualizado (comando xcrun novo; se falhar, atualizar Xcode) e Claude Code ≥ 2.1.229
- Claude Code não vem no plano grátis: Pro US$ 20/mês (decisão/pagamento do usuário)
- Publicar na App Store: Apple Developer US$ 99/ano (decisão do usuário). Testar no próprio iPhone: grátis com Apple ID pessoal (assinatura 7 dias)

## Instalação no Mac (quando houver)
1. Xcode > Settings > Intelligence > Model Context Protocol: permitir agentes externos
2. No Claude Code: `/plugin install xcode@claude-plugins-official`
3. Alternativa manual oficial Apple: `claude mcp add --transport stdio xcode -- xcrun mcpbridge` (Xcode aberto com o projeto)
4. Conferir permissões do agente no Xcode antes de deixar buildar/tocar no simulador

## Fluxo de trabalho
1. Antes de código: problema, público, telas principais, primeira versão mínima (usar github-spec-kit)
2. Agente escreve Swift/SwiftUI (skills swiftui-patterns, ecc-rules-swift, xcode-project-setup)
3. Build → rodar no simulador → olhar telas/previews → ler diagnósticos → corrigir → testar de novo (loop até verde)
4. Testes no aparelho real do usuário antes de mostrar a cliente
5. Publicação só com aprovação explícita + conta Developer do usuário

## Sem Mac (hoje)
- PWA instalável no iPhone (skill pwa-app-instalavel) — caminho atual da Fábrica
- Expo/React Native com build na nuvem EAS (skills expo-*, eas-app-stores) — conta/decisão do usuário
- Código Swift pode ser escrito aqui; compilar/assinar exige Mac ou nuvem
