#!/bin/bash
# Fábrica de Histórias — sobe o app (PWA) na rede local
cd "$(dirname "$0")"
exec python3 app/server.py "${1:-8765}"
