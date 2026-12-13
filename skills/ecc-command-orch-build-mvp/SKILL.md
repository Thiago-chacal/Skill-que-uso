---
name: ecc-command-orch-build-mvp
description: "Orchestrate bootstrapping a working MVP from a design/spec doc — ingest, slice, scaffold, TDD, review, gated commit (reuses the GAN harness). Wrapper for the orch-build-mvp skill."
metadata:
  origin: ECC (affaan-m/ECC, MIT)
---
> **Fonte:** https://github.com/affaan-m/ECC — commands/orch-build-mvp.md
> Texto adaptado instalado em 2026-12-12; conteúdo original preservado abaixo da seção de adaptação. Referências a "Claude Code" aplicam-se ao Muse.

## Adaptação local (Muse, 2026-12-12)

Instalado como texto adaptado do ECC (affaan-m/ECC, MIT), com confirmação do usuário após aviso de risco. Quem executa é o Muse (via subagentes quando fizer sentido), não o Claude Code. Hooks, scripts, instaladores e MCPs externos do repo NÃO foram executados nem ligados — ficam só no clone em `~/workspace/ecc/repo/` como referência. Referências a slash commands viram pedidos em linguagem natural; referências a ferramentas/modelos específicos são orientação, não permissão. Gates do usuário valem sempre: publicar, enviar mensagem, pagar/comprar, apagar ou mudar conta/senha só com aprovação explícita dele.

# /orch-build-mvp

Manually launch the **orch-build-mvp** orchestrator: turn an SDD/PRD/system-design
document into a running vertical slice.

## Usage

```
/orch-build-mvp <path to design/spec doc>
```

Examples:

```
/orch-build-mvp civicpulse/docs/SDD-v0.6.md
```

## What It Does

Invoke the `orch-build-mvp` skill with `$ARGUMENTS` as the doc path. The skill
(via the shared `orch-pipeline` engine, full pipeline incl. Scaffold) will:

1. Read the spec; extract scope, locked decisions, and a feature list ordered as
**thin vertical slices** (one end-to-end path first). → **GATE 1** (approve slice plan).
2. Scaffold the first end-to-end slice.
3. Reuse the GAN harness: translate the SDD into `gan-harness/spec.md` +
   `eval-rubric.md`, then drive `/gan-build "<brief>" --skip-planner`
   (generator → evaluator loop) until the score passes or plateaus.
4. `code-reviewer` (+ `security-reviewer` on any security-trigger slice), then
   commit the scaffold and each slice as separate `feat:` commits. → **GATE 2**.

If `$ARGUMENTS` is empty, ask the user for the path to the design/spec doc.
