# Sentinela defensiva — 2026-12-12 16:09

Auditoria somente dos nossos sistemas. Sem exploração, sem alvo de terceiro.

## OK (9)
- Fábrica de Histórias (127.0.0.1:8765): no ar
- FreeLLMAPI (127.0.0.1:3001): no ar
- Our Free Model (127.0.0.1:18900): no ar
- Nenhuma porta inesperada fora do localhost (8765 da Fábrica é intencional, com login)
- Fábrica: API sem login recusada (HTTP 401)
- freellmapi/.env: permissão 0o600
- freellmapi/.admin-pass: permissão 0o600
- fabrica-de-historias/.access-code-hash: permissão 0o600
- Disco livre: 107.4 GB

## INFO (4)
- ComfyUI (127.0.0.1:8188): parado
- Blender MCP (127.0.0.1:9876): parado
- Skills: 1562 pastas, 1561 com SKILL.md, manifesto 1561
- Pastas sem SKILL.md: ai_story_video_series
