from __future__ import annotations
import pathlib, yaml

def load(path: str | None = None) -> dict:
    p = pathlib.Path(path or "config/instinkt.yaml")
    if not p.exists(): return {}
    return yaml.safe_load(p.read_text(encoding="utf-8")) or {}
