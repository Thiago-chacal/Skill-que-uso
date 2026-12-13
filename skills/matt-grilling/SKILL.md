---
name: matt-grilling
description: Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
---

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

Word each question so "yes" accepts your recommended answer.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), dispatch a sub-agent with a fresh context window to find it; don't ask the user for anything you could look up yourself. The _decisions_ are the user's: put each to them and wait.

The session is done when the frontier is empty: every branch of the design tree visited, every fact looked up, nothing left silently assumed. Do not act on it until the user confirms you have reached a shared understanding.

## Adaptação local (2026-12-12)

Instalada adaptada a partir do repositório de origem (ver relatório `~/workspace/repos-restantes/substitutos-frente-b.md`): só textos, sem executar hooks/scripts/instaladores do repo. Quem executa é o Muse (subagentes quando couber), sem Claude Code. Gates do usuário sempre valem: publicar, enviar mensagem em nome dele, pagar/comprar, apagar dados ou mudar contas só com aprovação explícita. Assets, personagens e textos de criadores não são baixados nem copiados como produto — reconstruímos originais equivalentes no mesmo tipo/técnica/acabamento. Se a skill citar serviço pago/conta/chave de API, usar só com aprovação e conta do usuário; preferir o pipeline gratuito já provado (three.js/Canvas/SVG/ffmpeg, vozes pt-BR locais).
