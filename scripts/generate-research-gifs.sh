#!/usr/bin/env bash
# Creates short, lightweight, automatically looping previews from YOUR existing videos.
# Run from any directory: bash scripts/generate-research-gifs.sh
set -euo pipefail
cd "$(dirname "$0")/.."

if ! command -v ffmpeg >/dev/null 2>&1; then
  echo 'ffmpeg is required. On macOS: brew install ffmpeg' >&2
  exit 1
fi
mkdir -p assets/img/previews

make_gif() {
  local input="$1" output="$2" start="$3"
  if [[ ! -f "$input" ]]; then
    echo "Missing source (skipped): $input" >&2
    return 0
  fi
  # 3 seconds, 8 frames/s, 480px wide, optimized palette, infinite looping.
  # Adjust 'start' for each video if the first motion occurs later.
  ffmpeg -hide_banner -loglevel error -y -ss "$start" -i "$input" -t 3 \
    -filter_complex '[0:v]fps=8,scale=480:-1:flags=lanczos,split[a][b];[a]palettegen=stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=5' \
    -loop 0 "$output"
  echo "Created $output"
}

make_gif 'assets/video/DP_Longhorizon__.mp4' 'assets/img/previews/piper-manipulation.gif' 1
make_gif 'assets/video/UR_DP_Force_demo_lantern_third_1.8x.mp4' 'assets/img/previews/ur5e-peg-in-hole.gif' 1
make_gif 'assets/video/navisioner_demo_video_compressed.mp4' 'assets/img/previews/navisioner-navigation.gif' 1

echo 'Done. Commit GIFs in assets/img/previews/ along with the updated site files.'
