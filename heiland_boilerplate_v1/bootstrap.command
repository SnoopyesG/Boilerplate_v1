#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
chmod +x scripts/*.sh || true
just setup
mkdir -p data/audio data/text data/index session
open -a Terminal "$(pwd)/control.command"
echo "Bootstrap fertig. Jetzt control.command benutzen."
