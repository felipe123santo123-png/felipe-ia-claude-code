# Felipe IA — Claude Code na nuvem

Repositório para usar o **Claude Code pelo celular**, sem computador.
O Claude trabalha numa máquina na nuvem da Anthropic — você só manda a tarefa
e ele devolve o resultado. Já vem com as 5 skills gratuitas de vídeo e áudio
que o Felipe escolheu.

> Incluído no seu plano **Claude Pro**, sem pagar nada a mais.
> Usa o mesmo limite do seu plano. Não é um Windows com tela:
> não grava vídeo, não abre programa com janela.

## Passo a passo — primeira vez no celular

**1. Conta no GitHub (se ainda não tem)**
Abre github.com no navegador do celular, cria a conta grátis com o seu e-mail
e confirma o e-mail. Se já tem conta, pula este passo.

**2. Cria o repositório**
No GitHub, toca em **+ → New repository**, nome `felipe-ia-claude-code`,
marca **Public** (público evita o erro mais comum, ver abaixo) e cria.
Depois sobe os arquivos desta pasta pra dentro dele
(botão **Add file → Upload files**).

**3. Abre o Claude Code na nuvem**
No navegador do celular, abre **claude.ai/code** e entra com a sua conta
do Claude (a mesma do Pro). Ou abre o aplicativo do Claude e toca no
ícone **</>** (Code) no topo da barra lateral.

**4. Conecta o GitHub (só na primeira vez)**
Ele vai pedir pra conectar o GitHub. Segue o pedido, aprova na página
do GitHub e volta pro claude.ai/code.

**5. Escolhe o repositório e manda a tarefa**
Embaixo da caixa de texto, toca em **Repo** e escolhe
`felipe-ia-claude-code`. Depois cola a primeira tarefa (abaixo) e envia.
Pode fechar o celular: ele continua trabalhando e te avisa quando terminar.
No fim, ele mostra o que mudou e cria uma branch pra você revisar.

## Primeira tarefa — copiar e colar

```
Instala as skills deste repositório rodando ./instalar-skills.sh
e confirma que as 5 carregaram: hyperframes, Remotion, ffmpeg-skill,
Anatomy e find-skills. Depois me diz quais funcionaram.
```

## Onde costuma dar erro (e o que fazer)

- **"Nenhum repositório aparece"** — o repositório está privado e o
  aplicativo do Claude não foi instalado nele. Resolve deixando o
  repositório **público** (passo 2) ou instalando o Claude GitHub App
  no repositório privado.
- **"Só aparece o botão de entrar no GitHub"** — o GitHub ainda não
  foi conectado. Volta no passo 4 e autoriza.
- **"GitHub access is required"** — só aparece em plano Team/Enterprise.
  No Pro não acontece.
- **Uma skill falhar na instalação** — me manda o print do erro que eu
  digo o que é. Não promete que não dá erro: o que está aqui foi
  verificado hoje (20/12/2026) nos READMEs oficiais, mas comando muda.

## As 5 skills (verificadas 20/12/2026)

| Skill | Pra que serve |
|---|---|
| **hyperframes** | Escreve o vídeo como HTML e renderiza em MP4 |
| **Remotion** | Vídeo em código React, com legenda (motor do Mateus) |
| **ffmpeg-skill** | Tira silêncio, legenda palavra por palavra, recorte 9:16 |
| **Anatomy** | Animação explicativa isométrica |
| **find-skills** | Acha e instala qualquer outra skill |

Lista completa com 128 itens verificados: `Skills_Video_Audio_Gratis.md`
(está com o Muse — pede quando quiser).

## Depois que instalar

Exemplo de tarefa pra mandar na nuvem:

```
Com a skill hyperframes, cria um vídeo vertical 9:16 de 50 segundos
sobre o Chatwoot, no formato: gancho com número nos 3 primeiros segundos,
seções de 4 a 6 segundos, um número em quase toda seção, CTA só no final.
Narração em pt-BR, ritmo rápido. Me entrega o MP4.
```
