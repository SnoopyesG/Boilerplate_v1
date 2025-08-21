#!/usr/bin/env bash
# bash 3.2 kompatibel (macOS)
set -euo pipefail
CFG=${1:-config.yaml}

# Werte aus YAML holen (per python, ohne readarray)
PARALLEL=$(python3 - "$CFG" <<'PY'
import sys,yaml; print(yaml.safe_load(open(sys.argv[1]))['PARALLEL_STREAMS'])
PY
)
STAGGER=$(python3 - "$CFG" <<'PY'
import sys,yaml; print(yaml.safe_load(open(sys.argv[1]))['STAGGER_SECONDS'])
PY
)
AUDIO_DIR=$(python3 - "$CFG" <<'PY'
import sys,yaml; print(yaml.safe_load(open(sys.argv[1]))['AUDIO_SOURCE_DIR'])
PY
)

# Dateien einsammeln (ohne mapfile/readarray)
FILES=()
if [ -d "$AUDIO_DIR" ]; then
  for f in "$AUDIO_DIR"/*; do
    [ -f "$f" ] && FILES+=("$f")
  done
fi
if [ ${#FILES[@]} -eq 0 ]; then
  echo "Keine Audiodateien in $AUDIO_DIR"; exit 0
fi

# PARALLEL Streams, versetzt starten, mit Random-Pan/Gain
i=0
while [ $i -lt "$PARALLEL" ]; do
  idx=$(( i % ${#FILES[@]} ))
  f="${FILES[$idx]}"

  PAN=$(python3 - <<'PY'
import random; print(round(random.uniform(-1,1),2))
PY
)
  GAIN=$(python3 - <<'PY'
import random; print(round(random.uniform(-8,3),1))
PY
)

  ( sleep $(( i * STAGGER )); sox -q "$f" -d remix 1,2 vol "${GAIN}"dB pan "$PAN" ) &
  i=$(( i + 1 ))
done

wait

