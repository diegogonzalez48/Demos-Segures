#!/usr/bin/env bash
# Les quatre operacions de muntatge que fan falta per a una demo. L'original no es toca mai.
#   munta.sh retalla ENTRADA INICI FINAL SORTIDA          treu el que sobra al davant i al darrere
#   munta.sh tapa    ENTRADA X Y AMPLE ALT T1 T2 SORTIDA  rectangle sòlid entre els segons T1 i T2
#   munta.sh uneix   SORTIDA ENTRADA1 ENTRADA2...         enganxa trossos de la mateixa mida
#   munta.sh exporta ENTRADA SORTIDA [SUBTITOLS.srt]      so igualat, sense metadades, a punt per lliurar
set -euo pipefail

us() { sed -n '2,6s/^# \{0,1\}//p' "$0" >&2; exit 2; }
ff() { ffmpeg -hide_banner -v error -y "$@"; }
VIDEO=(-c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p)

[[ $# -ge 3 ]] || us
ordre=$1; shift
case $ordre in
  retalla)
    [[ $# -eq 4 ]] || us
    ff -i "$1" -ss "$2" -to "$3" "${VIDEO[@]}" -c:a aac "$4" ;;
  tapa)
    [[ $# -eq 8 ]] || us
    for n in "${@:2:6}"; do [[ $n =~ ^[0-9]+(\.[0-9]+)?$ ]] || us; done
    # Sòlid i no borrós: un text borrós de vegades es pot reconstruir.
    ff -i "$1" -vf "drawbox=x=$2:y=$3:w=$4:h=$5:color=black:t=fill:enable='between(t,$6,$7)'" "${VIDEO[@]}" -c:a copy "$8" ;;
  uneix)
    sortida=$1; shift
    entrades=(); for f in "$@"; do entrades+=(-i "$f"); done
    so=1; for f in "$@"; do [[ -n $(ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$f") ]] || so=0; done
    if ((so)); then
      ff "${entrades[@]}" -filter_complex "concat=n=$#:v=1:a=1[v][a]" -map '[v]' -map '[a]' "${VIDEO[@]}" -c:a aac "$sortida"
    else
      ff "${entrades[@]}" -filter_complex "concat=n=$#:v=1:a=0[v]" -map '[v]' "${VIDEO[@]}" "$sortida"
    fi ;;
  exporta)
    [[ $# -eq 2 || $# -eq 3 ]] || us
    subs=(); [[ $# -eq 2 ]] || subs=(-i "$3" -map 1:0 -c:s mov_text -metadata:s:s:0 language=cat)
    # -map_metadata -1 treu autor, títol i ruta. loudnorm deixa la veu a un volum normal.
    ff -i "$1" "${subs[@]}" -map 0:v:0 -map '0:a:0?' -map_metadata -1 -map_chapters -1 \
      "${VIDEO[@]}" -af loudnorm=I=-16:TP=-1.5 -ar 48000 -c:a aac -b:a 128k -movflags +faststart "$2" ;;
  *) us ;;
esac
