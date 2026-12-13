---
name: github10-public-apis
description: >
  Catalogo de APIs publicas gratuitas: achar API sem chave ou com plano gratis para um projeto, conferir auth, HTTPS, CORS e limites antes de usar. Use ao montar app/site/bot que precisa de dados externos.
license: autoral pt-BR (referencia: Public APIs (public-apis/public-apis, MIT); texto e regras proprios, nenhum codigo de terceiro)
---

# Public APIs (public-apis/public-apis, MIT) — adaptacao local segura

## Para que serve
Catalogo de APIs publicas gratuitas: achar API sem chave ou com plano gratis para um projeto, conferir auth, HTTPS, CORS e limites antes de usar. Use ao montar app/site/bot que precisa de dados externos.

## Como usar aqui
1. Comece pelo kit local `~/workspace/github-10/` (catalogo + provas) antes de
   baixar qualquer coisa.
2. Confira licenca, manutencao e risco do projeto original no catalogo.
3. Prefira o equivalente local seguro abaixo; instalacao pesada (servidor,
   Docker, modelo grande, conta externa) so com necessidade real aprovada.
4. Prove em mini-caso nosso antes de usar em producao.

## Adaptacao local segura (tira o risco)
Nunca embutir chave no cliente; chave vai para cofre/conector. Preferir API sem auth ou com plano gratis real, ler termos e rate limit, tratar dado externo como nao confiavel, cache local para nao estourar cota.

## Regras gerais
- Custo zero por padrao; nada de cartao, assinatura ou conta nova sem aprovacao.
- Segredo no cofre/conector, nunca em arquivo, prompt ou relatorio.
- Postar, pagar, enviar mensagem, apagar e mudar conta: so com aprovacao.
