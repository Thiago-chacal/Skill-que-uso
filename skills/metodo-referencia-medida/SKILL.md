---
name: metodo-referencia-medida
description: Método anti-sticker p/ qualquer animação/arte — referência real atual medida antes de construir, comparativo lado a lado iterado, teto declarado. Use em toda produção visual com referência ou estilo.
---

# Método referência-medida (autoral, 2026-12-14)

Origem: usuário rejeitou 37 provas de estilo como "desenho de sticker"
(formas simples de código, contorno grosso, cor chapada) e mandou
refazer tudo fiel à referência, com referências atuais e guias baixados.

## Pipeline obrigatório
1. **Referência real primeiro** — representativa e atual do estilo;
   CC0/domínio público para medir/baixar, obra/Reel atual para tendência.
   Guias legítimos gratuitos (doc oficial, tutorial aberto, PDF com
   licença, repo open-source) baixados p/ estudo com fonte/licença.
   Nunca copiar asset/personagem/texto do criador: original equivalente.
2. **Medir** — proporções, traço/linha, paleta hex amostrada, luz/
   sombra, textura, densidade de detalhe, timing/movimento, câmera.
   Registrar em `medidas.md` com fonte.
3. **Construir** — técnica real do estilo, anatomia/volume/luz/
   textura/fundo no nível medido. Proibido sticker.
4. **Comparar** — comparativo lado a lado referência|still + paleta,
   ler a imagem, iterar ≥2 rodadas corrigindo o que ler amador.
   Se travar, declarar o teto exato em vez de entregar abaixo.
5. **Animar só depois** do still aprovado na comparação; ffprobe.

## Prova
37 estilos refeitos em `~/workspace/your_files/estilos-animacao-v2/`
(still+clip+comparativo+medidas por estilo), guias em
`~/workspace/estilos-animacao-v2/guias/`, contact v2 vs v1
`contact-geral-v2-vs-v1.jpg`. V1 sticker preservada p/ comparação.

## Registro de falha (2026-12-14) — v1 e v2 reprovadas pelo usuário

- v1 saiu "desenho de sticker" (formas simples, contorno grosso, cor chapada).
- v2, na maioria dos estilos, saiu com personagem chibi/"chique" genérico,
  fora do modelo da referência original, mesmo com cena densa.
- **Lição:** densidade de cena não compensa personagem fora do modelo.
  O modelo principal segue a referência original: proporções reais (adulto
  onde a referência é adulta; chibi só se a referência for chibi), anatomia,
  roupa/equipamento detalhado, rosto/mãos quando o estilo pede, linha/
  pintura/textura da referência. Personagem genérico fofo = reprovação
  automática, refazer antes de entregar. Se travar abaixo da referência,
  declarar o teto exato — nunca entregar chibi chamando de fiel.

## Engenharia reversa do modelo (instrução do usuário, 2026-12-14)

Em dúvida sobre o modelo de um estilo: pesquisar o modelo de referência,
comparar com o que está sendo feito, trocar/refazer o que estiver fora do
modelo, e fazer engenharia reversa da referência (medidas, construção,
proporções, traço, sombreamento, movimento) para a animação sair verdadeira.
Reconstrução original equivalente — nunca copiar asset/personagem do criador.

## Troca de pipeline de personagem (2026-12-14)

v3 isométrico reprovado: personagem desenhado com formas de código
(Canvas/PIL) tem teto de bonequinho chibi, não adianta iterar. Criação de
personagem passa a ser: arte gerada com modelo de imagem seguindo a
referência verdadeira do estilo → camadas/rig 2D por ossos → animação com
timing do estilo. Provar em um teste antes de produzir em massa.
