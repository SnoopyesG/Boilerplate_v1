from __future__ import annotations
import argparse, pathlib, datetime as dt
from .clarity_filter import clarity_pass, summarize
from .truth_check import check, to_jsonl
from .config import load
from .tty import console

def resolve_outdir(cli_outdir: str | None, cfg: dict) -> pathlib.Path:
    outdir = cli_outdir or cfg.get("outdir") or cfg.get("clarity", {}).get("outdir") or "session/instinkt"
    p = pathlib.Path(outdir); p.mkdir(parents=True, exist_ok=True)
    return p

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="inp", required=True, help="Input-Text/Transkript")
    ap.add_argument("--outdir", default=None, help="Zielordner (überschreibt YAML)")
    ap.add_argument("--mode", default=None, help="memory|clarity|truth|both (überschreibt YAML)")
    args = ap.parse_args()

    raw_path = pathlib.Path(args.inp)
    if not raw_path.exists():
        raise SystemExit(f"Eingabedatei fehlt: {raw_path}")

    cfg = load()
    mode = (args.mode or cfg.get("mode", "both")).lower().strip()
    c_width = int(cfg.get("clarity", {}).get("width", 90))
    s_chars = int(cfg.get("summary_chars", 400))
    t_minlen = int(cfg.get("truth", {}).get("min_len", 5))
    t_rules = set(cfg.get("truth", {}).get("rules", ["EXTREM","WIDERSPRUCH","NEG_NEG","UNSCHAERFE","FREMDSIGNAL"]))
    outdir = resolve_outdir(args.outdir, cfg)

    ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    raw = raw_path.read_text(encoding="utf-8", errors="ignore")

    do_clarity = mode in ("clarity", "both")
    do_truth   = mode in ("truth", "both")

    if do_clarity:
        clear_txt = clarity_pass(raw, max_width=c_width)
        (outdir / f"{ts}_clarity.txt").write_text(clear_txt, encoding="utf-8")
        (outdir / f"{ts}_summary.txt").write_text(summarize(clear_txt, max_chars=s_chars), encoding="utf-8")

    if do_truth:
        flags = [f for f in check(raw) if len(f.span.split()) >= t_minlen and f.rule in t_rules]
        (outdir / f"{ts}_truth.jsonl").write_text(to_jsonl(flags), encoding="utf-8")

    print(f"OK → {outdir}")
    print_msg = f"OK → {outdir}"
    try:
        console.print(f"[green]{print_msg}[/]")
    except Exception:
        print(print_msg)

if __name__ == "__main__":
    main()
