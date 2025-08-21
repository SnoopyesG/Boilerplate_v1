from __future__ import annotations
import json, argparse, pathlib, collections
from .tty import console, simple_table, color_for, titled_panel

def load_flags(p: pathlib.Path):
    for line in p.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line: 
            continue
        yield json.loads(line)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--indir", default="session/instinkt")
    ap.add_argument("--top", type=int, default=5)
    args = ap.parse_args()

    indir = pathlib.Path(args.indir)
    files = sorted(indir.glob("*_truth.jsonl"))
    if not files:
        console.print("[yellow]Keine *_truth.jsonl gefunden.[/]")
        raise SystemExit(2)

    buckets = collections.Counter()
    samples = collections.defaultdict(list)

    for f in files:
        for flag in load_flags(f):
            rule = flag["rule"]
            buckets[rule] += 1
            if len(samples[rule]) < 3:
                span = str(flag.get("span","")).strip().replace("\n"," ")[:200]
                samples[rule].append(span)

    t = simple_table("INSTINKT – Top-Regeln", ["Regel", "Count", "Beispiele"])
    for rule, cnt in buckets.most_common(args.top):
        ex = "\n• " + "\n• ".join(samples[rule]) if samples[rule] else "-"
        t.add_row(f"[{color_for(rule)}]{rule}[/]", str(cnt), ex)

    titled_panel("Merge-Report", f"{len(files)} Dateien ausgewertet")
    console.print(t)
    console.print("[dim]Tipp: Regeln/Schwellen in config/instinkt.yaml anpassen.[/]")

if __name__ == "__main__":
    main()
