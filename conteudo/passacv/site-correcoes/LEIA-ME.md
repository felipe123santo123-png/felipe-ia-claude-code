> **NÃO USAR.** O código do site fica com o Muse, que fez as correções por lá (22/12/2026). Esta pasta é só referência.

# Correções do site https://passacv.pages.dev

As 4 páginas desta pasta (`index`, `teste`, `kit`, `privacidade`) foram feitas a partir das páginas públicas de 22/12/2026.
**Ainda não estão no ar.** Precisam ir para o projeto original e ser publicadas de lá.

## 1. Urgente: publicar a parte do servidor

`POST /api/analisar` responde 405 e `GET /api/metricas` devolve a página inicial. As funções do servidor não foram publicadas; na demonstração, elas respondem.
Causa provável: o envio de arquivos pelo painel do Cloudflare não publica a pasta `functions`. É preciso publicar com o Wrangler (`npx wrangler pages deploy`), a partir da raiz do projeto, ou ligar o projeto a um repositório Git.
Depois, conferir se a chave do Gemini e `MOCK=false` estão no ambiente de produção.

## 2. Trocar as 4 páginas

Substituir só estes 4 arquivos no projeto original, sem apagar CSS, JS, `functions` e as outras páginas.
**Não publicar esta pasta sozinha:** isso tiraria o resto do site do ar.
`corrige.py` faz as mesmas trocas: `python3 corrige.py <pasta-do-site> <pasta-de-saida>`.

## O que mudou

- Botões de compra: "Em breve", desativados. R$ 9,90 aparece como "preço previsto".
- Privacidade: contato felipeboks@gmail.com, sem os textos internos.
- Kit: "Em breve", sem os textos sobre funil e Cakto.
- Teste: só o aviso do Gemini que fica nos detalhes, junto do consentimento.
- Início: "Algumas empresas usam".
- Rodapé das 4 páginas: "Lançamento real — Gemini gratuito" virou "A nota é uma estimativa".

## Não mexido

`checkout`, `upsell`, `downsell` e `entrega` ainda têm o rodapé antigo, e três delas falam da Cakto. Nenhum botão ativo leva a elas.
