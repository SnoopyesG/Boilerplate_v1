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
