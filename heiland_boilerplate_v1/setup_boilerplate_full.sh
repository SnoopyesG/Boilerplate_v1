# setup_boilerplate_full.sh
#!/usr/bin/env bash
set -euo pipefail

# Pfad anpassen, falls nötig:
PROJ=~/Desktop/heiland_boilerplate_v1
mkdir -p "$PROJ"/{scripts,src/app,session,data/{audio,text,index}}
cd "$PROJ"

# ---------- config.yaml ----------
cat > config.yaml <<'YAML'
PROJECT_NAME: "Heiland_exe"
DATA_DIR: "data"
SESSIONS_DIR: "session"
RECORD_MODE: "both"
AUDIO_SOURCE_DIR: "data/audio"
PARALLEL_STREAMS: 3
STAGGER_SECONDS: 5
OUTPUT_MIX: "session/mix_master.wav"
TEXT_SOURCE_DIR: "data/text"
CHUNK_SIZE: 600
CHUNK_OVERLAP: 120
INDEX_DIR: "data/index"
FFMPEG_BIN: "ffmpeg"
SOX_BIN: "sox"
PYTHON_BIN: ".venv/bin/python"
YAML

# ---------- justfile ----------
cat > justfile <<'MAKE'
set shell := ["bash", "-eu", "-o", "pipefail", "-c"]
PY := ". .venv/bin/activate; python"

venv:
	python3 -m venv .venv
	. .venv/bin/activate && pip install -U pip wheel
	. .venv/bin/activate && pip install -r requirements.txt

brew:
	brew list sox >/dev/null 2>&1 || brew install sox
	brew list ffmpeg >/dev/null 2>&1 || brew install ffmpeg

setup: brew venv

ingest:
	$(PY) src/ingest_audio.py
	$(PY) src/ingest_text.py
	@echo "OK ingest."

index:
	$(PY) src/chunker.py
	$(PY) src/embed_index.py

link:
	$(PY) src/graph_linker.py

mix name="pilot":
	$(PY) src/mix_builder.py --name {{name}}

play:
	bash scripts/play_sox.sh config.yaml &

record:
	bash scripts/record_ffmpeg.sh config.yaml &

stop:
	bash scripts/stop_all.sh

status:
	ps aux | egrep "sox|ffmpeg|afplay|playback.py" | egrep -v egrep || true

logs:
	ls -lah session || true

menu:
	$(PY) src/app/cli.py
MAKE

# ---------- requirements.txt ----------
cat > requirements.txt <<'REQ'
pyyaml
REQ

# ---------- bootstrap.command ----------
cat > bootstrap.command <<'BASH'
#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
chmod +x scripts/*.sh || true
just setup
mkdir -p data/audio data/text data/index session
open -a Terminal "$(pwd)/control.command"
echo "Bootstrap fertig. Jetzt control.command benutzen."
BASH
chmod +x bootstrap.command

# ---------- control.command ----------
cat > control.command <<'BASH'
#!/usr/bin/env bash
cd "$(dirname "$0")"
while true; do
  clear
  echo "== Heiland Boilerplate v1 =="
  echo "1) Play  2) Record  3) Stop  4) Status  5) Logs  6) Ingest  7) Index  8) Menu (CLI)  9) Exit"
  read -rp "> " c
  case "$c" in
    1) just play;;
    2) just record;;
    3) just stop;;
    4) just status; read -rp "Enter..." _;;
    5) just logs; read -rp "Enter..." _;;
    6) just ingest;;
    7) just index;;
    8) just menu;;
    9) exit 0;;
  esac
done
BASH
chmod +x control.command

# ---------- scripts/play_sox.sh ----------
cat > scripts/play_sox.sh <<'BASH'
#!/usr/bin/env bash
set -euo pipefail
CFG=${1:-config.yaml}

# read config (pyyaml)
read_yaml(){ python3 - "$CFG" <<'PY'
import sys, yaml
cfg=yaml.safe_load(open(sys.argv[1]))
for k in ("PARALLEL_STREAMS","STAGGER_SECONDS","AUDIO_SOURCE_DIR"):
    print(cfg[k])
PY
}
readarray -t CFGVALS < <(read_yaml)
PARALLEL="${CFGVALS[0]}"
STAGGER="${CFGVALS[1]}"
AUDIO_DIR="${CFGVALS[2]}"

shopt -s nullglob
mapfile -t FILES < <(ls -1 "$AUDIO_DIR"/* 2>/dev/null)
[ ${#FILES[@]} -gt 0 ] || { echo "Keine Audiodateien in $AUDIO_DIR"; exit 0; }

for i in $(seq 0 $((PARALLEL-1))); do
  f=${FILES[$((i % ${#FILES[@]}))]}
  PAN=$(python3 - <<'PY' ); import random; print(round(random.uniform(-1,1),2))
PY
  GAIN=$(python3 - <<'PY' ); import random; print(round(random.uniform(-8,3),1))
PY
  ( sleep $((i*STAGGER)); sox -q "$f" -d remix 1,2 vol ${GAIN}dB pan $PAN ) &
done
wait
BASH
chmod +x scripts/play_sox.sh

# ---------- scripts/record_ffmpeg.sh ----------
cat > scripts/record_ffmpeg.sh <<'BASH'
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
BASH
chmod +x scripts/record_ffmpeg.sh

# ---------- scripts/stop_all.sh ----------
cat > scripts/stop_all.sh <<'BASH'
#!/usr/bin/env bash
pkill -f "sox -q" || true
pkill -f ffmpeg || true
pkill -f playback.py || true
echo "Stop: ok"
BASH
chmod +x scripts/stop_all.sh

# ---------- src/app/cli.py ----------
cat > src/app/cli.py <<'PY'
import os, subprocess, sys

def run(cmd):
    print("$", cmd)
    subprocess.call(cmd, shell=True)

def main():
    while True:
        os.system("clear")
        print("== Heiland CLI ==")
        print("1) Ingest 2) Index 3) Play 4) Record 5) Stop 6) Status 7) Exit")
        c = input("> ").strip()
        if c == "1": run("just ingest")
        elif c == "2": run("just index")
        elif c == "3": run("just play")
        elif c == "4": run("just record")
        elif c == "5": run("just stop")
        elif c == "6": run("just status; read -p 'Enter...' _")
        elif c == "7": sys.exit(0)

if __name__ == "__main__":
    main()
PY

# ---------- src/*.py Platzhalter ----------
cat > src/ingest_audio.py <<'PY'
from pathlib import Path
src = Path("data/audio"); src.mkdir(parents=True, exist_ok=True)
print("No audio files; skipping audio ingest." if not any(src.iterdir()) else "Audio ingest OK")
PY

cat > src/ingest_text.py <<'PY'
from pathlib import Path
p = Path("data/text"); p.mkdir(parents=True, exist_ok=True)
(p/"test.txt").write_text("Test-Notiz. Drei Sätze. Ende.\n")
print("OK text → test.txt")
PY

cat > src/chunker.py <<'PY'
print("TODO: Text in Fragmente schneiden gemäß config.yaml")
PY

cat > src/embed_index.py <<'PY'
print("TODO: Embeddings erzeugen und in data/index speichern")
PY

cat > src/graph_linker.py <<'PY'
print("TODO: Graph aus Fragment-Ähnlichkeiten linken")
PY

cat > src/playback.py <<'PY'
print("TODO: Intelligentes Routing / Master-Mix steuern")
PY

# ---------- README.md ----------
cat > README.md <<'MD'
# Heiland Boilerplate v1
Start:
1) Doppelklick `bootstrap.command`
2) In `control.command` Play/Record testen

Ordner:
- data/audio – deine Memos
- data/text  – Notizen
- session    – Outputs (z. B. mix_master.wav)
MD

echo "✅ Fertig: $PROJ"

