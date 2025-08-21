from __future__ import annotations
import re, textwrap

PUNKTUATION = re.compile(r"\s+([,.!?;:])")
MEHRFACH = re.compile(r"[ \t]{2,}")
FÜLLER = re.compile(r"\b(ähm|äh|halt|sozusagen|irgendwie|quasi|eigentlich|glaube|vielleicht)\b", re.I)

def normalize(s: str) -> str:
    s = s.replace("\r", "")
    s = re.sub(MEHRFACH, " ", s)
    s = re.sub(PUNKTUATION, r"\1", s)
    return s.strip()

def simplify_sentence(s: str) -> str:
    s = FÜLLER.sub("", s)
    s = re.sub(r"\b(?:gar|voll|mega|ultra)\b", "", s, flags=re.I)
    s = re.sub(r"\b(so|halt)\b", "", s, flags=re.I)
    s = re.sub(r"\s{2,}", " ", s).strip()
    return s

def clarity_pass(text: str, max_width: int = 90) -> str:
    text = normalize(text)
    sätze = re.split(r"(?<=[.!?])\s+", text) if text else []
    clean = [simplify_sentence(s) for s in sätze if s.strip()]
    clean_text = " ".join(clean)
    return "\n".join(textwrap.wrap(clean_text, width=max_width))

def summarize(text: str, max_chars: int = 400) -> str:
    """Ultrakurz: erste Sätze bis Limit (später LLM ersetzen)."""
    text = normalize(text)
    out = []
    for s in re.split(r"(?<=[.!?])\s+", text):
        if len(" ".join(out) + " " + s) > max_chars: break
        out.append(s)
    return " ".join(out).strip()

