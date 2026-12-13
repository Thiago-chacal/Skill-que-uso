# Sentinela defensiva — 2026-12-13 09:36

Auditoria somente dos nossos sistemas. Sem exploração, sem alvo de terceiro.

## OK (7)
- Fábrica de Histórias (127.0.0.1:8765): no ar
- Nenhuma porta inesperada fora do localhost (8765 da Fábrica é intencional, com login)
- Fábrica: API sem login recusada (HTTP 401)
- freellmapi/.env: permissão 0o600
- freellmapi/.admin-pass: permissão 0o600
- fabrica-de-historias/.access-code-hash: permissão 0o600
- Disco livre: 98.3 GB

## INFO (6)
- FreeLLMAPI (127.0.0.1:3001): parado
- Our Free Model (127.0.0.1:18900): parado
- ComfyUI (127.0.0.1:8188): parado
- Blender MCP (127.0.0.1:9876): parado
- Skills: 2639 pastas, 2638 com SKILL.md, manifesto 2401
- Pastas sem SKILL.md: ai_story_video_series
