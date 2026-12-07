#!/bin/sh
# Prepara o video do heroi para a web, a partir de Vídeos/IBACsite.mov
#
# Gera tres ficheiros em assets/video/:
#   heroi-grande.mp4  1600x582, para ecras largos
#   heroi-movel.mp4    960x350, para telemovel
#   capa.webp          primeiro fotograma, mostrado enquanto o video carrega
#
# Precisa do ffmpeg. Se nao existir no sistema:
#   python3 -m venv venv && ./venv/bin/pip install imageio-ffmpeg
#   FF=$(./venv/bin/python -c "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())")
set -e
BASE="$(cd "$(dirname "$0")" && pwd)"
ORIGEM="${1:-$BASE/Vídeos/IBACsite.mov}"
DESTINO="$BASE/assets/video"
FF="${FF:-ffmpeg}"

mkdir -p "$DESTINO"

# sem audio, faststart para comecar a tocar antes de acabar de descarregar
"$FF" -hide_banner -loglevel error -i "$ORIGEM" -an \
  -vf "scale=1600:582:flags=lanczos" -c:v libx264 -profile:v main -level 4.0 \
  -crf 27 -preset slow -pix_fmt yuv420p -g 60 -movflags +faststart \
  -y "$DESTINO/heroi-grande.mp4"

"$FF" -hide_banner -loglevel error -i "$ORIGEM" -an \
  -vf "scale=960:350:flags=lanczos" -c:v libx264 -profile:v main -level 3.1 \
  -crf 29 -preset slow -pix_fmt yuv420p -g 60 -movflags +faststart \
  -y "$DESTINO/heroi-movel.mp4"

"$FF" -hide_banner -loglevel error -i "$ORIGEM" \
  -vf "scale=1600:582:flags=lanczos" -frames:v 1 -q:v 3 -y "$DESTINO/capa.jpg"
python3 -c "
from PIL import Image
im = Image.open('$DESTINO/capa.jpg'); im.save('$DESTINO/capa.webp','WEBP',quality=72,method=6)
" && rm -f "$DESTINO/capa.jpg"

# ---- receita para um cartaz em video (ex: o culto com o Pr. Juninho Afram) ----
# Mais comprimido que o do heroi: tem muito movimento e so descarrega quando o evento esta aberto.
# Esta parada porque esse evento ja passou. Para a voltar a usar:
#   EVENTO_VIDEO=1 FF=... ./preparar_video.sh
EVENTO="$BASE/Vídeos/Junhio_LED.mov"
EVDEST="$BASE/assets/eventos"
if [ "$EVENTO_VIDEO" = "1" ] && [ -f "$EVENTO" ]; then
  "$FF" -hide_banner -loglevel error -i "$EVENTO" -vf "scale=1280:466:flags=lanczos" \
    -c:v libx264 -profile:v high -level 4.0 -crf 31 -preset veryslow -tune film -pix_fmt yuv420p -g 90 \
    -c:a aac -b:a 96k -ac 2 -movflags +faststart -y "$EVDEST/juninho.mp4"
  "$FF" -hide_banner -loglevel error -i "$EVENTO" -vf "scale=854:310:flags=lanczos" \
    -c:v libx264 -profile:v main -level 3.1 -crf 32 -preset veryslow -tune film -pix_fmt yuv420p -g 90 \
    -c:a aac -b:a 64k -ac 2 -movflags +faststart -y "$EVDEST/juninho-movel.mp4"
  "$FF" -hide_banner -loglevel error -ss 5 -i "$EVENTO" -vf "scale=1280:466:flags=lanczos" \
    -frames:v 1 -q:v 3 -y "$EVDEST/juninho-capa.jpg"
  python3 -c "
from PIL import Image
Image.open('$EVDEST/juninho-capa.jpg').save('$EVDEST/juninho-capa.webp','WEBP',quality=74,method=6)
" && rm -f "$EVDEST/juninho-capa.jpg"
fi

ls -lh "$DESTINO"
