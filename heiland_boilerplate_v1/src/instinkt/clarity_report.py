from __future__ import annotations
import argparse, pathlib, re
from .tty import console, simple_table, titled_panel

def stats(text: str):
    words = re.findall(r"\w+", text, flags=re.UNICODE)
    sents = re.split(r"(?<=[.!?])\s+", text.strip()) if text.strip() else []
    avg = (sum(map(len, words))/len(words) if words else 0)
    return len(words), len(sents), avg

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", required=True)
    args = ap.parse_args()
    p = pathlib.Path(args.file)
    t = p.read_text(encoding="utf-8", errors="ignore")
    w, s, avg = stats(t)

    titled_panel("Clarity-Report", p.name)
    tab = simple_table("Text-Metriken", ["Metrik", "Wert"])
    tab.add_row("Wörter", f"{w}")
    tab.add_row("Sätze", f"{s}")
    tab.add_row("Ø Wortlänge", f"{avg:.2f}")
    console.print(tab)

if __name__ == "__main__":
    main()
