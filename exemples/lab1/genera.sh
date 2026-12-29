#!/usr/bin/env bash
# Torna a fer dolenta.mp4: la demo del lab 1, amb fuites a la imatge, als subtítols i a les metadades.
set -euo pipefail
cd "$(dirname "$0")"
vhs dolenta.tape
ffmpeg -v error -y -i base.mp4 -i dolenta.srt -map 0:v -map 1 -c:v copy -c:s mov_text \
  -metadata title="Entrega Marta Soler 2n ASIX" -metadata artist="marta.soler" \
  -metadata comment="Exportat des de C:\\Users\\marta.soler\\Desktop\\feina" -movflags +faststart dolenta.mp4
rm -f base.mp4
