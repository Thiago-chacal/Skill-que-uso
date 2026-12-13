# REANIMATE — Saqueador v3 → guia v4

Fonte: `saqueador-parte1-v3-leve.mp4` · 1080×1920 · 30 fps · 137,26 s · análise a 10 fps (1.372 quadros).
Brutos: `spec.json` / `spec.md` nesta pasta. Atividade = diferença média de pixel entre quadros (0–255); "interior" exclui ±0,4 s dos cortes, p/ não inflar com a transição.

## Cortes vs 17 cenas autorais

Detectados **20 cortes → 21 segmentos**. O 1º (0,1 s) é só a saída do preto. Restam 20 segmentos = 17 cenas + **3 sub-beats que o detector leu como corte**:

| Sub-beat | Duração | Atividade interior |
|---|---|---|
| 15,4–17,4 s | 2,0 s | 2,31 (quase parado) |
| 91,1–92,1 s | 1,0 s | 2,48 |
| 99,7–103,0 s | 3,3 s | 4,33 |

Fundindo esses 3 nos vizinhos, bate exatamente nas 17. Cortes reais (s): 7,3 · 15,4 · 17,4 · 22,0 · 30,5 · 37,5 · 45,9 · 52,6 · 61,7 · 69,4 · 77,2 · 84,6 · 91,1 · 92,1 · 99,7 · 103,0 · 114,0 · 121,3 · 128,6. Duração típica 6,5–9,1 s; outlier: **103,0–114,0 s = 11,0 s** (a mais longa e lenta).

## Curva de atividade

Média geral 5,01 · mediana 3,44 (média inflada pelos cortes). Pan de câmera mediano **0,0 px/quadro** — não há pan sustentado detectável.

**Mais ativas (interior):** 7,3–15,4 s (**6,47**) · 92,1–99,7 s (5,32) · 17,4–22,0 s (4,83) · 30,5–37,5 s (4,77).
**Menos ativas:** 37,5–45,9 s (**2,24**, 8,4 s) · 77,2–84,6 s (2,63, também a mais escura: brilho 31,2) · bloco final 103,0–128,6 s (2,94–2,96 em três cenas seguidas, 25,6 s).
Vale mais fundo: **42,8–45,8 s abaixo de 4 por 3,1 s** (pior janela de 1 s do vídeo: 44,9 s = 1,30). Outros vales: 60,0–61,3 s (1,4 s <3) e 121,7–123,6 s.

## Picos de impacto

45 picos (limiar >16,1). **41 dos 45 caem a ≤0,3 s de um corte** — hoje o "impacto" é a própria transição. Único cluster interno de verdade: **11,2–11,8 s** (atividade 16–21, dentro da cena 7,3–15,4). Depois de 103 s, só picos de corte/fim: 114,0 · 121,3 · 128,8 · 137,1. (O `spec.json` trunca a lista em 40, até 103,3 s — os 5 restantes foram recalculados da curva.)

## Atividade por zona (legenda ok? Não de todo)

Médias gerais: topo 3,45 · centro 5,64 · **zona de legenda (¼ inferior) 5,29** — quase empata com o centro. No interior, a legenda **supera o centro em 7 segmentos**. Pior caso: **61,7–69,4 s: legenda 8,30 vs centro 3,45 (2,4×)** — ação/animação invadindo a faixa do texto. Também invertidos: 37,5–45,9 (3,32 vs 2,05), 77,2–84,6 (4,21 vs 2,48), 103–114 (4,35 vs 2,65).
Topo morto em várias: 52,6–61,7 s topo **0,68** vs centro 5,98; 99,7–103,0 topo 1,11. Ou seja: quadro pesado embaixo, vazio em cima.

## Paleta dominante

Arco claro em 3 atos: **início quente** (0–37,5 s: azul-noite `#131736` ~33% + bordô/magenta `#501d36`/`#461934` ~22–26% + bege `#c3b19d` ~12%, brilho 61–71) → **meio frio** (37,5–128,6 s: azul-petróleo/verde-escuro `#11192f`, `#233531`, `#0b182b`, brilho 31–55, magenta some) → **final aquece** (128,6–137,3 s: `#875d54` 22%, único retorno quente). Manter esse arco na v4; só cuidar do mergulho de brilho em 77,2–84,6 (31,2) e 121,3–128,6 (34,0).

## 5 melhorias concretas p/ v4

1. **Quebrar o vale 37,5–45,9 s** (interior 2,24; 42,8–45,8 s é o trecho mais parado do vídeo): inserir beat visual a ~41–42 s (push-in, elemento secundário, reação) ou encurtar a cena em 1–1,5 s. Meta: nenhuma janela de 1 s abaixo de ~2,0.
2. **Levantar o terço final 103,0–128,6 s** (25,6 s a ~2,95, zero pico interno): encurtar 103–114 de 11,0 → ~8,5 s e/ou um impacto interno por cena (~108,5 · ~117,5 · ~125 s). O clímax 92,1–103 s (5,32/4,33) não pode desaguar em 26 s mornos.
3. **Criar picos internos no modelo 11,2–11,8 s**: hoje 41/45 picos são o corte. Nas cenas >7 s (22–30,5 · 52,6–61,7 · 61,7–69,4 · 69,4–77,2 · 103–114), programar 1 hit/flash/shake a 60–70% da cena, longe da transição.
4. **Proteger a legenda e ocupar o topo**: em 61,7–69,4 s reduzir movimento no ¼ inferior (meta: legenda < centro, hoje 8,30 vs 3,45) — subir a ação, legenda só com fade; e dar vida ao topo morto de 52,6–61,7 s (0,68) com elemento de fundo/céu em movimento lento.
5. **Resolver os sub-beats e a câmera parada**: 15,4–17,4 s e 91,1–92,1 s são curtos mas parados (2,31/2,48) — ou viram punch de verdade (atividade alta, <1,5 s) ou fundem na cena vizinha. Como o pan mediano é 0, adicionar push-in/pan lento justamente nas cenas lentas (37,5–45,9 · 77,2–84,6 · 103–128,6) em vez de quadro estático.
