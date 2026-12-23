# PassaCV · Pendências (23/12/2026)

Nada vai ao ar até o Felipe confirmar que o Muse liberou o site.

## Conferência do site (só currículos inventados, nenhum pagamento)
- [x] O servidor responde (`mock: false`)
- [x] A nota sai em ~2 s, mas 2 de 7 tentativas deram erro 504 (limite de 20 s)
- [x] Contato, "Algumas empresas usam", sem o texto da "decisão do Felipe", sem aviso repetido, sem o rodapé antigo
- [x] Botão de compra leva ao checkout, que mostra "Pagar com Pix — R$ 9,90" com link da Cakto

## Para o Muse
Recado de 23/12/2026: a correção do pagamento fantasma está sendo publicada. Os outros itens foram corrigidos ou encaminhados e vão no pacote v8, ainda sem autorização. Marcar só depois de conferir no ar.
- [ ] O checkout mostra, junto do botão de pagar, o erro "O pagamento via Pix (Cakto) ainda não foi configurado"
- [ ] A IA chama datas de 2025 de "futuras": informar a data atual no pedido ao Gemini
- [ ] Erro 504 em 2 de 7 análises
- [ ] Kit ainda diz que a Cakto não foi configurada e "itens do funil"; a home diz "oferta em teste futuro"
- [ ] Privacidade ainda diz "decisão do responsável, 22/12/2026"
- [ ] `/api/metricas` é público e mostra vendas e receita (hoje, a compra fantasma de R$ 90,00)
- [ ] A página inicial ainda mostra o "Depois" da Ana Clara com nota 88, e-mail, telefone, datas, "4 anos", Excel e "40 clientes por dia". O 41 também não bate com a análise real (25, 25, 20)
- [ ] Publicar a correção do pagamento fantasma e testar uma compra real, até a entrega do PDF

## Para o Felipe
- [ ] ManyChat e Zernio: login (ver `publicar/LEIA-ME.md`)

## Quando o v8 entrar no ar (ordem)
1. Conferir os itens do Muse, inclusive o cartão "Depois" da página inicial.
2. Medir a Ana Clara 3 vezes na análise real e trocar o 41 no vídeo 1: capa, cena 4 (tela e fala), cartões das cenas 4 a 8 e legenda.
3. Medir a Lívia 3 vezes e produzir o Reel 2.
4. Conferir o Carrossel 1 (slides 3, 4 e 6 já corrigidos) e mandar tudo para o Felipe aprovar.
5. Só então juntar a branch na main. Decisão de 23/12/2026: nada junta antes.

## Depois da compra real testada
- [ ] Incluir o trecho dos R$ 9,90 na DM e trocar a resposta "Quanto custa?"
- Gemini: fica no plano gratuito; pago só quando houver vendas.
