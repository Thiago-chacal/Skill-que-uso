#!/usr/bin/env bash
# ADAPTAÇÃO LOCAL (2026-12-12) do setup.sh upstream, após auditoria script a script.
# Diferenças: NÃO baixa ffmpeg-static (usa o ffmpeg do sistema) e NÃO baixa
# Chromium automaticamente (reusa o já em cache via REANIMATE_CHROMIUM; se
# faltar, para e avisa em vez de baixar ~170 MB sem declarar).
# Baixa apenas os pacotes npm pequenos: playwright (só a biblioteca),
# pixelmatch e pngjs, via bun install.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$HERE"
BUN="${BUN:-$HOME/workspace/tools/bun/bun}"
[ -x "$BUN" ] || BUN="$(command -v bun || true)"
if [ -z "${BUN:-}" ]; then echo "bun is required (https://bun.sh)"; exit 1; fi
if [ ! -d node_modules/playwright ] || [ ! -d node_modules/pixelmatch ] || [ ! -d node_modules/pngjs ]; then
  "$BUN" install --silent
fi
if [ -z "${REANIMATE_CHROMIUM:-}" ]; then
  for c in "$HOME"/.cache/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell \
           "$HOME"/.cache/ms-playwright/chromium-*/chrome-linux64/chrome; do
    if [ -x "$c" ]; then export REANIMATE_CHROMIUM="$c"; break; fi
  done
fi
if ! "$BUN" -e 'const {chromium}=await import("playwright"); const b=await chromium.launch({executablePath:process.env.REANIMATE_CHROMIUM||undefined}); await b.close(); console.log("chromium ok:", process.env.REANIMATE_CHROMIUM||"playwright default")'; then
  echo "Chromium não encontrado/lançável. NÃO vou baixar automaticamente (~170 MB)."
  echo "Se quiser baixar, rode manualmente: bunx playwright install chromium"
  exit 1
fi
ffmpeg -hide_banner -version | head -1
echo "ready: $HERE (REANIMATE_CHROMIUM=${REANIMATE_CHROMIUM:-default})"
