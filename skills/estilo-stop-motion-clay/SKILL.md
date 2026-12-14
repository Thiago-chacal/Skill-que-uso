---
name: estilo-stop-motion-clay
description: Stop motion/claymation simulado em código (PIL/Canvas): 12fps reais sem interpolação, boiling de contorno, jitter de mão, impressão digital, squash em degraus. Use para massinha, clay, stop motion, craft animado sem Blender/foto física.
license: autoral pt-BR (2026-12-14, prova em your_files/estilos-animacao/stop-motion-clay.mp4; complementa arjun988-stop-motion-craft-style, que é Blender)
---
# Estilo Stop Motion / Clay (código)
Receita provada: `~/workspace/estilos-animacao/render_estilos.py:clay_frame` + nota `~/workspace/estilos-animacao/notas/stop-motion-clay.md`.
## Regras
1. 12fps de verdade no arquivo; NADA interpola entre poses (interpolar mata o stop motion).
2. Cada passo refeito: seed por passo → contorno boiling + jitter ±3px ("a mão mexeu").
3. Blob por harmônicos senoidais (3ª+5ª harmônica); ruído por ponto vira espinho.
4. Textura: ruído fino + arcos de impressão digital em alpha ~10/255 (20 vira marca d'água).
5. Squash & stretch quantizado pelo passo, piscada curta, cor da massa = cor final (sem gradiente/luz realista).
6. Câmera fixa de tripé; cenário em camadas de massa com boiling próprio.
## Teto
Sem volume/luz rasante/profundidade de miniatura reais. Acima: Blender (arjun988-stop-motion-craft-style) ou massinha física fotografada. Still-first inspecionado antes de animar.
