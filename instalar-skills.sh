#!/usr/bin/env bash
# Instala as 5 skills gratuitas de vídeo e áudio no Claude Code.
# Comandos copiados dos READMEs oficiais e verificados em 20/12/2026.
# Roda dentro de uma sessão do Claude Code (nuvem ou computador).
set -e

echo "1/5 hyperframes — vídeo como HTML, renderiza em MP4"
npx skills add heygen-com/hyperframes

echo "2/5 Remotion — vídeo em código React, com legenda"
npx skills add remotion-dev/skills

echo "3/5 ffmpeg-skill — edição local: silêncio, legenda, recorte 9:16"
npx ffmpeg-skill setup

echo "4/5 Anatomy — animação explicativa isométrica"
npx skills add wheresryan22/anatomy -g -a claude-code

echo "5/5 find-skills — acha e instala qualquer outra skill"
npx skills add https://github.com/vercel-labs/skills --skill find-skills

echo "Pronto. As 5 skills foram instaladas."
