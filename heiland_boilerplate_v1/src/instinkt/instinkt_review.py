from __future__ import annotations
import argparse, pathlib, json, datetime as dt
from .tty import console, color_for

def load_flags(path: pathlib.Path):
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip(): continue
        yield json.loads(line)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", required=True, help="*_truth.jsonl")
    ap.add_argument("--outdir", default="session/instinkt/reviews")
    args = ap.parse_args()

    infile = pathlib.Path(args.file)
    flags = list(load_flags(infile))
    if not flags:
        console.print(f"[yellow]Keine Flags in {infile}[/]")
        return

    outdir = pathlib.Path(args.outdir); outdir.mkdir(parents=True, exist_ok=True)
    ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    review_file = outdir / f"{ts}_review.jsonl"

    console.print(f"[cyan]Review startet für[/] {infile}")
    decisions = []

    for i, flag in enumerate(flags, 1):
        rule = flag["rule"]
        span = flag["span"].strip().replace("\n", " ")
        console.print()
        console.print(f"[bold white]({i}/{len(flags)})[/] [{color_for(rule)}]{rule}[/]")
        console.print(f"→ [dim]{span}[/]")

        while True:
            console.print("[blue]Aktion?[/] (a=akzeptieren, v=verwerfen, k=kommentieren, s=skip, q=quit): ", end="")
            choice = input().strip().lower()
            if choice in ("a","v","k","s","q"): break
            console.print("[red]Ungültige Eingabe[/]")

        entry = {"rule": rule, "span": span, "decision": choice}
        if choice == "k":
            console.print("Kommentar: ", end="")
            entry["comment"] = input().strip()
        decisions.append(entry)

        if choice == "q":
            break

    with review_file.open("w", encoding="utf-8") as f:
        for d in decisions:
            f.write(json.dumps(d, ensure_ascii=False)+"\n")

    console.print(f"[green]Review gespeichert in[/] {review_file}")

if __name__ == "__main__":
    main()
