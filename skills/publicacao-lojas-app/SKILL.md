---
name: publicacao-lojas-app
description: "Publicar app na Google Play e App Store: contas, builds assinados, fichas, privacidade, revisao, testes fechados e rejeicoes comuns. Use para Flutter, React Native/Expo, Capacitor ou nativo indo para loja."
---

# Publicação em lojas (Play + App Store)
## Antes do build
Conta desenvolvedor (Play: taxa única; Apple: anual — valores e regras mudam, conferir na fonte oficial antes de prometer custo/prazo). Nome, bundle ID/applicationId definitivos (não mudam depois), ícone, política de privacidade em URL pública, e-mail de suporte.
## Build
Versão + build number crescentes; assinatura: Android keystore guardada com backup (perder = não atualizar o app; usar Play App Signing), iOS certificados/provisioning via Xcode/EAS/fastlane. Build release testado em aparelho real, sem logs sensíveis, sem endpoint de teste.
## Ficha e conformidade
Screenshots reais por tamanho exigido, descrição sem promessa enganosa, classificação etária, formulário de segurança de dados (Play) / privacy labels (Apple) coerentes com SDKs usados, permissões justificadas uma a uma, conta de teste p/ revisor se houver login, exclusão de conta dentro do app se houver cadastro.
## Processo
Play: teste interno → fechado (contas pessoais novas podem ter exigência de testadores/dias — conferir regra vigente) → produção gradual (rollout %). Apple: TestFlight → revisão; responder rejeição com correção, não discussão.
## Rejeições comuns
Permissão sem uso, login quebrado p/ revisor, conteúdo placeholder, pagamento fora do IAP p/ bem digital, privacidade divergente, crash na abertura, metadado com marca de terceiro.
## Pós-lançamento
Monitorar crash (Crashlytics/Sentry), avaliações, rollout pausável, OTA só p/ JS/conteúdo permitido (nunca trocar função do app), plano de hotfix. Publicar é ação externa: só com aprovação explícita do usuário sobre ficha e build.
