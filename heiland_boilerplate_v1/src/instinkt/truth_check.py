from __future__ import annotations
import re, json
from dataclasses import dataclass, asdict
from typing import List

# Heuristiken (später ML/LLM)
EXTREM = re.compile(r"\b(immer|nie|jeder|niemand|100%|auf jeden fall)\b", re.I)
WIDERSPRUCH = re.compile(r"\b(aber|doch|trotzdem|gleichzeitig)\b", re.I)
NEG_NEG = re.compile(r"\b(nicht.*kein|kein.*nicht)\b", re.I)
UNSCHÄRFE = re.compile(r"\b(irgendwie|vielleicht|könnte|glaube|eventuell)\b", re.I)
FREMDSIGNAL = re.compile(r"\[(?:musik|geräusch|hintergrund|rauschen)\]", re.I)

@dataclass
class Flag:
    idx: int
    span: str
    rule: str
    note: str

def split_sentences(text: str) -> List[str]:
    return re.split(r"(?<=[.!?])\s+", text.strip())

def check(text: str) -> List[Flag]:
    flags: List[Flag] = []
    for i, s in enumerate(split_sentences(text)):
        if not s: continue
        if EXTREM.search(s): flags.append(Flag(i, s, "EXTREM", "Absolute Aussage prüfen."))
        if WIDERSPRUCH.search(s): flags.append(Flag(i, s, "WIDERSPRUCH", "Kontextbruch möglich."))
        if NEG_NEG.search(s): flags.append(Flag(i, s, "NEG_NEG", "Doppelte Negation."))
        if UNSCHÄRFE.search(s): flags.append(Flag(i, s, "UNSCHAERFE", "Unklare Modaler."))
        if FREMDSIGNAL.search(s): flags.append(Flag(i, s, "FREMDSIGNAL", "Evtl. Fremdquelle."))
    return flags

def to_jsonl(flags: List[Flag]) -> str:
    return "\n".join(json.dumps(asdict(f), ensure_ascii=False) for f in flags)
