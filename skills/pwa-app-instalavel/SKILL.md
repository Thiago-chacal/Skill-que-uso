---
name: pwa-app-instalavel
description: "Criar PWA instalavel (manifest, service worker, offline, cache, push, instalacao Android/iOS/desktop). Use quando pedirem app instalavel sem loja, transformar site em app, funcionar offline ou vite-plugin-pwa/Workbox."
---

# PWA instalável
## Decisão
PWA primeiro quando o app é web e não precisa de API nativa exclusiva (Bluetooth avançado, background contínuo). Loja não é requisito; HTTPS é.
## Essencial
1. `manifest.webmanifest`: name/short_name, start_url, scope, display standalone, theme/background, ícones 192+512 (maskable separados), screenshots p/ diálogo rico.
2. Service worker: precache do shell (HTML/CSS/JS/fontes), runtime cache por tipo — imagens stale-while-revalidate, API network-first com timeout, nunca cachear POST nem resposta autenticada sensível.
3. Offline de verdade: página fallback, fila de ações (Background Sync/IndexedDB) com reconciliação e aviso visual de estado offline.
4. Atualização: detectar SW novo, avisar "nova versão" e só recarregar com consentimento (nunca no meio de formulário).
5. Instalação: capturar `beforeinstallprompt` (Chromium), instruções manuais iOS (Compartilhar→Adicionar à Tela de Início; sem prompt programático), meta apple-touch-icon.
6. Push: VAPID + permissão só após gesto do usuário e valor claro; iOS exige PWA instalada (16.4+).
## Ferramentas
Vite: vite-plugin-pwa (Workbox generateSW p/ simples, injectManifest p/ controle). Next: Serwist. Testar: Lighthouse PWA, DevTools Application, modo avião real.
## Armadilhas
Cache velho servindo app quebrado (versionar cache + skipWaiting controlado), scope errado, ícone sem maskable cortado, guardar token em cache, prometer offline sem testar primeira visita sem rede.
