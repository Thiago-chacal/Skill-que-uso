---
name: tauri-electron-desktop
description: "Criar app desktop Windows/macOS/Linux com Tauri v2 ou Electron: escolha, empacotamento, assinatura, auto-update, IPC seguro. Use quando pedirem programa instalavel .exe/.dmg, app de bandeja ou transformar web em desktop."
---

# Desktop: Tauri × Electron
## Escolha
- Tauri v2: binário pequeno, webview do SO, core Rust; ideal p/ app web existente, bandeja, atalho global, arquivos locais. Exige toolchain Rust e testar webview de cada SO (WebView2/WKWebView/WebKitGTK diferem).
- Electron: Chromium embutido, comportamento idêntico, ecossistema enorme; binário/RAM grandes. Escolha se depender de APIs Chromium ou plugins Node nativos.
- Antes dos dois: PWA resolve "instalável" sem empacotar (ver pwa-app-instalavel).
## Segurança (inegociável)
Electron: contextIsolation true, nodeIntegration false, sandbox true, preload com API mínima via contextBridge, validar todo IPC no main, CSP restritiva, nunca carregar URL remota com privilégio.
Tauri: capabilities/permissões mínimas por janela, comandos Rust validando entrada, CSP no tauri.conf, não expor shell/fs genérico ao frontend.
Segredo embutido no binário não é segredo: chave de API fica no servidor.
## Distribuição
Assinatura: Windows (certificado OV/EV ou Azure Trusted Signing), macOS notarização (Developer ID), Linux AppImage/deb. Auto-update assinado (Tauri updater com chave própria guardada fora do repo; electron-updater) com canal estável/beta e rollback pensado. CI por SO (runner nativo), artefatos versionados, changelog.
## Checklist
Ícones todos tamanhos, deep link, instância única, abrir arquivo associado, fechar p/ bandeja opcional e claro, desinstalador limpo, teste em VM limpa sem toolchain.
