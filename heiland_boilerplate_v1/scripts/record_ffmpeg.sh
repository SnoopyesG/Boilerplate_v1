#!/usr/bin/env bash
set -euo pipefail
CFG=${1:-config.yaml}
OUT=$(python3 - "$CFG" <<'PY'
import sys,yaml
print(yaml.safe_load(open(sys.argv[1]))['OUTPUT_MIX'])
PY
)
# Hinweis: Für Systemaudio ggf. BlackHole/BackgroundMusic installieren.
ffmpeg -f avfoundation -i ":0" -ac 2 -ar 48000 -c:a pcm_s16le "$OUT"
