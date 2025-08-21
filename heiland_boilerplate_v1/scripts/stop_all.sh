#!/usr/bin/env bash
pkill -f "sox -q" || true
pkill -f ffmpeg || true
pkill -f playback.py || true
echo "Stop: ok"
